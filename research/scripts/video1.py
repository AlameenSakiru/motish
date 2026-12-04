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

ANGLES = [  # first match wins; read from the titles of this month's hits
    ('"They asked the general ..." (what a commander said afterwards)',
     r"they asked|was asked|asked .{0,40}(why|what|one thing)|interrogat|final interviews|he named|he said this"),
    ("Prisoner-of-war stories set in America",
     r"german (boy |women |woman )?pows?|captured german (women|nurses)|pows? (were|expected|reached|worked|laughed|looked|saw|shouted)|prisoner train|handed (him|them)"),
    ('Outsider\'s view ("N things X found strange about Y", "what X thought of Y")',
     r"found (strange|shocking)|couldn'?t understand|thought of|what every army|really thought|expected after"),
    ("What remains today (wrecks, sites, remains, closed islands)",
     r"still (there|closed|digging|inside|under|at the bottom|lying)|at the bottom|years later|after \d+ years|for \d+ years|what (noaa|divers|they|a robot|allied investigators) (actually )?found|robot went inside|drained|vanished|wreck|crash site|what was still inside|what.s still|hid in america"),
    ("What if / simulation", r"what if|simulat|\d{2,3},000 times|every outcome|hoi4|\bif the\b"),
    ("One decision, order or turning point",
     r"decision|\border(ed|s)?\b|mistake|refused|ignored|almost gave up|fired|why .{0,45}(stop|stopped|halted|lost|let|escape|failed)|how \d[\d,]* .{0,40}(beat|held|stopped|retook)|why \d[\d,]* .{0,30}couldn'?t|declared war|make peace|didn'?t he take|the trick that|turned the tide"),
    ('"The real reason X never ..." explainers', r"the real reason|never (became|tried|invaded|took)|why (didn'?t|did .{0,30} never|vietnam reunited)|why is|how .{0,30}became"),
    ("Whole story in N minutes / day by day / explained", r"\bentire(ty)?\b|in \d+ minutes|complete story|full story|day by day|every hour|explained|every major war"),
    ("Real colour or rare footage", r"colou?r|real footage|rare footage|gun camera|caught on film"),
    ("Life inside / ranked positions", r"inside a|every (position|compartment)|ranked|your life as|what it was like|real life inside|most terrifying job|how .{0,40}(actually )?worked"),
    ("Numbered list", r"^\d+ |top \d+"),
]
WAR = (r"ww2|wwii|ww1|world war|\bwars?\b|battle|\barmy|armies|soldier|marines?\b|\bnavy|naval|general|admiral|hitler|german|japan|soviet|stalin|\bpows?\b|"
       r"tank|panzer|u-boat|submarine|battleship|destroyer|d-day|omaha|civil war|confederate|napoleon|waterloo|vietnam|korea|troops|invaded?|invasion|"
       r"pearl harbor|iwo jima|okinawa|midway|kamikaze|custer|little bighorn|rommel|patton|macarthur|montgomery|grant\b|lincoln|reich|nazi|"
       r"berlin|kursk|stalingrad|bastogne|guadalcanal|tarawa|saipan|guam|green berets|ironclad|bunker hill|redcoat|colonists|cold war|missile")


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
        if not re.search(WAR, r["title"], re.I):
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
md.append("| Format (from the title) | Hits on new accounts | Hits on other small channels | Different channels | New accounts with a hit | Median length (min) | Median views | Hits on big channels |")
md.append("|---|---|---|---|---|---|---|---|")
by = defaultdict(list)
for v in hits:
    by[v["angle"]].append(v)
for a, g in sorted(by.items(), key=lambda t: -sum(v["kind"] in ("new", "small") for v in t[1])):
    s = [v for v in g if v["kind"] in ("new", "small")]
    md.append(f"| {a} | {sum(v['kind'] == 'new' for v in g)} | {sum(v['kind'] == 'small' for v in g)} | {len({v['channel_id'] for v in s})} | "
              f"{len({v['channel_id'] for v in s if v['kind'] == 'new'})} | "
              f"{st.median(v['min'] for v in s):.0f} | {st.median(v['views'] for v in s):,.0f} | {sum(v['kind'] == 'big' for v in g)} |" if s else
              f"| {a} | 0 | 0 | 0 | 0 | – | – | {sum(v['kind'] == 'big' for v in g)} |")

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

