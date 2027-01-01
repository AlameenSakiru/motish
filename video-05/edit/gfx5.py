# Video 5 graphics: fact cards (and see-through versions for moving film), number titles with the
# "how far from the base" line, maps, documents, the marked Kham Duc photograph, end screen.
import json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
D='/tmp/claude-0/s/610212066254/scratchpad/'; O=D+'gfx/out/'; PH=D+'ph/'
W,H=1920,1080; F='/usr/share/fonts/opentype/inter/'
def font(sz,w='SemiBold'): return ImageFont.truetype(F+f'Inter-{w}.otf',sz)
TXT=(236,232,222); ACC=(232,184,74); GREY=(170,168,160); RED=(226,92,72)
def card(name,lines):
    tot=sum(sz*1.35 for _,sz,_,_ in lines)
    ov=Image.new('RGBA',(W,H),(6,6,6,150)); veil=Image.new('L',(W,H),0)
    ImageDraw.Draw(veil).rounded_rectangle([W*0.08,H/2-tot/2-60,W*0.92,H/2+tot/2+60],radius=30,fill=95)
    dark=Image.new('RGBA',(W,H),(0,0,0,0)); dark.putalpha(veil.filter(ImageFilter.GaussianBlur(40)))
    ov=Image.alpha_composite(ov,dark); d=ImageDraw.Draw(ov); y=H/2-tot/2
    for t,sz,w,col in lines:
        f=font(sz,w)
        while d.textlength(t,font=f)>1700: sz-=2; f=font(sz,w)
        y+=sz*1.35/2; d.text((W/2+3,y+3),t,font=f,fill=(0,0,0,200),anchor='mm'); d.text((W/2,y),t,font=f,fill=col+(255,),anchor='mm'); y+=sz*1.35/2
    ov.save(O+'o_'+name+'.png')
