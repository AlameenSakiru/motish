#!/usr/bin/env python3
"""Turn the raw collection into CSVs and the tables for Steps 2-7.

Usage: analyze.py [comma-separated promising niches for Steps 6-7]
Writes data/channels.csv, data/channel_videos.csv, data/titles.csv and out/*.md
"""
import csv, json, math, os, re, statistics as st, sys
from collections import defaultdict, Counter
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
OUT = os.path.join(BASE, "out")
os.makedirs(OUT, exist_ok=True)
LONG = 480          # "longer than 8 minutes"
SIX_MONTHS = 190    # days; "6 months ago" buckets start at 182.6
THREE_MONTHS = 92   # applied to the UPPER bound of the first upload's age
SMALL = 20000


def parse_dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def wilson(k, n, z=1.96):
    if n == 0:
        return (0, 0)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


def pct(k, n):
    return f"{100 * k / n:.0f}%" if n else "n/a"


def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None


UNIT = {"second": 1 / 86400, "minute": 1 / 1440, "hour": 1 / 24, "day": 1, "week": 7,
        "month": 30.44, "year": 365.25}


def age_upper(text, lower):
    """Page ages are rounded down ('1 month ago' = 30 to 60 days); return the upper bound."""
    m = re.search(r"(\d+)\s*(second|minute|hour|day|week|month|year)", (text or "").lower())
    if not m:
        return lower
    return round((int(m.group(1)) + 1) * UNIT[m.group(2)], 2)


def template_share(titles):
    """Share of a channel's titles that open with its most common first two words (digits masked)."""
    keys = [" ".join(re.sub(r"\d+", "#", t.lower()).split()[:2]) for t in titles if t]
    return max(Counter(keys).values()) / len(keys) if keys else 0


def fmt(n):
    return "" if n is None else f"{n:,.0f}"


# ------------------------------------------------------------------ load
channels = []
for line in open(os.path.join(DATA, "channels_raw.jsonl"), encoding="utf-8"):
    c = json.loads(line)
    if c.get("error") or "videos" not in c:
        continue
    fetched = parse_dt(c["fetched"])
    rss = c.get("rss") or {}
    exact = {e["video_id"]: e for e in rss.get("entries", [])}
    vids = []
    for v in c["videos"]:
        e = exact.get(v["video_id"])
        views, src, age, pub = v["views_approx"], "page (rounded)", v["age_days"], None
        hi = age_upper(v.get("age_text"), age)
        if e and e.get("views") is not None:
            views, src = e["views"], "feed (exact)"
        if e and e.get("published"):
            pub = e["published"]
            age = round((fetched - parse_dt(pub)).total_seconds() / 86400, 2)
            hi = age
        if views is None or age is None:
            continue  # upcoming premiere / members-only
        vids.append({"video_id": v["video_id"], "title": v["title"] or "", "views": views,
                     "views_source": src, "age_days": age, "age_hi": hi, "published": pub,
                     "length_s": v["length_s"]})
    c["v"] = vids
    c["long"] = [v for v in vids if (v["length_s"] or 0) > LONG]
    created = rss.get("channel_created")
    c["created"] = created[:10] if created else None
    c["created_age"] = round((fetched - parse_dt(created)).total_seconds() / 86400) if created else None
    c["all_listed"] = not c.get("has_more_videos")
    c["oldest_listed_age"] = max((v["age_days"] for v in vids), default=None)
    c["first_upload_age"] = c["oldest_listed_age"] if c["all_listed"] else None
    c["first_upload_hi"] = max((v["age_hi"] for v in vids), default=None) if c["all_listed"] else None
    c["per_week"] = (len(vids) / max(c["first_upload_hi"], 7) * 7) if c["first_upload_hi"] else None
    c["template"] = template_share([v["title"] for v in vids])
    c["restarted"] = bool(c["created_age"] and c["first_upload_hi"] and c["created_age"] - c["first_upload_hi"] > 365)
    c["link"] = f"https://www.youtube.com/channel/{c['channel_id']}"
    c["median_views"] = med([v["views"] for v in c["long"]])
    c["max_views"] = max((v["views"] for v in vids), default=None)
    c["visible_views"] = sum(v["views"] for v in vids)
    c["median_len_min"] = (med([v["length_s"] for v in c["long"]]) or 0) / 60
    c["has_shorts"] = "Shorts" in (c.get("tabs") or [])
    channels.append(c)