# ---- denominators: all recent videos in a format (default order, not sorted by views)
pf = os.path.join(D, "video1_formats.jsonl")
if os.path.exists(pf):
    NAMES = {"remains": "What remains today", "decision": "One decision, order or turning point", "they_asked": '"They asked the general ..."',
             "outsider": "Outsider's view", "pow_story": "Prisoner-of-war stories set in America", "real_reason": '"The real reason X never ..."',
             "colour": "Real colour or rare footage", "inside": "Life inside / ranked positions", "what_if": "What if / simulation",
             "entire": "Whole story in N minutes"}
    g = defaultdict(dict)
    nq = Counter()
    for l in open(pf, encoding="utf-8"):
        pg = json.loads(l)
        nq[pg["format"]] += 1
        for r in pg["results"]:
            if (r["views"] is not None and r["video_id"] and english(r["title"]) and (r["length_s"] or 0) >= 480 and not r["live"]
                    and "Streamed" not in (r["published_text"] or "") and (r["age_days"] or 99) <= 45 and re.search(WAR, r["title"], re.I)):
                g[pg["format"]][r["video_id"]] = r
    md.append("\n## 3b. How ALL recent videos in each format did (not only the hits)\n")
    md.append("Search pages in YouTube's default order for videos uploaded in the last month, so low-view videos are included. "
              "English war-history videos of 8+ minutes. Still only what search chose to show.\n")
    md.append("| Format | Search pages | Videos | Different channels | Median views | 10,000+ | 100,000+ | 95% interval for 100,000+ |")
    md.append("|---|---|---|---|---|---|---|---|")

    def wilson(k, n, z=1.96):
        p_ = k / n
        d = 1 + z * z / n
        mid = (p_ + z * z / (2 * n)) / d
        half = z * ((p_ * (1 - p_) / n + z * z / (4 * n * n)) ** 0.5) / d
        return max(0, mid - half), min(1, mid + half)
    for fmt, vs in sorted(g.items(), key=lambda t: -sum(x["views"] >= HIT for x in t[1].values()) / len(t[1])):
        vs = list(vs.values())
        k = sum(x["views"] >= HIT for x in vs)
        a_, b_ = wilson(k, len(vs))
        md.append(f"| {NAMES.get(fmt, fmt)} | {nq[fmt]} | {len(vs)} | {len({x['channel_id'] for x in vs})} | {st.median(x['views'] for x in vs):,.0f} | "
                  f"{sum(x['views'] >= 10000 for x in vs)} ({sum(x['views'] >= 10000 for x in vs) / len(vs):.0%}) | {k} ({k / len(vs):.0%}) | {a_:.0%}–{b_:.0%} |")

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