L=lambda t,sz=64,w='SemiBold',col=TXT:(t,sz,w,col)
S=lambda t:L(t,32,'Medium',GREY)
G=L('',18)
FOX='Official Air Force history of base defense (Fox, 1979)'; BOW='Official Air Force history of airlift (Bowers, 1983)'; AFH='Air Force Heroes in Vietnam (Air University, 1979)'; TIL='Official Air Force history of rescue (Tilford, 1980)'; SCH='Official Air Force history (Schlight, 1988)'; CHE='U.S. Air Force CHECO study, January 1969'
card('draft',[L('“Draft motivated volunteers',76,'Bold'),L('are willing to trade extra time',76,'Bold'),L('in uniform for preferred service.”',76,'Bold'),G,L('President’s Commission on an All-Volunteer Armed Force, 1970',42,'SemiBold',ACC)])
card('hottest',[L('Cam Ranh Bay, 1967',56,'SemiBold',GREY),L('200 men',140,'Bold',ACC),L('From pistol bullets to 3,000-pound bombs',58),L('The Pentagon called them the “hottest” items',50,'Medium'),G,S('Defense Department newsfilm release 280-67, September 1967')])
card('bh65',[L('Bien Hoa Air Base',60),L('May 1965',130,'Bold',ACC),L('A Sunday, 8:15 in the morning',60),G,S(SCH)])
card('bh65b',[L('28 Americans killed',104,'Bold',ACC),L('about 100 hurt',70),L('Cause: one faulty fuze',60),G,S(SCH)])
card('redhorse',[L('RED HORSE',170,'Bold',RED),L('554th “Penny Short” · Phan Rang',56),L('555th “Triple Nickel” · Cam Ranh Bay',56),G,S('Defense Department newsfilm release 233-66, October 1966')])
card('nhatrang',[L('Nha Trang, July to December 1966',56,'SemiBold',GREY),L('22 major projects',120,'Bold',ACC),L('roads · wells · workshops · barracks',60),G,S(SCH)])
card('training',[L('Training for base defense, 1965 to early 1966',54,'SemiBold',GREY),L('A few hours',110,'Bold',ACC),L('on the M16 rifle',60),L('A 15-minute tape',110,'Bold',ACC),L('about Southeast Asia',60),G,S(FOX)])
card('scouts',[L('Bien Hoa, early May 1967',56,'SemiBold',GREY),L('3 scouts',140,'Bold',ACC),L('1 submachine gun · 1 pistol · 1 grenade',58),L('and a map drawn from photographs',58),G,S('From the captured man’s own account · '+FOX)])
card('orders',[L('Their orders',60,'SemiBold',GREY),L('Count the cargo planes',92,'Bold',ACC),L('Find out what is in the barrels',92,'Bold',ACC),G,S(FOX)])
card('may12',[L('12 May 1967',140,'Bold',ACC),L('“the devastating standoff attack”',66),L('on Bien Hoa Air Base',56,'Medium'),G,S(FOX)])
card('romad',[L('ROMAD',190,'Bold',ACC),L('Radio Operator, Maintainer And Driver',72),G,S('National Museum of the U.S. Air Force')])
card('delta',[L('Mekong Delta · one operation',56,'SemiBold',GREY),L('6 weeks',140,'Bold',ACC),L('resupplied only by helicopter',60),L('about 4 air strikes a day',60),G,S(CHE)])
card('seventy',[L('Late 1968',56,'SemiBold',GREY),L('about 70 places',140,'Bold',ACC),L('where the Air Force controlled strikes from',58),L('the field in Southeast Asia',58),G,S(CHE)])
card('wearisome',[L('“wearisome and sometimes',84,'Bold'),L('especially dangerous”',84,'Bold'),G,S(BOW+', on the early C-123 crews')])
card('levitow',[L('Airman First Class',52,'SemiBold',GREY),L('John L. Levitow',120,'Bold',ACC),L('Age 23 · about 180 combat missions',58),L('3rd Special Operations Squadron · Spooky 71',48,'Medium'),G,S(AFH+' · Ballard (1982)')])
card('flare',[L('The flare',56,'SemiBold',GREY),L('3 feet long · 27 pounds',92,'Bold'),L('20 seconds after the pin is pulled',66),L('4,000 degrees',130,'Bold',ACC),G,S(AFH)])
card('rounds',[L('19,000+',190,'Bold',ACC),L('rounds of live ammunition in the cabin',64),G,S(AFH)])
card('holes',[L('3,500+',190,'Bold',ACC),L('holes in the aircraft',70),L('8 men on board, all alive',58,'Medium'),G,S(AFH)])
card('mohlev',[L('Medal of Honor',110,'Bold',ACC),L('presented in 1970',56,'Medium'),L('The lowest-ranking airman ever to receive it',60),G,S('Official Air Force history of gunships (Ballard, 1982)')])
card('mday',[L('12 May 1968',140,'Bold',ACC),L('Mother’s Day',70),L('Kham Duc, South Vietnam',56,'Medium',GREY)])
card('backin',[L('The order',56,'SemiBold',GREY),L('GO BACK IN',170,'Bold',RED),G,S(BOW)])
card('silence',[L('“stunned radio silence”',110,'Bold',ACC),G,S(BOW)])
card('three',[L('Major John Gallagher',78,'Bold'),L('Technical Sergeant Mort Freedman',78,'Bold'),L('Sergeant Jim Lundie',78,'Bold'),G,L('11 magazines between them',64,'SemiBold',ACC),G,S(AFH)])
card('quote',[L('“We figured no one would come back',72,'Bold'),L('and we had two choices.',72,'Bold'),L('Either be taken prisoner or fight it out.”',72,'Bold'),G,L('Technical Sergeant Mort Freedman',46,'SemiBold',ACC),S(AFH)])
card('pj',[L('Diver',84,'Bold'),L('Medical technician',84,'Bold'),L('Parachutist',84,'Bold'),L('Small arms expert',84,'Bold',ACC),G,S(TIL)])
card('hackney',[L('Airman First Class',50,'SemiBold',GREY),L('Duane Hackney',130,'Bold',ACC),L('North Vietnam · February 1967',60),G,S(TIL)])
card('cammy',[L('11 April 1966',140,'Bold',ACC),L('Near Cam My, South Vietnam',66),G,S('Medal of Honor citation')])
card('mohpits',[L('Air Force Cross, 1966',80,'Bold'),L('Medal of Honor, 8 December 2000',80,'Bold',ACC),G,S(TIL+' · U.S. Air Force')])
card('saved',[L('3,883',230,'Bold',ACC),L('lives saved by Air Force rescue in Southeast Asia',62),G,S(TIL)])
# --- titles, with the distance line
def band(h=0.42):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); b=Image.new('RGBA',(W,int(H*h)),(0,0,0,0)); bd=ImageDraw.Draw(b)
    for k in range(b.height): bd.line([(0,k),(W,k)],fill=(0,0,0,int(205*min(1,1.25*k/b.height))))
    im.alpha_composite(b,(0,H-b.height)); return im
