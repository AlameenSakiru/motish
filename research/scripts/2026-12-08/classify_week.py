import json, statistics as S
INC = """Vung Tau Ferry|What Army Drill Sergeants Got Away|Full Metal Jacket Got Wrong|Still WON'T Do|17-Year-Old Recruit|The Party Where He Didn't|First 30 Days in Vietnam|Banned Today|Recon School|11 MORE Words|Horrors of Being Drafted|Weren't Allowed to Hit You|Great Lakes, 1966|Duffel Bag|Differences Only the Men|12 Jobs Sailors|Aircraft Carrier Off Vietnam|1966 vs 1969|Army Basic vs Marine Boot Camp in the 1960s - Who|Hour by Hour|Air Force Mess Hall|Volunteered for Vietnam|Every Vietnam Sailor Learned|Dishonorable Discharge|Vietnam Nurse in Her First Week|Drill Sergeant vs. Marine Drill|Came Home From WestPac|Drafted vs. Enlisted in the 1960s: How|Boot Camp Quiz|How Real Was Full Metal Jacket|Tried to Quit Marine Boot Camp in 1966|1960s Marines vs. 2026|Only Vietnam Veterans Can Do|Out of the VFW|Last 72 Hours in Vietnam|Fake Veteran|Letter That Changed American|Ate in 24 Hours in 1968|Parris Island Drill Instructors Got Away|Before Flying Home|Went to College in 1970|Canadian Basic Training|Bounce a Quarter|The Post Band|Military Draft Explained|1960s Marine Boot Camp vs Today|Black Drill Instructor|Punched His Drill Instructor|1962 Air Force Basic Training|First 24 Hours at Lackland|Cold in Vietnam|Every Point Man Knew|The Post Barber|The Military Police: The Army|How HARD Was Each 1960s|Draft Notice 1960s|Marine Corps Military Prison|1960s Military Prison""".split("|")
rows={}
for l in open('new/search_week.jsonl'):
    p=json.loads(l)
    if not p['filter'].startswith('week'): continue
    for r in p['results']:
        if any(s in r['title'] for s in INC) and (r['age_days'] or 0) <= 7.0:
            rows[r['video_id']]=r
miss=[s for s in INC if not any(s in r['title'] for r in rows.values())]
print('unmatched patterns:', miss)
v=[r['views'] for r in rows.values()]
n=len(v)
def share(c): k=sum(c(x) for x in v); return f"{k} ({k/n:.0%})"
print('cluster videos uploaded in last 7 days:', n, 'channels:', len({r['channel_name'] for r in rows.values()}))
print('median', S.median(v), '| under 100:', share(lambda x:x<100), '| under 1,000:', share(lambda x:x<1000), '| 10,000+:', share(lambda x:x>=10000), '| 50,000+:', share(lambda x:x>=50000))
old=[r['views'] for r in rows.values() if r['age_days']>=3]
young=[r['views'] for r in rows.values() if r['age_days']<3]
for name,vv in [('3-7 days old',old),('under 3 days',young)]:
    print(name, len(vv), 'median', S.median(vv), '10k+', sum(x>=10000 for x in vv), 'under 100', sum(x<100 for x in vv))
# channels in the 4 Dec table vs new
known={'American Air Force Back Then','Foxhole Files','Old Corps Days','American Navy Back Then','The Lunch Pail Years','The Service Years','Forgotten US Military','Firebase Journal',"The Short-Timer's Notebook",'Boonie Journal NRSL','Last Roll Call','Walt Mercer','The Old Neighborhood'}
kv=[r['views'] for r in rows.values() if r['channel_name'].strip() in known]
nv=[r for r in rows.values() if r['channel_name'].strip() not in known]
print('from channels in the brief:', len(kv), 'median', S.median(kv))
print('from other channels:', len(nv), 'median', S.median([r['views'] for r in nv]), '10k+', sum(r['views']>=10000 for r in nv), 'under 100', sum(r['views']<100 for r in nv))
print(sorted({r['channel_name'] for r in nv}))
json.dump(list(rows.values()), open('new/cluster_week.json','w'), indent=1)