# ---- how fast a winning title format fills up: "The real reason X never invaded Y"
pp = os.path.join(D, "video1_pairs.jsonl")
if os.path.exists(pp):
    RX = r"real reason.{0,70}never|never (invaded|annexed|conquered|attacked)"

    def loadv(paths, sps=None):
        out = {}
        for q in paths:
            for l in open(q, encoding="utf-8"):
                pg = json.loads(l)
                if sps and pg.get("sp") and pg["sp"] not in sps:
                    continue
                for r in pg["results"]:
                    if (r["views"] is not None and r["video_id"] and english(r["title"]) and (r["length_s"] or 0) >= 480
                            and r["age_days"] is not None and r["age_days"] <= 60 and re.search(RX, r["title"], re.I)):
                        out.setdefault(r["video_id"], r)
        return out
    every = loadv([pp, os.path.join(D, "video1_formats.jsonl"), os.path.join(D, "video1_search.jsonl")])
    dflt = loadv([pp, os.path.join(D, "video1_formats.jsonl")], sps={"month", "year"})
    md.append('\n## 6. How fast a winning format fills up: "The real reason X never invaded Y"\n')
    md.append(f"{len(every)} videos of 8+ minutes in this title pattern uploaded in the last 60 days ({len(dflt)} of them on pages in YouTube's default order, used for the first table).\n")
    md.append("| Uploaded | Videos | Different channels | Median views | 10,000+ | 100,000+ |")
    md.append("|---|---|---|---|---|---|")
    for lo, hi, name in [(-1, 7, "In the last 7 days"), (7, 14, "8 to 14 days ago"), (14, 21, "15 to 21 days ago"), (21, 60, "22 to 60 days ago")]:
        g = [v for v in dflt.values() if lo < v["age_days"] <= hi]
        if g:
            md.append(f"| {name} | {len(g)} | {len({v['channel_id'] for v in g})} | {st.median(v['views'] for v in g):,.0f} | "
                      f"{sum(v['views'] >= 10000 for v in g)} ({sum(v['views'] >= 10000 for v in g) / len(g):.0%}) | "
                      f"{sum(v['views'] >= HIT for v in g)} ({sum(v['views'] >= HIT for v in g) / len(g):.0%}) |")
    ACT = r"hitler|germany|nazi|stalin|soviets?|ussr|soviet union|russia|japan|america|united states|u\.?s\.?a?\b|china|mao|britain|napoleon|iran|castro|brezhnev|allies|spain|greece|north korea"
    ALIAS = {"germany": "hitler", "nazi": "hitler", "soviets": "stalin", "soviet": "stalin", "ussr": "stalin", "soviet union": "stalin",
             "united states": "america", "us": "america", "usa": "america", "u.s.": "america"}

    def subject(t):
        m = re.search(r"(?:the )?(" + ACT + r")[^,]{0,25}? never (?:tried to |launched a ground invasion of )?(?:invaded|attacked|annexed|took|retake|conquered|landed on|kept|became part of)"
                      r"\s+(?:the |all of |mainland |tito's |castro's )?([A-Za-z ]{3,30})", t, re.I)
        if not m:
            return None
        a_ = ALIAS.get(m.group(1).lower(), m.group(1).lower())
        b_ = re.split(r" in \d| after| from| — | - | again|\(| it ", m.group(2).lower())[0].strip()
        return a_, {"the soviet union": "soviet union", "great britain": "britain", "hokkaido": "japan"}.get(b_, b_)
    grp = defaultdict(list)
    for v in every.values():
        k = subject(v["title"])
        if k:
            grp[k].append(v)
    first, later = [], []
    for g in grp.values():
        g.sort(key=lambda v: (-v["age_days"], -v["views"]))
        if len(g) >= 2:
            first.append(g[0])
            later += g[1:]
    md.append(f"\n{len(first)} subjects (for example Hitler and Sweden) have two or more videos:\n")
    md.append("| Video | Videos | Median views | 10,000+ | 100,000+ |")
    md.append("|---|---|---|---|---|")
    for name, g in [("The first video on a subject", first), ("Every later video on the same subject", later)]:
        md.append(f"| {name} | {len(g)} | {st.median(v['views'] for v in g):,.0f} | {sum(v['views'] >= 10000 for v in g)} ({sum(v['views'] >= 10000 for v in g) / len(g):.0%}) | "
                  f"{sum(v['views'] >= HIT for v in g)} ({sum(v['views'] >= HIT for v in g) / len(g):.0%}) |")
    md.append("\nMost-copied subjects:\n")
    md.append("| Subject | Videos | First video | Median of the later ones | Best later one |")
    md.append("|---|---|---|---|---|")
    for k, g in sorted(grp.items(), key=lambda t: -len(t[1]))[:12]:
        md.append(f"| {k[0].title()} never invaded {k[1].title()} | {len(g)} | {g[0]['views']:,} ({g[0]['channel_name']}) | {st.median(v['views'] for v in g[1:]):,.0f} | {max(v['views'] for v in g[1:]):,} |")


