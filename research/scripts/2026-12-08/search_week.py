import sys, json, time, urllib.parse
sys.path.insert(0, '/home/user/alameensakiru/motish/research/scripts')
import collect as C
C.PAUSE = (2.5, 4.5)
WEEK, WEEK_VIEWS, MONTH, MONTH_VIEWS = "EgQIAxAB", "CAMSBAgDEAE%3D", "EgQIBBAB", "CAMSBAgEEAE%3D"
Q = [
 ("1960s marine boot camp", WEEK, "week"),
 ("1960s navy boot camp", WEEK, "week"),
 ("air force basic training 1960s", WEEK, "week"),
 ("things every vietnam veteran", WEEK, "week"),
 ("1960s army basic training", WEEK, "week"),
 ("parris island 1960s", WEEK, "week"),
 ("vietnam era sailor navy 1960s", WEEK, "week"),
 ("1960s airman air force base", WEEK, "week"),
 ("drafted 1960s military", WEEK, "week"),
 ("vietnam veterans 1960s military", WEEK_VIEWS, "week_by_views"),
 ("1960s marine boot camp", MONTH_VIEWS, "month_by_views"),
 ("1960s military vs", WEEK, "week"),
]
out = open('/tmp/claude-0/s/076769440730/scratchpad/new/search_week.jsonl', 'a', encoding='utf-8')
try:
    for q, sp, f in Q:
        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=" + sp
        rows = []
        for _ in range(2):
            d = C.initial_data(C.get(url)); rows = C.parse_search(d) if d else []
            if rows: break
            C.pause()
        out.write(json.dumps({"query": q, "filter": f, "url": url, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "results": rows}, ensure_ascii=False) + "\n"); out.flush()
        print(q, f, len(rows), flush=True)
        C.pause()
except C.BotCheck as e:
    print("STOPPED: bot check:", e); sys.exit(2)
