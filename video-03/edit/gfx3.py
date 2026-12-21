import json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D='/tmp/claude-0/s/076769440730/scratchpad/'; O=D+'v3/gfx/out/'
W,H=1920,1080; F='/usr/share/fonts/opentype/inter/'
def font(sz,w='SemiBold'): return ImageFont.truetype(F+f'Inter-{w}.otf',sz)
BG=(12,12,12); TXT=(236,232,222); ACC=(232,184,74); GREY=(160,158,150)
def card(name,lines,bg=BG):
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    tot=sum(sz*1.35 for _,sz,_,_ in lines); y=H/2-tot/2
    for t,sz,w,col in lines:
        y+=sz*1.35/2; d.text((W/2,y),t,font=font(sz,w),fill=col,anchor='mm'); y+=sz*1.35/2
    im.save(O+name+'.png')
L=lambda t,sz=64,w='SemiBold',col=TXT:(t,sz,w,col)

card('c01_tsn',[L('Tan Son Nhut Air Base, 1966',52,'SemiBold',GREY),L('',8),L('1,600',150,'Bold',ACC),L('takeoffs and landings a day',58,'SemiBold'),L('one every 54 seconds',58,'SemiBold'),L('',18),L('Defense Department newsfilm release 197-66, September 1966',34,'Medium',GREY)])
card('c02_showers',[L('“Many flowers',96,'Bold'),L('but no hot showers.”',96,'Bold'),L('',22),L('Saying at Bien Hoa Air Base, 1966',46,'SemiBold',ACC),L('Recorded in the official Air Force history (Schlight, 1988)',34,'Medium',GREY)])
card('c03_phanrang',[L('Phan Rang Air Base, 1966',58,'SemiBold'),L('',10),L('March: 118 airmen',84,'Bold'),L('September: over 4,500',84,'Bold',ACC),L('',18),L('Official Air Force history (Schlight, 1988)',34,'Medium',GREY)])
card('c04_mail',[L('2,470 tons',130,'Bold',ACC),L('of Christmas mail flown to Vietnam',58,'SemiBold'),L('26 November to 21 December 1966',46,'Medium'),L('',18),L('Defense Department newsfilm release 309-66, December 1966',34,'Medium',GREY)])
card('c05_pay',[L('$65 a month',110,'Bold',ACC),L('combat pay',58,'SemiBold'),L('',22),L('Enlisted pay free of income tax',50,'Medium'),L('10% interest on savings, when US banks paid about 4%',50,'Medium'),L('',18),L('Official Air Force history (Schlight, 1988)',34,'Medium',GREY)])
card('c06_58000',[L('58,000',150,'Bold',ACC),L('Air Force people in South Vietnam, early 1968',56,'SemiBold'),L('about 11% of the Americans there',50,'Medium'),L('',18),L('Official Air Force history (Schlight, 1988)',34,'Medium',GREY)])
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
f=font(132,'Bold'); t='ONE DAY ON THE BASE'
for dx,dy in ((4,4),(0,0)): d.text((W/2+dx,H*0.78+dy),t,font=f,fill=(0,0,0,200) if dx else TXT+(255,),anchor='mm')
d.text((W/2+2,H*0.78+112),'Vietnam, 1966 · from the Air Force film “A Day in Vietnam”',font=font(44,'Medium'),fill=(0,0,0,200),anchor='mm')
d.text((W/2,H*0.78+110),'Vietnam, 1966 · from the Air Force film “A Day in Vietnam”',font=font(44,'Medium'),fill=ACC+(255,),anchor='mm')
im.save(O+'ov_title.png')
bg=Image.open(D+'v3/gfx/es_src.png').convert('RGB').resize((1920,1440),Image.LANCZOS).crop((0,180,1920,1260))
bg=ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(5))).enhance(0.45); d=ImageDraw.Draw(bg)
d.text((960,105),'Which base? What was your job?',font=font(72,'Bold'),fill=(240,236,226),anchor='mm')
d.text((960,185),'And what time did your shift start?',font=font(42,'Medium'),fill=(232,190,90),anchor='mm')
VX0,VY0,VX1,VY1=150,330,990,802; CX,CY,R=1470,566,170
d.text(((VX0+VX1)/2,VY0-40),'WATCH NEXT',font=font(30,'SemiBold'),fill=(220,220,220),anchor='mm')
d.text((CX,CY+R+36),'SUBSCRIBE',font=font(30,'SemiBold'),fill=(220,220,220),anchor='mm')
d.text((960,1020),'FLIGHT LINE YEARS',font=font(26,'Bold'),fill=(200,200,200),anchor='mm')
bg.save(O+'c07_endscreen.png')
p=bg.copy(); q=ImageDraw.Draw(p); q.rectangle((VX0,VY0,VX1,VY1),outline=(255,0,0),width=3); q.ellipse((CX-R,CY-R,CX+R,CY+R),outline=(255,0,0),width=3); p.save(D+'v3/gfx/endscreen_preview.jpg')
# ---- South Vietnam maps
topo=json.load(open(D+'mapdata/package/countries-10m.json')); sc=topo['transform']['scale']; tr=topo['transform']['translate']
arcs=[]
for a in topo['arcs']:
    x=y=0; pts=[]
    for dx,dy in a: x+=dx;y+=dy; pts.append((x*sc[0]+tr[0], y*sc[1]+tr[1]))
    arcs.append(pts)
