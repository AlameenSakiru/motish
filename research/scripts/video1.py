#!/usr/bin/env python3
"""Video 1 analysis. Reads data/video1_search.jsonl and data/video1_channels.jsonl (plus the
channels already in data/channels.csv) and writes out/video1_tables.md.

A "hit" is an English video of 8+ minutes, uploaded in the last month, with 100,000+ views.
A SMALL channel has under 20,000 subscribers. A NEW account was created 120 days ago or less.
"""
import csv, json, os, re, statistics as st, sys
from collections import defaultdict, Counter
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from video1_collect import english

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(BASE, "data")
HIT = 100000

ANGLES = [  # first match wins
    ("Enemy's-eye view (what the Germans or Japanese said, thought or saw)",
     r"they asked|asked (him|them|a |the )|interrogat|germans? (soldiers? |generals? |officers? |pows? |troops? |commanders? |pilots? |tank crews? )?(actually |really |first |finally )?(thought|said|say|reacted|saw|felt|feared|found|realized|learned|discovered|couldn'?t|could not|were shocked|was shocked|laughed|admitted|believed|called|mocked|underestimated)|what (the )?(german|japanese|wehrmacht|luftwaffe|ss|soviet)|japanese (soldiers? |pilots? |admirals? |officers? |pows? )?(actually |really )?(thought|said|reacted|saw|felt|feared|found|realized|were shocked|couldn'?t|laughed)|found strange|couldn'?t believe|(german|japanese|enemy|axis).{0,40}(shocked|stunned|speechless|terrified|feared|laughed|mocked)|(laughed|mocked).{0,60}(until|then)"),
    ("What happened to ... after the war", r"what happened to|after (the war|ww2|wwii|world war)|final years|last years|fate of"),
    ("What if / simulation", r"what if|simulat|alternate history|had (won|listened|invaded|never)"),
    ("Whole story in N minutes / explained", r"\bentire(ty)?\b|in \d+ minutes|explained|full story|complete history|day by day|analyzed like"),
    ("Colour or rare footage", r"in colou?r|real footage|rare footage|4k|restored|archive footage|gun camera"),
    ("One decision, order or mistake", r"decision|\border(ed|s)?\b|mistake|blunder|refused|ignored|gamble|why .{0,30}(stopped|halted|lost|failed|let)|chose|the day|the night|the moment|hours? (that|before)"),
    ("One weapon, machine or unit", r"tank|rifle|\bgun\b|aircraft|plane|fighter|bomber|battleship|carrier|submarine|u-boat|destroyer|engine|jeep|truck|division|regiment|sniper|marines|rangers|paratroop|airborne"),
    ("Numbered list", r"^\d+ |^(five|seven|ten|top) "),
]


def angle(t):
    for name, rx in ANGLES:
        if re.search(rx, t, re.I):
            return name
    return "Other"


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# ---- channels: known sample + the new lookups
chan = {}
for r in csv.DictReader(open(os.path.join(D, "channels.csv"), encoding="utf-8")):
    chan[r["link"].rsplit("/", 1)[-1]] = {"name": r["channel_name"].strip(), "subs": f(r["subscribers_rounded"]),
                                          "acct": f(r["channel_created_age_days"]), "videos": f(r["total_videos_incl_shorts"])}
p = os.path.join(D, "video1_channels.jsonl")
if os.path.exists(p):
    for l in open(p, encoding="utf-8"):
        r = json.loads(l)
        acct = None
        cc = (r.get("rss") or {}).get("channel_created")
        if cc:
            acct = (datetime.fromisoformat(r["fetched"].replace("Z", "+00:00")) - datetime.fromisoformat(cc)).total_seconds() / 86400
        chan[r["channel_id"]] = {"name": r.get("title"), "subs": r.get("subscribers"), "acct": acct, "videos": r.get("video_count")}

# ---- videos found this month
vid = {}
pages = []
for l in open(os.path.join(D, "video1_search.jsonl"), encoding="utf-8"):
    pg = json.loads(l)
    pages.append(pg)
    for r in pg["results"]:
        if not (r["views"] and r["video_id"] and english(r["title"]) and (r["length_s"] or 0) >= 480):
            continue
        if r["live"] or "Streamed" in (r["published_text"] or "") or (r["age_days"] or 99) > 45:
            continue
        v = vid.setdefault(r["video_id"], dict(r, queries=[]))
        v["queries"].append(pg["query"])
        v["views"] = max(v["views"], r["views"])


