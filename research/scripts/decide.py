#!/usr/bin/env python3
"""Decision tables: which kind of channel should a new account start?

Reads data/channels.csv and data/channel_videos.csv (all collection rounds) and writes
out/decision_tables.md. The unit is the NEW ACCOUNT: a channel whose account was created
at most 120 days before it was read. Each one is put in a content family from its own
titles (not from the keyword that found it) and in a length band from its median video.

Watch hours are not public. They are ESTIMATED as views x video length x an assumed share
of the video watched (30%, with 20% and 40% shown as a range).
"""
import csv, os, re, statistics as st
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW_DAYS = 120
RET = 0.30

FAMILIES = {  # first match in this order wins when shares tie; a channel needs 30% of its titles
    "Sleep / fall-asleep history": r"sleep|asleep|boring history|to relax|bedtime",
    "Railroads": r"\brail|locomotive|\btrains?\b|steam engine|amtrak",
    "Military history": r"ww2|wwii|ww1|world war|battle|\barmy|soldier|wehrmacht|luftwaffe|\bwars?\b|troops|\bnavy|d-day|napoleon",
    "Physics explainers": r"physic|quantum|einstein|relativity|\batoms?\b|electron|photon|speed of light|gravity|entropy|space-?time|planck|proton|black holes?",
    "Earth history / prehistoric": r"million years|billion years|prehistoric|dinosaur|ice age|cretaceous|jurassic|extinct|megalodon|mammoth|cambrian|pangea|ancient earth",
    "Company / brand stories": r"rise and fall|what happened to|bankrupt|\bcompan|\bbrands?\b|went wrong|collapse of|\bceo\b|coca.cola|mcdonald|nike|netflix|sears|walmart|billion",
    "Nostalgia / vanished America": r"19[4-9]0s|vanish|disappear|remember|we (still )?miss|never see again|defunct|nostalg|boomer|\bmalls?\b|forgotten (american |scottish |british )?(brand|compan|store|restaurant|shop|food|toy|car)",
    "Everyday life in the past": r"what (life|winter|it|your life) was (really |actually )?like|how (people|families|they|ordinary|the poor|medieval|peasants) .*(lived|survived|stayed|kept)|if you were|born in \d|used to|before (electric|refriger|plumb|food stamps)|life in the|peasant",
    "Ancient / medieval history": r"\broman?\b|\brome\b|medieval|viking|ancient|egypt|pharaoh|crusade|greek|sparta|byzant|mongol|persian|middle ages",
    "Great Lakes": r"great lakes?|freighter|fitzgerald|mackinac|lake (superior|michigan|huron|erie|ontario)",
    "Geography explainers": r"geograph|nobody lives|\bborders?\b|\bcountr(y|ies)\b|\bisland|\bmap\b|population",
    "Aviation": r"airline|airport|aircraft|airliner|\bjets?\b|boeing|airbus|\bflights?\b|\bplanes?\b|pilot",
    "Roads and highways": r"highway|interstate|\broads?\b|route \d+|freeway|turnpike|motorway",
    "Industry and farming tours": r"\binside\b|harvest|factory|industry|\bfarm|quarr|\bmines?\b",
    "US states and regions": r"\b(alabama|alaska|arizona|arkansas|california|colorado|connecticut|delaware|florida|georgia|"
                             r"hawaii|idaho|illinois|indiana|iowa|kansas|kentucky|louisiana|maine|maryland|massachusetts|"
                             r"michigan|minnesota|mississippi|missouri|montana|nebraska|nevada|new hampshire|new jersey|"
                             r"new mexico|new york|north carolina|north dakota|ohio|oklahoma|oregon|pennsylvania|"
                             r"rhode island|south carolina|south dakota|tennessee|texas|utah|vermont|virginia|washington|"
                             r"wisconsin|wyoming|new england|midwest|appalachia)\b",
    "True crime and mafia (excluded by the brief)": r"true crime|murder|killer|mafia|cold case|\bcrimes?\b|mobster",
}

