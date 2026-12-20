import json,sys; sys.path.insert(0,'.'); import edl2
P=json.load(open('paras.json')); END=954.07
starts=[0.0]+[p['t0'] for p in P[1:]]+[END]
iv=[]
for i,items in edl2.EDL.items():
    L=starts[i+1]-starts[i]; W=sum(x[3] for x in items); t=starts[i]
    for k,x in enumerate(items):
        d=x[3]*L/W
        if x[0] in('clip','title'): iv.append((x[1],x[2],x[2]+d,i,round(t,1),k))
        t+=d
iv.sort()
for a in range(len(iv)):
    for b in range(a+1,len(iv)):
        A,B=iv[a],iv[b]
        if A[0]==B[0] and B[1]<A[2]-0.05: print('OVERLAP',A[0],f'{A[1]:.1f}-{A[2]:.1f} p{A[3]}@{A[4]}',f'{B[1]:.1f}-{B[2]:.1f} p{B[3]}@{B[4]}')