print(f"channels with usable data: {len(channels)}")

# ------------------------------------------------------------------ CSVs (Step 2)
with open(os.path.join(DATA, "channels.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["channel_name", "link", "handle", "niche_found_in", "found_keyword", "found_filter",
                "subscribers_rounded", "total_videos_incl_shorts", "videos_listed", "all_long_videos_listed",
                "channel_created_date", "channel_created_age_days", "oldest_listed_video_age_days",
                "first_upload_age_days_if_all_listed", "has_shorts_tab", "median_views_long_videos",
                "max_views_listed", "sum_views_listed", "median_length_min", "long_videos_last_6mo",
                "max_views_last_6mo", "other_niches_seen_in"])
    for c in channels:
        recent = [v for v in c["long"] if v["age_days"] <= SIX_MONTHS]
        allrecent = [v for v in c["v"] if v["age_days"] <= SIX_MONTHS]
        others = sorted({n for n, _ in c["seen_in"]} - {c["niche"]})
        w.writerow([c.get("title") or c["channel_name"], c["link"], c.get("handle"), c["niche"],
                    c["found_keyword"], c["found_filter"], c.get("subscribers"), c.get("video_count"),
                    len(c["v"]), c["all_listed"], c["created"], c["created_age"], c["oldest_listed_age"],
                    c["first_upload_age"], c["has_shorts"], c["median_views"], c["max_views"],
                    c["visible_views"], round(c["median_len_min"], 1), len(recent),
                    max((v["views"] for v in allrecent), default=""), ";".join(others)])

with open(os.path.join(DATA, "channel_videos.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["channel_name", "channel_link", "niche_found_in", "video_link", "title", "views",
                "views_source", "upload_age_days", "published_exact", "length_seconds"])
    for c in channels:
        for v in c["v"]:
            w.writerow([c.get("title") or c["channel_name"], c["link"], c["niche"],
                        f"https://www.youtube.com/watch?v={v['video_id']}", v["title"], v["views"],
                        v["views_source"], v["age_days"], v["published"], v["length_s"]])

md = []
niches = sorted({c["niche"] for c in channels})
by = defaultdict(list)
for c in channels:
    by[c["niche"]].append(c)

# ------------------------------------------------------------------ sample summary
pages = [json.loads(l) for l in open(os.path.join(DATA, "search_results.jsonl"), encoding="utf-8")]
md.append("## Sample\n")
md.append(f"- Search pages read: {len(pages)} across {len({p['keyword'] for p in pages})} keywords "
          f"and {len({p['niche'] for p in pages})} niches")
md.append(f"- Videos seen on those pages: {sum(len(p['results']) for p in pages):,}")
md.append(f"- Channels measured: {len(channels)}; videos recorded: {sum(len(c['v']) for c in channels):,}")
subs_known = [c for c in channels if c.get("subscribers") is not None]
md.append(f"- Channels with a public subscriber count: {len(subs_known)}; "
          f"under 20,000 subscribers: {sum(c['subscribers'] < SMALL for c in subs_known)}")
md.append("")

# ------------------------------------------------------------------ search-page demand
md.append("## Search pages: views on videos uploaded in the last month, by niche\n")
md.append("| Niche | Videos (8+ min) | Median views | Share with 10k+ | Share with 50k+ |")
md.append("|---|---|---|---|---|")
rows = []
for n in sorted({p["niche"] for p in pages}):
    vs = [r["views"] for p in pages if p["niche"] == n and p["filter"] == "month" for r in p["results"]
          if r["views"] is not None and (r["length_s"] or 0) > LONG]
    if vs:
        rows.append((n, len(vs), st.median(vs), sum(v >= 10000 for v in vs), sum(v >= 50000 for v in vs)))
for n, k, m, a, b in sorted(rows, key=lambda r: -r[4] / r[1]):
    md.append(f"| {n} | {k} | {m:,.0f} | {pct(a, k)} | {pct(b, k)} |")
