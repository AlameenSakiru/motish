#!/usr/bin/env python3
"""Video 1, fifth pass: the "how the machine actually worked / life inside the machine" format.
How all recent videos in it did, which channels are in it, and which subjects are untaken.

Writes data/video1_machines.jsonl and appends channel lookups to data/video1_channels.jsonl.
Sequential, 1 to 2 second pauses, stops at the first bot check. Resumable.
"""
import json, os, re, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collect as C
from video1_collect import english

SP = {"month_by_views": "CAMSBAgEEAE%3D", "month": "EgQIBBAB", "year": "EgQIBRAB"}
QUERIES = [(k, q, ["month_by_views", "month"]) for k, q in [
    ("format", "how the actually worked weapon"), ("format", "how it actually worked ww2"), ("format", "inside the atomic bomb how it worked"),
    ("format", "how men really lived inside ww2"), ("format", "how the gun actually worked"), ("format", "how the tank actually worked"),
    ("format", "how the bomb actually worked"), ("format", "how the engine actually worked ww2 aircraft"),
]] + [("subject", q, ["year"]) for q in [
    "how the proximity fuze actually worked", "how the norden bombsight actually worked", "how the mg 42 actually worked",
    "how the v-2 rocket actually worked", "inside the little boy atomic bomb how it worked", "how the english longbow actually worked",
    "how the trebuchet actually worked", "how the bazooka actually worked", "how the panzerfaust actually worked",
    "how the enigma machine actually worked", "how battleship fire control computer worked", "how the higgins boat worked",
    "how the flamethrower actually worked ww2", "how the maxim machine gun actually worked", "how the gatling gun actually worked",
    "how ww2 torpedoes actually worked", "how the tiger tank actually worked", "how the sherman tank actually worked",
    "how the b-17 ball turret actually worked", "how the musket actually worked", "how the crossbow actually worked",
    "how the bouncing bomb actually worked", "how the merlin engine actually worked", "how the thompson submachine gun actually worked",
    "how the hand grenade actually works", "how depth charges actually worked", "how radar actually worked battle of britain",
    "how sea mines actually worked", "how the m2 browning actually works", "how the stuka siren dive bomber actually worked",
    "how the kamikaze ohka actually worked", "how the roman gladius actually worked", "how the ak-47 actually works",
    "how the v-1 flying bomb actually worked", "how the sherman tank gyrostabilizer worked", "how aircraft carrier catapults actually work",
]]
DATA = C.DATA
path = os.path.join(DATA, "video1_machines.jsonl")
FMT = r"actually work|how .{0,60}work(ed|s)\b|^inside the|really lived|lived inside|life inside|inside a |ranked from safest"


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
                print(f"[machines] {q} / {sp}: {len(rows)}", flush=True)
                C.pause()


def channels(limit):
    cpath = os.path.join(DATA, "video1_channels.jsonl")
    done = {json.loads(l)["channel_id"] for l in open(cpath, encoding="utf-8")}
    cand = {}
    for l in open(path, encoding="utf-8"):
        for r in json.loads(l)["results"]:
            # every channel with a video in this format of 8+ minutes uploaded in the last ~45 days, whatever its views
            if (r["channel_id"] and r["views"] is not None and english(r["title"]) and re.search(FMT, r["title"], re.I)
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
        channels(90)
    except C.BotCheck as e:
        print("STOPPED: bot check:", e, flush=True)
        sys.exit(2)
