import sys,os,json,subprocess,bisect,concurrent.futures as cf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import edl5 as E4
S='/tmp/claude-0/s/610212066254/scratchpad/'; V=S; ED=S+'build/'
FPS=30; FONT='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
OUT=ED+(sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('--') else 'r1')+'/'
for d in ('shots','cap'): os.makedirs(OUT+d,exist_ok=True)
VO='/home/user/motish/video-05/voice/VO5_clean.mp3'
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: raise RuntimeError(' '.join(cmd)[:400]+'\n'+r.stderr[-1500:])
    return r.stdout
CUTS={}
for k in E4.SRC:
    f=S+f'shots/{k}.cuts.json'
    CUTS[k]=sorted(set(x for ab in json.load(open(f)) for x in ab)) if os.path.exists(f) else [0.0]
def span(src,a,d):
    ts=CUTS[src]; i=bisect.bisect_right(ts,a+0.01)
    c0=ts[i-1] if i>0 else 0.0; c1=ts[i] if i<len(ts) else a+999
    lo,hi=c0+0.15,c1-0.15
    if a+d<=hi: return a,1.0,''
    if hi-lo>=d: return round(hi-d,2),1.0,'shifted'
    st=max(lo,a-3); sp=(hi-st)/d
    return round(st,2),sp,('SLOW %.2f'%sp)
P=[{'t0':t} for t,_ in json.load(open('/home/user/motish/video-05/edit/paras.json'))]
TOTAL=E4.VOEND+E4.END_TAIL
keys=sorted(E4.EDL); plan=[]
for n,i in enumerate(keys):
    items=E4.EDL[i]; f0=round(P[i]['t0']*FPS) if i>0 else 0
    f1=round(P[keys[n+1]]['t0']*FPS) if n+1<len(keys) else round(TOTAL*FPS)
    W=sum(x[3] for x in items); cum=0; prev=f0
    for k,(kind,src,a,w,cap) in enumerate(items):
        cum+=w; end=f0+round(cum/W*(f1-f0)); nfr=end-prev; prev=end
        sh=dict(id=f'{i:02d}_{k}',p=i,kind=kind,src=src,a=a,frames=nfr,cap=None,ov=None,speed=1.0,t=round((end-nfr)/FPS,2))
        if kind in('clip','title','cardov'):
            st,sp,note=span(src,a,nfr/FPS); sh.update(a=st,speed=sp,note=note)
            if sp<0.72: print('WARN too slow',sh['id'],src,st,round(sp,2),flush=True)
            sh['cap']=cap if kind=='clip' and cap else E4.SRC[src][2]
            if kind in('title','cardov'): sh['ov']=cap
        if kind in('photo','photop'): sh['cap']=E4.PHOTOS[src][1]
        plan.append(sh)
json.dump(plan,open(OUT+'plan.json','w'),indent=0)
for s in plan:
    if s.get('note'): print(s['id'],s['src'],s['a'],round(s['frames']/FPS,2),s['note'])
assert sum(s['frames'] for s in plan)==round(TOTAL*FPS)
print('shots',len(plan),'total',TOTAL)
if '--plan' in sys.argv: sys.exit()
def esc(p): return p.replace(':','\\:')
HD='crop=ih*4/3-12:ih-8'; SD='yadif=deint=interlaced,crop=iw-16:ih-8'
SRC_FIT={'sd':SD,'load':HD+',eq=gamma=1.28:contrast=1.06:saturation=1.3','resc':HD+',eq=gamma=1.15:contrast=1.03','jol':HD+',eq=gamma=1.08:contrast=1.15:saturation=1.1','res':HD+',eq=gamma=1.12',
 'dark':SD+',eq=gamma=1.45:contrast=1.05:saturation=1.1','over':SD+',eq=gamma=0.68:saturation=1.0,colorlevels=romax=0.90:gomax=0.88:bomax=0.82','fac':HD+',eq=gamma=0.95,colorlevels=rimin=0.16:gimin=0.20:bimin=0.20:rimax=0.86:gimax=0.86:bimax=0.84,eq=saturation=1.3','t66':SD+',eq=gamma=0.8:saturation=1.05,colorlevels=romax=0.90:gomax=0.88:bomax=0.84','ks':SD+',eq=gamma=1.1,colorbalance=rm=-0.10:bm=-0.04:gm=0.03:rh=-0.08:bh=-0.03:rs=-0.05'}
def film(kind,sid):
    y=E4.YPOS.get(sid,E4.YDEF)
    return f"fps=30,{SRC_FIT[kind]},scale=1920:1440:flags=lanczos,setsar=1,crop=1920:1080:0:{y},unsharp=5:5:0.5"
def zoom(img,N,z,mode,fade=False):
    d=N/FPS
    if mode=='cover': pre="scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,unsharp=5:5:0.6,setsar=1,"
    elif mode=='fit': pre="scale=3840:2160:force_original_aspect_ratio=decrease,pad=3840:2160:(ow-iw)/2:(oh-ih)/2,setsar=1,"
    else: pre="scale=3840:2160,setsar=1,"
    vf=pre+f"zoompan=z='1+{z}*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30"
    if fade: vf+=f',fade=t=in:st=0:d=0.3,fade=t=out:st={max(0,d-0.3):.3f}:d=0.3'
    return ['-loop','1','-framerate','30','-i',img],vf
