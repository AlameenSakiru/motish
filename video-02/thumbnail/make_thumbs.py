# Video 2 thumbnails from real frames of the 1968 USAF film (DIMOC 27893, CC0).
import subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
SRC='/tmp/claude-0/s/076769440730/scratchpad/v2/films/dimoc27893.mpeg'
OUT='/home/user/motish/video-02/thumbnail/'
BEB='/usr/share/fonts/opentype/bebas-neue/BebasNeue-Bold.otf'
INT='/usr/share/fonts/opentype/inter/Inter-Black.otf'
W,H=1280,720
def frame(t):
    p=f'/tmp/claude-0/s/076769440730/scratchpad/v2/thumb/f_{t}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',SRC,'-frames:v','1','-vf','yadif=deint=interlaced,crop=704:472:8:4,scale=1440:1080:flags=lanczos,setsar=1',p],check=True)
    return Image.open(p).convert('RGB')
def cover(img,cx,cy,zoom=1.0):
    iw,ih=img.size; s=max(W/iw,H/ih)*zoom; img=img.resize((int(iw*s),int(ih*s)),Image.LANCZOS)
    iw,ih=img.size; x=int(min(max(cx*iw-W/2,0),iw-W)); y=int(min(max(cy*ih-H/2,0),ih-H))
    return img.crop((x,y,x+W,y+H))
def put(d,x,y,s,f,fill,side,stroke=7):
    w=d.textlength(s,font=f); xx=x if side=='left' else x-w
    d.text((xx,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0)); return w
def tag(d,x,y,s,side):
    f=ImageFont.truetype(INT,38); w=d.textlength(s,font=f); xx=x if side=='left' else x-w
    d.rectangle([xx-16,y,xx+w+16,y+60],fill=(200,30,30)); d.text((xx,y+6),s,font=f,fill=(255,255,255))
def shade(img,side,strength=215,width=0.55):
    g=Image.new('L',(W,H),0); d=ImageDraw.Draw(g)
    for x in range(W):
        f=x/W if side=='right' else 1-x/W
        a=max(0,(f-(1-width))/width); d.line([(x,0),(x,H)],fill=int(strength*min(1,a*1.5)))
    return Image.composite(Image.new('RGB',(W,H),(8,10,14)),img,g)

# A: THE NIGHT PERIMETER - handler and dog on the skyline (film 0:35.4).
# Colour grade only: the bright sky is mapped to a dusk gradient; nothing is added or removed.
im=cover(frame(35.4),0.40,0.62,1.0).filter(ImageFilter.UnsharpMask(2,60,2))
a=np.asarray(im).astype(float)/255; L=a.mean(2,keepdims=True)
L=np.clip((L-0.08)/0.84,0,1)**1.6
y=np.linspace(0,1,H)[:,None,None]
top=np.array([22,30,62])/255; hor=np.array([235,120,40])/255
sky=top*(1-y**1.4)+hor*(y**1.4)
dark=np.array([6,8,14])/255
out=dark*(1-L)+sky*L
im=Image.fromarray((np.clip(out,0,1)*255).astype('uint8'))
im=shade(im,'left',150,0.55)
d=ImageDraw.Draw(im)
put(d,50,40,'THE NIGHT',ImageFont.truetype(BEB,200),(255,255,255),'left')
put(d,50,225,'PERIMETER',ImageFont.truetype(BEB,200),(255,204,0),'left',8)
tag(d,66,440,'VIETNAM 1968','left')
im.save(OUT+'THUMB_A_night_perimeter.jpg',quality=92)

# B: WERE YOU A HANDLER? - sentry dog close-up (film 2:27.3), placed on the right, text on dark left.
src=frame(147.3)
src=ImageEnhance.Contrast(src).enhance(1.10); src=ImageEnhance.Color(src).enhance(1.15); src=ImageEnhance.Brightness(src).enhance(1.08)
src=src.resize((960,720),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
im=Image.new('RGB',(W,H),(8,10,14)); im.paste(src,(W-960+40,0))
m=Image.new('L',(W,H),0); md=ImageDraw.Draw(m)
for x in range(W):
    f=min(1,max(0,(x-380)/330)); md.line([(x,0),(x,H)],fill=int(255*f))
im=Image.composite(im,Image.new('RGB',(W,H),(8,10,14)),m)
d=ImageDraw.Draw(im)
put(d,44,60,'WERE YOU A',ImageFont.truetype(BEB,150),(255,255,255),'left')
put(d,44,205,'HANDLER?',ImageFont.truetype(BEB,215),(255,204,0),'left',8)
tag(d,60,470,'VIETNAM 1968','left')
im.save(OUT+'THUMB_B_were_you_a_handler.jpg',quality=92)
print('ok')
