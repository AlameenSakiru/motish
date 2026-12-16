import json, re, statistics as S
from collections import defaultdict
from datetime import datetime, timezone
NOW = datetime(2026,12,15,2,40,tzinfo=timezone.utc)
ERA=r"19[5-7]\d|1950s|1960s|1970s|'?60s|vietnam|\bnam\b|westpac|olongapo|subic|yokosuka|cubi point|tigerland|freedom bird|grunts?\b|draft(ed|ee)?\b|full metal jacket|ermey|hartman|cold war|korat|udorn|takhli|u-tapao|nakhon|ubon|okinawa|kadena|clark air|\bsac\b|strategic air|lackland|parris island|drill instructors?|tin can|shellback|tunnel rats|point man|huey|monsoon|donut dollies|tonkin|mekong|gunline|tet\b"
MIL=r"army|navy|marines?\b|air force|airm[ae]n|sailors?|soldiers?|\bgis?\b|grunts?|vietnam|boot camp|basic training|drill|recruits?|draft|veterans?|vets?\b|military|platoon|corps|westpac|liberty|destroyer|carrier|enlist|parris|lackland|firebase|freedom bird|barracks|sergeant|medic|helicopter|tour|air base|base\b|bomber|klaxon|stationed|nurse|gunnery|tin can|pbr|patrol|point man|rto|door gunner"
BAD=r"roblox|hell let loose|christmas song|eating with|salary in vietnam|trump|north korean air force fleet|minuteman|ufo|hindi|mig-21|kj-600|argentina|\bgame\b|gta|fortnite|\bdcs\b|arma|massage|asmr|market|apartment|\$\d+/month|moving to|beach city|saigon, vietnam!|shaped like|tax debt|civil war|ww2|world war|1941|1942|1944|1945|hitler|ss division|d-day|medieval|royal navy|raf\b|british|canadian|pirbright|baor|matelots|vulcan|north korea|triumphal|lakenheath|f-35|brunswick|manston|hooton|burtonwood|edzell|iran|ukrain|india|china|philippines vs|gear compared|drone|hypersonic|1975|1983|1984|1991|music full album|album vol|sees? the|\bpodcast\b|ep \d+"
def age_from_text(t):
    if not t: return None
    t=t.lower(); m=re.search(r"(\d+)\s*(second|minute|min|hour|hr|day|d\b|week|wk|w\b|month|mo|year|yr|y\b|h\b)",t)
    if not m: return None
    n=int(m.group(1)); u=m.group(2)
    if u.startswith(('s','mi')) and not u.startswith('mo'): return 0.01
    if u.startswith('h'): return n/24
    if u.startswith('d'): return n
    if u.startswith('w'): return n*7+3.5
    if u.startswith('mo'): return n*30.4+15
    if u.startswith('y'): return n*365
V={}
def add(vid, **k):
    r=V.setdefault(vid, {"video_id":vid})
    for a,b in k.items():
        if b is not None and (a not in r or r.get(a+'_src_rank',9) > k.get(a+'_src_rank',5)): r[a]=b
subs={}
for l in open('channels_dec15.jsonl'):
    d=json.loads(l); subs[d['title'].strip()]=d['subscribers']
    for v in d['videos']:
        V.setdefault(v['video_id'],{"video_id":v['video_id']}).update(
            {k:x for k,x in dict(title=v['title'],channel=d['title'].strip(),views=v['views_approx'],age=age_from_text(v['age_text']),length_s=v['length_s'],src='channel_page',subs=d['subscribers']).items() if x is not None and k not in V[v['video_id']] or k in('subs',)})
    for e in (d.get('rss') or {}).get('entries',[]):
        p=datetime.fromisoformat(e['published']); f=datetime.fromisoformat(d['fetched'].replace('Z','+00:00'))
        r=V.setdefault(e['video_id'],{"video_id":e['video_id'],"title":e['title'],"channel":d['title'].strip(),"subs":d['subscribers']})
        r.update(views=e['views'], age=(f-p).total_seconds()/86400, published=e['published'][:10], src='rss')
for l in open('search_dec15.jsonl'):
    p=json.loads(l)
    for x in p['results']:
        r=V.get(x['video_id'])
        if r is None:
            V[x['video_id']]=dict(video_id=x['video_id'],title=x['title'],channel=x['channel_name'],views=x['views'],age=age_from_text(x['published_text']),length_s=x['length_s'],src='search',subs=subs.get(x['channel_name']))
        else:
            if r.get('src')!='rss' and x['views'] is not None: r['views']=x['views']; r['src']='search'
            r.setdefault('length_s',x['length_s'])
