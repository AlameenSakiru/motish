#!/usr/bin/env python3
"""Assemble REPORT.md from report_parts/*.md, filling {{...}} placeholders from out/tables.md and the CSVs."""
import csv, glob, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = open(os.path.join(BASE, "out", "tables.md"), encoding="utf-8").read().split("\n")
CH = {r["channel_name"].strip(): r for r in csv.DictReader(open(os.path.join(BASE, "data", "channels.csv"), encoding="utf-8"))}
VID = {}
for r in csv.DictReader(open(os.path.join(BASE, "data", "channel_videos.csv"), encoding="utf-8")):
    VID.setdefault(r["channel_name"].strip(), []).append(r)


def table(after, nth=1, keep=None, limit=None):
    """The first markdown table after the nth line containing `after`; optionally filter or cut its body rows."""
    seen = 0
    for i, line in enumerate(T):
        if after in line:
            seen += 1
            if seen == nth:
                j = i + 1
                while not T[j].startswith("|"):
                    j += 1
                k = j
                while k < len(T) and T[k].startswith("|"):
                    k += 1
                head, body = T[j:j + 2], T[j + 2:k]
                if keep:
                    body = [b for b in body if keep(b)]
                if limit:
                    body = body[:limit]
                return "\n".join(head + body)
    raise KeyError(after)


def lines(after, n):
    for i, line in enumerate(T):
        if after in line:
            return "\n".join(l for l in T[i:i + n] if l.strip())
    raise KeyError(after)


def block(start, stop):
    """Lines from the one equal to `start` up to (not including) the next line starting with `stop`."""
    i = T.index(start)
    j = i + 1
    while j < len(T) and not T[j].startswith(stop):
        j += 1
    return "\n".join(l for l in T[i + 1:j] if l.strip())


def proof(names):
    out = []
    for n in names.split(";"):
        n = n.strip()
        c = CH[n]
        vs = sorted(VID[n], key=lambda v: -int(float(v["views"])))[:3]
        age = c["first_upload_age_days_if_all_listed"]
        when = f"first listed upload about {float(age):.0f} days ago, " if age else ""
        subs = f"{int(float(c['subscribers_rounded'])):,}" if c["subscribers_rounded"] else "hidden"
        best = "; ".join(f"[{v['title'].replace('|', '/')}]({v['video_link']}) ({int(float(v['views'])):,} views)" for v in vs)
        out.append(f"- [{n}]({c['link']}): {subs} subscribers, {when}account created {c['channel_created_date']}, "
                   f"{c['videos_listed']} videos listed. Best: {best}.")
    return "\n".join(out)


D = open(os.path.join(BASE, "out", "decision_tables.md"), encoding="utf-8").read().split("\n")


def dt(prefix):
    """Everything under the decision-tables heading that starts with '## ' + prefix, without the heading."""
    i = next(k for k, l in enumerate(D) if l.startswith("## " + prefix))
    j = i + 1
    while j < len(D) and not D[j].startswith("## "):
        j += 1
    return "\n".join(D[i + 1:j]).strip()


def dthead(prefix):
    i = next(k for k, l in enumerate(D) if l.startswith("## " + prefix))
    return D[i][3:].split(". ", 1)[1]


def dtwin(family):
    """The table of new accounts that reached 1,000 subscribers for one family (decision tables, section 6)."""
    i = next(k for k, l in enumerate(D) if l.startswith("**" + family + "**"))
    j = i + 1
    while not D[j].startswith("|"):
        j += 1
    k = j
    while k < len(D) and D[k].startswith("|"):
        k += 1
    return "\n".join(D[j:k])


def young(_):
    rows = []
    i = next(k for k, l in enumerate(T) if l.startswith("| Channel | Found under | First upload (days ago) | Account created"))
    j = i + 2
    while T[j].startswith("|"):
        c = [x.strip() for x in T[j].strip("|").split(" | ")]
        hi = float(c[2].split("-")[-1])
        if "(restarted)" not in c[3] and hi <= 45:
            rows.append(T[j])
        j += 1
    return "\n".join(T[i:i + 2] + rows[:25])


FILL = {
    "STEP3_ALL": lambda a: table("**All channels found under each niche**", 1),
    "STEP3_DEEP": lambda a: table("The seven deepened lanes, rounds 1 and 2 together (all channels"),
    "STEP6_ALL": lambda a: table("**All channels found under each niche**", 2),
    "STEP6_DEEP": lambda a: table("**The seven deepened lanes, rounds 1 and 2 together**"),
    "STEP5": lambda a: table("## Step 5. Subscribers per 100 views"),
    "LANES": lambda a: table("## Content lanes"),
    "TARGET": lambda a: table("## New channels that reached the target numbers", keep=lambda b: "Lane:" in b or "**All" in b),
    "EARLY": lambda a: table("## Early views", keep=lambda b: "Lane:" in b or "**" in b),
    "TITLES": lambda a: table("## Step 7. What titles win"),
    "PACE": lambda a: table("## Extra. Upload pace"),
    "DIRECT": lambda a: lines("- Channels whose first upload was 14 days ago or less", 3),
    "YOUNG": young,
    "RAIL_BREAKOUTS": lambda a: block("**railroads**", "**"),
    "PROOF": proof,
    "DT": dt,
    "DTHEAD": dthead,
    "DTWIN": dtwin,
}

parts = sorted(glob.glob(os.path.join(BASE, "report_parts", "*.md")))
text = "\n\n".join(open(p, encoding="utf-8").read().strip() for p in parts) + "\n"
text = re.sub(r"\{\{(\w+)(?::([^}]*))?\}\}", lambda m: FILL[m.group(1)](m.group(2)), text)
text = text.replace("| -0-", "| 0-")
open(os.path.join(BASE, "REPORT.md"), "w", encoding="utf-8").write(text)
print("REPORT.md", len(text.split()), "words")
