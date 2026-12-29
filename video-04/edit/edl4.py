# Video 4 edit decision list. Keys are paragraph indices (paras.json); a key's slot runs to the next key.
# C(src,in,w[,cap]) clip; T(src,in,w,ov) clip with overlay; K card; M map; P photo (cover); PP photo (portrait, blurred sides); E end screen.
S='/tmp/claude-0/s/076769440730/scratchpad/'
F3=S+'v3/films/'; F4=S+'v4/films/'; F2=S+'films2/'; V2=S+'v2/films/'
DAY='U.S. Air Force film “A Day in Vietnam”, 1966 · National Archives 342-USAF-40277'
TSN='Tan Son Nhut Air Base, 1966 · U.S. Air Force film, National Archives 342-USAF-40277'
SGN='Outside Tan Son Nhut Air Base, Saigon, 1966 · U.S. Air Force film, National Archives 342-USAF-40277'
SEA='Southeast Asia, 1966 · U.S. Air Force film, National Archives 342-USAF-40277'
TAKP='Pilots at Takhli Royal Thai Air Force Base, Thailand, 1967 · U.S. Air Force film, National Archives 342-USAF-42816A'
SRC={
 'R1':(F3+'40277-r1.mp4','dimoc',DAY),'R2':(F3+'40277-r2.mp4','dimoc',DAY),'R4':(F3+'40277-r4.mp4','dimoc',DAY),'R5':(F3+'40277-r5.mp4','dimoc',DAY),
 'TG':(F3+'45184.mp4','tg','Thanksgiving dinner, Tan Son Nhut Air Base, 1968 · U.S. Air Force film, National Archives 342-USAF-45184'),
 'DOG':(V2+'dimoc27893.mpeg','dimoc','Sentry dog team, Southeast Asia, 1968 · U.S. Air Force film (DIMOC 27893)'),
 'TAK1':(F2+'342-usaf-42816a-r1.mp4','dimoc','F-105 Thunderchiefs at Takhli Royal Thai Air Force Base, Thailand, 1967 · U.S. Air Force film, National Archives 342-USAF-42816A'),
 'TUY':(F4+'tuyhoa_188.mp4','hd43','188th Tactical Fighter Squadron, New Mexico Air National Guard, Tuy Hoa Air Base, 1969 · U.S. Air Force film, National Archives 330-DIMOC-NIAGARA0023'),
 'SPAD':(F4+'pleiku_spad.mp4','hd43','A-1 Skyraiders of the 6th Special Operations Squadron, Pleiku Air Base, 1968 · U.S. Air Force film “The Spad Story”, National Archives 342-USAF-47991'),
 'THU':(F4+'thule_igy.mp4','dimoc','Thule Air Base, Greenland, September 1957 · U.S. Air Force film, National Archives 342-USAF-24953A'),
 'DNN':(F4+'danang_navy67.mp4','dimoc','Da Nang area, December 1967 · U.S. Navy film, National Archives 428-NPC-39122'),
 'T66':(V2+'342-usaf-41804a.mp4','dimoc','Tan Son Nhut Air Base, the morning after the attack of 4 December 1966 · U.S. Air Force film, National Archives 342-USAF-41804A'),
 'BH':(V2+'342-usaf-37671.mp4','dimoc','Bien Hoa Air Base after the mortar attack of 1 November 1964 · U.S. Air Force film, National Archives 342-USAF-37671'),
}
PH=S+'v4/ph/'; V1='/home/user/motish/video-01/pictures/photos/'
SCH=' · photo printed in the official Air Force history (Schlight, 1988)'; NAL=' · photo printed in the official Air Force history (Nalty, 2000)'
PHOTOS={
 's082':(PH+'s/s-082-091.png','Construction at Cam Ranh Bay, 1965'+SCH),
 's083':(PH+'s/s-083-093.png','Installing aluminum matting at Cam Ranh Bay, 1965'+SCH),
 's127':(PH+'s/s-127-159.png','Tents of the 555th Civil Engineering Squadron, Cam Ranh Bay, February 1966'+SCH),
 's192':(PH+'s/s-192-247.png','Vietnamese civilians put up fencing at Phan Rang, January 1966'+SCH),
 's195':(PH+'s/s-195-252.png','The new all-faith chapel at Pleiku, September 1966'+SCH),
 's042':(PH+'s/s-042-043.png','Under the wing of a C-130 at Da Nang, 1965'+SCH),
 's043':(PH+'s/s-043-045.png','F-100s in sandbag revetments at Da Nang, March 1965'+SCH),
 'n025':(PH+'n/n-025-004.png','A bunker at Bien Hoa bears the scars of the Tet attack, 1968'+NAL),
 'n050a':(PH+'n/n-050-013.png','A revetment open to rockets from above, of the kind built before 1968 (base not named)'+NAL),
 'n050b':(PH+'n/n-050-014.png','A covered aircraft shelter, of the kind built after the 1968 Tet attacks (base not named)'+NAL),
 'n151':(PH+'n/n-151-042.png','Departing troops board a commercial airliner at Da Nang'+NAL),
 'n246':(PH+'n/n-246-068.png','Airmen load 500-pound bombs on an F-4 at Phu Cat'+NAL),
 'n334':(PH+'n/n-334-088.png','The gates of Tan Son Nhut, showing how close the base was to the city'+NAL),
 'udorn':(V1+'1968_325597227.jpg','U.S. Air Force CH-3 helicopter, Udorn Air Base, Thailand, 20 September 1968 · National Archives 342-C-K-35206'),
}
C=lambda s,a,w,cap=None:('clip',s,a,w,cap)
T=lambda s,a,w,ov:('title',s,a,w,ov)
K=lambda n,w:('card',n,None,w,None)
M=lambda n,w:('map',n,None,w,None)
P=lambda n,w:('photo',n,None,w,None)
PP=lambda n,w:('photop',n,None,w,None)
E=lambda w:('end','c20_endscreen',None,w,None)
KO=lambda card,src,a,w:('cardov',src,a,w,'o_'+card)
END_TAIL=12.0; VOEND=952.4
EDL={
 0:[C('TAK1',119,4.3),KO('c01_draft','TUY',395,4.1)],
 1:[C('TAK1',794,3.8,TAKP),C('TAK1',816,3.8,TAKP),C('TAK1',826,4.2,TAKP)],
 2:[KO('c02_half','TAK1',340,6),C('TAK1',1042,3.5),KO('c03_quote','TAK1',460,9.5),C('TAK1',1030,4)],
 3:[C('TUY',15,4),C('TAK1',89,4.2)],
 4:[KO('c04_94000','TAK1',400,6.5),C('R1',316,4.3,TSN)],
 5:[T('R1',230,8.5,'ov_title'),C('TAK1',298,4.8),C('TUY',322,4.8)],
 6:[T('TAK1',67,6,'ov_n7'),M('m01_thailand',6.5),C('TAK1',203,6.4)],
 8:[C('TAK1',11,5.5),KO('c05_thai','TAK1',540,8),C('TAK1',318,5),C('TAK1',237,4.4)],
 9:[C('TAK1',965,6),C('TAK1',988,6),C('TAK1',626,6,TAKP)],
 10:[P('udorn',5.5),KO('c06_udorn','TAK1',490,8),C('DOG',37.7,3.5),C('DOG',52,3.5)],
 11:[C('TAK1',528,7)],
 12:[C('SPAD',937,7)],
 13:[T('SPAD',183,7,'ov_n6')],
 14:[M('m02_sandbases',5.5),P('s082',5),C('SPAD',263,4.7)],
 15:[PP('s083',7),PP('s127',7.5),C('SPAD',216,7.7)],
 16:[P('s192',5.5),KO('c07_phanrang','SPAD',955,7),C('R2',300,4.9,SEA)],
 17:[C('TUY',646,6.5),C('R5',612,6),C('TUY',505,6.8)],
 18:[C('SPAD',1222,6),P('s195',5),C('SPAD',1004,5),C('SPAD',1470,5.1)],
 19:[KO('c08_1970','TUY',470,7),P('n246',5),C('TUY',418,3.5)],
 20:[C('R4',227,5.4,SGN)],
 21:[T('R5',145,6,'ov_n5'),C('R4',475,5.5,TSN),C('R4',527,5,TSN),C('R4',503,4.5,TSN)],
 23:[KO('c09_tsn','R5',78,7),P('n334',7.1)],
 24:[C('T66',300,5.5),C('T66',336,5),C('T66',344,5),C('T66',386,4.5),C('DOG',250,4),C('R1',447,4,TSN)],
 25:[C('TG',313,5),C('TG',803,5),KO('c21_1975','R1',395,8),C('R2',196,6,SEA)],
 26:[T('THU',21.2,6,'ov_n4'),M('m05_greenland',6.4)],
 27:[C('THU',6,6),C('THU',73,3.6),C('THU',77.2,4.6),KO('c23_hardhead','THU',103,8.5),C('THU',141,5.5),C('THU',154.3,5)],
 28:[KO('c10_thule','THU',166.5,7.5),C('THU',43,5.6)],
 29:[KO('c11_hobo','THU',88,11),C('THU',119,9),C('THU',134.5,5.5),C('THU',27.5,5.6)],
 30:[C('THU',53.5,3.8),C('THU',57.5,2.7),C('THU',149.5,4.4),C('THU',33.5,4.5),C('THU',60.5,3.4)],
 31:[KO('c12_crested','THU',12.5,10),C('THU',112,5.4)],
 32:[C('TUY',40,6.5)],
 33:[T('TUY',851,8,'ov_n3')],
 34:[C('TUY',529,6),C('TUY',565,6),C('TUY',175,7.4)],
 35:[KO('c13_pueblo','TUY',335,10),C('TUY',380,7.2)],
 36:[KO('c14_guard','TUY',655,8),M('m03_tuyhoa',6),C('TUY',451,6.9)],
 37:[KO('c15_turnkey','TUY',885,8),C('TUY',312.4,5),C('TUY',870,6),C('TUY',66,6),C('TUY',86,5),C('TUY',222,4.9)],
 38:[C('TUY',916,6),C('TUY',822,6),C('TUY',723,6),C('TUY',769,6),C('TUY',801,4),C('TUY',680,6),C('TUY',600,4.3)],
 39:[C('BH',15,5.7)],
 40:[T('BH',56,8.1,'ov_n2')],
 41:[C('BH',43.6,4.3),C('BH',48.4,5.5),C('BH',385,4.2)],
 42:[KO('c16_bh65','BH',66,8),C('BH',400.4,5.5),C('BH',406.8,4.4),C('BH',302.5,5),C('BH',309,5),C('BH',322,3)],
 43:[C('BH',333.3,5.5),PP('n025',6.5),C('BH',150,5.5),C('BH',157.5,5),C('BH',168,5.5),C('BH',184,5.5),C('BH',197,6),C('BH',216,6)],
 44:[KO('c17_bhlist','BH',100,7),C('BH',339.6,5.6)],
 45:[C('DNN',45,6.1)],
 46:[T('DNN',240,6,'ov_n1'),M('m04_danang',6),P('s043',6),C('DNN',292,5)],
 48:[P('s042',7),C('DNN',113,4.5),C('DNN',188,4.2)],
 49:[KO('c18_rockets','DNN',60,7),P('n050a',6.5),C('DNN',328,5),P('n050b',6.5),KO('c22_danang_later','DNN',255,8.5),C('DNN',305,5),C('DNN',222,5),C('DNN',195,5.6)],
 50:[KO('c19_rocketcity','DNN',272,6.3)],
 51:[P('n151',7.5),C('TAK1',913,5.5,TAKP)],
 52:[C('TAK1',857,6),C('BH',356,6),C('R5',372.6,6)],
 53:[C('TUY',493,6.8),E(END_TAIL)],
}
YDEF=120
YPOS={}
