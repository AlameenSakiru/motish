#!/usr/bin/env python3
"""Live check of proposed video subjects: what was uploaded on each in the last month.

Two YouTube searches per idea (upload date: this month), read one after another with the
collector's pauses; stops on a bot check. Appends raw results to data/title_check.json and
prints a summary table (on-subject videos of 8 minutes or more).
"""
import json, os, re, statistics as st, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collect as C

OUT = os.path.join(C.DATA, "title_check.json")
IDEAS = {
    1: ("Grant after the Wilderness", ["Grant Wilderness 1864 decision", "Grant Battle of the Wilderness"], r"wilderness|grant"),
    2: ("Hitler's halt order at Dunkirk", ["Hitler halt order Dunkirk", "why Hitler stopped tanks Dunkirk"], r"dunkirk|halt"),
    3: ("Eisenhower and the D-Day forecast", ["Eisenhower D-Day weather decision", "D-Day weather forecast Stagg"], r"d-day|eisenhower|overlord|weather|normandy|stagg"),
    4: ("Lee, Longstreet and Pickett's Charge", ["Pickett's Charge Lee Longstreet", "why Lee ordered Pickett's Charge"], r"pickett|longstreet|gettysburg"),
    5: ("Nimitz and Midway", ["Nimitz Midway codebreakers decision", "Battle of Midway Nimitz gamble"], r"midway|nimitz"),
    6: ("Hitler declares war on America", ["why Hitler declared war on America", "Hitler declares war United States 1941"], r"declar"),
    7: ("MacArthur at Inchon", ["MacArthur Inchon gamble", "Inchon landing MacArthur Joint Chiefs"], r"inchon|incheon|macarthur"),
    8: ("Sherman's March to the Sea", ["Sherman March to the Sea supply line", "Sherman's March to the Sea"], r"sherman"),
    9: ("Rommel, Hitler and the panzers in Normandy", ["Rommel panzers Normandy Hitler reserve", "Rommel D-Day panzer divisions held back"], r"rommel|panzer"),
    10: ("Washington crosses the Delaware", ["Washington crossing the Delaware 1776", "Washington Trenton 1776 enlistments"], r"washington|delaware|trenton"),
}
done = json.load(open(OUT)) if os.path.exists(OUT) else []
have = {(b["idea"], b["query"]) for b in done}
try:
    for k, (_, qs, _) in IDEAS.items():
        for q in qs:
            if (k, q) in have:
                continue
            url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=" + C.FILTERS["month"]
            done.append({"idea": k, "query": q, "rows": C.parse_search(C.initial_data(C.get(url)))})
            json.dump(done, open(OUT, "w"))
            C.pause()
except C.BotCheck as e:
    print("BOT CHECK: stopped.", e)

print("| # | Subject | On-subject videos found | Median views | With 10,000+ | With 50,000+ | Best |")
print("|---|---|---|---|---|---|---|")
for k, (name, _, rx) in IDEAS.items():
    seen = {}
    for b in done:
        if b["idea"] == k:
            for r in b["rows"]:
                seen.setdefault(r["video_id"], r)
    rows = sorted((r for r in seen.values() if r["length_s"] and r["length_s"] >= 480 and r["views"] is not None
                   and re.search(rx, r["title"], re.I)), key=lambda r: -r["views"])
    if not rows:
        print(f"| {k} | {name} | 0 | – | – | – | – |")
        continue
    vs = [r["views"] for r in rows]
    b = rows[0]
    print(f"| {k} | {name} | {len(rows)} | {st.median(vs):,.0f} | {sum(v >= 10000 for v in vs)} | {sum(v >= 50000 for v in vs)} | "
          f"[{b['title'].replace('|', '/')[:80]}](https://www.youtube.com/watch?v={b['video_id']}) — {b['views']:,.0f}, {b['channel_name']} |")