def kind(v):
    c = chan.get(v["channel_id"])
    if not c or c["subs"] is None:
        return "unknown"
    if c["acct"] is not None and c["acct"] <= 120:
        return "new"
    return "small" if c["subs"] < 20000 else "big"


for v in vid.values():
    v["kind"] = kind(v)
    v["angle"] = angle(v["title"])
    v["min"] = v["length_s"] / 60

V = list(vid.values())
hits = [v for v in V if v["views"] >= HIT]
ns = [v for v in hits if v["kind"] in ("new", "small")]
md = ["# Video 1: what is getting 100,000+ views this month\n",
      f"{len(pages)} search pages (videos uploaded in the last month, sorted by views), {len(V)} different English videos of 8+ minutes. "
      f"{len(hits)} have 100,000+ views; {sum(v['kind'] == 'new' for v in hits)} of those are on accounts created 120 days ago or less, "
      f"{sum(v['kind'] == 'small' for v in hits)} on older channels under 20,000 subscribers, {sum(v['kind'] == 'big' for v in hits)} on bigger channels, "
      f"{sum(v['kind'] == 'unknown' for v in hits)} on channels I did not look up.\n"]


def link(v):
    return f"[{v['title'].replace('|', '/')}](https://www.youtube.com/watch?v={v['video_id']})"


def chdesc(v):
    c = chan.get(v["channel_id"]) or {}
    s = f"{c['subs']:,.0f} subs" if c.get("subs") is not None else "subs unknown"
    a = f", account {c['acct']:.0f} days old" if c.get("acct") is not None else ""
    return f"{v['channel_name']} ({s}{a})"


md.append("## 1. By angle: hits this month on new accounts and small channels\n")
md.append("| Angle (from the title) | Hits on new accounts | Hits on other small channels | Different channels | Median length (min) | Median views | Hits on big channels |")
md.append("|---|---|---|---|---|---|---|")
by = defaultdict(list)
for v in hits:
    by[v["angle"]].append(v)
for a, g in sorted(by.items(), key=lambda t: -sum(v["kind"] in ("new", "small") for v in t[1])):
    s = [v for v in g if v["kind"] in ("new", "small")]
    md.append(f"| {a} | {sum(v['kind'] == 'new' for v in g)} | {sum(v['kind'] == 'small' for v in g)} | {len({v['channel_id'] for v in s})} | "
              f"{st.median(v['min'] for v in s):.0f} | {st.median(v['views'] for v in s):,.0f} | {sum(v['kind'] == 'big' for v in g)} |" if s else
              f"| {a} | 0 | 0 | 0 | – | – | {sum(v['kind'] == 'big' for v in g)} |")

md.append("\n## 2. By length: hits this month on new accounts and small channels\n")
md.append("| Length | Hits | Median views |")
md.append("|---|---|---|")
for lo, hi, name in [(8, 15, "8 to 15 minutes"), (15, 25, "15 to 25"), (25, 45, "25 to 45"), (45, 9999, "Over 45")]:
    g = [v for v in ns if lo <= v["min"] < hi]
    md.append(f"| {name} | {len(g)} | {st.median(v['views'] for v in g):,.0f} |" if g else f"| {name} | 0 | – |")

