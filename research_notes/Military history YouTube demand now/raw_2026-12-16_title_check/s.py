import sys, json, time, random, urllib.parse
sys.path.insert(0, '/home/user/motish/research/scripts')
import collect as C
Q = [
 ("The Airmen and Dogs Who Guarded Vietnam's Air Bases All Night", ""),
 ("vietnam sentry dogs air base", ""),
 ("vietnam war dogs", "CAMSBAgEEAE%3D"),
 ("sentry dog handler vietnam 1968", ""),
 ("air force security police vietnam", ""),
 ("thailand sentry dogs air base", ""),
]
out = open('rc.jsonl', 'w', encoding='utf-8')
try:
    for q, sp in Q:
        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + ("&sp="+sp if sp else "")
        d = C.initial_data(C.get(url)); rows = C.parse_search(d) if d else []
        out.write(json.dumps({"query": q, "sp": sp, "url": url, "results": rows}, ensure_ascii=False) + "\n"); out.flush()
        print(q, len(rows), flush=True)
        time.sleep(random.uniform(6, 10))
except C.BotCheck as e:
    print("STOPPED: bot check:", e); sys.exit(2)
