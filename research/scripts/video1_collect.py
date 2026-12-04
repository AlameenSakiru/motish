#!/usr/bin/env python3
"""Video 1 research: what is getting 100,000+ views on YouTube this month in military history?

Phase 1: for each subject query, read one YouTube search page: videos uploaded this month,
         sorted by view count (data/video1_search.jsonl).
Phase 2: for every channel that has an English video of 8+ minutes with 50,000+ views on those
         pages, read its videos page and public feed (data/video1_channels.jsonl) to learn its
         subscriber count and the date the account was created.

Sequential requests with a 1 to 2 second pause; stops at the first bot check. Resumable.
"""
import csv, json, os, re, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collect as C

DATA = C.DATA
SP_MONTH_BY_VIEWS = "CAMSBAgEEAE%3D"  # sort by view count + uploaded this month + type video
QUERIES = """
general|ww2 documentary;ww2 history explained;world war 2 what happened;military history documentary;war history explained;american civil war history;what if ww2;german generals ww2;ww2 interrogation german general;german pow america ww2;american soldiers ww2 germans reaction;battle explained;vietnam war history;korean war history;cold war history;world war 1 history;napoleonic wars history;american revolution history;ww2 in color footage;ww2 logistics;ww2 mistakes;ww2 decision;ww2 commander;ww2 pacific war history;eastern front ww2 history
leader|Hitler ww2 decision;Rommel ww2 history;Patton ww2 history;Eisenhower ww2 history;MacArthur history;Montgomery ww2 history;Churchill ww2 history;Stalin ww2 history;Zhukov ww2 history;Guderian ww2;Manstein ww2;Rundstedt ww2;Goering ww2 history;Yamamoto ww2 history;Nimitz ww2 history;Halsey ww2 history;Ulysses Grant civil war;Robert E Lee civil war;Sherman civil war;Stonewall Jackson civil war;Longstreet civil war;McClellan Lincoln civil war;Custer history;George Washington revolutionary war;Benedict Arnold history;Napoleon battle history
event|D-Day history;Dunkirk 1940 history;Battle of Midway history;Stalingrad history;Battle of Kursk history;Battle of the Bulge history;Pearl Harbor history;Operation Barbarossa history;Operation Market Garden history;Battle of Britain history;Okinawa 1945 history;Iwo Jima history;Hiroshima decision history;Battle of Berlin 1945 history;Bismarck battleship history;Yamato battleship history;kamikaze history;Guadalcanal history;Leyte Gulf history;El Alamein history;Fall of France 1940 history;U-boat war history;Nuremberg trials history;Gettysburg history;Antietam history;Vicksburg history;Little Round Top Chamberlain;Yorktown 1781 history;Six Day War history;Yom Kippur War history;Falklands War history;Gulf War 1991 history;Soviet Afghan War history;Battle of the Somme history;Verdun history;Waterloo history;Cuban Missile Crisis history;Inchon Korean War;Tet Offensive history;Battle of the Atlantic history
"""


def queries():
    out = []
    for line in QUERIES.strip().split("\n"):
        kind, qs = line.split("|")
        out += [(kind, q.strip()) for q in qs.split(";")]
    return out


def english(t):
    if not t:
        return False
    letters = [ch for ch in t if ch.isalpha()]
    if not letters or sum(ord(ch) > 127 for ch in letters) / len(letters) > 0.03:
        return False
    return not re.search(r"\b(der|die|und|wie|wäre|les|des|une|pourquoi|como|los|las|por|que|della|degli|perché|waarom|het)\b", t, re.I)


