"""One request at a time, 8-12 s apart. Any redirect to google.com (the bot check) stops everything."""
import sys, json, time, random, urllib.parse, urllib.request
sys.path.insert(0, '/home/user/alameensakiru/motish/research/scripts')
import collect as C
OUT = '/tmp/claude-0/s/076769440730/scratchpad/deep/'
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, hdrs, newurl):
        if 'google.com' in newurl:
            raise C.BotCheck(f'redirect to {newurl[:80]}')
        return super().redirect_request(req, fp, code, msg, hdrs, newurl)
opener = urllib.request.build_opener(NoRedirect)
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": C.UA, "Accept-Language": "en-US,en;q=0.9", "Cookie": "PREF=hl=en&gl=US"})
    try:
        with opener.open(req, timeout=45) as f:
            body = f.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        if e.code == 429: raise C.BotCheck('HTTP 429')
        raise
    if "unusual traffic" in body or 'action="/das_captcha"' in body: raise C.BotCheck('captcha page')
    return body
Q = [
 ("parris island vs san diego 1966", ""),
 ("airman stationed in thailand 1968 air force", ""),
 ("american airman stationed in england 1960s air force base", ""),
 ("air police vietnam air base 1968 perimeter", ""),
 ("thule air base 1960s airman", ""),
 ("kadena okinawa 1960s airman air force", ""),
 ("air force tech school 1960s", ""),
 ("seabees vietnam 1967 what it was like", ""),
 ("words sailors still use 1960s navy", ""),
 ("navy sailor liberty naples mediterranean 1960s", ""),
 ("hollywood marines san diego boot camp 1966", ""),
 ("infantry training regiment camp geiger 1960s marine", ""),
 ("lackland vs parris island 1960s", ""),
]
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    import os
    done = {json.loads(l)['query'] for l in open(OUT + 'idea_checks.jsonl')} if os.path.exists(OUT + 'idea_checks.jsonl') else set()
    Q = [x for x in Q if x[0] not in done]
    out = open(OUT + 'idea_checks.jsonl', 'a', encoding='utf-8')
    try:
        for i, (q, sp) in enumerate(Q):
            url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + (("&sp=" + sp) if sp else "")
            d = C.initial_data(get(url)); rows = C.parse_search(d) if d else []
            out.write(json.dumps({"query": q, "url": url, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "results": rows}, ensure_ascii=False) + "\n"); out.flush()
            print('[search]', q, len(rows), flush=True)
            if mode == 'probe': break
            time.sleep(random.uniform(8, 12))
    except C.BotCheck as e:
        open(OUT + 'STOPPED_BOT_CHECK_2.txt', 'w').write(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) + ' ' + str(e) + '\n')
        print('STOPPED: bot check:', e); sys.exit(2)
    except Exception as e:
        print('ERROR (stopping):', repr(e)[:300]); sys.exit(3)
