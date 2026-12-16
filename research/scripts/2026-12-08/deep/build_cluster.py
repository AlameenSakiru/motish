"""Combine every video seen on 4 Dec and 8 Dec into one table and keep the cluster videos."""
import json, re, glob, csv
from datetime import datetime, timezone, timedelta
R='/home/user/alameensakiru/motish/research/data/'
TOPIC=r"196\d|1960s|vietnam|\bnam\b|grunts?\b|parris island|lackland|westpac|olongapo|draft(ed)?\b|drill instructor|boot camp|basic training"
SERVICE=(r"boot camp|basic training|recruits?|drill (instructor|sergeant)|first (24 hours|week|day|night|year|30 days)|last (72 hours|48 hours|day|3 days)|"
 r"every (soldier|vietnam|grunt|new guy|marine|sailor|airman|digger)|^\d+ (more )?\w+|words|who had it worse|best \(?and worst|how hard|"
 r"young (american|sailor|airman|marine)|veterans?|vets?\b|grunts? |c-rations?|actually do all day|really like|was different|draft|"
 r"stationed|living (in|aboard)|coming home|came home|home from|after duty|squad bay|liberty|westpac|sailor|airman|marines?\b|full metal jacket|which was harder|ranked")
EXCL=r"\bww ?2\b|wwii|world war|korean war|civil war|#shorts|reaction|reacts|documentary \||trailer"
def ok(t):
    return t and re.search(TOPIC,t,re.I) and re.search(SERVICE,t,re.I) and not re.search(EXCL,t,re.I)
vids={}
def add(vid,title,views,ch,cid,length,pub,src,seen):
    if not vid or views is None: return
    old=vids.get(vid)
    rec=dict(video_id=vid,title=title,views=views,channel=ch,channel_id=cid,length_s=length,published=pub,src=src,seen=seen)
    if old is None or seen>=old['seen']:
        if old:
            for k in ('length_s','published','channel_id','channel'):
                if not rec[k] and old.get(k): rec[k]=old[k]
        vids[vid]=rec
    else:
        for k in ('length_s','published','channel_id'):
            if not old.get(k) and rec[k]: old[k]=rec[k]
def from_search(path, seen):
    for l in open(path,encoding='utf-8'):
        p=json.loads(l)
        f=datetime.fromisoformat(p['fetched'].replace('Z','+00:00'))
        for r in p['results']:
            pub=(f-timedelta(days=r['age_days'])).isoformat() if r.get('age_days') is not None else None
            add(r['video_id'],r['title'],r['views'],r['channel_name'],r['channel_id'],r['length_s'],pub,'search',seen if seen else f)
def from_channels(path, seen):
    for l in open(path,encoding='utf-8'):
        c=json.loads(l)
        f=datetime.fromisoformat(c['fetched'].replace('Z','+00:00'))
        lens={v['video_id']:v['length_s'] for v in c.get('videos',[])}
        rss=c.get('rss') if isinstance(c.get('rss'),dict) else {}
        exact={e['video_id']:e for e in rss.get('entries',[])}
        for v in c.get('videos',[]):
            e=exact.get(v['video_id'])
            add(v['video_id'],v['title'],e['views'] if e else v['views_approx'],c.get('title'),c['channel_id'],v['length_s'],e['published'] if e else ((f-timedelta(days=v['age_days'])).isoformat() if v.get('age_days') is not None else None),'channel',f)
        for vid,e in exact.items():
            add(vid,e['title'],e['views'],c.get('title'),c['channel_id'],lens.get(vid),e['published'],'rss',f)
for p in glob.glob(R+'video1_*.jsonl'):
    if 'channels' in p: from_channels(p,None)
    else: from_search(p,None)
from_channels(R+'channels_raw.jsonl',None)
from_search(R+'search_results.jsonl',None)
for p in ['search_week','video1_search']: from_search(R+f'2026-12-08/{p}.jsonl',None)
for p in ['channels_dec8','new_channels']: from_channels(R+f'2026-12-08/{p}.jsonl',None)
now=datetime(2026,12,8,13,0,tzinfo=timezone.utc)
out=[]
for v in vids.values():
    if not ok(v['title']): continue
    if v['length_s'] is not None and v['length_s']<480: continue
    out.append(v)
for v in out:
    v['seen']=v['seen'].isoformat()
json.dump(out,open('cluster_all.json','w'),indent=0,default=str)
print('all videos',len(vids),'cluster candidates',len(out))
