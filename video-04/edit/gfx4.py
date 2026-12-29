import json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D='/tmp/claude-0/s/076769440730/scratchpad/'; O=D+'v4/gfx/out/'
W,H=1920,1080; F='/usr/share/fonts/opentype/inter/'
def font(sz,w='SemiBold'): return ImageFont.truetype(F+f'Inter-{w}.otf',sz)
BG=(12,12,12); TXT=(236,232,222); ACC=(232,184,74); GREY=(160,158,150); RED=(214,92,72)
def card(name,lines,bg=BG):
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    tot=sum(sz*1.35 for _,sz,_,_ in lines); y=H/2-tot/2
    for t,sz,w,col in lines:
        y+=sz*1.35/2; d.text((W/2,y),t,font=font(sz,w),fill=col,anchor='mm'); y+=sz*1.35/2
    im.save(O+name+'.png')
    # overlay version: the same text over a dark translucent veil, for use on moving footage
    ov=Image.new('RGBA',(W,H),(6,6,6,150))
    veil=Image.new('L',(W,H),0); vd=ImageDraw.Draw(veil)
    vd.rounded_rectangle([W*0.08,H/2-tot/2-60,W*0.92,H/2+tot/2+60],radius=30,fill=95)
    ov.paste((0,0,0,0),(0,0),None) if False else None
    dark=Image.new('RGBA',(W,H),(0,0,0,0)); dark.putalpha(veil.filter(ImageFilter.GaussianBlur(40)))
    ov=Image.alpha_composite(ov,dark); d=ImageDraw.Draw(ov); y=H/2-tot/2
    for t,sz,w,col in lines:
        y+=sz*1.35/2
        d.text((W/2+3,y+3),t,font=font(sz,w),fill=(0,0,0,200),anchor='mm')
        d.text((W/2,y),t,font=font(sz,w),fill=col+(255,),anchor='mm'); y+=sz*1.35/2
    ov.save(O+'o_'+name+'.png')
