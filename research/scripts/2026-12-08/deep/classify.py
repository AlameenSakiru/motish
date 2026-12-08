import json, re, statistics as S
from collections import defaultdict
from datetime import datetime, timezone
now=datetime(2026,12,8,13,0,tzinfo=timezone.utc)
d=json.load(open('cluster_all.json'))
ERA=r"196\d|1960s|vietnam|\bnam\b|westpac|olongapo|tigerland|freedom bird|grunts?\b|draft(ed|ee)?\b|full metal jacket"
MIL=r"army|navy|marines?\b|air force|airm[ae]n|sailors?|soldiers?|\bgis?\b|grunts?|vietnam|boot camp|basic training|drill|recruits?|draft|veterans?|vets?\b|military|platoon|squad|corps|westpac|liberty|destroyer|carrier|digger|enlist|parris|lackland|fort |firebase|freedom bird|c-rations?|point m[ae]n|rifle|chow|barracks|tin can|sergeant|officer|nurse|medic|helicopter|door gunner|vc\b|viet cong|nva|tour"
BAD=r"in shape|how to|farm life|kitchen|toys?|christmas tv|songs|grocery|department store|cereal|teen in the|dad owned|tractor|celebrated|ottawa|san francisco|baby boomers|\b20[12]\d\b(?!.*196)|canadian armed forces|week 8 final test|reaction"
rows=[]
for v in d:
    t=v['title']
    if not (re.search(ERA,t,re.I) and re.search(MIL,t,re.I)) or re.search(BAD,t,re.I): continue
    pub=v.get('published')
    try: age=(now-datetime.fromisoformat(pub)).total_seconds()/86400 if pub else None
    except Exception: age=None
    v['age']=age; rows.append(v)
SUBJ=[
 ("Coming home / first days back", r"coming home|came home|home from|first week (back )?home|back home|freedom bird|back in the world|flight home|return(ed)? (to|from)|home,|went home|first 24 hours back|homecoming|welcome home|vfw"),
 ("Last days in Vietnam / going home", r"last (72|48|24) hours|last (day|days|week|month)|final (48|72) hours|short[- ]timer|before flying home|before coming home"),
 ("Boot camp / basic training", r"boot camp|basic training|recruits?\b|drill (instructor|sergeant)|parris island|lackland|great lakes|fort (dix|polk|jackson|leonard|ord|knox|benning)|squad bay|tigerland|reception|induction|full metal jacket|\bdi\b|\bdis\b"),
 ("Words and slang", r"\bwords?\b|slang|phrases|sayings|said\b"),
 ("Food", r"food|chow|c-rations?|ration|ate\b|eat\b|mess hall|meal"),
 ("Draft and enlisting", r"draft|enlist|lottery|recruiter|volunteer"),
 ("Jobs ranked / best and worst", r"jobs?\b|\bmos\b|ranked|best (and|\(and) worst|safest|deadliest"),
 ("Navy ship and port life", r"sailors?|navy|destroyer|carrier|tin can|westpac|liberty|olongapo|yokosuka|subic|ship|shellback|snipes"),
 ("Air Force base life", r"air force|airm[ae]n|air base|flight line|\bsac\b|clark|da nang air|tech school"),
 ("First days in Vietnam / new guy", r"first (24 hours|day|days|week|night|month|30 days|patrol)|new guys?|fng|landed in vietnam|arriv"),
 ("Grunt field life (gear, patrols, tricks)", r"grunts?|point m[ae]n|patrol|jungle|rucksack|helmet|gear|carried|firebase|viet cong|\bvc\b|nva|booby|tunnel|door gunner|rifle|m16|weapon"),
 ("Veterans today (won't do, can do, fakes)", r"veterans? (still|won'?t|never|can|refuse)|only (vietnam )?veterans|fake veteran|vets? (still|won'?t|never)|recognize|families never"),
 ("Discipline and punishment", r"punish|discharge|brig|prison|broke the rules|hit (his|a)|punched|court[- ]martial|quit|did to a"),
]
FMT=[
 ("Comparison", r"\bvs\.?\b|versus|who had it (worse|harder)|which was (harder|worse)|how hard was each|ranked|best (and|\(and) worst|differen(ce|t) between"),
 ("Quiz or test", r"quiz|test\b|questions only|only real|how much do you (still )?remember"),
 ("Numbered list", r"^\s*\d+\b|\b\d+ (more )?(things|rules|words|mistakes|ways|foods|reasons|jobs|sounds|differences|secrets|habits|items|questions)\b"),
 ("Story: what X did to Y", r"what (the )?\w+( \w+)? did to|what happened (to|if|when)|the day|the night|one night|one day|\bhe\b|his first|a young"),
 ("What it was really like / life inside", r"really like|was like|life (on|in|aboard|inside)|inside (a|the)|how .{0,40} lived|daily life|a day in"),
 ("Explainer: why / how / myth", r"^why |\bwhy\b|^how |real reason|myth|got wrong|wasn'?t real|truth"),
 ("Second person (you / your)", r"\byou\b|\byour\b"),
]
def first(t,table):
    for n,rx in table:
        if re.search(rx,t,re.I): return n
    return "Other"
for v in rows:
    v['subject']=first(v['title'],SUBJ); v['format']=first(v['title'],FMT)
json.dump(rows,open('cluster_classified.json','w'),indent=0,default=str)
def table(key, minage=7, maxage=75):
    g=defaultdict(list)
    for v in rows:
        if v['age'] is None or v['age']<minage or v['age']>maxage: continue
        g[v[key]].append(v)
    print(f"\n### by {key} (videos {minage}-{maxage} days old, n={sum(len(x) for x in g.values())})")
    print(f"{'':42} {'vids':>5} {'chans':>5} {'median':>8} {'10k+':>9} {'100k+':>8} {'ch w/10k':>8}")
    for k,vs in sorted(g.items(), key=lambda t:-S.median([v['views'] for v in t[1]])):
        n=len(vs); m=S.median([v['views'] for v in vs]); a=sum(v['views']>=10000 for v in vs); b=sum(v['views']>=100000 for v in vs)
        ch=len({v['channel'] for v in vs}); chw=len({v['channel'] for v in vs if v['views']>=10000})
        print(f"{k:42} {n:5} {ch:5} {m:8,.0f} {a:4} ({a/n:3.0%}) {b:3} ({b/n:3.0%}) {chw:8}")
print('rows', len(rows), 'with age', sum(v['age'] is not None for v in rows))
table('subject'); table('format')