FORMATS = {  # a channel has a title format when 40% or more of its titles match
    'Whole story in N minutes ("The ENTIRE history of ...")': r"\bentire(ty)?\b|in \d+ minutes|complete history",
    '"Every ... explained"': r"^every\b|\bevery\b.*explained",
    "Numbered list (title opens with a number)": r"^\d+ ",
    'Opens with "Why"': r"^why\b",
    'Opens with "What happened to"': r"^what happened",
    'Opens with "How"': r"^how\b",
}


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


channels = list(csv.DictReader(open(os.path.join(BASE, "data", "channels.csv"), encoding="utf-8")))
vids = defaultdict(list)
for r in csv.DictReader(open(os.path.join(BASE, "data", "channel_videos.csv"), encoding="utf-8")):
    vids[r["channel_link"]].append(r)

for c in channels:
    v = vids.get(c["link"], [])
    c["v"] = v
    c["views"] = sum(f(x["views"]) or 0 for x in v)
    c["subs"] = f(c["subscribers_rounded"])
    c["acct_age"] = f(c["channel_created_age_days"])
    c["len"] = f(c["median_length_min"])
    # estimated watch hours: every listed video's views x its length x assumed share watched
    c["view_minutes"] = sum((f(x["views"]) or 0) * (f(x["length_seconds"]) or 0) / 60 for x in v)
    c["hours"] = c["view_minutes"] * RET / 60
    c["sane1k"] = bool(c["subs"] and c["subs"] >= 1000 and c["views"] >= 20 * c["subs"])
    c["target"] = c["sane1k"] and c["hours"] >= 4000
    c["family"] = None
    if v:
        shares = {k: sum(bool(re.search(rx, x["title"], re.I)) for x in v) / len(v) for k, rx in FAMILIES.items()}
        best = max(shares, key=shares.get)
        if shares[best] >= 0.30:
            c["family"] = best
    c["format"] = None
    if v:
        fs = {k: sum(bool(re.search(rx, x["title"].strip(), re.I)) for x in v) / len(v) for k, rx in FORMATS.items()}
        bf = max(fs, key=fs.get)
        if fs[bf] >= 0.40:
            c["format"] = bf
    c["max"] = max((f(x["views"]) or 0 for x in v), default=0)
    c["n_videos"] = len(v)

new = [c for c in channels if c["acct_age"] is not None and c["acct_age"] <= NEW_DAYS and c["len"] and c["v"]]


def wilson(k, n, z=1.96):
    if not n:
        return (0, 0)
    p = k / n
    d = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (max(0, mid - half), min(1, mid + half))


def share(k, n):
    return f"{k} ({k / n:.0%})" if n else "0"


HEAD = ("| Group | New accounts | Reached 1,000 subscribers | 95% interval | Est. 4,000 hours too | 100k+ total views | "
        "Under 1,000 total views | Median total views | Median video length (min) | Median subs per 100 views (n) |\n"
        "|---|---|---|---|---|---|---|---|---|---|")


def row(name, g):
    n = len(g)
    if not n:
        return None
    k = sum(c["sane1k"] for c in g)
    lo, hi = wilson(k, n)
    conv = [100 * c["subs"] / c["views"] for c in g if c["subs"] and c["views"] >= 50000]
    cv = f"{st.median(conv):.2f} ({len(conv)})" if conv else "–"
    return (f"| {name} | {n} | {share(k, n)} | {lo:.0%}–{hi:.0%} | {share(sum(c['target'] for c in g), n)} | "
            f"{share(sum(c['views'] >= 100000 for c in g), n)} | {share(sum(c['views'] < 1000 for c in g), n)} | "
            f"{st.median([c['views'] for c in g]):,.0f} | {st.median([c['len'] for c in g]):.0f} | {cv} |")


md = ["# Decision tables (all three collection rounds)\n",
      f"- Channels with usable data: {len(channels)}; by round: "
      + ", ".join(f"round {r}: {sum(c['sample_round'] == str(r) for c in channels)}" for r in (1, 2, 3)),
      f"- New accounts (created {NEW_DAYS} days or less before they were read): {len(new)}",
      f"- New accounts that reached 1,000 subscribers their visible views can account for: {sum(c['sane1k'] for c in new)}",
      f"- Watch hours are an estimate: views x length x {RET:.0%} watched. At 20% or 40% the count of channels past "
      f"4,000 hours would be {sum(c['sane1k'] and c['view_minutes'] * 0.2 / 60 >= 4000 for c in new)} or "
      f"{sum(c['sane1k'] and c['view_minutes'] * 0.4 / 60 >= 4000 for c in new)} instead of {sum(c['target'] for c in new)}.\n"]