L=lambda t,sz=64,w='SemiBold',col=TXT:(t,sz,w,col)
SCH='Official Air Force history (Schlight, 1988)'; NAL='Official Air Force history (Nalty, 2000)'
card('c01_draft',[L('THE DRAFT',150,'Bold',ACC),L('1960s',70,'SemiBold'),L('',14),L('Enlist for four years, or wait to be drafted for two',46,'Medium',GREY)])
card('c02_half',[L('As many as',64,'SemiBold'),L('HALF',170,'Bold',ACC),L('of Air Force enlistments were pushed by the draft',54,'SemiBold'),L('',18),L('John T. Correll, Air Force Magazine, April 2008, on the Gates Commission',34,'Medium',GREY)])
card('c03_quote',[L('“Draft motivated volunteers',76,'Bold'),L('are willing to trade extra time',76,'Bold'),L('in uniform for preferred service.”',76,'Bold'),L('',22),L('President’s Commission on an All-Volunteer Armed Force, 1970',42,'SemiBold',ACC),L('The same report: “the Air Force has never used the draft.”',36,'Medium',GREY)])
card('c04_94000',[L('Early 1968',56,'SemiBold',GREY),L('',6),L('58,000',140,'Bold',ACC),L('Air Force people in South Vietnam',54,'SemiBold'),L('',14),L('about 36,000',96,'Bold',ACC),L('more in Thailand',54,'SemiBold'),L('',18),L(SCH+'; video 1 research',32,'Medium',GREY)])
card('c05_thai',[L('9 March 1967',100,'Bold',ACC),L('US first officially admits strikes on North Vietnam',52,'SemiBold'),L('from bases in Thailand',52,'SemiBold'),L('',22),L('Late 1967: 4 of every 5 Air Force strikes on the North flew from Thailand',42,'Medium'),L('',16),L('Time magazine, 1967; video 1 research',32,'Medium',GREY)])
card('c06_udorn',[L('Udorn, Thailand',56,'SemiBold',GREY),L('26 July 1968',110,'Bold',ACC),L('About two dozen guerrillas get in where there is no fence',52,'SemiBold'),L('An F-4 and a C-141 damaged · a Thai guard killed · 4 Americans wounded',42,'Medium'),L('',16),L('Official Air Force history; video 1 research',32,'Medium',GREY)])
card('c07_phanrang',[L('Phan Rang Air Base, 1966',58,'SemiBold'),L('',10),L('March: 118 airmen',84,'Bold'),L('September: over 4,500',84,'Bold',ACC),L('',18),L(SCH,34,'Medium',GREY)])
card('c08_1970',[L('1970',130,'Bold',ACC),L('Phan Rang hit 11 times by rockets or grenades',54,'SemiBold'),L('Phu Cat: one barrage of 10 rockets · 1 killed, 15 wounded',48,'Medium'),L('',18),L(NAL,34,'Medium',GREY)])
card('c09_tsn',[L('Tan Son Nhut Air Base, 1966',58,'SemiBold'),L('',10),L('January: 7,780 airmen',84,'Bold'),L('December: over 15,000',84,'Bold',ACC),L('',18),L(SCH,34,'Medium',GREY)])
card('c10_thule',[L('Thule Air Base, Greenland',58,'SemiBold'),L('',10),L('750 miles north of the Arctic Circle',60,'SemiBold',ACC),L('Months without sunrise',60,'SemiBold'),L('207 mph wind recorded, 1972',60,'SemiBold'),L('',18),L('Wikipedia, citing Air Force and Danish records',32,'Medium',GREY)])
card('c11_hobo',[L('21 January 1968',110,'Bold',ACC),L('B-52G, call sign HOBO 28',58,'SemiBold'),L('four hydrogen bombs aboard',58,'SemiBold'),L('crashed on the sea ice 7.5 miles from Thule',50,'Medium'),L('',18),L('No nuclear blast. Radioactive material scattered on the ice.',38,'Medium',GREY)])
card('c12_crested',[L('Project Crested Ice',90,'Bold',ACC),L('700 American and Danish personnel',54,'SemiBold'),L('Average −40°F, down to −76°F · winds to 89 mph',50,'Medium'),L('Nine months of work',50,'Medium'),L('',18),L('Wikipedia, citing Strategic Air Command history',32,'Medium',GREY)])
card('c13_pueblo',[L('23 January 1968',84,'Bold',ACC),L('North Korea seizes USS Pueblo',52,'SemiBold'),L('',12),L('26 January',84,'Bold',ACC),L('8 Air National Guard fighter squadrons mobilized',52,'SemiBold'),L('',12),L('30 January',84,'Bold',ACC),L('The Tet offensive begins',52,'SemiBold'),L('',16),L(NAL,32,'Medium',GREY)])
card('c14_guard',[L('Guard F-100 squadrons sent to Vietnam, 1968',54,'SemiBold',GREY),L('',12),L('Denver  →  Phan Rang',72,'Bold'),L('Sioux City  →  Phu Cat',72,'Bold'),L('Albuquerque  →  Tuy Hoa',72,'Bold',ACC),L('Niagara Falls  →  Tuy Hoa',72,'Bold',ACC),L('',16),L(NAL,32,'Medium',GREY)])
card('c15_turnkey',[L('Tuy Hoa Air Base',58,'SemiBold'),L('5½ months',150,'Bold',ACC),L('from contract to operations',58,'SemiBold'),L('“a strip of sand six months before”',50,'Medium'),L('',18),L('Defense Department newsfilm release 317-66, 1966',32,'Medium',GREY)])
card('c16_bh65',[L('Bien Hoa Air Base',58,'SemiBold'),L('May 1965',120,'Bold',ACC),L('28 Americans killed',64,'SemiBold'),L('10 of the squadron’s 18 B-57s destroyed',54,'Medium'),L('',18),L(SCH,32,'Medium',GREY)])
card('c17_bhlist',[L('Bien Hoa',64,'SemiBold',GREY),L('',10),L('1964  mortars',80,'Bold'),L('1965  explosion',80,'Bold'),L('1968  Tet',80,'Bold'),L('1970  rockets',80,'Bold',ACC)])
card('c18_rockets',[L('27 February 1967',100,'Bold',ACC),L('more than 50 rockets',72,'Bold'),L('in one minute',72,'Bold'),L('',18),L('Da Nang Air Base · official Marine Corps history, via Wikipedia',34,'Medium',GREY)])
card('c19_rocketcity',[L('ROCKET CITY',190,'Bold',ACC),L('Da Nang Air Base',64,'SemiBold'),L('',14),L('The nickname veterans still use',40,'Medium',GREY)])
card('c21_1975',[L('29 April 1975',110,'Bold',ACC),L('Rockets hit Tan Son Nhut',60,'SemiBold'),L('A C-130 waiting for evacuees set on fire',50,'Medium'),L('The end of fixed-wing flights in the evacuation of Saigon',46,'Medium'),L('',18),L(NAL,32,'Medium',GREY)])
card('c22_danang_later',[L('Da Nang Air Base',58,'SemiBold',GREY),L('',8),L('Tet 1968  ·  55 rockets in 20 minutes',62,'Bold'),L('1970  ·  five barrages',62,'Bold'),L('1971  ·  six barrages',62,'Bold'),L('August 1972  ·  43 rockets',62,'Bold',ACC),L('',16),L('Official Air Force history (Nalty, 2000); Wikipedia',32,'Medium',GREY)])
card('c23_hardhead',[L('From 1961',100,'Bold',ACC),L('nuclear-armed B-52s secretly took turns',56,'SemiBold'),L('circling high above Thule',56,'SemiBold'),L('to keep its missile-warning radar in sight',48,'Medium'),L('',18),L('Wikipedia, citing declassified US documents',32,'Medium',GREY)])
# title overlay and number overlays
def ov(name,big,small,top=None,y=0.78,bs=132):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    band=Image.new('RGBA',(W,int(H*0.36)),(0,0,0,0)); bd=ImageDraw.Draw(band)
    for k in range(band.height): bd.line([(0,k),(W,k)],fill=(0,0,0,int(170*k/band.height)))
    im.alpha_composite(band,(0,H-band.height))
    yy=H*y
    if top:
        d.text((W/2+3,yy-bs*0.85+3),top,font=font(46,'Bold'),fill=(0,0,0,220),anchor='mm'); d.text((W/2,yy-bs*0.85),top,font=font(46,'Bold'),fill=ACC+(255,),anchor='mm')
    f=font(bs,'Bold')
    d.text((W/2+4,yy+4),big,font=f,fill=(0,0,0,220),anchor='mm'); d.text((W/2,yy),big,font=f,fill=TXT+(255,),anchor='mm')
    if small:
        d.text((W/2+2,yy+bs*0.78+2),small,font=font(44,'Medium'),fill=(0,0,0,220),anchor='mm'); d.text((W/2,yy+bs*0.78),small,font=font(44,'Medium'),fill=ACC+(255,),anchor='mm')
    im.save(O+name+'.png')
