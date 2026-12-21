# Video 3 thumbnails from a real frame of the 1966 USAF film "A Day in Vietnam" (342-USAF-40277, reel 5, 6:13).
import subprocess
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
SRC='/tmp/claude-0/s/076769440730/scratchpad/v3/films/40277-r5.mp4'
OUT='/home/user/motish/video-03/thumbnail/'
BEB='/usr/share/fonts/opentype/bebas-neue/BebasNeue-Bold.otf'
INT='/usr/share/fonts/opentype/inter/Inter-Black.otf'
W,H=1280,720
p='/tmp/claude-0/s/076769440730/scratchpad/v3/thumb/face.png'
subprocess.run(['ffmpeg','-v','error','-y','-ss','373.5','-i',SRC,'-frames:v','1','-vf','yadif=deint=interlaced,crop=704:472:8:4,scale=1440:1080:flags=lanczos,setsar=1',p],check=True)
src=Image.open(p).convert('RGB')
src=ImageEnhance.Brightness(src).enhance(1.25); src=ImageEnhance.Contrast(src).enhance(1.12); src=ImageEnhance.Color(src).enhance(1.12)
src=src.resize((960,720),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2))
def base():
    im=Image.new('RGB',(W,H),(8,10,14)); im.paste(src,(0,0))
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    for x in range(W):
        f=min(1,max(0,(x-560)/300)); d.line([(x,0),(x,H)],fill=int(255*f))
    return Image.composite(Image.new('RGB',(W,H),(8,10,14)),im,m)
def put(d,x,y,s,f,fill,stroke=7):
    w=d.textlength(s,font=f); d.text((x-w,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
def tag(d,x,y,s):
    f=ImageFont.truetype(INT,34); w=d.textlength(s,font=f)
    d.rectangle([x-w-16,y,x+16,y+56],fill=(200,30,30)); d.text((x-w,y+6),s,font=f,fill=(255,255,255))
# A: YOU REMEMBER THIS MORNING.
im=base(); d=ImageDraw.Draw(im)
put(d,W-44,40,'YOU',ImageFont.truetype(BEB,170),(255,255,255))
put(d,W-44,185,'REMEMBER',ImageFont.truetype(BEB,170),(255,255,255))
put(d,W-44,330,'THIS MORNING.',ImageFont.truetype(BEB,150),(255,204,0),8)
tag(d,W-60,560,'VIETNAM 1966 • REAL FOOTAGE')
im.save(OUT+'THUMB_A_you_remember_this_morning.jpg',quality=92)
# B: NO HOT SHOWERS.  (the 1966 saying "Many flowers but no hot showers", Schlight)
im=base(); d=ImageDraw.Draw(im)
put(d,W-44,80,'NO HOT',ImageFont.truetype(BEB,200),(255,255,255))
put(d,W-44,275,'SHOWERS.',ImageFont.truetype(BEB,200),(255,204,0),8)
tag(d,W-60,560,'VIETNAM 1966 • REAL FOOTAGE')
im.save(OUT+'THUMB_B_no_hot_showers.jpg',quality=92)
print('ok')
