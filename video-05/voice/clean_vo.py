import json,re,difflib,subprocess,numpy as np
V='/home/user/motish/video-05/voice/'; SR=44100
raw=subprocess.run(['ffmpeg','-v','error','-i','vo_fixed.wav','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout
a=np.frombuffer(raw,np.float32).reshape(-1,2).copy()
W=json.load(open('words_fixed.json')); n=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
P=[p for i in(1,2) for p in open(V+f'VIDEO5_CLEAN_PART{i}.txt').read().split('\n\n') if p.strip()]
S=[];first=[]
for p in P:
    first.append(len(S)); S+=[w for w in re.split(r'[\s\-]+',p) if n(w)]
H=[(n(w),t) for w,t in W if n(w)]
M={}
for b in difflib.SequenceMatcher(None,[n(x) for x in S],[h for h,_ in H],autojunk=False).get_matching_blocks():
    for k in range(b.size): M[b.a+k]=b.b+k
sil=[tuple(map(float,re.findall(r'[\d.]+',l)))[:2] for l in open('sil.txt')]
env=20*np.log10(np.sqrt(np.convolve((a.mean(1)**2),np.ones(441)/441,'same')[::441])+1e-7); rows_g=[]
def gap(t):
    lo,hi=int((t-.7)*100),int((t+.2)*100); w=np.convolve(env[lo:hi],np.ones(7)/7,'valid'); q=lo+3+int(np.argmin(w)); th=max(env[q-3:q+4].max()+4,-42)
    b=q
    while env[b-1]<th: b-=1
    c=q
    while env[c+1]<th: c+=1
    return b/100,(c+1)/100
ed=[] ; rows=[]
for p,i in zip(P[1:],first[1:]):
    if i not in M: print('UNMATCHED',p[:50]); continue
    t=H[M[i]][1]; s,e=gap(t); rows_g.append((round(e-s,2),round(t,2),p[:40]))
    tgt=0.85
    if re.match(r'Number \w+:',p): tgt=1.6
    elif p.startswith(('If you joined the Air Force to stay','So look at this again')): tgt=1.6
    elif p.startswith(('The next one sounds','For the next job','But at least you were','Number three didn','He had one thing','Three airmen had waited','So tell us','Here is what was out','Nobody drafted','And then there is Airman','The order is ours')): tgt=1.1
    add=max(0,tgt-(e-s)); ed.append(((s+e)/2,add)); rows.append((p,t))
CUT=(681.76,684.22)
pos=lambda t:t+sum(x for m,x in ed if m<=t)-((CUT[1]-CUT[0]) if t>CUT[0] else 0)
out=[];cur=0;f=int(.01*SR);r=np.linspace(0,1,f)[:,None]
def piece(s,e):
    x=a[int(s*SR):int(e*SR)].copy(); x[:f]*=r; x[-f:]*=r[::-1]; out.append(x)
for m,x in sorted(ed+[(CUT[0],None)],key=lambda z:z[0]):
    piece(cur,m)
    if x is None: cur=CUT[1]
    else: out.append(np.zeros((int(x*SR),2),np.float32)); cur=m
piece(cur,len(a)/SR)
y=np.concatenate(out); print('shortest gaps',sorted(rows_g)[:8]); print('cut edges dB',[env[int(x*100)].round() for x in CUT]); print('paras',len(P),'gaps',len(ed),'added',round(sum(x for _,x in ed),1),'len',len(y)/SR)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','alimiter=limit=0.77:attack=3:release=60:level=0','-b:a','192k',V+'VO5_clean.mp3'],input=y.astype(np.float32).tobytes(),check=True)
json.dump([[round(pos(t),2),p] for p,t in [(P[0],H[0][1])]+rows],open('paras.json','w'),indent=0)
