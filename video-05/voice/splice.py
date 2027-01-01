import json,subprocess,numpy as np
SR=44100
def dec(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
a,b=dec('vo.mp3'),dec('new.mp3'); A,B,a0,b0=730.21,738.98,.11,7.55
m=b[int(a0*SR):int(b0*SR)]; f=int(.01*SR); r=np.linspace(0,1,f)[:,None]; m[:f]*=r; m[-f:]*=r[::-1]
L,R=a[:int(A*SR)],a[int(B*SR):]; L[-f:]*=r[::-1]; R[:f]*=r
y=np.concatenate([L,m,R]); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','vo_fixed.wav'],input=y.tobytes(),check=True)
W=json.load(open('words.json')); d=(b0-a0)-(B-A); out=[]
nw=[('On',.16),('the',.32),('11th',.48),('of',.96),('April',1.12),('1966,',1.6),('an',3.04),('army',3.28),('company',3.68),('was',4.08),('caught',4.24),('in',4.56),('the',4.64),('jungle',4.8),('and',5.52),('its',5.68),('wounded',5.92),("couldn't",6.4),('be',6.72),('got',6.88),('out.',7.12)]
out=[w for w in W if w[1]<A]+[[w,A+t-a0] for w,t in nw]+[[w,t+d] for w,t in W if t>=B]
json.dump(out,open('words_fixed.json','w')); print(len(y)/SR,d)