ov('ov_title','7 PLACES THE AIR FORCE SENT YOU','If you joined to beat the draft · real footage, 1957–1972',bs=104)
for n,big,small in [(7,'THAILAND','The bases that officially weren’t there'),(6,'THE SAND BASES','Cam Ranh Bay · Phan Rang · Phu Cat · Pleiku'),(5,'TAN SON NHUT','The busiest airfield in the world'),(4,'THULE, GREENLAND','The top of the world'),(3,'TUY HOA','And the men who joined the Guard'),(2,'BIEN HOA','Hit early, and hit often'),(1,'DA NANG','Rocket City')]:
    ov(f'ov_n{n}',big,small,top=f'NUMBER {n}')
# end screen
bg=Image.open(D+'v4/gfx/es_src.png').convert('RGB').resize((1920,1440),Image.LANCZOS).crop((0,180,1920,1260))
bg=ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(5))).enhance(0.42); d=ImageDraw.Draw(bg)
d.text((960,105),'Did you join to beat the draft?',font=font(72,'Bold'),fill=(240,236,226),anchor='mm')
d.text((960,185),'Where did they send you? Tell us in the comments.',font=font(42,'Medium'),fill=(232,190,90),anchor='mm')
VX0,VY0,VX1,VY1=150,330,990,802; CX,CY,R=1470,566,170
d.text(((VX0+VX1)/2,VY0-40),'WATCH NEXT',font=font(30,'SemiBold'),fill=(220,220,220),anchor='mm')
d.text((CX,CY+R+36),'SUBSCRIBE',font=font(30,'SemiBold'),fill=(220,220,220),anchor='mm')
d.text((960,1020),'FLIGHT LINE YEARS',font=font(26,'Bold'),fill=(200,200,200),anchor='mm')
bg.save(O+'c20_endscreen.png')
p=bg.copy(); q=ImageDraw.Draw(p); q.rectangle((VX0,VY0,VX1,VY1),outline=(255,0,0),width=3); q.ellipse((CX-R,CY-R,CX+R,CY+R),outline=(255,0,0),width=3); p.save(D+'v4/gfx/endscreen_preview.jpg')
# ---- maps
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
SEA=(18,27,36); LAND=(58,64,66); HL=(120,104,74); BORDER=(150,150,140)
def label(d,t,xy,sz=30,col=TXT,anchor='lm',w='SemiBold'):
    x,y=xy; f=font(sz,w); d.text((x+2,y+2),t,font=f,fill=(0,0,0),anchor=anchor); d.text((x,y),t,font=f,fill=col,anchor=anchor)