def t(d,xy,s,f,c,a='mm',o=3): d.text((xy[0]+o,xy[1]+o),s,font=f,fill=(0,0,0,220),anchor=a); d.text(xy,s,font=f,fill=c+(255,),anchor=a)
def ov(name,big,small,top=None,bs=118,pos=None):
    im=band(); d=ImageDraw.Draw(im); y=790
    if top: t(d,(W/2,y-96),top,font(46,'Bold'),ACC)
    t(d,(W/2,y),big,font(bs,'Bold'),TXT,o=4)
    t(d,(W/2,y+88),small,font(42,'Medium'),ACC)
    if pos is not None:
        x0,x1,yy=560,1360,958
        d.line([(x0,yy),(x1,yy)],fill=(255,255,255,120),width=5)
        x=x0+(x1-x0)*pos; d.line([(x0,yy),(x,yy)],fill=ACC+(255,),width=7)
        for k in range(7): q=x0+(x1-x0)*k/6; d.ellipse([q-6,yy-6,q+6,yy+6],fill=(210,210,205,255))
        d.ellipse([x-16,yy-16,x+16,yy+16],fill=ACC+(255,),outline=(0,0,0,255),width=3)
        t(d,(x0-30,yy),'THE FLIGHT LINE',font(28,'Bold'),TXT,'rm',2); t(d,(x1+30,yy),'THE JUNGLE FLOOR',font(28,'Bold'),TXT,'lm',2)
    im.save(O+name+'.png')
ov('title','7 JOBS THAT PUT YOU IN THE WAR ANYWAY','If you joined the Air Force to beat the draft · real footage',bs=76)
for n,b,s in [(7,'WEAPONS CREWS','Bombs, fuzes, and a concrete ramp'),(6,'RED HORSE ENGINEERS','The builders who learned to crawl'),(5,'AIR POLICE','The men on the fence'),(4,'ROMAD','The airman who lived with the Army'),(3,'LOADMASTER','The man at the open door'),(2,'COMBAT CONTROL','The three men who were sent back'),(1,'PARARESCUE','The man on the cable')]:
    ov(f'n{n}',b,s,top=f'NUMBER {n}',pos=(7-n)/6)
# --- documents
def doc(name,img,box,hl=None):
    im=Image.open(img).convert('RGB').crop(box).resize((W,H),Image.LANCZOS)
    if hl:
        k=W/(box[2]-box[0]); m=Image.new('RGB',(W,H),(255,255,255))
        for a,b,c,e in hl: ImageDraw.Draw(m).rectangle([(a-box[0])*k,(b-box[1])*k,(c-box[0])*k,(e-box[1])*k],fill=(255,222,70))
        im=ImageChops.multiply(im,m)
    im.save(O+name+'.png')
R=D+'sheets/102043198_0.jpg'
doc('d_rel1',R,(0,0,2388,1343)); doc('d_rel2a',R,(0,1794,2388,3137)); doc('d_rel2b',R,(0,1794,2388,3137),[(345,2512,1725,2570)])
pg=Image.open(PH+'595521_2.jpg'); print('page',pg.size)
# --- Kham Duc photograph
k=Image.open(PH+'595530_0.gif').convert('RGB'); bx=(44,130,460,364)
big=k.crop(bx).resize((W*2,H*2),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)).filter(ImageFilter.UnsharpMask(8,90,2)).resize((W,H),Image.LANCZOS); big.save(O+'k_plain.png')
def box(d,xy,lines,tip):
    x,y=xy; w=max(d.textlength(a,font=f) for a,f,_ in lines)+44; h=sum(f.size*1.32 for _,f,_ in lines)+26
    d.line([(x+w/2,y+h if tip[1]>y else y),tip],fill=ACC,width=6); d.rounded_rectangle([x,y,x+w,y+h],12,fill=(10,10,10),outline=ACC,width=4)
    yy=y+13
    for a,f,c in lines: d.text((x+22,yy),a,font=f,fill=c); yy+=f.size*1.32
