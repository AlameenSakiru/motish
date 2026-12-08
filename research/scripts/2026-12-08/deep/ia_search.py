import json, sys, time, urllib.parse, urllib.request
qs = sys.argv[1:]
for q in qs:
    url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode({"q": q, "fl[]": ["identifier","title","date","collection"], "rows": 25, "output": "json", "sort[]": "date asc"}, doseq=True)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    d = json.load(urllib.request.urlopen(req, timeout=60))
    docs = d["response"]["docs"]
    print(f"\n=== {q}  ({d['response']['numFound']} found)")
    for x in docs:
        c = x.get("collection"); c = c if isinstance(c, str) else ",".join(c or [])
        print(f"  {str(x.get('date',''))[:10]:10} {x['identifier'][:40]:40} | {x['title'][:80]} [{c[:40]}]")
    time.sleep(2)