# ---- 7. every format on the same two measures
FILES = ["video1_search.jsonl", "video1_formats.jsonl", "video1_pairs.jsonl", "video1_colour.jsonl", "video1_machines.jsonl", "video1_final_checks.jsonl"]
FORMATS = [  # first match wins
    ("1960s and Vietnam-era service life", r"196\d|1960s|vietnam|\bnam\b|grunts?\b|parris island|lackland",
     r"boot camp|basic training|recruits?|drill (instructor|sergeant)|first (24 hours|week|day|night|year)|last (72 hours|day|3 days)|"
     r"every (soldier|vietnam|grunt|new guy|marine|sailor|airman)|^\d+ (more )?\w+|words|who had it worse|best \(?and worst|how hard|"
     r"young (american|sailor|airman|marine)|veterans?|vets?\b|grunts? |c-rations?|actually do all day|really like|was different|draft|"
     r"stationed|living (in|aboard)|coming home|after duty|squad bay"),
    ("Captured rations and army food", None, r"\brations?\b|\bfoods?\b|\bate\b|\beat\b|k-ration|c-ration|\bspam\b|refused to eat"),
    ("WWII soldier daily life (lists)", r"ww2|wwii|world war|\bgis?\b|veterans?|soldiers?", r"^\d+ (army |more )?(things|jobs|habits|mistakes|words|foods)|veterans? (never|refused|hated|brought|still|kept)|soldiers? (were forbidden|prayed|hated|carried|never)|what scared|turned away|were paid|actually do all day"),
    ('"The real reason X never invaded Y"', None, r"real reason.{0,70}never|never (invaded|annexed|conquered|attacked)"),
    ("Real colour footage", None, r"colou?r footage|in colou?r|real colou?r|colou?r film"),
    ("How the machine actually worked", None, r"actually work|how .{0,60}\bwork(s|ed)\b|^inside the .{0,40}(bomb|gun|engine|turret)"),
    ("Life inside a machine / ranked positions", None, r"lived inside|life (inside|aboard|on)|(months|year|night|hours) inside|what it was like|every (position|compartment)|ranked from safest|terrifying reality|being on a"),
    ("Why is the place still closed / what is still there", None, r"still (closed|there|off.limits|digging|inside|under|at the bottom)|can'?t you visit|why can'?t|drained|what.s still"),
    ("What if / simulation", None, r"^what if|simulat|every outcome"),
    ("One decision or order", None, r"decision|\border(ed|s)?\b|refused|ignored|almost gave up|fired|why .{0,45}(stop|stopped|halted)"),
]


def fmt_of(t):
    for name, need, rx in FORMATS:
        if (need is None or re.search(need, t, re.I)) and re.search(rx, t, re.I):
            return name
    return None


lists = {}   # channel id -> its own video list, from the lookups
for l in open(os.path.join(D, "video1_channels.jsonl"), encoding="utf-8"):
    r = json.loads(l)
    if r.get("videos"):
        lists[r["channel_id"]] = [v for v in r["videos"] if (v.get("length_s") or 0) >= 480 and v.get("views_approx") is not None]
dfl, anyp = defaultdict(dict), defaultdict(dict)
npages = 0
for fn in FILES:
    q = os.path.join(D, fn)
    if not os.path.exists(q):
        continue
    for l in open(q, encoding="utf-8"):
        pg = json.loads(l)
        npages += 1
        default_order = fn == "video1_formats.jsonl" or pg.get("sp") in ("month", "year")
        for r in pg["results"]:
            if not (r["views"] is not None and r["video_id"] and english(r["title"]) and 480 <= (r["length_s"] or 0) <= 3600 and not r["live"]
                    and "Streamed" not in (r["published_text"] or "") and r["age_days"] is not None and r["age_days"] <= 45):
                continue
            k = fmt_of(r["title"])
            if not k:
                continue
            anyp[k][r["video_id"]] = r
            if default_order:
                dfl[k][r["video_id"]] = r
md.append("\n## 7. Every format on the same two measures\n")
md.append(f"All {npages} search pages of the video-1 research. English videos of 8 to 60 minutes uploaded in the last 45 days, put into a format by the wording of the title. "
          "Left half: videos on pages in YouTube's default order (so the unseen majority is at least partly included). "
          "Right half: the accounts created 120 days ago or less that made a video in the format and whose own video list I read; "
          "a 10,000+ or 100,000+ video means any video on that account.\n")
