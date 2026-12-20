import json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
E='/tmp/claude-0/s/076769440730/scratchpad/v2/edit/'; R=E+(sys.argv[1] if len(sys.argv)>1 else 'r1')+'/'
plan=json.load(open(R+'plan.json')); os.makedirs(R+'qc',exist_ok=True)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',15)
TW,TH=200,112
def grab(sid,fr):
    p=R+f'qc/{sid}_{fr}.png'
    if not os.path.exists(p):
        subprocess.run(['ffmpeg','-v','error','-y','-i',R+f'shots/{sid}.mp4','-vf',f'select=eq(n\\,{fr}),scale={TW}:{TH}','-frames:v','1',p])
    return Image.open(p)
PER=40; COLS=4
for sh in range(0,len(plan),PER):
    part=plan[sh:sh+PER]; rows=(len(part)+COLS-1)//COLS
    img=Image.new('RGB',(COLS*(3*TW+12),rows*(TH+20)),'black'); d=ImageDraw.Draw(img)
    for j,s in enumerate(part):
        x=(j%COLS)*(3*TW+12); y=(j//COLS)*(TH+20); N=s['frames']
        for k,fr in enumerate((1,N//2,N-2)):
            img.paste(grab(s['id'],fr),(x+k*TW,y+18))
        d.text((x+2,y+1),f"{s['id']} t={s['t']:.0f}s {s['kind']} {s['src']} {s['a'] if s['a'] is not None else ''}",fill='yellow',font=F)
    img.save(R+f'qc/sheet_{sh//PER}.jpg',quality=85)
print('ok')