md.append("")


# ------------------------------------------------------------------ Step 3
def small_active(c):
    return (c.get("subscribers") is not None and c["subscribers"] < SMALL
            and sum(v["age_days"] <= SIX_MONTHS for v in c["long"]) >= 3)


def breakout(c, thr=50000):
    return any(v["age_days"] <= SIX_MONTHS and v["views"] >= thr for v in c["v"])


md.append("## Step 3. Where small channels break out\n")
md.append("Small = under 20,000 subscribers with at least 3 videos over 8 minutes in the last 6 months. "
          "Breakout = at least one video with 50,000+ views in that time. Interval = 95% Wilson interval.\n")
md.append("| Niche | Channels | 100k+ subs | Small active | With 50k+ video | Share | 95% interval | With 100k+ video |")
md.append("|---|---|---|---|---|---|---|---|")
s3 = []
for n in niches:
    cs = by[n]
    sm = [c for c in cs if small_active(c)]
    bo = [c for c in sm if breakout(c)]
    bo100 = [c for c in sm if breakout(c, 100000)]
    big = sum((c.get("subscribers") or 0) >= 100000 for c in cs)
    s3.append((n, len(cs), big, len(sm), len(bo), len(bo100)))
for n, tot, big, sm, bo, bo100 in sorted(s3, key=lambda r: -(r[4] / r[3] if r[3] else 0)):
    lo, hi = wilson(bo, sm)
    md.append(f"| {n} | {tot} | {big} ({pct(big, tot)}) | {sm} | {bo} | {pct(bo, sm)} | "
              f"{100 * lo:.0f}-{100 * hi:.0f}% | {bo100} |")
allsm = sum(r[3] for r in s3); allbo = sum(r[4] for r in s3)
md.append(f"| **All** | {len(channels)} | | {allsm} | {allbo} | {pct(allbo, allsm)} | | |")
md.append("")


# ------------------------------------------------------------------ Step 4 / 6 helpers
def is_new(c):
    """New = first long-form upload within ~3 months and 30 or fewer videos listed, all visible."""
    return (c["all_listed"] and c["first_upload_hi"] is not None
            and c["first_upload_hi"] <= THREE_MONTHS and 1 <= len(c["v"]) <= 30)


def vlink(v):
    return f"https://www.youtube.com/watch?v={v['video_id']}"


new = [c for c in channels if is_new(c)]
md.append("## Step 4. Young channels already hitting the target\n")
md.append(f"New channels in the sample (first listed upload at most {THREE_MONTHS} days ago, all videos visible, "
          f"30 or fewer): {len(new)}, of which {sum(c['restarted'] for c in new)} sit on an account created more "
          f"than a year before that first upload (restarted or repurposed accounts). Of these, {sum(c['max_views'] >= 50000 for c in new)} have a video "
          f"with 50,000+ views and {sum(c['max_views'] >= 100000 for c in new)} have one with 100,000+.\n")
md.append("| Channel | Found under | First upload (days ago) | Account created | Videos | Per week | Subscribers | Visible views | Best three videos |")
md.append("|---|---|---|---|---|---|---|---|---|")
for c in sorted([c for c in new if c["max_views"] >= 50000], key=lambda c: -c["max_views"]):
    top = sorted(c["v"], key=lambda v: -v["views"])[:3]
    best = "<br>".join(f"[{v['title'][:70]}]({vlink(v)}) — {v['views']:,} ({v['age_days']:.0f}d old)" for v in top)
    age = f"{c['first_upload_age']:.0f}" if c["first_upload_age"] == c["first_upload_hi"] else f"{c['first_upload_age']:.0f}-{c['first_upload_hi']:.0f}"
    md.append(f"| [{c.get('title')}]({c['link']}) | {c['niche']} | {age} | {c['created']}{' (restarted)' if c['restarted'] else ''} | "
              f"{len(c['v'])} | {c['per_week']:.1f} | {fmt(c.get('subscribers'))} | {c['visible_views']:,} | {best} |")
md.append("")