md += ["## 1. Video length\n", HEAD]
for lo, hi, label in ((0, 10, "Under 10 minutes"), (10, 15, "10 to 15"), (15, 20, "15 to 20"), (20, 30, "20 to 30"),
                      (30, 60, "30 to 60"), (60, 9999, "Over 60")):
    md.append(row(label, [c for c in new if lo <= c["len"] < hi]))
md.append(row("**All new accounts**", new))

md += ["\n## 2. Content family (from the channel's own titles)\n", HEAD]
fam = defaultdict(list)
for c in new:
    fam[c["family"] or "(no family: mixed or other topics)"].append(c)
order = sorted(fam, key=lambda k: -sum(c["sane1k"] for c in fam[k]) / len(fam[k]))
for k in order:
    md.append(row(k, fam[k]))

md += ["\n## 3. Family by length (under 20 minutes against 20 minutes or more)\n", HEAD]
for k in order:
    if k.startswith("("):
        continue
    for label, sel in (("under 20 min", lambda c: c["len"] < 20), ("20 min or more", lambda c: c["len"] >= 20)):
        r = row(f"{k}, {label}", [c for c in fam[k] if sel(c)])
        if r:
            md.append(r)

md += ["\n## 3b. Title format (40% or more of the channel's titles)\n", HEAD]
fmt = defaultdict(list)
for c in new:
    fmt[c["format"] or "(no single format)"].append(c)
for k in sorted(fmt, key=lambda k: -sum(c["sane1k"] for c in fmt[k]) / len(fmt[k])):
    md.append(row(k, fmt[k]))

md += ["\n## 4. How many videos the account has published\n", HEAD]
for lo, hi, label in ((1, 5, "1 to 4 videos"), (5, 10, "5 to 9"), (10, 20, "10 to 19"), (20, 31, "20 to 30 (the most the page lists)")):
    md.append(row(label, [c for c in new if lo <= c["n_videos"] < hi]))

md += ["\n## 4b. Publishing pace (videos listed per week of account age; accounts with more than 30 videos are a lower bound)\n", HEAD]
for c in new:
    c["pace"] = c["n_videos"] / max(c["acct_age"], 7) * 7
for lo, hi, label in ((0, 1, "Under 1 a week"), (1, 2, "1 to 2 a week"), (2, 3.5, "2 to 3.5 a week (every 2 to 3 days)"),
                      (3.5, 7, "3.5 to 7 a week"), (7, 999, "Daily or more")):
    md.append(row(label, [c for c in new if lo <= c["pace"] < hi]))

md += ["\n## 4c. The first 45 days only (accounts 15 to 45 days old)\n", HEAD]
young = [c for c in new if 15 <= c["acct_age"] <= 45]
md.append(row("**All accounts 15 to 45 days old**", young))
for lo, hi, label in ((0, 15, "Median video under 15 min"), (15, 30, "15 to 30 min"), (30, 9999, "30 min or more")):
    md.append(row(label, [c for c in young if lo <= c["len"] < hi]))
for lo, hi, label in ((0, 2, "Under 2 videos a week"), (2, 3.5, "2 to 3.5 a week"), (3.5, 999, "3.5 a week or more")):
    md.append(row(label, [c for c in young if lo <= c["pace"] < hi]))
for k in order:
    g = [c for c in young if (c["family"] or "(no family: mixed or other topics)") == k]
    if len(g) >= 5:
        md.append(row("Family: " + k, g))

md += ["\n## 5. How fast: account age of the new accounts that reached 1,000 subscribers\n",
       "| Account age (days) | New accounts that old | With 1,000+ subscribers | With 1,000+ and est. 4,000 hours |", "|---|---|---|---|"]
