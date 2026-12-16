import sys, json, time, random
sys.path.insert(0, '/home/user/alameensakiru/motish/research/scripts')
import collect as C
C.PAUSE = (2.0, 4.0)
ids = """UChXXq7_-Zzwm8l6D_HA0tJg UCNw0QY-xjO1vM0bAPCZw_hA UCQ30JSxjqfGBAHDIbK7jnCw UCDp6lMNOppeum7fM4RXLU7Q UCFyEIw_XZ2m8Z-Qc4sRvcDw UC39JvhDidinj2_-3btAhu2Q UCOLpP7l5Bmne_8M8goAjPqg UCDgEG9oN2tM1F2OytC9Odzg UCwPS4sDfniSTfm9-GYTSmIw UC00cYR_Z1y0U52Vd93wfrJQ UCXlfV0YjTuF_RskOmxoazXg UC19X4PD2_3hy13D-u6fYZmA UCQ_UKZgQx38fx6t5STG80_Q""".split()
out = open('/tmp/claude-0/s/076769440730/scratchpad/new/channels_dec8.jsonl', 'a', encoding='utf-8')
try:
    for cid in ids:
        rec = {"channel_id": cid, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        try:
            d = C.initial_data(C.get(f"https://www.youtube.com/channel/{cid}/videos"))
            rec.update(C.parse_channel(d) if d else {"error": "no page data"})
        except C.BotCheck: raise
        except Exception as e: rec["error"] = f"channel page: {e}"
        C.pause()
        try: rec["rss"] = C.parse_rss(C.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"))
        except C.BotCheck: raise
        except Exception as e: rec["rss"] = {"error": str(e)}
        out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
        print(rec.get('title'), rec.get('subscribers'), rec.get('video_count'), rec.get('error'), flush=True)
        C.pause()
except C.BotCheck as e:
    print("STOPPED: bot check:", e); sys.exit(2)
