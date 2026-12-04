#!/usr/bin/env python3
"""Video 1, third pass: map the "The real reason X never invaded Y" format and the
"why is this island still closed" format: which subjects are taken, how first versions and
copies did, and whether a channel's FIRST video was a hit.

Writes data/video1_pairs.jsonl (search pages) and appends to data/video1_channels.jsonl.
Sequential, 1 to 2 second pauses, stops at the first bot check. Resumable.
"""
import json, os, re, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collect as C
from video1_collect import english

SP = {"month_by_views": "CAMSBAgEEAE%3D", "month": "EgQIBBAB", "year": "EgQIBRAB", "year_by_views": "CAMSBAgFEAE%3D"}
QUERIES = [
    ("map", "the real reason never invaded", ["month_by_views", "year_by_views", "month"]),
    ("map", "the real reason hitler never invaded", ["month_by_views", "month"]),
    ("map", "the real reason japan never invaded", ["month_by_views", "month"]),
    ("map", "the real reason stalin never invaded", ["month_by_views", "month"]),
    ("map", "the real reason soviet union never invaded", ["month_by_views"]),
    ("map", "the real reason america never invaded", ["month_by_views"]),
    ("map", "the real reason china never invaded", ["month_by_views"]),
    ("map", "the real reason britain never invaded", ["month_by_views"]),
    ("map", "the real reason germany never invaded", ["month_by_views"]),
    ("map", "the real reason napoleon never invaded", ["month_by_views"]),
    ("map", "the real reason never attacked", ["month_by_views"]),
    ("map", "why is island still closed ww2", ["month_by_views"]),
    ("map", "still off-limits ww2 island", ["month_by_views", "month"]),
] + [("candidate", q, ["year"]) for q in [
    "real reason hitler never invaded switzerland", "real reason japan never invaded hawaii", "real reason hitler never invaded sweden",
    "real reason stalin never invaded japan hokkaido", "real reason soviets never invaded yugoslavia", "real reason hitler never invaded turkey",
    "real reason japan never invaded soviet union siberia", "real reason napoleon never invaded britain", "real reason germany never invaded malta",
    "real reason japan never invaded india", "real reason america never invaded canada", "real reason stalin never invaded finland",
    "real reason hitler never took gibraltar", "real reason japan never invaded alaska", "real reason germany never invaded america",
    "real reason japan never invaded california west coast", "real reason soviet union never invaded china", "real reason britain never invaded ireland ww2",
    "real reason america never invaded cuba", "real reason north korea never invaded south again",
]]

DATA = C.DATA
path = os.path.join(DATA, "video1_pairs.jsonl")


def searches():
    done = set()
    if os.path.exists(path):
        done = {(json.loads(l)["query"], json.loads(l)["sp"]) for l in open(path, encoding="utf-8") if json.loads(l)["results"]}
    with open(path, "a", encoding="utf-8") as out:
        for kind, q, sps in QUERIES:
            for sp in sps:
                if (q, sp) in done:
                    continue
                url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=" + SP[sp]
                rows = []
                for _ in range(3):
                    d = C.initial_data(C.get(url))
                    rows = C.parse_search(d) if d else []
                    if rows:
                        break
                    C.pause()
                out.write(json.dumps({"kind": kind, "query": q, "sp": sp, "url": url,
                                      "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "results": rows}, ensure_ascii=False) + "\n")
                out.flush()
                print(f"[pairs] {q} / {sp}: {len(rows)}", flush=True)
                C.pause()


FMT = r"real reason|never invaded|still (closed|off-limits|off limits)|why is .{0,40}(closed|off-limits)"


def channels(limit):
    cpath = os.path.join(DATA, "video1_channels.jsonl")
    done = {json.loads(l)["channel_id"] for l in open(cpath, encoding="utf-8")}
    best = {}
    for p in (path, os.path.join(DATA, "video1_formats.jsonl"), os.path.join(DATA, "video1_search.jsonl")):
        for l in open(p, encoding="utf-8"):
            for r in json.loads(l)["results"]:
                if (r["channel_id"] and r["views"] and r["views"] >= 5000 and english(r["title"]) and re.search(FMT, r["title"], re.I)
                        and r["channel_id"] not in done):
                    best[r["channel_id"]] = max(best.get(r["channel_id"], 0), r["views"])
    todo = [c for c, _ in sorted(best.items(), key=lambda t: -t[1])][:limit]
    print(f"[channels] {len(best)} candidates, {len(todo)} to read", flush=True)
    with open(cpath, "a", encoding="utf-8") as out:
        for i, cid in enumerate(todo, 1):
            rec = {"channel_id": cid, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
            try:
                d = C.initial_data(C.get(f"https://www.youtube.com/channel/{cid}/videos"))
                rec.update(C.parse_channel(d) if d else {"error": "no page data"})
            except C.BotCheck:
                raise
            except Exception as e:
                rec["error"] = f"channel page: {e}"
            C.pause()
            try:
                rec["rss"] = C.parse_rss(C.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"))
            except C.BotCheck:
                raise
            except Exception as e:
                rec["rss"] = {"error": str(e)}
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            out.flush()
            print(f"[channel {i}/{len(todo)}] {rec.get('title')}: subs={rec.get('subscribers')}", flush=True)
            C.pause()


if __name__ == "__main__":
    try:
        searches()
        channels(60)
    except C.BotCheck as e:
        print("STOPPED: bot check:", e, flush=True)
        sys.exit(2)
