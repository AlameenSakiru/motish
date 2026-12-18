from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
P='/home/user/motish/video-01/pictures/photos/'
OUT='/home/user/motish/video-01/thumbnail/'
BEB='/usr/share/fonts/opentype/bebas-neue/BebasNeue-Bold.otf'
INT='/usr/share/fonts/opentype/inter/Inter-Black.otf'
W,H=1280,720
def cover(img,cx,cy,zoom=1.0):
    iw,ih=img.size; s=max(W/iw,H/ih)*zoom; img=img.resize((int(iw*s),int(ih*s)),Image.LANCZOS)
    iw,ih=img.size; x=int(min(max(cx*iw-W/2,0),iw-W)); y=int(min(max(cy*ih-H/2,0),ih-H))
    return img.crop((x,y,x+W,y+H))
def shade(img,side,strength=215,width=0.55):
    g=Image.new('L',(W,H),0); d=ImageDraw.Draw(g)
    for x in range(W):
        f=x/W if side=='right' else 1-x/W
        a=max(0,(f-(1-width))/width); d.line([(x,0),(x,H)],fill=int(strength*min(1,a*1.5)))
    return Image.composite(Image.new('RGB',(W,H),(8,10,14)),img,g)
def put(d,x,y,s,f,fill,side,stroke=7):
    w=d.textlength(s,font=f); xx=x if side=='left' else x-w
    d.text((xx,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0)); return w
def tag(d,x,y,s,side):
    f=ImageFont.truetype(INT,38); w=d.textlength(s,font=f); xx=x if side=='left' else x-w
    d.rectangle([xx-16,y,xx+w+16,y+60],fill=(200,30,30)); d.text((xx,y+6),s,font=f,fill=(255,255,255))

# E: OFFICIALLY THAI  (F-4E at Korat, 1970)
im=Image.open(P+'1970_176246932.jpg').convert('RGB')
r,g,b=im.split(); r=r.point(lambda v:min(255,int(v*1.10))); b=b.point(lambda v:int(v*0.92)); im=Image.merge('RGB',(r,g,b))
im=cover(im,0.47,0.47,1.12)
im=ImageEnhance.Brightness(im).enhance(1.12); im=ImageEnhance.Contrast(im).enhance(1.18); im=ImageEnhance.Color(im).enhance(1.2)
gm=Image.new('L',(W,H),0); gd=ImageDraw.Draw(gm)
for y in range(H):
    a=max(0,(y-H*0.5)/(H*0.5)); gd.line([(0,y),(W,y)],fill=int(235*min(1,a*1.3)))
im=Image.composite(Image.new('RGB',(W,H),(8,10,14)),im,gm)
d=ImageDraw.Draw(im)
f=ImageFont.truetype(BEB,215)
w1=d.textlength('OFFICIALLY ',font=f); w2=d.textlength('"THAI"',font=f); x=(W-w1-w2)/2
d.text((x,500),'OFFICIALLY ',font=f,fill=(255,255,255),stroke_width=7,stroke_fill=(0,0,0))
d.text((x+w1,500),'"THAI"',font=f,fill=(255,204,0),stroke_width=7,stroke_fill=(0,0,0))
im.save(OUT+'THUMB_E_officially_thai.jpg',quality=92)

# F: WERE YOU THERE?  (HH-53 maintenance, Udorn, 1968)
im=Image.open(P+'1968_176246808.jpg').convert('RGB')
r,g,b=im.split(); r=r.point(lambda v:min(255,int(v*1.18))); b=b.point(lambda v:int(v*0.86)); im=Image.merge('RGB',(r,g,b))
im=cover(im,0.46,0.42,1.0)
im=ImageEnhance.Brightness(im).enhance(1.15); im=ImageEnhance.Contrast(im).enhance(1.12)
im=shade(im,'right',215,0.52)
d=ImageDraw.Draw(im)
put(d,W-50,40,'WERE YOU',ImageFont.truetype(BEB,190),(255,255,255),'right')
put(d,W-50,215,'THERE?',ImageFont.truetype(BEB,270),(255,204,0),'right',8)
tag(d,W-50,560,'THAILAND 1968','right')
im.save(OUT+'THUMB_F_were_you_there.jpg',quality=92)
print('ok')