md.append("The right half is only filled in where I read at least half of the channels found in the format. In the other formats I read mainly the channels "
          "that already had a 50,000+ video, so their accounts would look far better than they are.\n")
md.append("| Format | Videos | Different channels | Median views | 10,000+ | 100,000+ | Channels found / read | New accounts read | With a 10,000+ video | With a 100,000+ video | Median of each account's median video |")
md.append("|---|---|---|---|---|---|---|---|---|---|---|")
rows7 = []
for name, _, _ in FORMATS:
    vs = list(dfl[name].values())
    if not vs:
        continue
    newc = {r["channel_id"] for r in anyp[name].values()
            if r["channel_id"] in lists and (chan.get(r["channel_id"]) or {}).get("acct") is not None and chan[r["channel_id"]]["acct"] <= 120}
    found = {r["channel_id"] for r in anyp[name].values()}
    read = {c for c in found if c in lists or c in chan}
    a10 = sum(any(v["views_approx"] >= 10000 for v in lists[c]) for c in newc)
    a100 = sum(any(v["views_approx"] >= HIT for v in lists[c]) for c in newc)
    meds = [st.median(v["views_approx"] for v in lists[c]) for c in newc if lists[c]]
    rows7.append((sum(x["views"] >= 10000 for x in vs) / len(vs),
                  f"| {name} | {len(vs)} | {len({x['channel_id'] for x in vs})} | {st.median(x['views'] for x in vs):,.0f} | "
                  f"{sum(x['views'] >= 10000 for x in vs)} ({sum(x['views'] >= 10000 for x in vs) / len(vs):.0%}) | "
                  f"{sum(x['views'] >= HIT for x in vs)} ({sum(x['views'] >= HIT for x in vs) / len(vs):.0%}) | {len(found)} / {len(read)} | "
                  + (f"{len(newc)} | {a10} ({a10 / len(newc):.0%}) | {a100} ({a100 / len(newc):.0%}) | {st.median(meds):,.0f} |"
                     if newc and len(read) >= 0.5 * len(found) else "not comparable | – | – | – |")))
for _, row in sorted(rows7, reverse=True):
    md.append(row)

# ---- 8. the new accounts that keep winning
md.append("\n## 8. New accounts where most videos do well\n")
md.append("Accounts created 120 days ago or less with at least 5 videos of 8+ minutes on their own list, where at least half of those videos have 10,000+ views. "
          "Views on channel pages are rounded by YouTube.\n")
md.append("| Channel | Account age (days) | Subscribers | Videos listed | 10,000+ | 100,000+ | Median views | Median length (min) | Most common format | Biggest video |")
md.append("|---|---|---|---|---|---|---|---|---|---|")
rows8 = []
for cid, vs in lists.items():
    c = chan.get(cid) or {}
    if c.get("acct") is None or c["acct"] > 120 or len(vs) < 5:
        continue
    k10 = sum(v["views_approx"] >= 10000 for v in vs)
    if k10 * 2 < len(vs):
        continue
    fm = Counter(fmt_of(v["title"]) or "Other" for v in vs).most_common(1)[0][0]
    b = max(vs, key=lambda v: v["views_approx"])
    rows8.append((k10 / len(vs), sum(v["views_approx"] >= HIT for v in vs),
                  f"| [{c['name']}](https://www.youtube.com/channel/{cid}) | {c['acct']:.0f} | {c['subs'] or 0:,.0f} | {len(vs)} | {k10} | {sum(v['views_approx'] >= HIT for v in vs)} | "
                  f"{st.median(v['views_approx'] for v in vs):,.0f} | {st.median(v['length_s'] for v in vs) / 60:.0f} | {fm} | {b['title'].replace('|', '/')} ({b['views_approx']:,.0f}) |"))
for _, _, row in sorted(rows8, reverse=True):
    md.append(row)

# ---- 9. the same title, many channels
md.append("\n## 9. The same title on many channels\n")
md.append("Titles that appear almost word for word on three or more channels in the last 45 days (first seven words, ignoring numbers and punctuation).\n")
md.append("| Title (as first found) | Channels | Best | Second best | Median of the rest | Under 1,000 views |")
md.append("|---|---|---|---|---|---|")
allv = {}
for d_ in anyp.values():
    allv.update(d_)