def mapimg(P,box,hl_names=()):
    lo0,lo1,la0,la1=box
    im=Image.new('RGB',(W,H),SEA); d=ImageDraw.Draw(im)
    geos=[g for g in topo['objects']['countries']['geometries'] if 'arcs' in g]
    for g in geos:
        nm=g.get('properties',{}).get('name','')
        for r in rings(g):
            if not any(lo0-5<lon<lo1+5 and la0-5<lat<la1+5 for lon,lat in r): continue
            d.polygon([P(*p) for p in r],fill=HL if nm in hl_names else LAND)
    for g in geos:
        for r in rings(g):
            if not any(lo0-5<lon<lo1+5 and la0-5<lat<la1+5 for lon,lat in r): continue
            d.line([P(*p) for p in r]+[P(*r[0])],fill=BORDER,width=2)
    return im,d
def dot(d,P,nm,lon,lat,side,on=True,sz=34):
    x,y=P(lon,lat); r=11 if on else 7; col=ACC if on else (150,140,120)
    d.ellipse([x-r,y-r,x+r,y+r],fill=col,outline=(0,0,0),width=3)
    label(d,nm,(x+18,y) if side=='r' else (x-18,y),sz=sz,col=ACC if on else TXT,anchor='lm' if side=='r' else 'rm')
def credit(d,t='Map: Natural Earth (public domain). Borders as today. Base positions approximate.'):
    d.rectangle([0,H-50,W,H],fill=(10,12,14)); d.text((24,H-26),t,font=font(20,'Regular'),fill=GREY,anchor='lm')
def titlebar(d,t):
    d.rectangle([0,0,W,104],fill=(10,12,14)); d.text((W/2,52),t,font=font(48,'Bold'),fill=TXT,anchor='mm')
# Southeast Asia: Thailand bases
LAT0,LAT1,LONC=8.6,21.2,102.8
KY=H/(LAT1-LAT0); KX=KY*math.cos(math.radians(14))
P1=lambda lon,lat:(W/2+(lon-LONC)*KX,(LAT1-lat)*KY)
im,d=mapimg(P1,(95,111,5,22),('Thailand',))
for t,ll in [('THAILAND',(100.2,16.4)),('LAOS',(102.6,19.6)),('CAMBODIA',(104.9,12.7)),('SOUTH\nVIETNAM',(107.6,13.6))]:
    x,y=P1(*ll); d.multiline_text((x,y),t,font=font(38,'Bold'),fill=(225,220,205),anchor='mm',align='center')
