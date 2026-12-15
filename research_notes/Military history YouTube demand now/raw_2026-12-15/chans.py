import sys, json, time, random
sys.path.insert(0, '/home/user/motish/research/scripts')
import collect as C
CH = """UCDgEG9oN2tM1F2OytC9Odzg Firebase_Journal rss
UCvbWOnejp_mHo63o6zgmRUw Saluting_Distance rss
UCNT4gbywNQqfgK5D_szqNzg Vietnam_Untold rss
UCx9MfqGqYxuax9lJdLXwCWQ NAMTRACE rss
UCkirJCoCA8Ohu-TtfOsdccg Plan_of_the_Day rss
UCK7vZN7AxCCnn73TklRbZYA Flight_Line_Years rss
UCk9HylMlQgXRCpYvc_s0TdA Tertisk rss
UCNw0QY-xjO1vM0bAPCZw_hA Foxhole_Files -
UCQ30JSxjqfGBAHDIbK7jnCw Old_Corps_Days -
UCOLpP7l5Bmne_8M8goAjPqg Forgotten_US_Military -
UC39JvhDidinj2_-3btAhu2Q Service_Years -
UChXXq7_-Zzwm8l6D_HA0tJg AAFBT -
UCgY0av1HqYPJ9vo6NfQClSQ Boots_Back_Then -
UC5Z2NcVbCM4CNuqhnIIhhbg Reveille_Taps -
UCsZDXQnlD3cX1lO5b7DSyiA US_Mission -
UCAiLWgo6X3pSEmgTCWJhjZQ Forgotten_Bases -
UC2M4hGYezcw0meR1hGtbW8Q Navy_Life_Remembered -""".splitlines()
out = open('channels_dec15.jsonl', 'a', encoding='utf-8')
try:
    for line in CH:
        cid, name, rss = line.split()
        rec = {"channel_id": cid, "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        try:
            d = C.initial_data(C.get(f"https://www.youtube.com/channel/{cid}/videos"))
            rec.update(C.parse_channel(d) if d else {"error": "no page data"})
        except C.BotCheck: raise
        except Exception as e: rec["error"] = f"channel page: {e}"
        time.sleep(random.uniform(6, 10))
        if rss == "rss":
            try: rec["rss"] = C.parse_rss(C.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"))
            except C.BotCheck: raise
            except Exception as e: rec["rss"] = {"error": str(e)}
            time.sleep(random.uniform(6, 10))
        out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
        print(rec.get('title'), rec.get('subscribers'), rec.get('video_count'), len(rec.get('videos',[])), rec.get('error'), flush=True)
except C.BotCheck as e:
    print("STOPPED: bot check:", e); open('STOPPED_BOT_CHECK.txt','w').write(str(e)); sys.exit(2)
