# Video 2 edit decision list. One list per script paragraph (paras.json index).
# Items: C(src, in_seconds, weight[, caption]) clip; K(card, w) card; M(map, w) map; P(photo, w); T(w) title clip; S(w) still frame.
# Weights are scaled so each paragraph fills exactly its slot in the voiceover.
F='/tmp/claude-0/s/076769440730/scratchpad/v2/films/'
SRC={ # key: (file, kind, default caption)
 'DOG':(F+'dimoc27893.mpeg','dimoc','Sentry dog team, Southeast Asia · U.S. Air Force film, 1968 (DIMOC 27893)'),
 'WD':(F+'428-npc-39254.mp4','nara','U.S. Navy sentry dogs, Da Nang, 1967 · U.S. Navy film, National Archives 428-NPC-39254'),
 'TA':(F+'428-npc-39453.mp4','nara','Tan Son Nhut Air Base, 31 January to 1 February 1968 · U.S. Navy film, National Archives 428-NPC-39453'),
 'TM':(F+'428-npc-39450.mp4','nara','Tan Son Nhut Air Base, 1 February 1968 · U.S. Navy film, National Archives 428-NPC-39450'),
 'T66':(F+'342-usaf-41804a.mp4','nara66','Tan Son Nhut Air Base, 4 December 1966 · U.S. Air Force film, National Archives 342-USAF-41804'),
 'BH':(F+'342-usaf-37671.mp4','nara','Bien Hoa Air Base, 1 November 1964 · U.S. Air Force film, National Archives 342-USAF-37671'),
 'TAK1':('/tmp/claude-0/s/076769440730/scratchpad/films2/342-usaf-42816a-r1.mp4','nara','Takhli, Thailand, 1967 · U.S. Air Force film, National Archives 342-USAF-42816'),
 'TAK2':('/tmp/claude-0/s/076769440730/scratchpad/films2/342-usaf-42816a-r2.mp4','nara','Takhli, Thailand, 1967 · U.S. Air Force film, National Archives 342-USAF-42816'),
}
VET='Veterinary care for sentry dogs, Southeast Asia · U.S. Air Force film, 1968 (DIMOC 27893)'
KEN='Sentry dog kennels, Southeast Asia · U.S. Air Force film, 1968 (DIMOC 27893)'
AIRB='An air base in South Vietnam · U.S. Air Force film, 1968 (DIMOC 27893)'
TSNDOG='Tan Son Nhut Air Base · U.S. Air Force film, 1968 (DIMOC 27893)'
SAME='Tan Son Nhut Air Base, the same night · U.S. Navy film, National Archives 428-NPC-39453'
PH={
 'udorn1':('/tmp/claude-0/s/076769440730/scratchpad/v2/photos/342-C-K-42369_0.jpg','432nd Security Police Squadron on alert, Udorn, Thailand, January 1971 · National Archives 342-C-K-42369'),
 'udorn2':('/tmp/claude-0/s/076769440730/scratchpad/v2/photos/342-C-K-42373_0.jpg','432nd Security Police Squadron on alert, Udorn, Thailand, January 1971 · National Archives 342-C-K-42373'),
 'spveh':('/home/user/motish/video-01/pictures/photos/1970_325597257.jpg','U.S. Air Force security police vehicles, Nakhon Phanom, Thailand, April 1970 · National Archives 342-C-K-38016'),
 'apc':('/home/user/motish/video-01/pictures/photos/1972_325597332.jpg','Security police armored carrier used for base defense, Nakhon Phanom, October 1972 · National Archives 342-C-K-52654'),
 'sp':('/home/user/motish/video-01/pictures/photos/1969_542309.jpg','U.S. security police instructor with a Royal Thai Air Force officer, U-Tapao, March 1969 · National Archives 342-AF-105184'),
}
C=lambda s,a,w,cap=None:('clip',s,a,w,cap)
K=lambda n,w:('card',n,None,w,None)
M=lambda n,w:('map',n,None,w,None)
P=lambda k,w:('photo',k,None,w,None)
T=lambda w:('title','DOG',31.85,w,None)
G=lambda n,w:('gmap',n,None,w,None)   # video 1 map
EDL={
 0:[K('c01_bienhoa',4.8),C('TA',507,5.5,SAME)],
 1:[M('m04_bienhoa',6.45)],
 2:[C('DOG',1369.4,2.1)],
 3:[K('c02_nalty',9),C('DOG',37.7,4),C('DOG',88,3.5)],
 4:[T(7.2),C('DOG',63.1,3.8),C('DOG',67.2,3.8)],
 5:[C('DOG',113.6,3.6),C('DOG',988,3.6,VET),C('DOG',1100.5,3.6,VET),C('DOG',1248,3.8,KEN)],
 6:[C('BH',55,4.8),C('BH',477,4.5)],
 7:[C('BH',15,5),C('BH',44,4.5),C('BH',296,4.5),C('BH',386,4),C('BH',158,4.4)],
 8:[C('BH',401,3.2),C('BH',184,3.2)],
 9:[M('m01_svn_bases',7),K('c15_1966',7),C('DOG',262,4.8,TSNDOG),C('DOG',250,4.9)],
 10:[C('DOG',157,5.5),C('DOG',52,5.9)],
 11:[C('DOG',97.4,2.8)],
 12:[C('WD',11,4.5),C('WD',170,4),C('WD',178,4.5),C('WD',232,5.3)],
 13:[C('DOG',743.3,6,AIRB),C('BH',96,5.5)],
 14:[K('c04_wanted',11),C('WD',456,5),C('WD',285,5.8)],
 15:[C('WD',249,5),C('WD',265,4.5),C('WD',296,4.5)],
 16:[C('WD',469,4.8),C('DOG',118,4.9)],
 17:[C('WD',309,4.5),C('WD',332,4.5),C('WD',367,4),C('WD',384,4.1)],
 18:[C('WD',400,4),C('WD',407,4),C('WD',421,4.5),C('WD',437,4.5)],
 19:[C('DOG',101,3.6),C('DOG',105.3,3.4),C('DOG',825.2,3.7)],
 20:[C('DOG',1016,5,VET),C('DOG',1043.3,3.5,VET),C('DOG',1092.2,4.5,VET),C('DOG',1135,6.2,VET)],
 21:[C('WD',100,4.9)],
 22:[C('DOG',782,6,KEN),C('DOG',789,6.7,KEN)],
 23:[K('c05_cloak',9),C('DOG',841,5.3,KEN)],
 24:[K('c06_vigil',11),C('DOG',164,5.3),C('WD',55,5.3)],
 25:[C('WD',215,5.5),C('WD',195,5.5),C('DOG',835,5.6,KEN)],
 26:[C('DOG',239.7,3.3),C('DOG',244.7,3.4)],
 27:[C('DOG',73,7.5),C('DOG',80.5,6),C('DOG',174,6.5),C('WD',130,6.6)],
 28:[C('DOG',851,5.5,KEN),C('DOG',1310.2,3,VET),C('DOG',1314,8,VET),C('DOG',1262,5,KEN)],
 29:[C('DOG',1285.5,4.5),C('DOG',183,6.4)],
 30:[C('DOG',145.4,4.2),C('DOG',109.3,3.5),C('DOG',141.3,2.8),C('DOG',1297.9,7)],
 31:[C('DOG',152.6,3.7),C('WD',78,4.4),C('WD',86,4.3)],
 32:[C('DOG',193.5,5),C('DOG',204.75,1.8),C('DOG',45.6,4),C('DOG',199,3.5)],
 33:[C('DOG',222,4.5),C('DOG',128.5,4.5),C('DOG',135.5,4.5)],
 34:[C('DOG',58.3,5.2),C('DOG',1293.3,3.8,VET),C('DOG',229.3,3.9,VET),C('DOG',235.25,2.0)],
 35:[C('DOG',1304.5,4.5,VET),C('DOG',1058.3,3.5,VET),C('DOG',1048,1.8,VET),C('DOG',992,3,VET)],
 36:[C('DOG',944.5,5,KEN),C('DOG',951.4,3.4,KEN),C('DOG',955.2,3.4,KEN),C('DOG',971,4.5,KEN),C('DOG',965.5,4.5,KEN)],
 37:[C('DOG',1107,3.8,VET)],
 38:[C('T66',25,3.5),C('T66',33,4),C('T66',43,5),C('T66',179,4)],
 39:[C('T66',220,4.1)],
 40:[K('c07_nemo',9),C('T66',301,4),C('T66',318,4),C('T66',343,4),C('T66',365,2.8),C('T66',380,5.2)],
 41:[('still','es_src2',None,9.3,'A sentry dog team, Southeast Asia, 1968 (not Nemo) · U.S. Air Force film (DIMOC 27893)'),C('DOG',1272.8,4,KEN),C('DOG',1278,4,KEN)],
 42:[C('T66',245.5,4.5),C('WD',155,4.7)],
 43:[C('DOG',473,4.3,VET)],
 44:[C('DOG',481.5,5.5,VET),C('DOG',558,6,VET),C('DOG',578,5.6,VET)],
 45:[C('DOG',1022,5,VET),C('DOG',998.9,2.9,VET),C('DOG',1002.2,3.2,VET),C('DOG',1005.6,3.4,VET),C('DOG',1028.5,5,VET),C('DOG',1123.5,5,VET),C('DOG',1111.5,3.8,VET)],
 46:[C('DOG',1340.5,4.2,VET),C('DOG',1350,4,VET)],
 47:[C('DOG',1036.5,5.5,VET),C('DOG',1360,5.5,VET)],
 48:[K('c08_tet',6.3)],
 49:[M('m02_bienhoa_tsn',7),C('TA',219,4.5),C('TA',236,5),C('TA',260,4.5),C('TA',285,4.5),C('TA',300,3.6)],
 50:[K('c09_tsn_stats',9.5)],
 51:[C('BH',70,5),C('DOG',92,5),C('TA',310,5.8)],
 52:[C('TA',430,4),C('TA',155,6),C('TM',165,6.8)],
 53:[C('TM',317,3.2),C('TM',421,3.2)],
 54:[C('TAK1',240,3.4),C('TAK2',600,3.4)],
 55:[C('TAK1',300,4.5),P('udorn1',7),K('c10_patrol',9),P('udorn2',5)],
 56:[G('map_02_bases_7',6.5),P('apc',6.5),P('spveh',6.1)],
 57:[K('c11_va',14),C('TAK1',1042,4),P('sp',4.1)],
 58:[M('m03_binhthuy_pleiku',8.5),C('DOG',1267.3,5,KEN),C('WD',222.5,3.6)],
 59:[C('DOG',1252.3,4.5,KEN),C('DOG',800,4.5,KEN),K('c12_numbers',12),C('WD',186,2.7),C('DOG',976.2,2.8,KEN)],
 60:[C('WD',462,3.5),C('DOG',1282.4,2.4,KEN),C('DOG',805.1,2.8,KEN)],
 61:[K('c13_2000',7.6),C('DOG',1373.5,4)],
 62:[C('TA',440,5),C('DOG',169.6,3),K('c14_fox',11.1)],
 63:[C('WD',140,4),C('BH',108,4),C('TM',143,3.9)],
 64:[C('DOG',828.5,5),C('DOG',33,5.6)],
 65:[('end','c16_endscreen',None,9.51,None)],
}
END_TAIL=10.5  # seconds of end screen after the voice ends