for nm,lon,lat,s in [('Takhli',100.35,15.28,'l'),('Korat',102.08,14.93,'l'),('Ubon',104.87,15.25,'r'),('Udorn',102.79,17.39,'l'),('Nakhon Phanom',104.64,17.38,'r'),('U-Tapao',101.0,12.68,'l')]:
    dot(d,P1,nm,lon,lat,s)
titlebar(d,'The American air bases in Thailand, 1968'); credit(d); im.save(O+'m01_thailand.png')
# South Vietnam maps
LAT0,LAT1,LONC=8.0,18.3,106.2
KY=H/(LAT1-LAT0); KX=KY*math.cos(math.radians(13))
P2=lambda lon,lat:(W/2+(lon-LONC)*KX,(LAT1-lat)*KY)
B={'Da Nang':(108.20,16.04,'r'),'Pleiku':(108.02,13.98,'l'),'Phu Cat':(109.04,13.95,'r'),'Tuy Hoa':(109.30,13.10,'r'),'Cam Ranh Bay':(109.22,11.99,'r'),'Phan Rang':(108.95,11.63,'r'),'Bien Hoa':(106.82,10.98,'r'),'Tan Son Nhut':(106.66,10.82,'l')}
def svn(name,hl,title):
    im,d=mapimg(P2,(100,112,8,18))
    x0,y0=P2(106.55,17.0); x1,y1=P2(107.15,17.0)
    for k in range(0,int(x1-x0),10): d.line([(x0+k,y0),(min(x0+k+6,x1),y0)],fill=TXT,width=3)
    for t,ll in [('SOUTH\nVIETNAM',(107.1,13.0)),('CAMBODIA',(104.6,12.6)),('LAOS',(105.9,16.2)),('THAILAND',(101.6,14.8))]:
        x,y=P2(*ll); d.multiline_text((x,y),t,font=font(40,'Bold'),fill=(225,220,205),anchor='mm',align='center')
    x,y=P2(106.70,10.77); d.rectangle([x-5,y+14,x+5,y+24],fill=TXT); label(d,'Saigon',(x+12,y+24),sz=24,w='Medium')
    for nm,(lon,lat,side) in B.items(): dot(d,P2,nm,lon,lat,side,on=nm in hl,sz=34 if nm in hl else 28)
    titlebar(d,title); credit(d,'Map: Natural Earth (public domain). Borders as today; dashed line = 1954 demarcation line. Base positions approximate.'); im.save(O+name+'.png')
svn('m02_sandbases',('Cam Ranh Bay','Phan Rang','Phu Cat','Pleiku'),'The new bases, 1965–1966')
svn('m03_tuyhoa',('Tuy Hoa','Phan Rang','Phu Cat'),'Where the Guard F-100 squadrons went, 1968')
svn('m04_danang',('Da Nang',),'Da Nang, in the far north of South Vietnam')
# Greenland
LAT0,LAT1,LONC=58,84,-42
KY=H/(LAT1-LAT0); KX=KY*math.cos(math.radians(72))
P3=lambda lon,lat:(W/2+(lon-LONC)*KX,(LAT1-lat)*KY)
im,d=mapimg(P3,(-80,-5,55,85),('Greenland',))
y=P3(0,66.56)[1]
for k in range(0,W,22): d.line([(k,y),(k+12,y)],fill=(170,190,210),width=2)
label(d,'Arctic Circle',(30,y-22),sz=26,col=(170,190,210),w='Medium')
x,y=P3(-41,72); d.text((x,y),'GREENLAND',font=font(48,'Bold'),fill=(225,220,205),anchor='mm')
x,y=P3(-63,63.5); d.text((x,y),'CANADA',font=font(36,'Bold'),fill=(200,196,184),anchor='mm')
dot(d,P3,'Thule Air Base',-68.7,76.53,'r',sz=40)
titlebar(d,'Thule Air Base, Greenland'); credit(d,'Map: Natural Earth (public domain). Simple projection; distances near the pole are stretched.'); im.save(O+'m05_greenland.png')
print('ok')