for v in vid.values():
    allv.setdefault(v["video_id"], v)


def key9(t):
    w = re.sub(r"[^a-z ]", " ", t.lower()).split()
    return " ".join(w[:7])


g9 = defaultdict(list)
for v in allv.values():
    g9[key9(v["title"])].append(v)
rows9 = []
for k, g in g9.items():
    ch = {}
    for v in g:
        if v["channel_id"] not in ch or v["views"] > ch[v["channel_id"]]["views"]:
            ch[v["channel_id"]] = v
    g = sorted(ch.values(), key=lambda v: -v["views"])
    if len(g) >= 3:
        rest = [v["views"] for v in g[1:]]
        rows9.append((len(g), f"| {g[0]['title'].replace('|', '/')} | {len(g)} | {g[0]['views']:,} ({g[0]['channel_name']}) | {g[1]['views']:,} | {st.median(rest):,.0f} | {sum(x < 1000 for x in rest)} of {len(rest)} |"))
for _, row in sorted(rows9, reverse=True)[:15]:
    md.append(row)

# ---- 10. what the first video of a new account does
md.append("\n## 10. What video number one does on new accounts\n")
full = []
for cid, vs in lists.items():
    c = chan.get(cid) or {}
    r_ = None
    if c.get("acct") is None or c["acct"] > 120 or not c.get("videos"):
        continue
    allvs = vs
    if len(allvs) < 4 or len(allvs) < 0.8 * c["videos"]:   # need (nearly) the whole list to know which video was first
        continue
    full.append((cid, allvs))
if full:
    firsts = [vs[-1]["views_approx"] for _, vs in full]
    best4 = [max(v["views_approx"] for v in vs[-4:]) for _, vs in full]
    md.append(f"{len(full)} accounts created 120 days ago or less whose whole video list I read (4+ videos). These accounts were looked up BECAUSE one of their videos "
              "appeared in a search, most of them because it had 50,000+ views, so they are far more successful than a random new channel. "
              "Use this only to compare video one with the videos after it.\n")
    md.append("| | Accounts | Share |")
    md.append("|---|---|---|")
    for name, k in [("First video has 100,000+ views", sum(x >= HIT for x in firsts)), ("First video has 10,000+ views", sum(x >= 10000 for x in firsts)),
                    ("First video has under 1,000 views", sum(x < 1000 for x in firsts)),
                    ("One of the first four has 100,000+", sum(x >= HIT for x in best4)), ("One of the first four has 10,000+", sum(x >= 10000 for x in best4))]:
        md.append(f"| {name} | {k} | {k / len(full):.0%} |")
    md.append(f"\nMedian views of the first video: {st.median(firsts):,.0f}.")


# ---- 11. the cluster picked for video 1
CLUSTER = "1960s and Vietnam-era service life"
BR = [("Marines", r"marines?\b|parris island|\bcorps\b|drill instructor"), ("Navy", r"navy|sailors?\b|destroyer|carrier|subic|westpac|tin can"),
      ("Air Force", r"air force|airm[ae]n|lackland|\bsac\b|air base|flight line"), ("Army and Vietnam in general", r".")]


def branch(t):
    for n_, rx in BR:
        if re.search(rx, t, re.I):
            return n_


cl_acc = {}
for cid, vs in lists.items():
    c = chan.get(cid) or {}
    if c.get("acct") is None or c["acct"] > 120 or len(vs) < 3:
        continue
    m = [v for v in vs if fmt_of(v["title"]) == CLUSTER]
    if len(m) * 2 >= len(vs):
        cl_acc[cid] = m
