import subprocess,json,re,os,sys,concurrent.futures as cf
S='/tmp/claude-0/s/076769440730/scratchpad/'
FILMS={'TUY':S+'v4/films/tuyhoa_188.mp4','SPAD':S+'v4/films/pleiku_spad.mp4','THU':S+'v4/films/thule_igy.mp4',
 'DNN':S+'v4/films/danang_navy67.mp4','TAK1':S+'films2/342-usaf-42816a-r1.mp4','TAK2':S+'films2/342-usaf-42816a-r2.mp4',
 'TAK3':S+'films2/342-usaf-42816a-r3.mp4','T66':S+'v2/films/342-usaf-41804a.mp4','BH':S+'v2/films/342-usaf-37671.mp4'}
O=S+'v4/shots/'
FONT='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def cuts(k):
    p=FILMS[k]; f=O+k+'.cuts.json'
    if os.path.exists(f): return k,json.load(open(f))
    r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-vf','scale=320:-2,select=gt(scene\\,0.32),showinfo','-an','-f','null','-'],capture_output=True,text=True).stderr
    ts=[float(x) for x in re.findall(r'pts_time:([0-9.]+)',r)]
    D=dur(p); b=[0.0]
    for t in ts:
        if t-b[-1]>=1.2: b.append(round(t,2))
    if D-b[-1]<1.0: b[-1]=D
    else: b.append(round(D,2))
    sh=[(b[i],b[i+1]) for i in range(len(b)-1)]
    json.dump(sh,open(f,'w')); return k,sh
def sheet(k,sh):
    p=FILMS[k]; tiles=[]
    for i,(a,b) in enumerate(sh):
        t=a+min(1.5,(b-a)*0.4); png=O+f'f/{k}_{i:03d}.jpg'
        if not os.path.exists(png):
            subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',p,'-frames:v','1','-vf',f"scale=320:240,setsar=1,drawtext=fontfile={FONT}:text='{k} {a:.1f}-{b:.1f}':x=3:y=3:fontsize=15:fontcolor=yellow:box=1:boxcolor=black@0.7",png])
        tiles.append(png)
    n=0
    for j in range(0,len(tiles),48):
        part=tiles[j:j+48]; lst=O+f'{k}_{n}.txt'
        open(lst,'w').write(''.join(f"file '{x}'\nduration 1\n" for x in part))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-vf','tile=8x6:padding=2','-frames:v','1',O+f'sheet_{k}_{n}.jpg']); n+=1
    return k,len(sh),n
os.makedirs(O+'f',exist_ok=True)
with cf.ThreadPoolExecutor(5) as ex: res=dict(ex.map(cuts,FILMS))
with cf.ThreadPoolExecutor(5) as ex:
    for r in ex.map(lambda k:sheet(k,res[k]),FILMS): print(r,flush=True)
