"""Quick check of the GTA 6 niche (16 December 2026): who is getting the views, and how new accounts do.

Writes data/gta6_search.jsonl and data/gta6_channels.jsonl. Modest volume, a pause after every
request, stops at the first bot check.
"""
import json, os, sys, time, urllib.parse
sys.path.insert(0, 'scripts')
import collect as C

MONTH, MONTH_VIEWS, YEAR_VIEWS, WEEK = "EgQIBBAB", "CAMSBAgEEAE%3D", "CAMSBAgFEAE%3D", "EgQIAxAB"
Q = [
    ("GTA 6 Can Do Things We Never Imagined in GTA 5", MONTH_VIEWS, "month_by_views"),
    ("GTA 6", MONTH_VIEWS, "month_by_views"),
    ("GTA 6", MONTH, "month"),
    ("GTA 6", WEEK, "week"),
    ("GTA 6 details you missed", MONTH, "month"),
    ("GTA 6 vs GTA 5", MONTH, "month"),
    ("GTA 6 things you can do", MONTH, "month"),
    ("GTA 6 explained", MONTH, "month"),
    ("GTA 6 map", MONTH, "month"),
    ("GTA 6 secrets easter eggs", MONTH, "month"),
    ("GTA 6 story explained", MONTH, "month"),
    ("GTA 6 documentary", MONTH, "month"),
    ("GTA 6", YEAR_VIEWS, "year_by_views"),
    ("GTA 6 gameplay", WEEK, "week"),
]


def searches():
    done = set()
    if os.path.exists('data/gta6_search.jsonl'):
        done = {(json.loads(l)['query'], json.loads(l)['sp']) for l in open('data/gta6_search.jsonl', encoding='utf-8')}
    with open('data/gta6_search.jsonl', 'a', encoding='utf-8') as out:
        for q, sp, name in Q:
            if (q, name) in done:
                continue
            url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=" + sp
            try:
                d = C.initial_data(C.get(url))
            except C.BotCheck:
                print("BOT CHECK - stopping"); return False
            rows = C.parse_search(d) if d else []
            out.write(json.dumps({"query": q, "sp": name, "url": url, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                  "results": rows}, ensure_ascii=False) + "\n"); out.flush()
            print(q, name, len(rows), flush=True)
            C.pause(); time.sleep(1.5)
    return True


def lookups(limit):
    done = set()
    if os.path.exists('data/gta6_channels.jsonl'):
        done = {json.loads(l)['channel_id'] for l in open('data/gta6_channels.jsonl', encoding='utf-8')}
    best = {}
    for l in open('data/gta6_search.jsonl', encoding='utf-8'):
        for r in json.loads(l)['results']:
            if r['channel_id'] and r['views'] is not None and (r['length_s'] or 0) >= 480 and 'gta' in r['title'].lower():
                best[r['channel_id']] = max(best.get(r['channel_id'], 0), r['views'])
    todo = [c for c, _ in sorted(best.items(), key=lambda t: -t[1]) if c not in done][:limit]
    print(f"[channels] {len(best)} found, {len(todo)} to read", flush=True)
    with open('data/gta6_channels.jsonl', 'a', encoding='utf-8') as out:
        for i, cid in enumerate(todo, 1):
            rec = {"channel_id": cid, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
            try:
                d = C.initial_data(C.get(f"https://www.youtube.com/channel/{cid}/videos"))
                rec.update(C.parse_channel(d) if d else {"error": "no page data"})
                C.pause()
                rec["rss"] = C.parse_rss(C.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"))
            except C.BotCheck:
                print("BOT CHECK - stopping"); return
            except Exception as e:
                rec.setdefault("error", str(e))
            out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
            print(f"[{i}/{len(todo)}] {rec.get('title')}: subs={rec.get('subscribers')}", flush=True)
            C.pause()
    print("lookups done")


if __name__ == "__main__":
    if searches():
        lookups(int(sys.argv[1]) if len(sys.argv) > 1 else 70)