def phase1():
    path = os.path.join(DATA, "video1_search.jsonl")
    done = set()
    if os.path.exists(path):
        done = {json.loads(l)["query"] for l in open(path, encoding="utf-8") if json.loads(l)["results"]}
    with open(path, "a", encoding="utf-8") as out:
        for kind, q in queries():
            if q in done:
                continue
            url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=" + SP_MONTH_BY_VIEWS
            rows = []
            for _ in range(3):
                d = C.initial_data(C.get(url))
                rows = C.parse_search(d) if d else []
                if rows:
                    break
                C.pause()
            out.write(json.dumps({"kind": kind, "query": q, "url": url,
                                  "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                  "results": rows}, ensure_ascii=False) + "\n")
            out.flush()
            print(f"[search] {q}: {len(rows)}", flush=True)
            C.pause()


def phase2(limit):
    known = {r["link"].rsplit("/", 1)[-1] for r in csv.DictReader(open(os.path.join(DATA, "channels.csv"), encoding="utf-8"))}
    best = {}
    for l in open(os.path.join(DATA, "video1_search.jsonl"), encoding="utf-8"):
        for r in json.loads(l)["results"]:
            if (r["channel_id"] and r["views"] and r["views"] >= 50000 and (r["length_s"] or 0) >= 480
                    and english(r["title"]) and r["channel_id"] not in known):
                best[r["channel_id"]] = max(best.get(r["channel_id"], 0), r["views"])
    path = os.path.join(DATA, "video1_channels.jsonl")
    done = set()
    if os.path.exists(path):
        done = {json.loads(l)["channel_id"] for l in open(path, encoding="utf-8")}
    todo = [c for c, _ in sorted(best.items(), key=lambda t: -t[1]) if c not in done][:max(0, limit - len(done))]
    print(f"[channels] {len(best)} candidates, {len(done)} done, {len(todo)} to read", flush=True)
    with open(path, "a", encoding="utf-8") as out:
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


FORMAT_QUERIES = """
remains|what is still at the bottom of pearl harbor;why is the island still closed ww2;ww2 wreck found years later;what is still there today ww2 battlefield;civil war wreck found what was inside
decision|why did hitler stop his tanks;the order that changed the battle ww2;why the general was fired ww2;ww2 general refused the order;the decision that lost the war;almost gave up omaha
they_asked|they asked general he named one thing;general was asked why hitler
outsider|things german soldiers found strange about;what japanese soldiers thought of americans
pow_story|german pows america farm;german women pows americans
real_reason|the real reason never invaded;the real reason america never
colour|real color footage ww2 battle;ww2 in color rare footage
inside|every position ranked from safest to deadliest;life inside ww2 tank;what it was like inside ww2
what_if|what if ww2 simulation;what if hitler had
entire|entire history in minutes ww2;explained in 17 minutes war
"""


def phase_formats():
    """One search page per query: uploaded this month, YouTube's default order (not sorted by views).
    Used as the denominator: how do ALL recent videos in a format do, not only the hits."""
    path = os.path.join(DATA, "video1_formats.jsonl")
    done = set()
    if os.path.exists(path):
        done = {json.loads(l)["query"] for l in open(path, encoding="utf-8") if json.loads(l)["results"]}
    with open(path, "a", encoding="utf-8") as out:
        for line in FORMAT_QUERIES.strip().split("\n"):
            fmt, qs = line.split("|")
            for q in [x.strip() for x in qs.split(";")]:
                if q in done:
                    continue
                url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=EgQIBBAB"
                rows = []
                for _ in range(3):
                    d = C.initial_data(C.get(url))
                    rows = C.parse_search(d) if d else []
                    if rows:
                        break
                    C.pause()
                out.write(json.dumps({"format": fmt, "query": q, "url": url,
                                      "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                      "results": rows}, ensure_ascii=False) + "\n")
                out.flush()
                print(f"[format] {q}: {len(rows)}", flush=True)
                C.pause()


if __name__ == "__main__":
    try:
        phase1()
        phase_formats()
        phase2(int(sys.argv[1]) if len(sys.argv) > 1 else 220)
    except C.BotCheck as e:
        print("STOPPED: bot check:", e, flush=True)
        sys.exit(2)
