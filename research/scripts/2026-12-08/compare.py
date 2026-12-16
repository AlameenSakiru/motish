import json, statistics as S
from datetime import datetime, timezone
base={}
for l in open('/home/user/alameensakiru/motish/research/data/video1_channels.jsonl',encoding='utf-8'):
    r=json.loads(l); base.setdefault(r['channel_id'],r)
now=datetime(2026,12,8,13,0,tzinfo=timezone.utc)
for l in open('new/channels_dec8.jsonl',encoding='utf-8'):
    r=json.loads(l); b=base[r['channel_id']]
    if not r.get('title'): print('### REMOVED', b['title']); continue
    bv={e['video_id']:e['views'] for e in b['rss']['entries']}
    bvid={v['video_id'] for v in b['videos']}
    created=datetime.fromisoformat(r['rss']['channel_created'])
    print(f"### {r['title']} | age {(now-created).days}d | subs {b['subscribers']} -> {r['subscribers']} | videos {b['video_count']} -> {r['video_count']}")
    ents=r['rss']['entries']
    lens={v['video_id']:v['length_s'] for v in r['videos']}
    for e in ents[:6]:
        pub=datetime.fromisoformat(e['published']); age=(now-pub).total_seconds()/86400
        old=bv.get(e['video_id'])
        new = 'NEW' if e['video_id'] not in bvid and e['video_id'] not in bv else ''
        ln=lens.get(e['video_id']); ln=f"{ln//60}m" if ln else '?'
        print(f"   {e['published'][:10]} age {age:4.1f}d {ln:>4} views {e['views']:>8,} (4 Dec: {old if old is not None else '-'}) {new} | {e['title'][:95]}")
