import sys,os,json,subprocess,bisect,concurrent.futures as cf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import edl2
S='/tmp/claude-0/s/076769440730/scratchpad/'; V=S+'v2/'; E=V+'edit/'
FPS=30; FONT='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
OUT=E+'r3/'
for d in ('shots','cap'): os.makedirs(OUT+d,exist_ok=True)
VO='/home/user/motish/video-02/voice/VO2_clean.mp3'; VOEND=954.07
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: raise RuntimeError(' '.join(cmd)[:400]+'\n'+r.stderr[-1500:])
    return r.stdout
# scene cuts per source
def nara_cuts(name):
    ts=[]
    for line in open(V+f'scout/{name}.shots.txt'):
        p=line.split(); ts+= [float(p[1]),float(p[2])]
    return sorted(set(ts))
def pts_cuts(path):
    return sorted(float(l.split('pts_time:')[1].split()[0]) for l in open(path) if 'pts_time' in l)
CUTS={'DOG':sorted([0.0]+[float(x) for x in open(V+'scout/dimoc.scenes.txt').read().split()]+[51.0,145.2,149.7,204.6,208.6,220.8,228.7,233.2,235.1,1106.3,1142.3,1148.5,1293.0,1404.1]),
 'WD':nara_cuts('wardog67'),'TA':nara_cuts('tsnatk2'),'TM':nara_cuts('tsnatk1'),'T66':sorted(nara_cuts('tsn66')+[32.6]),'BH':nara_cuts('bienhoa'),
 'TAK1':[0.0]+pts_cuts(S+'films2/scout/342-usaf-42816a-r1.scenes.txt')+[1502.1],'TAK2':[0.0]+pts_cuts(S+'films2/scout/342-usaf-42816a-r2.scenes.txt')+[1708.1]}
def span(src,a,d):
    ts=CUTS[src]; i=bisect.bisect_right(ts,a+0.01)
    c0=ts[i-1] if i>0 else 0.0; c1=ts[i] if i<len(ts) else a+999
    lo,hi=c0+0.1,c1-0.1
    if a+d<=hi: return a,1.0,''
    if hi-lo>=d: return round(hi-d,2),1.0,'shifted'
    sp=(hi-max(lo,a-3))/d; st=max(lo,a-3)
    return round(st,2),sp,('SLOW %.2f'%sp)
P=json.load(open(E+'paras.json'))
starts=[0.0]+[p['t0'] for p in P[1:]]+[VOEND]
TOTAL=VOEND+edl2.END_TAIL
plan=[]
for i in sorted(edl2.EDL):
    items=edl2.EDL[i]; f0=round(starts[i]*FPS); f1=round((starts[i+1] if i<65 else TOTAL)*FPS)
    W=sum(x[3] for x in items); cum=0; prev=f0
    for k,(kind,src,a,w,cap) in enumerate(items):
        cum+=w; end=f0+round(cum/W*(f1-f0)); n=end-prev; prev=end
        sh=dict(id=f'{i:02d}_{k}',p=i,kind=kind,src=src,a=a,frames=n,cap=cap,speed=1.0,t=round((end-n)/FPS,2))
        if kind in('clip','title'):
            st,sp,note=span(src,a,n/FPS); sh.update(a=st,speed=sp,note=note)
            if sp<0.72: print('WARN too slow',sh,flush=True)
            if not cap and kind=='clip': sh['cap']=edl2.SRC[src][2]
        if kind=='photo': sh['cap']=edl2.PH[src][1]
        plan.append(sh)
json.dump(plan,open(OUT+'plan.json','w'),indent=0)
for s in plan:
    if s.get('note'): print(s['id'],s['src'],s['a'],round(s['frames']/FPS,2),s['note'])
assert sum(s['frames'] for s in plan)==round(TOTAL*FPS)
if '--plan' in sys.argv: sys.exit()
def esc(p): return p.replace(':','\\:')
FILM={'dimoc':'yadif=deint=interlaced,crop=iw-16:ih-8,scale=1440:1080,setsar=1,pad=1920:1080:240:0,fps=30',
      'nara':'fps=30,crop=iw-12:ih-8,scale=1440:1080,setsar=1,pad=1920:1080:240:0',
      'nara66':'fps=30,crop=iw-12:ih-8,eq=contrast=1.3:brightness=-0.10:saturation=1.25:gamma=0.9,scale=1440:1080,setsar=1,pad=1920:1080:240:0'}