md.append("\n## 11. The cluster picked for video 1: what military service was like in the 1960s\n")
if cl_acc:
    allm = [v for m in cl_acc.values() for v in m]
    a10 = sum(any(v["views_approx"] >= 10000 for v in m) for m in cl_acc.values())
    a100 = sum(any(v["views_approx"] >= HIT for v in m) for m in cl_acc.values())
    md.append(f"{len(cl_acc)} accounts created 120 days ago or less where at least half of the listed videos are in this cluster "
              f"(boot camp, first days, Vietnam tours, coming home, by branch). {a10} of them ({a10 / len(cl_acc):.0%}) have a 10,000+ video and "
              f"{a100} ({a100 / len(cl_acc):.0%}) a 100,000+ video. Together they list {len(allm)} cluster videos: median {st.median(v['views_approx'] for v in allm):,.0f} views, "
              f"{sum(v['views_approx'] >= 10000 for v in allm)} ({sum(v['views_approx'] >= 10000 for v in allm) / len(allm):.0%}) with 10,000+, "
              f"{sum(v['views_approx'] >= HIT for v in allm)} ({sum(v['views_approx'] >= HIT for v in allm) / len(allm):.0%}) with 100,000+. "
              "These are whole video lists, so the weak videos of each account are included; the accounts themselves were found through search.\n")
    md.append("| Channel | Account age (days) | Subscribers | Cluster videos listed | 10,000+ | 100,000+ | Median views | Median length (min) | Biggest |")
    md.append("|---|---|---|---|---|---|---|---|---|")
    for cid, m in sorted(cl_acc.items(), key=lambda t: -st.median(v["views_approx"] for v in t[1])):
        c = chan[cid]
        b = max(m, key=lambda v: v["views_approx"])
        md.append(f"| [{c['name']}](https://www.youtube.com/channel/{cid}) | {c['acct']:.0f} | {c['subs'] or 0:,.0f} | {len(m)} | {sum(v['views_approx'] >= 10000 for v in m)} | "
                  f"{sum(v['views_approx'] >= HIT for v in m)} | {st.median(v['views_approx'] for v in m):,.0f} | {st.median(v['length_s'] for v in m) / 60:.0f} | "
                  f"{b['title'].replace('|', '/')} ({b['views_approx']:,.0f}) |")
    md.append("\nThe same videos by when they were uploaded:\n")
    md.append("| Uploaded | Videos | Median views | 10,000+ | 100,000+ |")
    md.append("|---|---|---|---|---|")
    for lo, hi, name in [(-1, 7, "In the last 7 days"), (7, 14, "8 to 14 days ago"), (14, 21, "15 to 21 days ago"), (21, 31, "22 to 31 days ago"), (31, 999, "Over a month ago")]:
        g = [v for v in allm if v.get("age_days") is not None and lo < v["age_days"] <= hi]
        if g:
            md.append(f"| {name} | {len(g)} | {st.median(v['views_approx'] for v in g):,.0f} | {sum(v['views_approx'] >= 10000 for v in g)} ({sum(v['views_approx'] >= 10000 for v in g) / len(g):.0%}) | "
                      f"{sum(v['views_approx'] >= HIT for v in g)} ({sum(v['views_approx'] >= HIT for v in g) / len(g):.0%}) |")
    # every cluster video found anywhere, by branch
    evid = {}
    for r in anyp[CLUSTER].values():
        evid[r["video_id"]] = (r["title"], r["views"], r["channel_id"])
    for cid, vs in lists.items():
        for v in vs:
            if fmt_of(v["title"]) == CLUSTER and (v.get("age_days") is None or v["age_days"] <= 45):
                evid.setdefault(v["video_id"], (v["title"], v["views_approx"], cid))
    md.append(f"\nEvery cluster video found in the last 45 days, on search pages or on the lists of the channels read ({len(evid)} videos), by the branch named in the title:\n")
    md.append("| Branch | Videos | Different channels | Median views | 10,000+ | 100,000+ |")
    md.append("|---|---|---|---|---|---|")
    bb = defaultdict(list)
    for t, v_, c_ in evid.values():
        bb[branch(t)].append((v_, c_))
    for n_, _ in BR:
        g = bb.get(n_) or []
        if g:
            md.append(f"| {n_} | {len(g)} | {len({c_ for _, c_ in g})} | {st.median(v_ for v_, _ in g):,.0f} | {sum(v_ >= 10000 for v_, _ in g)} ({sum(v_ >= 10000 for v_, _ in g) / len(g):.0%}) | "
                      f"{sum(v_ >= HIT for v_, _ in g)} ({sum(v_ >= HIT for v_, _ in g) / len(g):.0%}) |")
    MB = r"(marine|parris island).{0,60}(boot camp|recruit|drill instructor|squad bay)|(boot camp|recruit|drill instructor).{0,60}(marine|parris island)|what parris island"
    g = sorted([(v_, t, c_) for t, v_, c_ in evid.values() if re.search(MB, t, re.I)], reverse=True)
    if g:
        md.append(f"\nMarine boot camp in the 1950s to 1970s, the subject of the pick: {len(g)} videos from {len({c_ for _, _, c_ in g})} channels in the last 45 days, "
                  f"median {st.median(v_ for v_, _, _ in g):,.0f} views, {sum(v_ >= 10000 for v_, _, _ in g)} ({sum(v_ >= 10000 for v_, _, _ in g) / len(g):.0%}) with 10,000+, "
                  f"{sum(v_ >= HIT for v_, _, _ in g)} ({sum(v_ >= HIT for v_, _, _ in g) / len(g):.0%}) with 100,000+.\n")
        for v_, t, c_ in g:
            md.append(f"- {v_:,} — {t.replace('|', '/')} ({(chan.get(c_) or {}).get('name') or 'channel not read'})")
    CMP = r"\bvs\.?\b|who had it worse|best \(?and worst|how hard was each|ranked"
    g = sorted([(v_, t, c_) for t, v_, c_ in evid.values() if re.search(CMP, t, re.I)], reverse=True)
    if g:
        md.append(f"\nComparison titles inside the cluster (\"X vs. Y\", \"who had it worse\", \"best and worst\", \"how hard was each\"): {len(g)} videos, "
                  f"median {st.median(v_ for v_, _, _ in g):,.0f}, {sum(v_ >= 10000 for v_, _, _ in g)} ({sum(v_ >= 10000 for v_, _, _ in g) / len(g):.0%}) with 10,000+, "
                  f"{sum(v_ >= HIT for v_, _, _ in g)} ({sum(v_ >= HIT for v_, _, _ in g) / len(g):.0%}) with 100,000+.\n")
        for v_, t, c_ in g:
            md.append(f"- {v_:,} — {t.replace('|', '/')} ({(chan.get(c_) or {}).get('name') or 'channel not read'})")

