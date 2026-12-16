import json, re, statistics as S
from collections import defaultdict
rows=json.load(open('niche_dec15_combined.json'))
FMT=[
 ("Horror superlative ('Most TERRIFYING', 'Will Haunt You')", r"haunt|most (terrifying|disturbing|horrific|humiliating|painful)|unspeakable|horrors"),
 ("Film vs reality / real footage or records named", r"full metal jacket|ermey|hartman|real (\d{4} )?footage|actual \d{4} footage|real records|rare .*footage"),
 ("Story: 'What X did to a recruit who...' / 'What happened to...'", r"what (the )?[\w' ]{0,25} did to|what happened (to|if|when)|what happens (to|when)"),
 ("Single-person story hook (He..., The nurse who...)", r"^he |\bhe (enlisted|left)|who asked|the party where|the day|one night|one man's|nurse who|the black drill"),
 ("Comparison: X vs Y / who had it worse", r"\bvs\.?\b|versus|who had it (worse|harder)|which was (harder|worse)|how hard was each|equipped worse"),
 ("Ranked list (best/worst, safest/deadliest)", r"ranked|best \(?and\)? worst|safest|deadliest"),
 ("Words / slang / quiz", r"\bwords?\b|slang|quiz|language|talk like"),
 ("Veterans today / fake vets / won't do", r"fake|won'?t do|still won'?t|vfw|wears the hat|salute|refuse to eat|families never"),
 ("'How 1960s X was different: N things you'll never see again' / gone today", r"never see again|gone today|gone forever|banned today|fired today|gone since"),
 ("Numbered list (other)", r"^\s*\d+\b|\b\d+ (more )?(things|rules|words|mistakes|reasons|foods|dirty jobs|unwritten|forgotten|items|differences)\b"),
 ("Young airman/sailor 'first 24 hours / first week' POV", r"a young (airman|american|sailor)|first 24 hours|first week|first night|first 30 days|first port"),
 ("Place-and-year 'life at X in 1966' / stationed at", r"stationed|life (at|on|aboard)|in 19\d\d|19\d\d:|\(19\d\d\)|, 19\d\d"),
 ("Why explainer", r"^why |\bwhy\b|real reason|got wrong|so why"),
]
def fmt(t):
    for n,rx in FMT:
        if re.search(rx,t,re.I): return n
    return "Other"
for r in rows: r['format']=fmt(r['title'])
win=[r for r in rows if 1.0<=r['age']<=60]
fresh=[r for r in rows if 1.0<=r['age']<=14]
def tab(rs,key,label):
    g=defaultdict(list)
    for r in rs: g[r[key]].append(r)
    print(f"\n## {label} n={len(rs)}")
    for k,vs in sorted(g.items(), key=lambda t:-S.median([v['vpd'] for v in t[1]])):
        print(f"{k} | {len(vs)} | ch {len({v['channel'] for v in vs})} | med vpd {S.median([v['vpd'] for v in vs]):,.0f} | med views {S.median([v['views'] for v in vs]):,.0f} | 10k+ {sum(v['views']>=10000 for v in vs)} | under1k {sum(v['views']<1000 for v in vs)}")
tab(win,'format','FORMAT 1-60 d'); tab(fresh,'format','FORMAT 1-14 d'); tab(fresh,'subject','SUBJECT 1-14 d')
older=[r for r in rows if 14<r['age']<=60]; tab(older,'subject','SUBJECT 15-60 d')
print("\n## AIR FORCE / overseas / Thailand / Cold War items (all ages)")
for r in sorted(rows,key=lambda r:-r['vpd']):
    if re.search(r"air force|airm[ae]n|air base|lackland|sac\b|b-52|thailand|korat|udorn|okinawa|germany|cold war|klaxon|clark|guam|korea|japan|england",r['title'],re.I):
        print(f"{r['vpd']:,.0f}/d | {r['views']:,} | {r['age']:.1f}d | {round((r.get('length_s') or 0)/60)}m | {r['channel']} ({r.get('subs')}) | {r['title']} | {r['src']}")
print("\n## ratio views/subs >=10 where subs known & <20k (1-60 d)")
for r in sorted([r for r in win if r.get('subs') and r['subs']<20000 and r['views']/r['subs']>=10],key=lambda r:-r['views']/r['subs']):
    print(f"{r['views']/r['subs']:.1f}x | {r['views']:,} | subs {r['subs']} | {r['age']:.1f}d | {round((r.get('length_s') or 0)/60)}m | {r['channel']} | {r['title']}")