for lo, hi in ((0, 14), (15, 21), (22, 30), (31, 45), (46, 60), (61, 90), (91, 120)):
    g = [c for c in new if lo <= c["acct_age"] <= hi]
    md.append(f"| {lo} to {hi} | {len(g)} | {share(sum(c['sane1k'] for c in g), len(g))} | {share(sum(c['target'] for c in g), len(g))} |")

md += ["\n## 6. Every new account that reached 1,000 subscribers, by family\n"]
for k in order:
    win = sorted([c for c in fam[k] if c["sane1k"]], key=lambda c: c["acct_age"])
    if not win:
        continue
    md.append(f"\n**{k}** ({len(win)} of {len(fam[k])})\n")
    md.append("| Channel | Account age (days) | Videos | Median length (min) | Subscribers | Visible views | Est. watch hours | Best video |")
    md.append("|---|---|---|---|---|---|---|---|")
    for c in win:
        b = max(c["v"], key=lambda x: f(x["views"]) or 0)
        md.append(f"| [{c['channel_name'].strip()}]({c['link']}) | {c['acct_age']:.0f} | {c['n_videos']} | {c['len']:.0f} | "
                  f"{c['subs']:,.0f} | {c['views']:,.0f} | {c['hours']:,.0f} | [{b['title'].replace('|', '/')[:90]}]({b['video_link']}) — "
                  f"{f(b['views']):,.0f} |")

open(os.path.join(BASE, "out", "decision_tables.md"), "w", encoding="utf-8").write("\n".join(x for x in md if x is not None) + "\n")
print(len(md), "lines written to out/decision_tables.md")


# ------------------------------------------------------------------ inside military history
MIL = FAMILIES["Military history"]
WHOLE = r"\bentire(ty)?\b|in \d+ minutes|complete history"
out = ["\n## 7. Inside military history: new accounts with 30% or more war titles\n"]
mil_new = [c for c in new if sum(bool(re.search(MIL, x["title"], re.I)) for x in c["v"]) / len(c["v"]) >= 0.30]
for c in mil_new:
    c["whole"] = sum(bool(re.search(WHOLE, x["title"], re.I)) for x in c["v"]) / len(c["v"]) >= 0.40
out.append(f"{len(mil_new)} new accounts; {sum(c['sane1k'] for c in mil_new)} reached 1,000 subscribers. "
           f"({len(mil_new) - len(fam['Military history'])} of them sit in another family in table 2 because another topic is stronger.)\n")
out.append("| Group | New accounts | Reached 1,000 subscribers | Under 1,000 total views | Median total views |")
out.append("|---|---|---|---|---|")


def mrow(name, g):
    if g:
        out.append(f"| {name} | {len(g)} | {share(sum(c['sane1k'] for c in g), len(g))} | "
                   f"{share(sum(c['views'] < 1000 for c in g), len(g))} | {st.median([c['views'] for c in g]):,.0f} |")


mrow('Titles follow "The ENTIRE history of ... in N minutes"', [c for c in mil_new if c["whole"]])
mrow("Any other title format", [c for c in mil_new if not c["whole"]])
mrow("Median video under 15 minutes", [c for c in mil_new if c["len"] < 15])
mrow("15 to 25 minutes", [c for c in mil_new if 15 <= c["len"] < 25])
mrow("25 to 60 minutes", [c for c in mil_new if 25 <= c["len"] < 60])
mrow("Over 60 minutes", [c for c in mil_new if c["len"] >= 60])
mrow("1 to 9 videos published", [c for c in mil_new if c["n_videos"] < 10])
mrow("10 or more videos published", [c for c in mil_new if c["n_videos"] >= 10])
mrow("10 or more videos and not the ENTIRE-history format", [c for c in mil_new if c["n_videos"] >= 10 and not c["whole"]])
w = [c for c in mil_new if c["sane1k"]]
out.append(f"\nThe {len(w)} that reached 1,000 subscribers: median account age {st.median([c['acct_age'] for c in w]):.0f} days, "
           f"median {st.median([c['n_videos'] for c in w]):.0f} videos, median video length {st.median([c['len'] for c in w]):.0f} minutes, "
           f"median {st.median([c['pace'] for c in w]):.1f} videos a week, median views per video "
           f"{st.median([f(c['median_views_long_videos']) or 0 for c in w]):,.0f}.")