# ---- 12. every subject checked for video 1
pfc = os.path.join(D, "video1_final_checks.jsonl")
if os.path.exists(pfc):
    GN = {"inside_subject": "Life inside a machine", "soldier_subject": "WWII soldier daily life", "pick_check": "Captured rations, Japan and America",
          "veteran_subject": "1960s service life", "army_posts": "Army basic training by post", "cluster_subject": "1960s service life", None: "Machine explainers",
          "vietnam_life": "Vietnam soldier life", "soldier_life": "WWII soldier daily life"}
    md.append("\n## 12. Subjects checked one by one before choosing\n")
    md.append("One search page per line. Videos are English and 5+ minutes. \"Sorted by views\" pages show the biggest videos first, so a short list there means few videos exist.\n")
    md.append("| Area | Search | Order | Videos shown | Uploaded in the last 45 days | Best video | Under 1,000 views |")
    md.append("|---|---|---|---|---|---|---|")
    for l in open(pfc, encoding="utf-8"):
        pg = json.loads(l)
        rs = [r for r in pg["results"] if r["views"] is not None and english(r["title"]) and (r["length_s"] or 0) >= 300]
        b = max(rs, key=lambda r: r["views"]) if rs else None
        md.append(f"| {GN.get(pg.get('group'), pg.get('group'))} | {pg['query']} | {pg['sp'].replace('_', ' ')} | {len(rs)} | {sum((r['age_days'] or 999) <= 45 for r in rs)} | "
                  + (f"{b['views']:,} — {b['title'].replace('|', '/')[:90]} ({b['channel_name'][:30]})" if b else "none") + f" | {sum(r['views'] < 1000 for r in rs)} |")

open(os.path.join(BASE, "out", "video1_tables.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print(len(V), "videos;", len(hits), "hits;", Counter(v["kind"] for v in hits))
