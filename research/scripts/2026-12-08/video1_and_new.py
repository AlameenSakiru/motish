import sys, json, time, urllib.parse
sys.path.insert(0, '/home/user/alameensakiru/motish/research/scripts')
import collect as C
C.PAUSE = (2.5, 4.5)
NONE, MONTH, MONTH_VIEWS, YEAR_VIEWS, ALL_VIEWS = "", "EgQIBBAB", "CAMSBAgEEAE%3D", "CAMSBAgFEAE%3D", "CAM%3D"
Q = [
 ("Parris Island vs. San Diego in 1966: Which Marines Really Had It Harder?", NONE, "default"),
 ("Parris Island vs. San Diego in 1966: Which Marines Really Had It Harder?", MONTH_VIEWS, "month_by_views"),
 ("parris island vs san diego", NONE, "default"),
 ("parris island vs san diego boot camp 1960s", MONTH, "month"),
 ("hollywood marines parris island who had it harder", YEAR_VIEWS, "year_by_views"),
 ("san diego marine boot camp 1960s", MONTH, "month"),
]
out = open('/tmp/claude-0/s/076769440730/scratchpad/new/video1_search.jsonl', 'a', encoding='utf-8')
chan = open('/tmp/claude-0/s/076769440730/scratchpad/new/new_channels.jsonl', 'a', encoding='utf-8')
try:
    for q, sp, f in Q:
        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + ("&sp=" + sp if sp else "")
        rows = []
        for _ in range(2):
            d = C.initial_data(C.get(url)); rows = C.parse_search(d) if d else []
            if rows: break
            C.pause()
        out.write(json.dumps({"query": q, "filter": f, "url": url, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "results": rows}, ensure_ascii=False) + "\n"); out.flush()
        print('[search]', q[:50], f, len(rows), flush=True)
        C.pause()
    ids = json.load(open('/tmp/claude-0/s/076769440730/scratchpad/new/new_channel_ids.json'))
    for name, (cid, cname, curl) in ids.items():
        if not cid: continue
        rec = {"channel_id": cid, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        try:
            d = C.initial_data(C.get(f"https://www.youtube.com/channel/{cid}/videos"))
            rec.update(C.parse_channel(d) if d else {"error": "no page data"})
        except C.BotCheck: raise
        except Exception as e: rec["error"] = str(e)
        C.pause()
        try: rec["rss"] = C.parse_rss(C.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"))
        except C.BotCheck: raise
        except Exception as e: rec["rss"] = {"error": str(e)}
        chan.write(json.dumps(rec, ensure_ascii=False) + "\n"); chan.flush()
        print('[channel]', rec.get('title'), rec.get('subscribers'), rec.get('video_count'), flush=True)
        C.pause()
except C.BotCheck as e:
    print("STOPPED: bot check:", e); sys.exit(2)