m=ImageEnhance.Brightness(big).enhance(0.86); d=ImageDraw.Draw(m)
d.rectangle([405,508,795,598],outline=ACC,width=6); d.rectangle([1115,462,1432,545],outline=ACC,width=6)
box(d,(90,690),[('JACKSON’S PLANE',font(54,'Bold'),TXT),('call sign BOOKIE 771',font(36,'Medium'),ACC)],(560,598))
box(d,(1290,210),[('THE THREE MEN',font(54,'Bold'),TXT),('“Survivors”',font(36,'Medium'),ACC)],(1275,462))
d.rectangle([0,960,W,H],fill=(8,8,8)); d.text((W/2,1000),'Taken while Jackson’s plane was on the ground at Kham Duc, 12 May 1968',font=font(38,'Bold'),fill=TXT,anchor='mm')
d.text((W/2,1048),'From his Medal of Honor papers · National Archives 595530 and 595521 · yellow marks are ours',font=font(25,'Medium'),fill=GREY,anchor='mm'); m.save(O+'k_marked.png')
doc('d_cit',PH+'595524_0.jpg',(0,0,1,1)) if False else None
c=Image.open(PH+'595524_0.jpg').convert('RGB'); cw,ch=c.size; q=c.crop((int(cw*.1),int(ch*.16),int(cw*.92),int(ch*.16)+int(cw*.82*9/16))); q.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,80,2)).save(O+'d_cit.png')
# ---- maps
topo=json.load(open(D+'map/package/countries-10m.json')); sc=topo['transform']['scale']; tr=topo['transform']['translate']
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

LAT0,LAT1,LONC=9.6,17.6,107.0
KY=H/(LAT1-LAT0); KX=KY*math.cos(math.radians(13)); P2=lambda lon,lat:(W/2+(lon-LONC)*KX,(LAT1-lat)*KY)
def svn(name,title,pts):
    im,d=mapimg(P2,(98,116,8,19))
    for tt,ll in [('SOUTH\nVIETNAM',(107.9,13.1)),('CAMBODIA',(104.9,12.7)),('LAOS',(106.0,15.9)),('THAILAND',(102.6,15.3))]:
        x,y=P2(*ll); d.multiline_text((x,y),tt,font=font(40,'Bold'),fill=(225,220,205),anchor='mm',align='center')
    for nm,lon,lat,side,on in pts: dot(d,P2,nm,lon,lat,side,on=on,sz=46 if on else 30)
    titlebar(d,title); credit(d,'Map: Natural Earth (public domain). Borders as today. Positions approximate.'); im.save(O+name+'.png')
SG=('Saigon',106.66,10.72,'l',False); DN=('Da Nang',108.20,16.04,'r',False)
svn('m_bh','Bien Hoa Air Base',[('Bien Hoa',106.82,10.98,'r',True),SG,DN]); svn('m_dt','Dau Tieng, November 1966',[('Dau Tieng',106.34,11.28,'l',True),SG,DN])
svn('m_lb','Long Binh, 24 February 1969',[('Long Binh',106.93,10.93,'r',True),SG,DN]); svn('m_kd','Kham Duc, near the border with Laos',[('Kham Duc',107.80,15.44,'l',True),SG,DN])
svn('m_cm','Near Cam My, 11 April 1966',[('Cam My',107.24,10.82,'r',True),SG,DN])
import subprocess
subprocess.run(['ffmpeg','-v','error','-y','-ss','421','-i',D+'film/111-dd-66-67.mp4','-frames:v','1','-vf','crop=1428:804:246:130,scale=1920:1080',D+'gfx/es.png'])
bg=ImageEnhance.Brightness(Image.open(D+'gfx/es.png').convert('RGB').filter(ImageFilter.GaussianBlur(4))).enhance(0.5); d=ImageDraw.Draw(bg)
d.text((960,105),'What was your job in the Air Force?',font=font(72,'Bold'),fill=(240,236,226),anchor='mm'); d.text((960,185),'How far from the flight line did it take you? Tell us in the comments.',font=font(42,'Medium'),fill=(232,190,90),anchor='mm')
d.text((570,290),'WATCH NEXT',font=font(30,'SemiBold'),fill=(220,220,220),anchor='mm'); d.text((1470,772),'SUBSCRIBE',font=font(30,'SemiBold'),fill=(220,220,220),anchor='mm'); d.text((960,1020),'FLIGHT LINE YEARS',font=font(26,'Bold'),fill=(200,200,200),anchor='mm'); bg.save(O+'endscreen.png')
def crop(src,out,bx): a=Image.open(PH+src).convert('RGB'); w,h=a.size; a.crop((int(w*bx[0]),int(h*bx[1]),int(w*bx[2]),int(h*bx[3]))).save(D+'gfx/'+out)
crop('6606405_0.jpeg','pits_close.png',(.16,.34,.98,.66)); crop('6606402_0.jpeg','pits_far.png',(.1,.1,1,.46)); crop('6436864_0.jpeg','lev_stone.png',(.36,.55,.66,.8)); crop('6366894_0.jpeg','jackson.png',(.03,.03,.99,.99))
print('ok')
