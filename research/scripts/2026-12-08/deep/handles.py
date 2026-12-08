import sys, time, random, urllib.request, urllib.error
sys.path.insert(0, '/tmp/claude-0/s/076769440730/scratchpad/deep')
from check_ideas import get, C
for h in sys.argv[1:]:
    try:
        body = get(f"https://www.youtube.com/@{h}")
        d = C.initial_data(body)
        title = d.get('metadata', {}).get('channelMetadataRenderer', {}).get('title') if d else None
        print(h, 'TAKEN' if title else 'unclear', title, flush=True)
    except urllib.error.HTTPError as e:
        print(h, 'FREE (404)' if e.code == 404 else f'HTTP {e.code}', flush=True)
    except C.BotCheck as e:
        print('STOPPED: bot check', e); break
    time.sleep(random.uniform(8, 12))
