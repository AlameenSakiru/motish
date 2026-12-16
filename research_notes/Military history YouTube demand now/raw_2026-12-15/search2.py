import sys, json, time, random, urllib.parse
sys.path.insert(0, '/home/user/motish/research/scripts')
import collect as C
MONTH_VIEWS, MONTH = "CAMSBAgEEAE%3D", "EgQIBBAB"
Q = [
 ("stationed in germany 1960s army", MONTH, "month"),
 ("air force thailand vietnam war airmen", MONTH, "month"),
 ("american air base england 1960s", MONTH, "month"),
 ("stationed on okinawa 1960s", MONTH, "month"),
 ("1960s military what it was really like", MONTH_VIEWS, "month_by_views"),
 ("cold war soldier life", MONTH_VIEWS, "month_by_views"),
]
out = open('search_dec15.jsonl', 'a', encoding='utf-8')
try:
    for q, sp, f in Q:
        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=" + sp
        d = C.initial_data(C.get(url)); rows = C.parse_search(d) if d else []
        out.write(json.dumps({"query": q, "filter": f, "url": url, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "results": rows}, ensure_ascii=False) + "\n"); out.flush()
        print(q, f, len(rows), flush=True)
        for r in rows: print('   ',r['views'], r['published_text'], round((r['length_s'] or 0)/60), r['channel_name'][:30],'|', r['title'][:100])
        time.sleep(random.uniform(6, 10))
except C.BotCheck as e:
    print("STOPPED: bot check:", e); open('STOPPED_BOT_CHECK.txt','w').write(str(e)); sys.exit(2)