# 14-day test: channels whose first upload is <= 21 days old
md.append("### Direct test of the 14-day target\n")
for days in (14, 21, 31):
    grp = [c for c in new if c["first_upload_hi"] <= days]
    if not grp:
        continue
    tv = sorted(c["visible_views"] for c in grp)
    md.append(f"- Channels whose first upload was {days} days ago or less: {len(grp)}. "
              f"Median total views {st.median(tv):,.0f}; with 40,000+ total views: "
              f"{sum(v >= 40000 for v in tv)} ({pct(sum(v >= 40000 for v in tv), len(tv))}); "
              f"with 100,000+: {sum(v >= 100000 for v in tv)}; "
              f"with 1,000+ subscribers: {sum((c.get('subscribers') or 0) >= 1000 for c in grp)}.")
md.append("")
md.append("| Channel | Found under | First upload (days ago) | Videos | Subscribers | Total visible views |")
md.append("|---|---|---|---|---|---|")
for c in sorted([c for c in new if c["first_upload_hi"] <= 21], key=lambda c: -c["visible_views"])[:40]:
    md.append(f"| [{c.get('title')}]({c['link']}) | {c['niche']} | {c['first_upload_hi']:.0f} | {len(c['v'])} | "
              f"{fmt(c.get('subscribers'))} | {c['visible_views']:,} |")
md.append("")

# ------------------------------------------------------------------ Step 5
md.append("## Step 5. Subscribers per 100 views\n")
md.append("Only channels whose whole long-form catalogue is visible (so visible views are close to total "
          "long-form views), with a public subscriber count and at least 10,000 visible views. "
          "Channels with a Shorts tab are shown separately because Shorts views are not counted here.\n")
md.append("| Niche | Channels | Median subs per 100 views | Middle half | Pooled (all subs / all views) | Of which no Shorts tab: n, median |")
md.append("|---|---|---|---|---|---|")
s5 = []
for n in niches:
    cs = [c for c in by[n] if c["all_listed"] and c.get("subscribers") and c["visible_views"] >= 10000]
    if len(cs) < 3:
        continue
    r = sorted(100 * c["subscribers"] / c["visible_views"] for c in cs)
    q = st.quantiles(r, n=4) if len(r) >= 4 else [r[0], st.median(r), r[-1]]
    pooled = 100 * sum(c["subscribers"] for c in cs) / sum(c["visible_views"] for c in cs)
    ns = [100 * c["subscribers"] / c["visible_views"] for c in cs if not c["has_shorts"]]
    s5.append((n, len(cs), st.median(r), q[0], q[2], pooled, len(ns), med(ns)))
for n, k, m, q1, q3, pooled, nn, nm in sorted(s5, key=lambda r: -r[2]):
    md.append(f"| {n} | {k} | {m:.2f} | {q1:.2f}-{q3:.2f} | {pooled:.2f} | {nn}, {'' if nm is None else f'{nm:.2f}'} |")
allr = [100 * c["subscribers"] / c["visible_views"] for c in channels
        if c["all_listed"] and c.get("subscribers") and c["visible_views"] >= 10000]
md.append(f"| **All** | {len(allr)} | {st.median(allr):.2f} | | | |")
md.append("")
newr = [100 * c["subscribers"] / c["visible_views"] for c in new if c.get("subscribers") and c["visible_views"] >= 10000]
if newr:
    q = st.quantiles(newr, n=4) if len(newr) >= 4 else [min(newr), st.median(newr), max(newr)]
    md.append(f"New channels only (n={len(newr)}): median {st.median(newr):.2f} subscribers per 100 views, "
              f"middle half {q[0]:.2f}-{q[2]:.2f}.\n")

# ------------------------------------------------------------------ Step 6
md.append("## Step 6. How crowded each lane is right now\n")
md.append("New channel = first listed upload at most 92 days ago, 30 or fewer videos, all visible. "
          "Hit = a video over 30,000 views. Struggling = no hit and median video under 1,000 views.\n")
md.append("| Niche | New channels | With a hit | Struggling | In between | Hit share | Struggling share |")
md.append("|---|---|---|---|---|---|---|")
s6 = []
for n in niches:
    cs = [c for c in by[n] if is_new(c)]
    hit = [c for c in cs if c["max_views"] > 30000]
    strug = [c for c in cs if c["max_views"] <= 30000 and (med([v["views"] for v in c["v"]]) or 0) < 1000]
    s6.append((n, len(cs), len(hit), len(strug)))
