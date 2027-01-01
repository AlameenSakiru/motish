"""Video lists of the closest channels (one page each, slow)."""
import sys,json,time,random,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import collect as C
rows=[json.loads(l) for l in open('video5_search.jsonl')]
ids={}
for r in rows:
    for x in r['results']:
        c=x.get('channel_id') or x.get('channel')
        ids[x.get('channel_name')]=c
want=['Flight Line Years','Steel and Strategy','Saluting Distance','Olive Drab Years','The Payroll Years',"Crew Chief's Notebook and 2 more"]
out=open('video5_channels.jsonl','a')
def text(o):
    if not isinstance(o,dict): return ''
    return o.get('simpleText') or o.get('content') or ''.join(a.get('text','') for a in o.get('runs',[]))
for n in want:
    i=ids.get(n); print('\n##',n,i)
    if not i or not str(i).startswith('UC'): continue
    try: h=C.get(f'https://www.youtube.com/channel/{i}/videos')
    except C.BotCheck as e: print('STOPPED',e); break
    d=C.initial_data(h); s=re.search(r'([\d.,]+[KM]?) subscribers',h); print(s and s.group(0))
    L=[]; C.find_all(d,'lockupViewModel',L)
    for v in L[:22]:
        m=v.get('metadata',{}).get('lockupMetadataViewModel',{}); parts=[]
        C.find_all(m,'metadataParts',parts)
        info=[text(p.get('text',{})) for a in parts for p in a]
        t=text(m.get('title',{})); dur=re.search(r'"text": "(\d+:\d\d(?::\d\d)?)"',json.dumps(v)); dur=dur and dur.group(1)
        print('  ',info,dur,t); out.write(json.dumps({'ch':n,'id':v.get('contentId'),'t':t,'info':info,'dur':dur})+'\n')
    time.sleep(random.uniform(4,6))