def arc(i): return arcs[i] if i>=0 else arcs[~i][::-1]
def rings(g):
    out=[]; polys=[g['arcs']] if g['type']=='Polygon' else g['arcs']
    for poly in polys:
        for ring in poly:
            pts=[]
            for i in ring: pts+=arc(i)
            out.append(pts)
    return out
LAT0,LAT1=8.2,17.6; LONC=106.2
KY=H/(LAT1-LAT0); KX=KY*math.cos(math.radians(13))
def P(lon,lat): return (W/2+(lon-LONC)*KX,(LAT1-lat)*KY)
SEA=(18,27,36); LAND=(58,64,66); SVN=(120,104,74); BORDER=(150,150,140)
def base():
    im=Image.new('RGB',(W,H),SEA); d=ImageDraw.Draw(im)
    for g in topo['objects']['countries']['geometries']:
        if 'arcs' not in g: continue
        for r in rings(g):
            if not any(95<lon<120 and 0<lat<25 for lon,lat in r): continue
            lat_ok=sum(1 for lon,lat in r if lat<17.0)/len(r)
            nm=g.get('properties',{}).get('name','')
            d.polygon([P(*p) for p in r],fill=LAND)
    for g in topo['objects']['countries']['geometries']:
        if 'arcs' not in g: continue
        for r in rings(g):
            if not any(95<lon<120 and 0<lat<25 for lon,lat in r): continue
            d.line([P(*p) for p in r]+[P(*r[0])],fill=BORDER,width=2)
    x0,y0=P(106.55,17.0); x1,y1=P(107.15,17.0)
    for k in range(0,int(x1-x0),10): d.line([(x0+k,y0),(min(x0+k+6,x1),y0)],fill=TXT,width=3)
    return im,d
def label(d,t,xy,sz=30,col=TXT,anchor='lm',w='SemiBold'):
    x,y=xy; f=font(sz,w); d.text((x+2,y+2),t,font=f,fill=(0,0,0),anchor=anchor); d.text((x,y),t,font=f,fill=col,anchor=anchor)
B={'Da Nang':(108.20,16.04,'r'),'Pleiku':(108.02,13.98,'l'),'Phu Cat':(109.04,13.95,'r'),'Tuy Hoa':(109.30,13.10,'r'),'Nha Trang':(109.19,12.23,'r'),'Cam Ranh Bay':(109.22,11.99,'r'),'Phan Rang':(108.95,11.63,'r'),'Bien Hoa':(106.82,10.98,'r'),'Tan Son Nhut':(106.66,10.82,'l'),'Binh Thuy':(105.71,10.08,'l')}
def svn(name,hl=(),title='Air bases in this video, 1966',dim=False):
    im,d=base()
    for t,ll in [('SOUTH\nVIETNAM',(107.1,13.0)),('CAMBODIA',(104.6,12.6)),('LAOS',(105.9,16.2)),('THAILAND',(101.6,14.8))]:
        x,y=P(*ll); f=font(40,'Bold'); d.multiline_text((x+2,y+2),t,font=f,fill=(0,0,0),anchor='mm',align='center'); d.multiline_text((x,y),t,font=f,fill=(225,220,205),anchor='mm',align='center')
    x,y=P(106.70,10.77); d.rectangle([x-5,y+14,x+5,y+24],fill=TXT)
    label(d,'Saigon',(x+12,y+24),sz=24,w='Medium')
    for nm,(lon,lat,side) in B.items():
        on=(not hl) or nm in hl
        if dim and not on: continue
        x,y=P(lon,lat); r=11 if on else 7; col=ACC if on else (150,140,120)
        d.ellipse([x-r,y-r,x+r,y+r],fill=col,outline=(0,0,0),width=3)
        if on or not hl: label(d,nm,(x+18,y) if side=='r' else (x-18,y),sz=34 if hl else 30,col=ACC if hl else TXT,anchor='lm' if side=='r' else 'rm')
    d.text((W/2,52),title,font=font(48,'Bold'),fill=TXT,anchor='mm')
    d.text((24,H-26),'Map: Natural Earth (public domain). Borders as today; dashed line = 1954 demarcation line. Base positions approximate.',font=font(20,'Regular'),fill=GREY,anchor='lm')
    im.save(O+name+'.png')
svn('m01_bases_1966',hl=('Tan Son Nhut','Bien Hoa','Cam Ranh Bay','Phan Rang'),title='The air bases in this video, 1966')
print('ok')