# title features on small military channels (any age), breakout = 3x the channel's own median
T = []
nch = 0
for c in channels:
    v = [x for x in c["v"] if (f(x["length_seconds"]) or 0) >= 480]
    if len(v) < 5 or c["subs"] is None or c["subs"] >= 20000:
        continue
    if sum(bool(re.search(MIL, x["title"], re.I)) for x in c["v"]) / len(c["v"]) < 0.30:
        continue
    m = st.median([f(x["views"]) or 0 for x in v])
    if m <= 0:
        continue
    nch += 1
    for x in v:
        if (f(x["upload_age_days"]) or 0) < 3:
            continue
        T.append({"t": x["title"].strip(), "b": (f(x["views"]) or 0) / m >= 3, "views": f(x["views"]) or 0, "ratio": (f(x["views"]) or 0) / m,
                  "ch": c["channel_name"].strip(), "chlink": c["link"], "link": x["video_link"], "min": (f(x["length_seconds"]) or 0) / 60})
base = sum(t["b"] for t in T) / len(T)
out.append(f"\n## 8. Military titles: {len(T)} titles from {nch} channels under 20,000 subscribers; baseline breakout rate {base:.1%}\n")
out.append("| Title feature | Titles | Breakouts | Breakout rate | vs baseline | 95% interval |")
out.append("|---|---|---|---|---|---|")
FEATS = [
    ("Names Hitler", r"hitler"),
    ('"ENTIRE" or "in N minutes"', r"\bentire(ty)?\b|in \d+ minutes"),
    ("US Civil War or Revolution", r"civil war|confedera|gettysburg|revolution|1776|178\d"),
    ("Names a commander or leader", r"hitler|napoleon|rommel|patton|eisenhower|churchill|stalin|macarthur|montgomery|sherman|grant\b|lee\b|rundstedt|guderian|manstein|yamamoto|nimitz|zhukov|caesar|hannibal"),
    ('Has "explained"', r"explained"),
    ("Second World War", r"ww2|wwii|world war (2|ii|two)|hitler|nazi|d-day|wehrmacht|luftwaffe|194\d|stalingrad|normandy|pearl harbor|midway|pacific"),
    ("Has a year", r"\b1[0-9]\d\d\b"),
    ('Opens with "What"', r"^what\b"),
    ("Ancient, medieval or Napoleonic", r"roman|rome|medieval|viking|sparta|crusade|mongol|napoleon|hannibal"),
    ('Has "Battle of"', r"battle of"),
    ('Opens with "How"', r"^how\b"),
    ("Vietnam, Korea or Cold War", r"vietnam|korea|cold war|afghanistan"),
    ("Has a vertical-bar separator", r"\|"),
    ('Has "Documentary"', r"documentary"),
    ('Opens with "Why"', r"^why\b"),
    ("Two sentences", r"[.!?] +\S"),
    ("Has a question mark", r"\?"),
]
frows = []
for name, rx in FEATS:
    g = [t for t in T if re.search(rx, t["t"], re.I)]
    b = sum(t["b"] for t in g)
    lo, hi = wilson(b, len(g))
    frows.append((b / len(g), f"| {name} | {len(g)} | {b} | {b / len(g):.1%} | {b / len(g) / base:.2f}x | {lo:.0%}–{hi:.0%} |"))
for name, sel in (("Under 50 characters", lambda t: len(t) < 50), ("50 to 90 characters", lambda t: 50 <= len(t) <= 90),
                  ("Over 90 characters", lambda t: len(t) > 90)):
    g = [t for t in T if sel(t["t"])]
    b = sum(t["b"] for t in g)
    lo, hi = wilson(b, len(g))
    frows.append((b / len(g), f"| {name} | {len(g)} | {b} | {b / len(g):.1%} | {b / len(g) / base:.2f}x | {lo:.0%}–{hi:.0%} |"))