rows=[r for r in V.values() if r.get('title') and re.search(ERA,r['title'],re.I) and re.search(MIL,r['title'],re.I) and not re.search(BAD,r['title'],re.I) and r.get('views') is not None and r.get('age') is not None]
SUBJ=[
 ("Horror / atrocity / POW / executions", r"haunt|horrif|terrify|disturbing|execution|massacre|war crimes|ways to die|pow\b|pows|unspeakable|humiliating|sick"),
 ("Hollywood film vs reality (Full Metal Jacket etc.)", r"full metal jacket|ermey|hartman|private pyle"),
 ("Fake veterans / veterans today", r"fake|still won'?t|won'?t do|wears the hat|salute a vietnam|vfw|families never|refuse to eat"),
 ("Coming home / going home", r"coming home|came home|home from|first week (back )?home|back home|freedom bird|flight home|plane home|went home|homecoming|welcome home|left vietnam|last stretch|wake-up|counted down|was home|party where|medevac flight|last day in the corps|before leaving"),
 ("Words and slang", r"\bwords?\b|slang|language|phrases|sayings|talk like|di di mau|same same"),
 ("Air Force basic (Lackland)", r"lackland|air force (boot camp|basic)"),
 ("Air Force postings / base life / jobs", r"air force|airm[ae]n|air base|flight line|\bsac\b|b-52|clark air|thailand|korat|udorn|takhli|u-tapao|da nang air"),
 ("Boot camp / basic training (Army, Marine, Navy)", r"boot camp|basic training|recruits?\b|drill (instructor|sergeant)|parris island|great lakes|fort (dix|polk|jackson|leonard|ord|knox)|squad bay|tigerland|\bdis?\b|drafting men|dishonorable"),
 ("Navy ship and port life", r"sailors?|navy|destroyer|carrier|tin can|westpac|liberty|olongapo|yokosuka|subic|cubi|shellback|snipes|gunline|pbr|brown-water|mekong|fenwick|hong kong"),
 ("Ranked by danger / casualties", r"ranked|safest|deadliest|never came home|casualt"),
 ("Overseas bases (Germany, Okinawa, Korea, Japan)", r"germany|okinawa|korea|japan|guam|turkey|england"),
 ("Draft and enlisting", r"draft|enlist|volunteer"),
 ("Grunt field life / jobs (gear, patrols, tricks)", r"grunts?|point m[ae]n|patrol|jungle|helmet|gear|firebase|tunnel|door gunner|m16|m60|rto\b|monsoon|medic|artiller|mail call|second tour|new guy|rear vs|recon|loach|sniper|nurse|donut|phone call|one man's year|equipped"),
]
def subj(t):
    for n,rx in SUBJ:
        if re.search(rx,t,re.I): return n
    return "Other"
for r in rows:
    r['subject']=subj(r['title']); r['vpd']=r['views']/max(r['age'],1.0)
    r['ratio']=(r['views']/r['subs']) if r.get('subs') else None
json.dump(sorted(rows,key=lambda r:-r['vpd']),open('niche_dec15_combined.json','w'),indent=1,default=str)
print("niche videos", len(rows), "aged<=60d", sum(r['age']<=60 for r in rows))
def tab(rs, label):
    g=defaultdict(list)
    for r in rs: g[r['subject']].append(r)
    print(f"\n## {label} n={len(rs)}")
    print("subject | videos | channels | median views/day | median views | 10k+ | top video")
    for k,vs in sorted(g.items(), key=lambda t:-S.median([v['vpd'] for v in t[1]])):
        top=max(vs,key=lambda v:v['views'])
        print(f"{k} | {len(vs)} | {len({v['channel'] for v in vs})} | {S.median([v['vpd'] for v in vs]):,.0f} | {S.median([v['views'] for v in vs]):,.0f} | {sum(v['views']>=10000 for v in vs)} | {top['views']:,} {top['title'][:60]} ({top['channel'][:20]})")
win=[r for r in rows if 1.0<=r['age']<=60]
tab(win, "15 Dec: videos 1-60 days old")
# 8 Dec, same classifier and metric
d8=json.load(open('/home/user/motish/research/data/2026-12-08/deep/cluster_classified.json'))
r8=[]
for v in d8:
    if v.get('age') is None or v.get('views') is None: continue
    # age stored relative to 8 Dec 13:00
    if 1.0<=v['age']<=60:
        r8.append(dict(title=v['title'],channel=v['channel'],views=v['views'],age=v['age'],subject=subj(v['title']),vpd=v['views']/max(v['age'],1)))
tab(r8, "8 Dec data re-scored with the same classifier: videos 1-60 days old")
# length bands
def band(s):
    m=(s or 0)/60
    return "<8" if m<8 else "8-12" if m<12 else "12-17" if m<17 else "17-25" if m<25 else "25-35" if m<35 else "35-60" if m<60 else "60+"
g=defaultdict(list)
for r in win:
    if r.get('length_s'): g[band(r['length_s'])].append(r)
print("\n## length bands (15 Dec, 1-60 d)")
for k in ["<8","8-12","12-17","17-25","25-35","35-60","60+"]:
    vs=g.get(k,[])
    if vs: print(f"{k} | {len(vs)} | median vpd {S.median([v['vpd'] for v in vs]):,.0f} | median views {S.median([v['views'] for v in vs]):,.0f} | 10k+ {sum(v['views']>=10000 for v in vs)} ({sum(v['views']>=10000 for v in vs)/len(vs):.0%})")
print("\n## top 45 by views/day (1-60 d)")
for r in sorted(win,key=lambda r:-r['vpd'])[:45]:
    print(f"{r['vpd']:,.0f}/d | {r['views']:,} | {r['age']:.1f}d | {round((r.get('length_s') or 0)/60)}m | {r['channel']} ({r.get('subs')}) | ratio {r['ratio'] and round(r['ratio'],1)} | {r['subject']} | {r['title']} | {r['src']}")
