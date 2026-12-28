import json,re,difflib
D='/tmp/claude-0/s/076769440730/scratchpad/v3/'
s=open('/home/user/motish/video-03/VIDEO3_SCRIPT_AIR_BASE_DAY.md').read()
nar=s.split('<!-- NARRATION START -->')[1].split('<!-- NARRATION END -->')[0]
norm=lambda t:re.findall(r"[a-z0-9]+",t.lower().replace("'","").replace('’',''))
paras=[]; note=None; sec=None
for l in nar.split('\n'):
    l=l.strip()
    if not l: continue
    if l.startswith('## '): sec=l[3:]; continue
    if l.startswith('>'): note=(note+' || ' if note else '')+l.lstrip('> 🎞'); continue
    paras.append(dict(sec=sec,note=note,text=l)); note=None
SW=[];owner=[]
for i,p in enumerate(paras):
    for w in norm(p['text']): SW.append(w); owner.append(i)
W=json.load(open(D+'vo/clean_words.json')); A=[w['word'] for w in W]
sm=difflib.SequenceMatcher(None,SW,A,autojunk=False)
first={};last={}
for a,b,n in sm.get_matching_blocks():
    for k in range(n):
        i=owner[a+k]; t0=W[b+k]['start']; t1=W[b+k]['end']
        first.setdefault(i,t0); last[i]=t1
for i,p in enumerate(paras): p['t0']=first.get(i); p['t1']=last.get(i)
json.dump(paras,open('paras.json','w'),indent=1)
for i,p in enumerate(paras):
    print(f"{i:2d} {p['t0']:7.2f}-{p['t1']:7.2f} {p['text'][:70]}" + ('   [NOTE]' if p['note'] else ''))
