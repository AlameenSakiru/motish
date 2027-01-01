"""Video 5 topic check: slow, sequential search pages; stops on any bot check."""
import sys,json,time,random,urllib.parse,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import collect as C
MV,WK,MO="CAMSBAgEEAE%3D","EgQIAxAB","EgQIBBAB"
Q=[("You Joined the Air Force to Beat the Draft",None),("joined to beat the draft vietnam",MV),("joined to beat the draft vietnam",WK),
("air force jobs vietnam",MV),("worst air force jobs vietnam war",None),("air force vietnam 1960s",WK),
("B-52 ground crew guam vietnam war",None),("vietnam war weapons loader air force bomb loaders",None),
("vietnam war real footage",MV),("vietnam draft",MV),("worst jobs vietnam war",MV),("steel and strategy navy vietnam draft",None)]
out=open('video5_search.jsonl','a')
try:
    for q,sp in Q:
        u="https://www.youtube.com/results?search_query="+urllib.parse.quote_plus(q)+("&sp="+sp if sp else "")
        d=C.initial_data(C.get(u)); rows=C.parse_search(d) if d else []
        out.write(json.dumps({"q":q,"sp":sp,"t":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),"results":rows})+"\n"); out.flush()
        print("\n##",q,sp,len(rows))
        for r in rows[:14]: print("  ",{k:(v[:95] if isinstance(v,str) else v) for k,v in r.items() if k in('title','views','age','published','length','seconds','channel','channel_name','dur')})
        time.sleep(random.uniform(6,10))
except C.BotCheck as e: print("STOPPED bot check",e); open('STOPPED_BOT_CHECK.txt','w').write(str(e))
