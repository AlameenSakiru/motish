import sys, json, time, random, urllib.parse
sys.path.insert(0, '/home/user/motish/research/scripts')
import collect as C
MONTH_VIEWS, WEEK, MONTH = "CAMSBAgEEAE%3D", "EgQIAxAB", "EgQIBBAB"
Q = [
 ("vietnam veteran", MONTH_VIEWS, "month_by_views"),
 ("stationed in thailand vietnam war", MONTH_VIEWS, "month_by_views"),
 ("cold war air base life", MONTH_VIEWS, "month_by_views"),
 ("basic training 1960s", MONTH_VIEWS, "month_by_views"),
 ("what it was like vietnam", MONTH_VIEWS, "month_by_views"),
 ("okinawa 1960s", MONTH_VIEWS, "month_by_views"),
 ("strategic air command", MONTH_VIEWS, "month_by_views"),
 ("airman 1960s", MONTH_VIEWS, "month_by_views"),
 ("1960s navy sailor", MONTH_VIEWS, "month_by_views"),
 ("1960s marines vietnam", MONTH_VIEWS, "month_by_views"),
 ("soldiers germany 1960s cold war", MONTH_VIEWS, "month_by_views"),
 ("coming home from vietnam", MONTH_VIEWS, "month_by_views"),
 ("korat udorn air base", MONTH, "month"),
 ("1960s air force", WEEK, "week"),
 ("vietnam veterans 1960s military", WEEK, "week"),
 ("1960s boot camp", WEEK, "week"),
 ("1960s army life", MONTH_VIEWS, "month_by_views"),
 ("korea 1960s us soldiers", MONTH_VIEWS, "month_by_views"),
]
out = open('search_dec15.jsonl', 'a', encoding='utf-8')
try:
    for q, sp, f in Q:
        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=" + sp
        d = C.initial_data(C.get(url)); rows = C.parse_search(d) if d else []
        out.write(json.dumps({"query": q, "filter": f, "url": url, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "results": rows}, ensure_ascii=False) + "\n"); out.flush()
        print(q, f, len(rows), flush=True)
        time.sleep(random.uniform(6, 10))
except C.BotCheck as e:
    print("STOPPED: bot check:", e); open('STOPPED_BOT_CHECK.txt','w').write(str(e)); sys.exit(2)