for n, k, h, s in sorted(s6, key=lambda r: -(r[2] / r[1] if r[1] else 0)):
    md.append(f"| {n} | {k} | {h} | {s} | {k - h - s} | {pct(h, k)} | {pct(s, k)} |")
k = sum(r[1] for r in s6); h = sum(r[2] for r in s6); s = sum(r[3] for r in s6)
md.append(f"| **All** | {k} | {h} | {s} | {k - h - s} | {pct(h, k)} | {pct(s, k)} |")
md.append("")

# ------------------------------------------------------------------ Step 7
promising = sys.argv[1].split(",") if len(sys.argv) > 1 else niches
FEATURES = {
    "hiding / nobody talks about": r"\b(hiding|hidden|hid|nobody talks about|no one talks about|they don'?t want)\b",
    "still": r"\bstill\b",
    "danger words": r"\b(dangerous|deadly|deadliest|danger|killed|death|disaster|doomed|fatal|destroyed|collapse[ds]?)\b",
    "most/biggest/last/first/only": r"\b(most|biggest|largest|last|first|only)\b",
    "never / nobody / no one": r"\b(never|nobody|no one)\b",
    "starts with Why": r"^\W*why\b",
    "starts with How": r"^\W*how\b",
    "has a year (1500-2029)": r"\b(1[5-9]\d\d|20[0-2]\d)s?\b",
    "hype words": r"\b(terrifying|shocking|insane|horrifying|unbelievable|crazy|mind-?blowing|incredible|brutal)\b",
    "two sentences": r"[.!?…]\s+\S.*|\s[-–—|:]\s",
    "forgotten / lost / abandoned / vanished": r"\b(forgotten|lost|abandoned|vanished|disappeared|erased)\b",
    "question mark": r"\?",
    "number in title": r"\b\d+\b",
    "America / American / US": r"\b(america|american|u\.?s\.?a?|united states)\b",
}
small_ch = [c for c in channels if c["niche"] in promising and c.get("subscribers") is not None
            and c["subscribers"] < SMALL and len(c["long"]) >= 5]
titles = []
for c in small_ch:
    m = st.median(v["views"] for v in c["long"])
    for v in c["long"]:
        titles.append({"channel": c.get("title"), "link": c["link"], "niche": c["niche"], "title": v["title"],
                       "views": v["views"], "median": m, "ratio": v["views"] / m if m else 0,
                       "breakout": m > 0 and v["views"] >= 3 * m, "video": vlink(v), "age": v["age_days"]})
with open(os.path.join(DATA, "titles.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["channel", "channel_link", "niche", "title", "views", "channel_median_views",
                "ratio_to_median", "breakout_3x", "video_link", "upload_age_days"])
    for t in titles:
        w.writerow([t["channel"], t["link"], t["niche"], t["title"], t["views"], t["median"],
                    round(t["ratio"], 2), t["breakout"], t["video"], t["age"]])
nb = sum(t["breakout"] for t in titles)
base = nb / len(titles) if titles else 0
md.append("## Step 7. What titles win\n")
md.append(f"{len(titles):,} titles from {len(small_ch)} small channels (under 20,000 subscribers, 5+ long videos) "
          f"in: {', '.join(promising)}. Breakout = at least 3x the channel's own median. "
          f"Baseline breakout rate: {100 * base:.1f}% ({nb} of {len(titles)}).\n")
md.append("| Title feature | Titles with it | Breakouts | Breakout rate | vs baseline | 95% interval |")
md.append("|---|---|---|---|---|---|")


def row(name, sel):
    k = sum(t["breakout"] for t in sel)
    n = len(sel)
    if n == 0:
        return (name, 0, 0, 0, 0, (0, 0))
    return (name, n, k, k / n, (k / n) / base if base else 0, wilson(k, n))


