# Video 5 edit list. Keys are paragraph numbers (paras.json); a key runs to the next key.
# C(src,in,weight[,cap]) clip; T clip with title; KO card over clip; K still graphic; P photo; PP portrait photo.
S='/tmp/claude-0/s/610212066254/scratchpad/'; F=S+'film/'; PH=S+'ph/'; G=S+'gfx/'
NA=' · National Archives '
LO='Arming aircraft, Vietnam · U.S. Air Force film dated August 1965'+NA+'342-USAF-40111C'
DT='Dau Tieng airstrip, South Vietnam, November 1966 · U.S. Air Force film'+NA+'342-USAF-42030'
GCT='Air Force ground control team, Dau Tieng, South Vietnam, November 1966 · U.S. Air Force film'+NA+'342-USAF-42030'
INF='U.S. Army infantry, Dau Tieng, South Vietnam, November 1966 · U.S. Air Force film'+NA+'342-USAF-42030'
ARM='Army radio operators, Dau Tieng area, November 1966 · U.S. Air Force film'+NA+'342-USAF-42030'
B57='B-57 bombers, Vietnam · U.S. Air Force film dated August 1965'+NA+'342-USAF-40111C'
RAMP='An air base in Vietnam · U.S. Air Force film dated August 1965'+NA+'342-USAF-40111C'
FAC='Forward air controller over Vietnam · U.S. Air Force film dated August 1965'+NA+'342-USAF-40111C'
TOWN='Near Bien Hoa, December 1968 · U.S. Navy film'+NA+'428-NPC-41768'
IN47='Air Force crew dropping leaflets from an AC-47, December 1968 · U.S. Navy film'+NA+'428-NPC-41768'
C123='C-123 cargo plane, Dau Tieng, November 1966 · U.S. Air Force film'+NA+'342-USAF-42030'
KSN='An airstrip in Vietnam, early 1968 · U.S. Marine Corps film'+NA+'127-R-5102'
JETS='Southeast Asia · Air Force rescue film released March 1967'+NA+'111-DD-66-67'
SRC={
 'PAL':(F+'111-dd-181-68.mp4','resc','The rescue near Khe Sanh, South Vietnam, 1 June 1968 · U.S. Air Force film'+NA+'111-DD-181-68'),
 'JOL':(F+'111-dd-109-67.mp4','jol','Air Force rescue, Southeast Asia · film released April 1967'+NA+'111-DD-109-67'),
 'RES':(F+'111-dd-66-67.mp4','res','Air Force rescue, Southeast Asia · film released March 1967'+NA+'111-DD-66-67'),
 'THA':(F+'111-dd-18-68.mp4','resc','Air Force rescue helicopter crew, Southeast Asia, 1968 · U.S. Air Force film'+NA+'111-DD-18-68'),
 'L1':(F+'342-usaf-40111c-r1.mp4','load',LO),'L2':(F+'342-usaf-40111c-r2.mp4','load',LO),'L2F':(F+'342-usaf-40111c-r2.mp4','fac',FAC),'L4':(F+'342-usaf-40111c-r4.mp4','load',LO),'L5':(F+'342-usaf-40111c-r5.mp4','load',B57),
 'RUN':(F+'428-npc-35934.mp4','dark','Runway construction, Cam Ranh Bay, October 1965 · U.S. Navy film'+NA+'428-NPC-35934'),
 'T66':(F+'342-usaf-41804a.mp4','t66','Tan Son Nhut Air Base, the morning after the attack of 4 December 1966 · U.S. Air Force film'+NA+'342-USAF-41804A'),
 'DNG':(F+'428-npc-39254.mp4','sd','Sentry post near Da Nang, November 1967 · U.S. Navy film'+NA+'428-NPC-39254'),
 'ATT':(F+'342-usaf-42030.mp4','over',DT),
 'PSY':(F+'428-npc-41768.mp4','sd','AC-47 over South Vietnam, December 1968 · U.S. Navy film'+NA+'428-NPC-41768'),
 'KS':(F+'127-r-5102.mp4','ks','Vietnam, early 1968 (not Kham Duc) · U.S. Marine Corps film'+NA+'127-R-5102'),
 'CCT':(F+'330-dimoc-52762df.mp4','resc','Combat control team in training (a later film, not Vietnam) · U.S. Air Force'+NA+'330-DIMOC-52762DF'),
}
PIT='William Pitsenbarger on the cable, Bien Hoa, 7 March 1966 · U.S. Air Force photo'+NA
PHOTOS={
 'ac47':(PH+'6344045_0.jpeg','AC-47 gunship over South Vietnam, 1967 · U.S. Air Force photo'+NA+'6344045'),
 'c130':(PH+'6344060_0.jpeg','C-130 at a remote airstrip, Vietnam, 1968 · U.S. Air Force photo'+NA+'6344060'),
 'lev':(G+'lev_stone.png','Memorial to John Levitow, photographed 1987 · Defense Department photo'+NA+'6436864'),
 'levp':(PH+'6436864_0.jpeg','Memorial to John Levitow and an AC-47, photographed 1987 · Defense Department photo'+NA+'6436864'),
 'jack':(G+'jackson.png','Joe Jackson beside his portrait, 1982 · Defense Department photo'+NA+'6366894'),
 'kd':(PH+'595530_0.png','Kham Duc, 12 May 1968 · from Joe Jackson’s Medal of Honor papers'+NA+'595530'),
 'pfar':(G+'pits_far.png',PIT+'6606402'),'p2':(PH+'6606402_0.jpeg',PIT+'6606402'),'p4':(PH+'6606404_0.jpeg','Pitsenbarger lifts a wounded soldier out of a minefield, Bien Hoa, 7 March 1966 · U.S. Air Force photo'+NA+'6606404'),
 'pclose':(G+'pits_close.png','Pitsenbarger and the soldier he lifted out, Bien Hoa, 7 March 1966 · U.S. Air Force photo'+NA+'6606405'),
}
C=lambda s,a,w,cap=None:('clip',s,a,w,cap)
T=lambda s,a,w,ov,cap=None:('title',s,a,w,ov)
K=lambda n,w:('card',n,None,w,None)
P=lambda n,w:('photo',n,None,w,None)
M=lambda n,w:('map',n,None,w,None)
Q=lambda n,w:('still',n,None,w,None)
PP=lambda n,w:('photop',n,None,w,None)
E=lambda w:('end','endscreen',None,w,None)
KO=lambda card,src,a,w:('cardov',src,a,w,'o_'+card)
END_TAIL=12.0; VOEND=873.85
EDL={
 0:[C('PAL',96.9,11.5)],
 1:[C('JOL',136,4.7),C('PAL',112,5),C('JOL',155.4,3.1),C('JOL',207.3,3.9)],
 2:[C('THA',24,5.4)],
 3:[KO('draft','L1',13,7.4),C('L1',35.3,5.2)],
 4:[C('RES',363.5,3.7)],
 5:[T('L4',372.3,5.6,'title'),C('L1',404.4,4.6,RAMP),C('JOL',178,3.6),C('KS',503,3.3,KSN)],
 6:[C('RES',427,5)],
 7:[T('L4',200.15,5.6,'n7'),C('L4',381.3,4.7),C('L4',394.5,5.2)],
 9:[KO('hottest','L2',583,7.2),C('L2',600.7,4),C('L2',650,4.1)],
 10:[KO('bh65','L5',33,5.8),C('L5',412,5.5)],
 11:[C('L5',419,4.6),C('L5',377,4.5),C('L4',350,4.9),C('L1',318,4.5,RAMP)],
 12:[KO('bh65b','L5',142,6.1),C('L1',104.7,5)],
 13:[C('L1',128.5,5.8)],
 14:[C('RUN',476,5.7)],
 15:[T('RUN',485.5,8.3,'n6')],
 16:[K('d_rel1',4.4),C('RUN',403,3.4),Q('d_rel2a',8.6),M('d_rel2b',4.97)],
 17:[KO('redhorse','RUN',496,8.6)],
 18:[KO('nhatrang','RUN',509,7),C('RUN',518,5),C('RUN',188,5)],
 19:[C('RUN',463,4),C('T66',46,5.2)],
 20:[T('T66',180,6,'n5'),C('DNG',233,4.4),C('T66',213,4.5)],
 22:[C('T66',33,5),C('T66',60,4.5),KO('training','T66',234,8),C('T66',113,4.6),C('T66',328,4.7)],
 23:[C('DNG',98,4.6),K('m_bh',4),C('DNG',153,3.6),KO('scouts','DNG',110,11.43)],
 25:[KO('orders','L1',365,8.3)],
 26:[C('T66',302,4.7),C('T66',318,4.8)],
 27:[C('PSY',271,5.5,TOWN),KO('may12','PSY',284,7.2)],
 28:[C('DNG',130,5.2),C('DNG',60,4.3)],
 29:[C('ATT',2780,8.1,INF)],
 30:[C('ATT',2814,6.8,INF)],
 31:[T('ATT',3020,5.5,'n4'),KO('romad','ATT',3034,5.2)],
 32:[C('L2F',546,4.2),C('L2F',462,3.8),C('ATT',3096,4.2,GCT)],
 33:[K('m_dt',5.9),C('ATT',3904,2.8,INF),C('ATT',3056,3.07,GCT)],
 34:[C('ATT',1436,4.6,ARM),C('ATT',1480,4.4,ARM),C('L2F',512,3.6),C('ATT',3118,4.3,GCT),KO('delta','L2F',480,8.6)],
 35:[C('ATT',3156,4.5,GCT),C('ATT',4014,5,ARM)],
 36:[KO('seventy','L2F',400,7),C('ATT',1536,3.8,ARM),C('ATT',3896,4,INF)],
 37:[C('PSY',139,7.2)],
 38:[T('ATT',2838,5.5,'n3'),C('ATT',2857,3.6,C123),C('ATT',1036,3.7,DT)],
 39:[KO('wearisome','PSY',55,6.3),C('KS',496,4,KSN),C('KS',479,4,KSN)],
 40:[PP('lev',5.6),KO('levitow','PSY',145,6.9),P('ac47',5.3)],
 41:[C('PSY',61,3,IN47),KO('flare','PSY',171,10.5)],
 42:[K('m_lb',4.6),C('PSY',147.3,5),C('PSY',159,4.6)],
 43:[KO('rounds','PSY',54.3,5)],
 44:[C('PSY',133.4,4),C('PSY',51.4,3.5,IN47),C('PSY',84,5),C('PSY',174.5,6)],
 45:[KO('holes','PSY',130.5,5),P('ac47',4.8)],
 46:[P('levp',5.6)],
 47:[C('KS',388,7.4,KSN)],
 48:[T('CCT',188.5,5.5,'n2'),C('CCT',180,4),C('CCT',159.5,4.5)],
 49:[KO('mday','KS',395,6.5)],
 50:[K('m_kd',5.5),PP('kd',6.5)],
 51:[P('c130',4.2),C('KS',391.5,3.6),C('KS',498,3.5),C('KS',503,3.6)],
 52:[KO('backin','CCT',195,4)],
 53:[C('KS',479,5),C('CCT',201.5,4),C('KS',488.5,4)],
 54:[C('L2F',534,6)],
 55:[KO('silence','KS',448.5,9.4)],
 56:[KO('three','KS',488.5,8.4),KO('quote','KS',396,8.9)],
 57:[PP('kd',8.4)],
 58:[PP('jack',6),C('ATT',2829.5,4.6,C123),Q('k_plain',4.4),M('k_marked',11)],
 59:[K('d_cit',8.1)],
 60:[C('RES',377,4.6),C('THA',60,5.2)],
 61:[T('THA',36,4.5,'n1'),KO('pj','RES',346,7.1),C('JOL',155.4,3.1),C('JOL',185.73,3.6)],
 63:[KO('hackney','RES',251,7.5),C('JOL',20,3.8),C('RES',347,4.6),C('RES',362.5,6.5),C('JOL',206.9,4.2)],
 64:[C('RES',393,7.9)],
 65:[P('pfar',5.5)],
 66:[KO('cammy','RES',278,5),K('m_cm',4.6),PP('p2',6),C('JOL',164,4.6),PP('p4',5.6),P('pclose',4)],
 67:[C('RES',418.5,6.4)],
 68:[C('JOL',179,5.8),P('pclose',7)],
 69:[KO('mohpits','RES',436,8.6)],
 70:[KO('saved','JOL',222,7),C('JOL',202.5,3.8),C('RES',403,4.2)],
 71:[C('PAL',86,8.25)],
 72:[C('L1',90.4,3.6),C('ATT',3060,3.6,GCT),C('JOL',214.5,3.8)],
 73:[C('JOL',155.6,2.8)],
 74:[C('L4',411,3.4),C('DNG',90.6,3.4),C('THA',84.4,3.4)],
 75:[C('L4',250,5),E(END_TAIL)],
}
YDEF=150
YPOS={}
