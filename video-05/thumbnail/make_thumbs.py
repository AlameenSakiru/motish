# Video 5 thumbnails, from real frames of US Air Force film (National Archives). Only brightness, contrast, colour and sharpness are adjusted.
# usage: make_thumbs.py <folder with films> <BebasNeue ttf>
import subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
F,BEB=sys.argv[1:3]; OUT=os.path.dirname(os.path.abspath(__file__))+'/'
INT='/usr/share/fonts/opentype/inter/Inter-Black.otf'; W,H=1280,720; BG=(8,10,14); Y=(255,204,0); WH=(255,255,255)
def grab(f,t,br,x=240,w=1440):
    p='/tmp/_thumb.png'; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'{F}/{f}','-frames:v','1','-vf',f'crop={w}:1080:{x}:0',p],check=True)
    im=Image.open(p).convert('RGB'); im=im.resize((int(im.width*H/im.height),H),Image.LANCZOS)
    for E,v in((ImageEnhance.Brightness,br),(ImageEnhance.Contrast,1.15),(ImageEnhance.Color,1.2)): im=E(im).enhance(v)
    return im.filter(ImageFilter.UnsharpMask(2,80,2))
def base(src,x0,a,b,flip=False):
    im=Image.new('RGB',(W,H),BG); im.paste(src,(x0,0)); m=Image.new('L',(W,H)); d=ImageDraw.Draw(m)
    for x in range(W):
        f=min(1,max(0,(x-a)/(b-a))); f=1-f if flip else f; d.line([(x,0),(x,H)],fill=int(255*f))
    return Image.composite(Image.new('RGB',(W,H),BG),im,m)
def put(d,x,y,s,z,c,right=False):
    f=ImageFont.truetype(BEB,z); x=x-d.textlength(s,font=f) if right else x
    d.text((x,y),s,font=f,fill=c,stroke_width=7,stroke_fill=(0,0,0))
# The words never claim anything about the man himself.
# A: sergeant with a fuzed bomb, Vietnam, film dated 24 Aug 1965 (342-USAF-40111C, reel 4). Subject is on the right.
bomb=grab('342-usaf-40111c-r4.mp4',384,1.75)
im=base(bomb,W-bomb.width+40,370,640,True); d=ImageDraw.Draw(im)
put(d,45,70,'BEAT THE',165,WH); put(d,45,230,'DRAFT?',165,WH); put(d,45,405,'NOT THE WAR.',125,Y)
im.save(OUT+'THUMB_A_beat_the_draft_not_the_war.jpg',quality=93)
im=base(bomb,W-bomb.width+40,370,640,True); d=ImageDraw.Draw(im)
put(d,45,80,'NOT THE',165,WH); put(d,45,240,'ARMY.',165,WH); put(d,45,410,'STILL THE WAR.',118,Y)
im.save(OUT+'THUMB_B_not_the_army.jpg',quality=93)
# C: the pilot on the cable near Khe Sanh, 1 June 1968 (111-DD-181-68). Subject is on the left.
cab=grab('111-dd-181-68.mp4',108,1.25)
im=base(cab,0,640,900); d=ImageDraw.Draw(im)
put(d,W-40,70,'"SAFE"',190,WH,True); put(d,W-40,255,'AIR FORCE',150,WH,True); put(d,W-40,400,'JOBS',190,Y,True)
im.save(OUT+'THUMB_C_safe_air_force_jobs.jpg',quality=93)