rows = [row(name, [t for t in titles if re.search(rx, t["title"], re.I)]) for name, rx in FEATURES.items()]
rows.append(row("length under 50 characters", [t for t in titles if len(t["title"]) < 50]))
rows.append(row("length 50 to 90", [t for t in titles if 50 <= len(t["title"]) <= 90]))
rows.append(row("length over 90", [t for t in titles if len(t["title"]) > 90]))
for name, n, k, r, lift, (lo, hi) in sorted(rows, key=lambda r: -r[3]):
    md.append(f"| {name} | {n} | {k} | {100 * r:.1f}% | {lift:.2f}x | {100 * lo:.0f}-{100 * hi:.0f}% |")
md.append("")
md.append("### Biggest breakouts on small channels, by niche (word for word)\n")
for n in promising:
    ts = sorted([t for t in titles if t["niche"] == n and t["breakout"]], key=lambda t: -t["views"])[:15]
    if not ts:
        continue
    md.append(f"**{n}**\n")
    for t in ts:
        md.append(f"- [{t['title']}]({t['video']}) — {t['views']:,} views, {t['ratio']:.0f}x median, "
                  f"[{t['channel']}]({t['link']})")
    md.append("")

# ------------------------------------------------------------------ extra: pace, templates, lengths
md.append("## Extra. Upload pace, title templates and video length among new channels\n")
md.append("| Group | Channels | Median uploads per week | Share uploading daily or more | Median template share | Median video length (min) |")
md.append("|---|---|---|---|---|---|")
for name, grp in (("New channels with a hit (30k+)", [c for c in new if c["max_views"] > 30000]),
                  ("New channels without a hit", [c for c in new if c["max_views"] <= 30000])):
    if grp:
        md.append(f"| {name} | {len(grp)} | {med([c['per_week'] for c in grp]):.1f} | "
                  f"{pct(sum(c['per_week'] >= 7 for c in grp), len(grp))} | "
                  f"{100 * med([c['template'] for c in grp]):.0f}% | "
                  f"{med([c['median_len_min'] for c in grp if c['median_len_min']]) or 0:.0f} |")
md.append("")
md.append("Video length of 50k+ videos from small channels (last 6 months), by niche:\n")
md.append("| Niche | 50k+ videos | Median length (min) | Share 20+ min | Share 40+ min |")
md.append("|---|---|---|---|---|")
for n in niches:
    ls = [v["length_s"] / 60 for c in by[n] if (c.get("subscribers") or 10**9) < SMALL for v in c["long"]
          if v["age_days"] <= SIX_MONTHS and v["views"] >= 50000]
    if len(ls) >= 5:
        md.append(f"| {n} | {len(ls)} | {st.median(ls):.0f} | {pct(sum(l >= 20 for l in ls), len(ls))} | {pct(sum(l >= 40 for l in ls), len(ls))} |")
md.append("")

open(os.path.join(OUT, "tables.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")

# every new channel, by niche, for reading (Steps 6 and 8)
nd = ["# New channels by niche (first upload at most 92 days ago, 30 or fewer videos)\n",
      "Template share = share of the channel's titles opening with its most common first two words.\n"]
for n in niches:
    cs = sorted([c for c in by[n] if is_new(c)], key=lambda c: -c["max_views"])
    if not cs:
        continue
    nd.append(f"## {n} ({len(cs)})\n")
    nd.append("| Channel | First upload (days, upper bound) | Account created | Videos | Per week | Subscribers | Median views | Best video views | Template share | Median length (min) | Best title |")
    nd.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for c in cs:
        best = max(c["v"], key=lambda v: v["views"])
        nd.append(f"| [{c.get('title')}]({c['link']}) | {c['first_upload_hi']:.0f} | {c['created']} | {len(c['v'])} | "
                  f"{c['per_week']:.1f} | {fmt(c.get('subscribers'))} | {fmt(med([v['views'] for v in c['v']]))} | "
                  f"{best['views']:,} | {100 * c['template']:.0f}% | {c['median_len_min']:.0f} | {best['title'][:90].replace('|', '/')} |")
    nd.append("")
open(os.path.join(OUT, "new_channels_by_niche.md"), "w", encoding="utf-8").write("\n".join(nd) + "\n")
print("\n".join(md))
