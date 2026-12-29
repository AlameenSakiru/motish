# Video 4 thumbnails, from real frames of US Air Force film (National Archives). Nothing in the photos is altered.
import subprocess
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
S='/tmp/claude-0/s/076769440730/scratchpad/'
OUT='/home/user/motish/video-04/thumbnail/'
BEB='/usr/share/fonts/opentype/bebas-neue/BebasNeue-Bold.otf'
INT='/usr/share/fonts/opentype/inter/Inter-Black.otf'
W,H=1280,720
def grab(path,t,name,crop='yadif=deint=interlaced,crop=704:472:8:4'):
    p=S+f'v4/thumb/{name}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',S+path,'-frames:v','1','-vf',f'{crop},scale=1080:720:flags=lanczos,setsar=1',p],check=True)
    im=Image.open(p).convert('RGB')
    im=ImageEnhance.Brightness(im).enhance(1.08); im=ImageEnhance.Contrast(im).enhance(1.18); im=ImageEnhance.Color(im).enhance(1.15)
    return im.filter(ImageFilter.UnsharpMask(2,80,2))
def base(src,x0=0,fade0=520,fade1=820):
    im=Image.new('RGB',(W,H),(8,10,14)); im.paste(src,(x0,0))
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    for x in range(W):
        f=min(1,max(0,(x-fade0)/(fade1-fade0))); d.line([(x,0),(x,H)],fill=int(235*f))
    return Image.composite(Image.new('RGB',(W,H),(8,10,14)),im,m)
def put(d,x,y,s,f,fill,stroke=7):
    w=d.textlength(s,font=f); d.text((x-w,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
def tag(d,x,y,s):
    f=ImageFont.truetype(INT,34); w=d.textlength(s,font=f)
    d.rectangle([x-w-16,y,x+16,y+56],fill=(200,30,30)); d.text((x-w,y+6),s,font=f,fill=(255,255,255))
face=grab('films2/342-usaf-42816a-r1.mp4',818,'face')      # pilot at Takhli RTAFB, Thailand, 1967 (342-USAF-42816A)
wreck=grab('v2/films/342-usaf-37671.mp4',388,'wreck')      # B-57 wreck, Bien Hoa, 1 Nov 1964 (342-USAF-37671)
shades=grab('films2/342-usaf-42816a-r1.mp4',830,'shades')  # pilot at Takhli, 1967
# A: BEAT THE DRAFT? / THEY SENT YOU HERE.
im=base(face,-60); d=ImageDraw.Draw(im)
put(d,W-40,60,'BEAT THE',ImageFont.truetype(BEB,165),(255,255,255))
put(d,W-40,215,'DRAFT?',ImageFont.truetype(BEB,190),(255,255,255))
put(d,W-40,400,'THEY SENT YOU HERE.',ImageFont.truetype(BEB,92),(255,204,0),6)
tag(d,W-56,560,'7 REAL PLACES • REAL FOOTAGE')
im.save(OUT+'THUMB_A_beat_the_draft.jpg',quality=92)
# B: the wreck. YOU JOINED TO STAY SAFE.
im=base(wreck,-40,560,860); d=ImageDraw.Draw(im)
put(d,W-40,70,'YOU JOINED',ImageFont.truetype(BEB,150),(255,255,255))
put(d,W-40,215,'TO STAY',ImageFont.truetype(BEB,150),(255,255,255))
put(d,W-40,360,'SAFE.',ImageFont.truetype(BEB,170),(255,204,0),8)
tag(d,W-56,575,'BIEN HOA AIR BASE • 1964')
im.save(OUT+'THUMB_B_you_joined_to_stay_safe.jpg',quality=92)
# C: big 7 / PLACES THEY SENT YOU
im=base(shades,-80,520,820); d=ImageDraw.Draw(im)
put(d,W-40,10,'7',ImageFont.truetype(BEB,360),(255,204,0),9)
put(d,W-40,360,'PLACES THEY',ImageFont.truetype(BEB,112),(255,255,255))
put(d,W-40,470,'SENT YOU',ImageFont.truetype(BEB,112),(255,255,255))
tag(d,W-56,612,'BEAT THE DRAFT? • REAL FOOTAGE')
im.save(OUT+'THUMB_C_7_places.jpg',quality=92)
# small-size preview, as on a phone
prev=Image.new('RGB',(3*336+40,189+20),(30,30,30))
for i,n in enumerate(['THUMB_A_beat_the_draft','THUMB_B_you_joined_to_stay_safe','THUMB_C_7_places']):
    prev.paste(Image.open(OUT+n+'.jpg').resize((336,189),Image.LANCZOS),(10+i*346,10))
prev.save(S+'v4/thumb/small_preview.jpg')
print('ok')