def render(s):
    out=OUT+f'shots/{s["id"]}.mp4'
    if os.path.exists(out): return out
    N=s['frames']; d=N/FPS; fc=False
    if s['kind'] in('clip','title'):
        path,kind,_=E4.SRC[s['src']]
        inp=['-ss',f'{s["a"]:.3f}','-t',f'{d*s["speed"]+0.5:.2f}','-i',path]
        vf=film(kind,s['id'])+(f',setpts=PTS/{s["speed"]:.4f},fps=30' if s['speed']<0.999 else '')
        if s['kind']=='title':
            inp+=['-loop','1','-i',V+f'gfx/out/{s["ov"]}.png']; hold=min(d-0.6,5.0)
            vf=f'[0:v]{vf}[b];[1:v]format=rgba,fade=t=in:st=0.3:d=0.6:alpha=1,fade=t=out:st={hold-0.6:.2f}:d=0.6:alpha=1[o];[b][o]overlay=0:0:shortest=1'
            fc=True; s=dict(s,cap=None)
    if s['kind']=='cardov':
        path,kind,_=E4.SRC[s['src']]
        inp=['-ss',f'{s["a"]:.3f}','-t',f'{d*s["speed"]+0.5:.2f}','-i',path,'-loop','1','-i',V+f'gfx/out/{s["ov"]}.png']
        base=film(kind,s['id'])+(f',setpts=PTS/{s["speed"]:.4f},fps=30' if s['speed']<0.999 else '')
        vf=f'[0:v]{base}[b];[1:v]format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st={d-0.4:.2f}:d=0.4:alpha=1[o];[b][o]overlay=0:0:shortest=1'
        fc=True
    elif s['kind']=='map': inp,vf=zoom(V+f'gfx/out/{s["src"]}.png',N,0.035,'stretch')
    elif s['kind']=='still': inp,vf=zoom(V+f'gfx/out/{s["src"]}.png',N,0,'stretch')
    elif s['kind']=='card': inp,vf=zoom(V+f'gfx/out/{s["src"]}.png',N,0.03,'stretch',fade=True)
    elif s['kind']=='photo': inp,vf=zoom(E4.PHOTOS[s['src']][0],N,0.06,'cover')
    elif s['kind']=='photop':
        img=E4.PHOTOS[s['src']][0]
        inp=['-loop','1','-framerate','30','-i',img]
        vf=(f"split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=120:steps=3,eq=brightness=-0.32:saturation=0.5[bg];"
            f"[b]scale=-2:1080:flags=lanczos,unsharp=5:5:0.6[fg];[bg][fg]overlay=(W-w)/2:0,setsar=1,"
            f"scale=3840:2160,zoompan=z='1+0.04*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30")
        fc=True
    elif s['kind']=='end':
        inp=['-loop','1','-framerate','30','-i',V+f'gfx/out/{s["src"]}.png']; vf='scale=1920:1080,setsar=1,fade=t=in:st=0:d=0.5'
    if s.get('cap'):
        cp=OUT+f'cap/{s["id"]}.txt'; open(cp,'w').write(s['cap'])
        vf+=f",drawtext=fontfile={FONT}:textfile={esc(cp)}:fontsize=24:fontcolor=white@0.95:borderw=2:bordercolor=black@0.7:shadowcolor=black@0.6:shadowx=1:shadowy=1:x=40:y=h-56"
    vf+=',format=yuv420p'
    flt=['-filter_complex',vf] if fc else ['-vf',vf]
    run(['ffmpeg','-v','error','-y']+inp+flt+['-frames:v',str(N),'-r',str(FPS),'-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-an',out+'.tmp.mp4'])
    n=int(run(['ffprobe','-v','error','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames','-of','csv=p=0',out+'.tmp.mp4']).strip())
    if n!=N: raise RuntimeError(f'{s["id"]}: {n} frames, wanted {N}')
    os.rename(out+'.tmp.mp4',out); return out
fails=0
with cf.ThreadPoolExecutor(4) as ex:
    futs={ex.submit(render,s):s['id'] for s in plan}
    for f in cf.as_completed(futs):
        try: f.result()
        except Exception as e: print('FAIL',futs[f],e,flush=True); fails+=1
print('rendered',len(plan),'fails',fails,flush=True)
if fails: sys.exit(1)
lst=OUT+'list.txt'; open(lst,'w').write(''.join(f"file '{OUT}shots/{s['id']}.mp4'\n" for s in plan))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',OUT+'video.mp4'])
run(['ffmpeg','-v','error','-y','-i',OUT+'video.mp4','-i',VO,'-filter_complex','[1:a]apad[a]','-map','0:v','-map','[a]','-t',f'{TOTAL:.3f}','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT+'draft.mp4'])
print('done',flush=True)