md.append("\n## 3. By subject: hits this month on new accounts and small channels\n")
SUBJ = {"Hitler": r"hitler", "Rommel / North Africa": r"rommel|afrika|tobruk|alamein|malta", "Patton": r"patton", "Eisenhower": r"eisenhower",
        "MacArthur": r"macarthur", "Montgomery": r"montgomery|monty", "Churchill": r"churchill", "Stalin / Zhukov / Red Army": r"stalin\b|zhukov|red army|soviet",
        "German generals by name": r"guderian|manstein|rundstedt|keitel|g[oö]e?ring|kesselring|jodl|d[oö]e?nitz|speer|paulus|model\b|galland|himmler",
        "German soldiers, POWs, civilians": r"german (soldier|pow|prisoner|troop|civilian|women|pilot|officer|tank crew|sniper|child|general)|wehrmacht|luftwaffe|\bss\b",
        "American soldiers / GIs": r"american (soldier|troop|gi|pilot|marine|tank)|\bgis?\b|u\.?s\.? (army|marine|soldier|troop|navy)",
        "British / Commonwealth": r"british|britain|australian|canadian|royal navy|\braf\b|commando|sas\b|gurkha",
        "Japan / Pacific": r"japan|pacific|midway|okinawa|iwo jima|kamikaze|guadalcanal|yamamoto|nimitz|pearl harbor|hiroshima|yamato|leyte",
        "D-Day / Normandy": r"d-day|normandy|omaha", "Eastern Front": r"stalingrad|kursk|barbarossa|eastern front|moscow|leningrad",
        "Bulge / Market Garden / 1944-45 West": r"bulge|bastogne|market garden|arnhem|rhine|remagen", "Dunkirk / France 1940": r"dunkirk|fall of france|1940",
        "Ships and U-boats": r"bismarck|battleship|u-boat|submarine|destroyer|carrier|convoy|navy", "Tanks": r"tank|panzer|tiger|sherman|t-34",
        "Aircraft": r"spitfire|mustang|p-51|b-17|bomber|fighter|aircraft|luftwaffe|pilot", "US Civil War": r"civil war|confederate|gettysburg|grant\b|\blee\b|sherman'?s march|stonewall|union army|lincoln",
        "American Revolution": r"revolution|washington|yorktown|redcoat", "Vietnam": r"vietnam|viet cong|tet\b", "Korea": r"korea|inchon",
        "Cold War / nuclear": r"cold war|nuclear|missile crisis|soviet union", "WW1": r"ww1|world war (1|i\b|one)|somme|verdun|trench",
        "Napoleon": r"napoleon|waterloo", "Middle East wars": r"six.day|yom kippur|israel|gulf war|iraq|afghan"}
md.append("| Subject (word in the title) | Hits on new or small channels | Different channels | Median views of those | All 8+ minute videos found this month with the word | Share of those with 100,000+ |")
md.append("|---|---|---|---|---|---|")
rows = []
for k, rx in SUBJ.items():
    g = [v for v in ns if re.search(rx, v["title"], re.I)]
    allv = [v for v in V if re.search(rx, v["title"], re.I)]
    if allv:
        rows.append((len(g), k, len({v["channel_id"] for v in g}), st.median(v["views"] for v in g) if g else 0, len(allv),
                     sum(v["views"] >= HIT for v in allv) / len(allv)))
for r in sorted(rows, reverse=True):
    md.append(f"| {r[1]} | {r[0]} | {r[2]} | {r[3]:,.0f} | {r[4]} | {r[5]:.0%} |")

md.append("\n## 4. New accounts with a hit this month\n")
md.append("| Channel | Subscribers | Account age (days) | Hits found | Best hit | Views | Length (min) | Angle |")
md.append("|---|---|---|---|---|---|---|---|")
byc = defaultdict(list)
for v in ns:
    byc[v["channel_id"]].append(v)
for cid, g in sorted(byc.items(), key=lambda t: -max(v["views"] for v in t[1])):
    c = chan[cid]
    if c["acct"] is None or c["acct"] > 120:
        continue
    b = max(g, key=lambda v: v["views"])
    md.append(f"| [{b['channel_name']}](https://www.youtube.com/channel/{cid}) | {c['subs']:,.0f} | {c['acct']:.0f} | {len(g)} | {link(b)} | {b['views']:,.0f} | {b['min']:.0f} | {b['angle']} |")

md.append("\n## 5. Every hit this month on a new account or small channel\n")
for v in sorted(ns, key=lambda v: -v["views"]):
    md.append(f"- {link(v)} — {v['views']:,.0f} views, {v['min']:.0f} min, {v['published_text']}, {chdesc(v)}. *{v['angle']}*")

open(os.path.join(BASE, "out", "video1_tables.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print(len(V), "videos;", len(hits), "hits;", Counter(v["kind"] for v in hits))
