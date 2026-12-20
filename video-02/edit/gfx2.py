import json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D='/tmp/claude-0/s/076769440730/scratchpad/'; O=D+'v2/gfx/out/'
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
card('c01_bienhoa',[L('Bien Hoa Air Base, South Vietnam',60,'Medium'),L('31 January 1968',96,'Bold',ACC)])
card('c02_nalty',[L('“A sentry dog detected',84,'Bold'),L('the presence of the enemy.”',84,'Bold'),L('',24),L('Air War over South Vietnam, 1968–1975 · official Air Force history (2000)',36,'Medium',GREY)])
card('c03_1965',[L('Summer 1965',96,'Bold',ACC),L('The first 40 Air Force sentry dog teams arrive in Vietnam',52,'SemiBold'),L('a 120-day trial',44,'Medium',GREY)])
card('c04_wanted',[L('German Shepherds wanted',84,'Bold',ACC),L('1 to 3 years old  ·  at least 60 lb  ·  at least 23 in at the shoulder',48,'SemiBold'),L('Male, or spayed female',44,'Medium'),L('',20),L('Summary of Defense Department newsfilm release 159-65, August 1965',34,'Medium',GREY)])
card('c05_cloak',[L('“The sentry dog and handler work at night',66,'Bold'),L('to counter the cloak of darkness',66,'Bold'),L('so useful to the enemy.”',66,'Bold'),L('',22),L('U.S. Air Force film, 1968',38,'Medium',GREY)])
card('c06_vigil',[L('“Actual patrols are usually performed at night,',60,'Bold'),L('when the enemy is most likely to attempt',60,'Bold'),L('an infiltration and attack.”',60,'Bold'),L('',22),L('Defense Department newsfilm release 248-65, December 1965',36,'Medium',GREY)])
card('c07_nemo',[L('NEMO  A534',120,'Bold',ACC),L('Tan Son Nhut Air Base  ·  4 December 1966',52,'SemiBold'),L('Handler: Airman Second Class Robert Throneburg, 377th Air Police Squadron',38,'Medium',GREY)])
card('c08_tet',[L('31 January 1968',96,'Bold',ACC),L('The Tet Offensive',64,'SemiBold'),L('Tan Son Nhut and Bien Hoa attacked the same night',44,'Medium',GREY)])
card('c09_tsn_stats',[L('Tan Son Nhut, 31 January 1968',52,'SemiBold',GREY),L('',10),L('Fewer than 250 US defenders at the cutting edge',54,'SemiBold'),L('4 Air Force security police killed, 11 wounded',54,'SemiBold'),L('13 US aircraft damaged · none destroyed',54,'Bold',ACC),L('',14),L('Source: official Air Force history (Nalty, 2000)',34,'Medium',GREY)])
card('c10_patrol',[L('Sentry dog',64,'Bold',ACC),L('one response: detect, then attack when released',46,'Medium'),L('',30),L('Patrol dog',64,'Bold',ACC),L('works off the leash · can be called off · holds a suspect at bay',46,'Medium'),L('',20),L('Defense Department newsfilm release V-13-71, Nakhon Phanom, January 1971',34,'Medium',GREY)])
card('c11_va',[L('Served at a US or Royal Thai base in Thailand',56,'SemiBold'),L('9 January 1962 – 30 June 1976?',70,'Bold',ACC),L('',20),L('The VA presumes Agent Orange exposure under the PACT Act.',44,'Medium'),L('Details: VA.gov',44,'Medium',GREY)])
card('c12_numbers',[L('About 4,000 to 5,000',90,'Bold',ACC),L('US military dogs served in the Vietnam War',50,'SemiBold'),L('',24),L('About 200',90,'Bold',ACC),L('survived to leave Vietnam, reassigned to US bases overseas',50,'SemiBold'),L('',18),L('Estimates: no complete records were kept',36,'Medium',GREY)])
card('c13_2000',[L('2000',110,'Bold',ACC),L('A new US law lets retired military working dogs be adopted',52,'SemiBold')])
card('c14_fox',[L('“Of all the equipment and methods used',64,'Bold'),L('to detect an attacking enemy force,',64,'Bold'),L('the sentry dog has provided',64,'Bold'),L('the most sure, all-inclusive means.”',64,'Bold'),L('',22),L('Quoted in Air Base Defense in the Republic of Vietnam (Office of Air Force History, 1979)',34,'Medium',GREY)])
card('c15_1966',[L('1966',110,'Bold',ACC),L('The Air Police become the Security Police',58,'SemiBold')])
# title overlay (transparent)
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
f=font(132,'Bold'); t='THE NIGHT PERIMETER'
for dx,dy in ((4,4),(0,0)): d.text((W/2+dx,H*0.80+dy),t,font=f,fill=(0,0,0,200) if dx else TXT+(255,),anchor='mm')
d.text((W/2,H*0.80+110),'Air Force sentry dog teams, Vietnam and Thailand',font=font(44,'Medium'),fill=ACC+(255,),anchor='mm')
im.save(O+'ov_title.png')
# end screen: DIMOC silhouette background
bg=Image.open(D+'v2/gfx/es_src2.png').convert('RGB'); w,h=bg.size
bg=bg.resize((1920,int(h*1920/w)),Image.LANCZOS); top=(bg.size[1]-1080)//2; bg=bg.crop((0,max(0,top),1920,max(0,top)+1080)) if bg.size[1]>=1080 else bg.resize((1920,1080))
bg=ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(5))).enhance(0.45); d=ImageDraw.Draw(bg)
d.text((960,105),'Were you a handler?',font=font(72,'Bold'),fill=(240,236,226),anchor='mm')
d.text((960,185),"Which base, which year, and what was your dog's name?",font=font(38,'Medium'),fill=(232,190,90),anchor='mm')
VX0,VY0,VX1,VY1=150,330,990,802; CX,CY,R=1470,566,170
d.text(((VX0+VX1)/2,VY0-40),'WATCH NEXT',font=font(30,'SemiBold'),fill=(220,220,220),anchor='mm')
d.text((CX,CY+R+36),'SUBSCRIBE',font=font(30,'SemiBold'),fill=(220,220,220),anchor='mm')
d.text((960,1020),'FLIGHT LINE YEARS',font=font(26,'Bold'),fill=(200,200,200),anchor='mm')
bg.save(O+'c16_endscreen.png')
p=bg.copy(); q=ImageDraw.Draw(p); q.rectangle((VX0,VY0,VX1,VY1),outline=(255,0,0),width=3); q.ellipse((CX-R,CY-R,CX+R,CY+R),outline=(255,0,0),width=3); p.save(D+'v2/gfx/endscreen_preview.jpg')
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
def svn(name,hl=(),title='US Air Force bases in South Vietnam, 1968',dim=False):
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
svn('m01_svn_bases')
svn('m02_bienhoa_tsn',hl=('Bien Hoa','Tan Son Nhut'),title='Saigon’s two big air bases')
svn('m03_binhthuy_pleiku',hl=('Binh Thuy','Pleiku'),title='Sentry dog teams still on patrol, end of 1970')
svn('m04_bienhoa',hl=('Bien Hoa',),title='Bien Hoa Air Base')
print('ok')
