#!/usr/bin/env python3
"""Video 1, fourth pass: the real-colour-footage format. Which battles and subjects have already
been made, how they did, and how NEW entrants to the format did.

Writes data/video1_colour.jsonl (search pages) and appends channel lookups to
data/video1_channels.jsonl. Sequential, 1 to 2 second pauses, stops at the first bot check.
"""
import json, os, re, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collect as C
from video1_collect import english

SP = {"month_by_views": "CAMSBAgEEAE%3D", "month": "EgQIBBAB", "year": "EgQIBRAB", "year_by_views": "CAMSBAgFEAE%3D"}
QUERIES = [
    ("format", "ww2 real color footage documentary", ["month_by_views", "month", "year_by_views"]),
    ("format", "real color footage battle 1944", ["month_by_views", "month"]),
    ("format", "ww2 in color rare footage filmed by", ["month_by_views", "month"]),
    ("format", "the film they shot ww2 real footage", ["month"]),
    ("format", "vietnam war real color footage documentary", ["month_by_views"]),
    ("format", "korean war real color footage documentary", ["month_by_views"]),
] + [("subject", q, ["year_by_views", "month"]) for q in [
    "Memphis Belle B-17 real color footage", "B-17 bombing raid Germany real color footage", "Germany 1945 real color footage",
    "Berlin 1945 real color footage", "Battle of the Philippine Sea Marianas Turkey Shoot color footage", "aircraft carrier war pacific real color footage Fighting Lady",
    "Leyte Gulf Philippines 1944 real color footage", "Guadalcanal real color footage", "B-29 Tokyo raids real color footage",
    "Aleutians Kiska Attu real color footage", "Battle of the Bulge real color footage", "Battle of Britain real color footage",
    "liberation of Paris 1944 real color footage", "P-47 Thunderbolt Italy 1944 real color footage", "USS Franklin 1945 real color footage",
    "kamikaze real color footage", "North Africa Tunisia 1943 real color footage", "V-J Day 1945 real color footage",
    "Battle of Manila 1945 real color footage", "Tinian Enola Gay real color footage", "Normandy 1944 real color footage after D-Day",
    "Rhine crossing 1945 real color footage", "Anzio Cassino Italy real color footage", "New Guinea Cape Gloucester real color footage",
]]
DATA = C.DATA
path = os.path.join(DATA, "video1_colour.jsonl")
COL = r"colou?r|real footage|rare footage|gun camera|caught on film|film they|filmed|16mm|restored"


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
                print(f"[colour] {q} / {sp}: {len(rows)}", flush=True)
                C.pause()


def channels(limit):
    cpath = os.path.join(DATA, "video1_channels.jsonl")
    done = {json.loads(l)["channel_id"] for l in open(cpath, encoding="utf-8")}
    cand = {}
    for p in (path, os.path.join(DATA, "video1_formats.jsonl"), os.path.join(DATA, "video1_search.jsonl")):
        for l in open(p, encoding="utf-8"):
            pg = json.loads(l)
            for r in pg["results"]:
                # every channel with a colour-footage video of 8+ minutes uploaded in the last ~45 days, whatever its views
                if (r["channel_id"] and r["views"] is not None and english(r["title"]) and re.search(COL, r["title"], re.I)
                        and (r["length_s"] or 0) >= 480 and (r["age_days"] or 999) <= 45 and r["channel_id"] not in done):
                    cand[r["channel_id"]] = max(cand.get(r["channel_id"], 0), r["views"])
    todo = [c for c, _ in sorted(cand.items(), key=lambda t: -t[1])][:limit]
    print(f"[channels] {len(cand)} candidates, {len(todo)} to read", flush=True)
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
        channels(70)
    except C.BotCheck as e:
        print("STOPPED: bot check:", e, flush=True)
        sys.exit(2)