def zoom(img,N,z,fade=False,fit=True):
    d=N/FPS
    vf=(f"scale=3840:2160:force_original_aspect_ratio=decrease,pad=3840:2160:(ow-iw)/2:(oh-ih)/2,setsar=1," if fit else "scale=3840:2160,setsar=1,")
    vf+=f"zoompan=z='1+{z}*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30"
    if fade: vf+=f',fade=t=in:st=0:d=0.3,fade=t=out:st={max(0,d-0.3):.3f}:d=0.3'
    return ['-loop','1','-framerate','30','-i',img],vf
def render(s):
    out=OUT+f'shots/{s["id"]}.mp4'
    if os.path.exists(out): return out
    N=s['frames']; d=N/FPS; extra=[]
    if s['kind'] in('clip','title'):
        path,kind,_=edl2.SRC[s['src']]
        need=d*s['speed']+0.5
        inp=['-ss',f'{s["a"]:.3f}','-t',f'{need:.2f}','-i',path]
        vf=FILM[kind]+(f',setpts=PTS/{s["speed"]:.4f},fps=30' if s['speed']<0.999 else '')
        if s['kind']=='title':
            inp+=['-loop','1','-i',V+'gfx/out/ov_title.png']
            vf=f'[0:v]{vf}[b];[1:v]format=rgba,fade=t=in:st=1.0:d=0.8:alpha=1,fade=t=out:st={d-1.0:.2f}:d=0.7:alpha=1[o];[b][o]overlay=0:0:shortest=1'
            extra=['-filter_complex_flag']
    elif s['kind']=='photo': inp,vf=zoom(edl2.PH[s['src']][0],N,0.07)
    elif s['kind']=='still': inp,vf=zoom(V+f'gfx/{s["src"]}.png',N,0.06)
    elif s['kind']=='map': inp,vf=zoom(V+f'gfx/out/{s["src"]}.png',N,0.035)
    elif s['kind']=='gmap': inp,vf=zoom(S+f'gfx/out/{s["src"]}.png',N,0.035)
    elif s['kind']=='card': inp,vf=zoom(V+f'gfx/out/{s["src"]}.png',N,0.03,fade=True,fit=False)
    elif s['kind']=='end':
        inp=['-loop','1','-framerate','30','-i',V+f'gfx/out/{s["src"]}.png']; vf='scale=1920:1080,setsar=1,fade=t=in:st=0:d=0.5'
    if s.get('cap'):
        cp=OUT+f'cap/{s["id"]}.txt'; open(cp,'w').write(s['cap'])
        vf+=f",drawtext=fontfile={FONT}:textfile={esc(cp)}:fontsize=24:fontcolor=white@0.85:shadowcolor=black@0.9:shadowx=2:shadowy=2:x=40:y=h-56"
    vf+=',format=yuv420p'
    flt=['-filter_complex',vf] if extra else ['-vf',vf]
    run(['ffmpeg','-v','error','-y']+inp+flt+['-frames:v',str(N),'-r',str(FPS),'-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-an',out+'.tmp.mp4'])
    n=int(run(['ffprobe','-v','error','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames','-of','csv=p=0',out+'.tmp.mp4']).strip())
    if n!=N: raise RuntimeError(f'{s["id"]}: {n} frames, wanted {N}')
    os.rename(out+'.tmp.mp4',out); return out
with cf.ThreadPoolExecutor(4) as ex:
    futs={ex.submit(render,s):s['id'] for s in plan}
    for f in cf.as_completed(futs):
        try: f.result()
        except Exception as e: print('FAIL',futs[f],e,flush=True)
print('rendered',len(plan),flush=True)
lst=OUT+'list.txt'; open(lst,'w').write(''.join(f"file '{OUT}shots/{s['id']}.mp4'\n" for s in plan))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',OUT+'video.mp4'])
run(['ffmpeg','-v','error','-y','-i',OUT+'video.mp4','-i',VO,'-filter_complex','[1:a]apad[a]','-map','0:v','-map','[a]','-t',f'{TOTAL:.3f}','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT+'draft.mp4'])
print('done',flush=True)
