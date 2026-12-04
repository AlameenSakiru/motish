"""Video 1, last pass: the soldier-daily-life format and the "life inside" subjects nobody has made yet.

Appends to data/video1_final_checks.jsonl. Modest volume, a pause after every page,
stops at the first bot check.
"""
import json, sys, time, urllib.parse
sys.path.insert(0, 'scripts')
import collect as C

MONTH, MONTH_VIEWS, YEAR_VIEWS = "EgQIBBAB", "CAMSBAgEEAE%3D", "CAMSBAgFEAE%3D"
Q = [
    # the soldier-daily-life format, this month
    ("what ww2 veterans refused to eat", MONTH, "month", "soldier_life"),
    ("things ww2 soldiers hated most", MONTH, "month", "soldier_life"),
    ("what ww2 veterans never talked about", MONTH, "month", "soldier_life"),
    ("army jobs ww2 soldiers", MONTH, "month", "soldier_life"),
    ("what american soldiers ate ww2 rations", MONTH_VIEWS, "month_by_views", "soldier_life"),
    ("ww2 veterans soldiers daily life", MONTH_VIEWS, "month_by_views", "soldier_life"),
    # "life inside" subjects not made by the leading channels, last year by views
    ("life inside higgins boat d-day what it was like", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life aboard ww2 troopship queen mary soldiers crossing", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside ww2 aircraft carrier uss enterprise crew", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside battleship bismarck crew", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside battleship yamato crew", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside ww2 us submarine gato crew pacific", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside b-24 liberator crew", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside liberty ship crew ww2", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside lst landing ship tank ww2", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside pt boat ww2 crew", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside panzer iv crew", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside titan missile silo crew", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("life inside iowa class battleship crew", YEAR_VIEWS, "year_by_views", "inside_subject"),
    ("what it was like inside p-51 mustang escort mission", YEAR_VIEWS, "year_by_views", "inside_subject"),
    # soldier-daily-life subjects: is the angle already made?
    ("soviet soldiers american spam lend-lease food second front", YEAR_VIEWS, "year_by_views", "soldier_subject"),
    ("what british soldiers thought of american rations food ww2", YEAR_VIEWS, "year_by_views", "soldier_subject"),
    ("what japanese soldiers thought of american rations food", MONTH_VIEWS, "month_by_views", "soldier_subject"),
    ("why american soldiers could not go home after ww2 points system", YEAR_VIEWS, "year_by_views", "soldier_subject"),
    ("what ww2 submarine crews ate food best in the navy", YEAR_VIEWS, "year_by_views", "soldier_subject"),
    ("how much were ww2 soldiers paid army pay", YEAR_VIEWS, "year_by_views", "soldier_subject"),
    ("what ww2 soldiers carried in their pack", MONTH_VIEWS, "month_by_views", "soldier_subject"),
    ("ww2 navy ice cream barge", YEAR_VIEWS, "year_by_views", "soldier_subject"),
    ("ww2 army rations food soldiers", MONTH_VIEWS, "month_by_views", "soldier_subject"),
    ("ww2 army rations food soldiers", MONTH, "month", "soldier_subject"),
    # the pick: captured rations, Japan and America, both directions
    ("japanese soldiers captured american rations shocked", YEAR_VIEWS, "year_by_views", "pick_check"),
    ("what marines found captured japanese rations guadalcanal", YEAR_VIEWS, "year_by_views", "pick_check"),
    ("things japanese soldiers found shocking american", MONTH, "month", "pick_check"),
    ("captured rations ww2 soldiers found shocking", MONTH, "month", "pick_check"),
    ("japanese soldiers american food ww2", MONTH_VIEWS, "month_by_views", "pick_check"),
    # Vietnam soldier life
    ("things every soldier vietnam war veterans", MONTH_VIEWS, "month_by_views", "vietnam_life"),
    ("things vietnam veterans soldiers", MONTH, "month", "vietnam_life"),
    ("c-rations vietnam veterans refused to eat", YEAR_VIEWS, "year_by_views", "vietnam_life"),
    ("worst jobs vietnam war soldiers", YEAR_VIEWS, "year_by_views", "vietnam_life"),
    ("what vietnam soldiers carried daily life grunt", MONTH, "month", "vietnam_life"),
    # veteran-life subjects next to the ones already made
    ("what basic training was really like army 19", MONTH, "month", "veteran_subject"),
    ("what basic training was really like", YEAR_VIEWS, "year_by_views", "veteran_subject"),
    ("marine boot camp parris island 1968 what it was really like", YEAR_VIEWS, "year_by_views", "veteran_subject"),
    ("things every soldier stationed in west germany cold war", YEAR_VIEWS, "year_by_views", "veteran_subject"),
    ("things that happened to every soldier desert storm 1991", YEAR_VIEWS, "year_by_views", "veteran_subject"),
    ("navy boot camp great lakes 1970s what it was like", YEAR_VIEWS, "year_by_views", "veteran_subject"),
    ("things every soldier knew that are gone today army 1970s 1980s", MONTH, "month", "veteran_subject"),
    # Army basic training in the 1960s, by training post
    ("a young american's first 24 hours army basic training 1966", YEAR_VIEWS, "year_by_views", "army_posts"),
    ("fort polk tigerland 1968 basic training what it was like", YEAR_VIEWS, "year_by_views", "army_posts"),
    ("fort dix basic training 1960s what it was like", YEAR_VIEWS, "year_by_views", "army_posts"),
    ("fort ord basic training 1960s what it was like", YEAR_VIEWS, "year_by_views", "army_posts"),
    ("fort leonard wood fort jackson basic training 1960s", YEAR_VIEWS, "year_by_views", "army_posts"),
    ("army basic training 1960s draftee", MONTH, "month", "army_posts"),
    ("army basic training 1966 1968 drill sergeant", MONTH_VIEWS, "month_by_views", "army_posts"),
    # last subject checks inside the 1960s-service cluster
    ("best and worst army jobs in vietnam mos ranked", YEAR_VIEWS, "year_by_views", "cluster_subject"),
    ("army jobs vietnam draftees prayed they would never get", MONTH, "month", "cluster_subject"),
    ("words every vietnam veteran still uses", MONTH, "month", "cluster_subject"),
    ("words only navy sailors understand 1960s slang", YEAR_VIEWS, "year_by_views", "cluster_subject"),
    ("parris island vs san diego hollywood marines who had it worse", YEAR_VIEWS, "year_by_views", "cluster_subject"),
    ("parris island vs san diego marine boot camp 1960s", MONTH, "month", "cluster_subject"),
    ("crossing the line shellback ceremony navy 1960s what happened", YEAR_VIEWS, "year_by_views", "cluster_subject"),
    ("marine boot camp 1960s", MONTH, "month", "cluster_subject"),
]
import os
DONE = set()
if os.path.exists('data/video1_final_checks.jsonl'):
    for l in open('data/video1_final_checks.jsonl', encoding='utf-8'):
        r = json.loads(l); DONE.add((r['query'], r['sp']))
Q = [x for x in Q if (x[0], x[2]) not in DONE]
out = open('data/video1_final_checks.jsonl', 'a', encoding='utf-8')
for q, sp, name, group in Q:
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=" + sp
    try:
        d = C.initial_data(C.get(url))
    except C.BotCheck:
        print("BOT CHECK - stopping"); break
    rows = C.parse_search(d) if d else []
    out.write(json.dumps({"query": q, "sp": name, "group": group, "url": url,
                          "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                          "results": rows}, ensure_ascii=False) + "\n"); out.flush()
    print(q, len(rows), flush=True)
    C.pause(); time.sleep(1.5)
print("done")


def lookups(limit=90):
    """Read the videos page and public feed of every channel seen in the soldier-life and
    Vietnam-life searches with a video uploaded in the last 45 days, so that this format can be
    measured the same way as the others: of the new accounts making it, how many have a hit."""
    import csv, os
    from video1_collect import english
    known = {r["link"].rsplit("/", 1)[-1] for r in csv.DictReader(open("data/channels.csv", encoding="utf-8"))}
    path = "data/video1_channels.jsonl"
    done = {json.loads(l)["channel_id"] for l in open(path, encoding="utf-8")}
    best = {}
    for l in open('data/video1_final_checks.jsonl', encoding='utf-8'):
        p = json.loads(l)
        if p.get("group") not in ("soldier_life", "vietnam_life"):
            continue
        for r in p["results"]:
            if (r["channel_id"] and r["views"] is not None and (r["length_s"] or 0) >= 480 and (r["length_s"] or 0) <= 3600
                    and english(r["title"]) and (r["age_days"] or 99) <= 45):
                best[r["channel_id"]] = max(best.get(r["channel_id"], 0), r["views"])
    todo = [c for c, _ in sorted(best.items(), key=lambda t: -t[1]) if c not in done and c not in known][:limit]
    print(f"[channels] {len(best)} in the format, {len(todo)} to read", flush=True)
    with open(path, "a", encoding="utf-8") as outc:
        for i, cid in enumerate(todo, 1):
            rec = {"channel_id": cid, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
            try:
                d = C.initial_data(C.get(f"https://www.youtube.com/channel/{cid}/videos"))
                rec.update(C.parse_channel(d) if d else {"error": "no page data"})
            except C.BotCheck:
                print("BOT CHECK - stopping"); return
            except Exception as e:
                rec["error"] = f"channel page: {e}"
            C.pause()
            try:
                rec["rss"] = C.parse_rss(C.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"))
            except C.BotCheck:
                print("BOT CHECK - stopping"); return
            except Exception as e:
                rec["rss"] = {"error": str(e)}
            outc.write(json.dumps(rec, ensure_ascii=False) + "\n"); outc.flush()
            print(f"[channel {i}/{len(todo)}] {rec.get('title')}: subs={rec.get('subscribers')}", flush=True)
            C.pause()
    print("lookups done")


if len(sys.argv) > 1 and sys.argv[1] == "lookups":
    lookups(int(sys.argv[2]) if len(sys.argv) > 2 else 90)
