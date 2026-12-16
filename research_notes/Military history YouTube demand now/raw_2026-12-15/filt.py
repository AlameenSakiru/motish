import json, re
ERA=r"19[5-7]\d|1950s|1960s|1970s|vietnam|\bnam\b|westpac|olongapo|tigerland|freedom bird|grunts?\b|draft(ed|ee)?\b|full metal jacket|cold war|korat|udorn|takhli|u-tapao|nakhon|ubon|okinawa|kadena|clark air|\bsac\b|strategic air"
MIL=r"army|navy|marines?\b|air force|airm[ae]n|sailors?|soldiers?|\bgis?\b|grunts?|vietnam|boot camp|basic training|drill|recruits?|draft|veterans?|vets?\b|military|platoon|corps|westpac|liberty|destroyer|carrier|enlist|parris|lackland|firebase|freedom bird|barracks|sergeant|medic|helicopter|tour|air base|base\b|bomber|klaxon|stationed"
BAD=r"roblox|hell let loose|christmas song|eating with|salary in vietnam|trump|north korean air force fleet|minuteman|ufo|hindi|mig-21|kj-600|argentina|game|fortnite|\bdcs\b|arma"
seen={}
for l in open('search_dec15.jsonl'):
    p=json.loads(l)
    for r in p['results']:
        k=r['video_id']
        if k in seen: seen[k]['qs'].append(p['query']); continue
        seen[k]=dict(r,qs=[p['query']],filter=p['filter'])
rows=[r for r in seen.values() if re.search(ERA,r['title'],re.I) and re.search(MIL,r['title'],re.I) and not re.search(BAD,r['title'],re.I)]
rows.sort(key=lambda r:-(r['views'] or 0)/max(r['age_days'] or 1,1))
json.dump(rows,open('niche_rows.json','w'),indent=0)
print(len(seen),len(rows))
for r in rows:
    a=r['age_days'] or 0
    print(f"{r['views']}|{r['published_text']}|{(r['length_s'] or 0)/60:.0f}m|{r['channel_name'][:28]}|{r['title'][:100]}")
