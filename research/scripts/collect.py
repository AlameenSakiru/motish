#!/usr/bin/env python3
"""Light, sequential reader of public YouTube pages.

Phase 1: for every keyword, read two search pages (uploaded this month / this year).
Phase 2: pick channels from those pages (in rank order, long videos only).
Phase 3: for every picked channel read its Videos tab (latest ~30 long-form videos,
         subscribers, video count) and its public RSS feed (channel creation date,
         exact views and dates of the latest 15 uploads).

One request at a time, a pause between requests, and a hard stop on any bot check.
Everything is written as JSON lines so the run can be resumed.
"""
import csv, json, os, random, re, sys, time, urllib.parse, urllib.request, urllib.error
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/126.0 Safari/537.36")
FILTERS = {"month": "EgQIBBAB", "year": "EgQIBRAB"}  # type=video + upload date
PER_KEYWORD = {"month": 5, "year": 3}
MIN_LONG = 480  # seconds; "longer than 8 minutes"
PAUSE = (1.0, 2.0)


class BotCheck(Exception):
    pass


def get(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA, "Accept-Language": "en-US,en;q=0.9",
        "Cookie": "PREF=hl=en&gl=US"})
    try:
        with urllib.request.urlopen(req, timeout=45) as f:
            final = f.geturl()
            body = f.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code == 429:
            raise BotCheck(f"HTTP 429 on {url}")
        raise
    if "google.com/sorry" in final or "consent.youtube.com" in final:
        raise BotCheck(f"redirected to {final}")
    if "unusual traffic" in body or 'action="/das_captcha"' in body:
        raise BotCheck(f"bot-check page on {url}")
    return body


def pause():
    time.sleep(random.uniform(*PAUSE))


def initial_data(html):
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
    return json.loads(m.group(1)) if m else None