out += [r for _, r in sorted(frows, key=lambda x: -x[0])]
out.append("\n**By video length (the same titles):**\n")
out.append("| Length | Videos | Median views | Share with 50,000+ views | Breakout rate |")
out.append("|---|---|---|---|---|")
for lo, hi, label in ((8, 15, "8 to 15 minutes"), (15, 25, "15 to 25"), (25, 45, "25 to 45"), (45, 9999, "Over 45")):
    g = [t for t in T if lo <= t["min"] < hi]
    out.append(f"| {label} | {len(g)} | {st.median([t['views'] for t in g]):,.0f} | "
               f"{sum(t['views'] >= 50000 for t in g) / len(g):.1%} | {sum(t['b'] for t in g) / len(g):.1%} |")

out.append("\n## 9. Biggest breakouts on small military channels (at most three per channel)\n")
seen = defaultdict(int)
n = 0
for t in sorted(T, key=lambda t: -t["views"]):
    if not t["b"] or seen[t["ch"]] >= 3 or not re.search(MIL + r"|hitler|german|1944|1945|general|invasion", t["t"], re.I):
        continue
    seen[t["ch"]] += 1
    n += 1
    out.append(f"- [{t['t'].replace('|', '/')}]({t['link']}) — {t['views']:,.0f} views, {t['min']:.0f} min, "
               f"{t['ratio']:.0f}x median, [{t['ch']}]({t['chlink']})")
    if n >= 24:
        break
with open(os.path.join(BASE, "out", "decision_tables.md"), "a", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
print(len(out), "more lines (military sections)")


# ------------------------------------------------------------------ the first four videos
def first_hit(c, th):
    """Position (1 = first upload) of the first video that now has th views or more."""
    idx = list(enumerate(c["v"]))
    idx.sort(key=lambda t: (-(f(t[1]["upload_age_days"]) or 0), -t[0]))  # oldest first
    for i, (_, x) in enumerate(idx, 1):
        if (f(x["views"]) or 0) >= th:
            return i
    return None


e4 = [c for c in new if c["all_long_videos_listed"] == "True" and c["n_videos"] >= 4]
groups4 = [("All new accounts", e4),
           ("Military (30% or more war titles)", [c for c in e4 if c in mil_new]),
           ("Military, median video 15 minutes or more", [c for c in e4 if c in mil_new and c["len"] >= 15]),
           ("Military, median video 15 to 25 minutes", [c for c in e4 if c in mil_new and 15 <= c["len"] < 25])]
o4 = ["\n## 10. The first four videos: how often one of them has a hit\n",
      f"New accounts with every video listed and at least 4 videos ({len(e4)} accounts). Views are today's views, "
      "so a first video that only took off after a later one did still counts.\n",
      "| Group | Accounts | 10,000+ video in the first 4 | 95% interval | 50,000+ video in the first 4 | 95% interval | 10,000+ on the very first video |",
      "|---|---|---|---|---|---|---|"]
for name, g in groups4:
    k10 = sum(1 for c in g if (first_hit(c, 10000) or 99) <= 4)
    k50 = sum(1 for c in g if (first_hit(c, 50000) or 99) <= 4)
    k1 = sum(1 for c in g if first_hit(c, 10000) == 1)
    a, b = wilson(k10, len(g)); a2, b2 = wilson(k50, len(g))
    o4.append(f"| {name} | {len(g)} | {share(k10, len(g))} | {a:.0%}–{b:.0%} | {share(k50, len(g))} | {a2:.0%}–{b2:.0%} | {share(k1, len(g))} |")
o4 += ["\n**What the first four videos say about the rest:**\n",
       "| Group | 10,000+ video in the first 4? | Accounts | Reached 1,000 subscribers |", "|---|---|---|---|"]
for name, g in groups4[:2]:
    yes = [c for c in g if (first_hit(c, 10000) or 99) <= 4]
    no = [c for c in g if c not in yes]
    o4.append(f"| {name} | Yes | {len(yes)} | {share(sum(c['sane1k'] for c in yes), len(yes))} |")
    o4.append(f"| {name} | No | {len(no)} | {share(sum(c['sane1k'] for c in no), len(no))} |")
with open(os.path.join(BASE, "out", "decision_tables.md"), "a", encoding="utf-8") as fh:
    fh.write("\n".join(o4) + "\n")
print(len(o4), "more lines (first four videos)")