def find_all(o, key, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key:
                out.append(v)
            find_all(v, key, out)
    elif isinstance(o, list):
        for v in o:
            find_all(v, key, out)
    return out


def secs(t):
    if not t:
        return None
    p = t.strip().split(":")
    try:
        p = [int(x) for x in p]
    except ValueError:
        return None
    s = 0
    for x in p:
        s = s * 60 + x
    return s


MULT = {"k": 1e3, "thousand": 1e3, "m": 1e6, "million": 1e6, "b": 1e9, "billion": 1e9}


def num(txt):
    """'55K' / '1.2 million' / '1,234' / 'No' -> int (None if unparseable)."""
    if txt is None:
        return None
    t = txt.strip().lower().replace(",", "")
    if t.startswith("no"):
        return 0
    m = re.match(r"([\d.]+)\s*(k|m|b|thousand|million|billion)?", t)
    if not m:
        return None
    return int(round(float(m.group(1)) * MULT.get(m.group(2) or "", 1)))


AGE = {"s": 1 / 86400, "second": 1 / 86400, "min": 1 / 1440, "minute": 1 / 1440,
       "h": 1 / 24, "hr": 1 / 24, "hour": 1 / 24, "d": 1, "day": 1, "w": 7, "wk": 7,
       "week": 7, "mo": 30.44, "month": 30.44, "y": 365.25, "yr": 365.25, "year": 365.25}


def age_days(txt):
    """'3w ago' / '2 months ago' / 'Streamed 5 days ago' -> days (lower bound of the bucket)."""
    if not txt:
        return None
    m = re.search(r"(\d+)\s*(second|minute|min|hour|hr|day|week|wk|month|mo|year|yr|s|h|d|w|y)s?\b",
                  txt.lower())
    if not m:
        return None
    return round(int(m.group(1)) * AGE[m.group(2)], 2)


# ---------------------------------------------------------------- phase 1
def parse_search(d):
    rows = []
    try:
        sections = d["contents"]["twoColumnSearchResultsRenderer"]["primaryContents"][
            "sectionListRenderer"]["contents"]
    except (KeyError, TypeError):
        return rows
    rank = 0
    for s in sections:
        for it in s.get("itemSectionRenderer", {}).get("contents", []):
            v = it.get("videoRenderer")
            if not v:
                continue
            rank += 1
            owner = (v.get("ownerText") or v.get("longBylineText") or {}).get("runs", [{}])[0]
            be = owner.get("navigationEndpoint", {}).get("browseEndpoint", {})
            vt = v.get("viewCountText", {})
            vtxt = vt.get("simpleText") or "".join(r.get("text", "") for r in vt.get("runs", []))
            live = "watching" in vtxt or any(
                "LIVE" in json.dumps(b) for b in v.get("badges", []))
            rows.append({
                "rank": rank,
                "video_id": v.get("videoId"),
                "title": "".join(r.get("text", "") for r in v.get("title", {}).get("runs", [])),
                "channel_id": be.get("browseId"),
                "channel_name": (owner.get("text") or "").strip(),
                "channel_url": be.get("canonicalBaseUrl"),
                "views": None if live else num(vtxt.replace(" views", "").replace(" view", "")),
                "published_text": v.get("publishedTimeText", {}).get("simpleText"),
                "age_days": age_days(v.get("publishedTimeText", {}).get("simpleText")),
                "length_s": secs(v.get("lengthText", {}).get("simpleText")),
                "live": live,
            })
    return rows


def phase1(keywords):
    path = os.path.join(DATA, "search_results.jsonl")
    done = set()
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            if r["results"]:
                done.add((r["keyword"], r["filter"]))
    with open(path, "a", encoding="utf-8") as out:
        for niche, kw in keywords:
            for fname, sp in FILTERS.items():
                if (kw, fname) in done:
                    continue
                url = ("https://www.youtube.com/results?search_query="
                       + urllib.parse.quote_plus(kw) + "&sp=" + sp)
                rows = []
                for attempt in range(3):  # a page sometimes arrives without its result list
                    d = initial_data(get(url))
                    rows = parse_search(d) if d else []
                    if rows:
                        break
                    pause()
                out.write(json.dumps({"niche": niche, "keyword": kw, "filter": fname,
                                      "url": url, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                      "results": rows}, ensure_ascii=False) + "\n")
                out.flush()
                print(f"[search] {kw} / {fname}: {len(rows)} videos", flush=True)
                pause()


# ---------------------------------------------------------------- phase 2
def pick_channels():
    picked = {}  # channel_id -> info
    for line in open(os.path.join(DATA, "search_results.jsonl"), encoding="utf-8"):
        page = json.loads(line)
        took = 0
        for r in page["results"]:
            cid = r.get("channel_id")
            if not cid or r["live"] or not r["length_s"] or r["length_s"] < MIN_LONG:
                continue
            if cid in picked:
                picked[cid]["seen_in"].add((page["niche"], page["keyword"]))
                continue
            if took >= PER_KEYWORD[page["filter"]]:
                continue
            picked[cid] = {"channel_id": cid, "channel_name": r["channel_name"],
                           "niche": page["niche"], "found_keyword": page["keyword"],
                           "found_filter": page["filter"], "found_rank": r["rank"],
                           "seen_in": {(page["niche"], page["keyword"])}}
            took += 1
    return picked


# ---------------------------------------------------------------- phase 3
def parse_channel(d):
    out = {"subscribers": None, "video_count": None, "handle": None, "title": None,
           "description": None, "videos": []}
    meta = d.get("metadata", {}).get("channelMetadataRenderer", {})
    out["title"] = meta.get("title")
    out["description"] = (meta.get("description") or "")[:600]
    out["handle"] = meta.get("vanityChannelUrl", "").rsplit("/", 1)[-1] or None
    hdr = json.dumps(find_all(d.get("header", {}), "metadataRows", []))
    m = re.search(r"([\d.,]+)\s*(K|M|B|thousand|million|billion)?\s+subscribers?", hdr)
    if m:
        out["subscribers"] = num(m.group(1) + (m.group(2) or ""))
    m = re.search(r"([\d.,]+)\s*(K|M|B|thousand|million|billion)?\s+videos?", hdr)
    if m:
        out["video_count"] = num(m.group(1) + (m.group(2) or ""))
    tabs = d.get("contents", {}).get("twoColumnBrowseResultsRenderer", {}).get("tabs", [])
    grid = None
    for t in tabs:
        tr = t.get("tabRenderer") or {}
        if tr.get("selected") and tr.get("title") == "Videos":
            grid = tr.get("content", {}).get("richGridRenderer", {}).get("contents", [])
    out["has_videos_tab"] = grid is not None
    out["tabs"] = [(t.get("tabRenderer") or {}).get("title") for t in tabs if (t.get("tabRenderer") or {}).get("title")]
    out["has_more_videos"] = any("continuationItemRenderer" in it for it in grid or [])
    for it in grid or []:
        c = it.get("richItemRenderer", {}).get("content", {})
        l = c.get("lockupViewModel")
        if l:
            md = l.get("metadata", {}).get("lockupMetadataViewModel", {})
            parts = []
            for row in md.get("metadata", {}).get("contentMetadataViewModel", {}).get("metadataRows", []):
                for p in row.get("metadataParts", []):
                    parts.append((p.get("text", {}).get("content"), p.get("accessibilityLabel")))
            views = age = None
            age_txt = None
            for txt, lab in parts:
                both = f"{txt} {lab}"
                if "ago" in both:
                    age_txt = lab or txt
                    age = age_days(both)
                elif "view" in both.lower():
                    views = num((lab or txt).replace("views", "").replace("view", ""))
            badge = None
            for b in find_all(l.get("contentImage", {}), "thumbnailBadgeViewModel", []):
                if re.match(r"^\d+(:\d+)+$", b.get("text", "")):
                    badge = b["text"]
            out["videos"].append({"video_id": l.get("contentId"),
                                  "title": md.get("title", {}).get("content"),
                                  "views_approx": views, "age_text": age_txt, "age_days": age,
                                  "length_s": secs(badge)})
            continue
        v = c.get("videoRenderer")
        if v:
            vt = v.get("viewCountText", {}).get("simpleText", "")
            pt = v.get("publishedTimeText", {}).get("simpleText")
            out["videos"].append({"video_id": v.get("videoId"),
                                  "title": "".join(r.get("text", "") for r in v.get("title", {}).get("runs", [])),
                                  "views_approx": num(vt.replace("views", "").replace("view", "")) if vt else None,
                                  "age_text": pt, "age_days": age_days(pt),
                                  "length_s": secs(v.get("lengthText", {}).get("simpleText"))})
    return out


NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "media": "http://search.yahoo.com/mrss/"}


def parse_rss(xml):
    root = ET.fromstring(xml)
    out = {"channel_created": None, "entries": []}
    p = root.find("a:published", NS)
    if p is not None:
        out["channel_created"] = p.text
    for e in root.findall("a:entry", NS):
        st = e.find("media:group/media:community/media:statistics", NS)
        out["entries"].append({
            "video_id": e.findtext("yt:videoId", default=None, namespaces=NS),
            "title": e.findtext("a:title", default=None, namespaces=NS),
            "published": e.findtext("a:published", default=None, namespaces=NS),
            "views": int(st.get("views")) if st is not None and st.get("views") else None})
    return out


def phase3(picked):
    # WORK_DIR lets a long run write outside the repository; copy the file into data/ when it is finished
    path = os.path.join(os.environ.get("WORK_DIR", DATA), "channels_raw.jsonl")
    done = set()
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            done.add(json.loads(line)["channel_id"])
    todo = [c for c in picked.values() if c["channel_id"] not in done]
    print(f"[channels] {len(picked)} picked, {len(done)} done, {len(todo)} to read", flush=True)
    with open(path, "a", encoding="utf-8") as out:
        for i, c in enumerate(todo, 1):
            cid = c["channel_id"]
            rec = dict(c)
            rec["seen_in"] = sorted(list(x) for x in c["seen_in"])
            rec["fetched"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            try:
                d = initial_data(get(f"https://www.youtube.com/channel/{cid}/videos"))
                rec.update(parse_channel(d) if d else {"error": "no page data"})
            except BotCheck:
                raise
            except Exception as e:  # channel gone, network blip
                rec["error"] = f"channel page: {e}"
            pause()
            try:
                rec["rss"] = parse_rss(get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"))
            except BotCheck:
                raise
            except Exception as e:
                rec["rss"] = {"error": str(e)}
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            out.flush()
            print(f"[channel {i}/{len(todo)}] {rec.get('title') or c['channel_name']}: "
                  f"subs={rec.get('subscribers')} vids={len(rec.get('videos', []))}", flush=True)
            pause()


def main():
    keywords = [(r["niche"], r["keyword"]) for r in csv.DictReader(
        open(os.path.join(DATA, "keywords.csv"), encoding="utf-8"))]
    try:
        phase1(keywords)
        picked = pick_channels()
        phase3(picked)
        print("DONE", flush=True)
    except BotCheck as e:
        open(os.path.join(DATA, "STOPPED_BOT_CHECK.txt"), "w").write(str(e) + "\n")
        print("STOPPED: bot check:", e, flush=True)
        sys.exit(2)


if __name__ == "__main__":
    main()
