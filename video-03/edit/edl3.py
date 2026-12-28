# Video 3 edit decision list. One list per script paragraph (paras.json index).
# Items: C(src, in_seconds, weight[, caption]) clip; K(card, w); M(map, w); T(src, in, w) title over a clip; E(w) end screen.
# Weights are scaled so each paragraph fills exactly its slot in the voiceover.
F='/tmp/claude-0/s/076769440730/scratchpad/v3/films/'
DAY='U.S. Air Force film “A Day in Vietnam”, 1966 · National Archives 342-USAF-40277'
TSN='Tan Son Nhut Air Base, 1966 · U.S. Air Force film, National Archives 342-USAF-40277'
SGN='Saigon, early morning, 1966 · U.S. Air Force film, National Archives 342-USAF-40277'
SEA='Southeast Asia, 1966 · U.S. Air Force film, National Archives 342-USAF-40277'
FAC='U.S. Air Force forward air controller at an Army field camp, 1966 · National Archives 342-USAF-40277'
RES='HH-43 Huskie rescue crew, 1966 · U.S. Air Force film, National Archives 342-USAF-40277'
SRC={ # key: (file, kind, default caption)
 'R1':(F+'40277-r1.mp4','dimoc',DAY),'R2':(F+'40277-r2.mp4','dimoc',DAY),'R3':(F+'40277-r3.mp4','dimoc',DAY),
 'R4':(F+'40277-r4.mp4','dimoc',DAY),'R5':(F+'40277-r5.mp4','dimoc',DAY),
 'TG':(F+'45184.mp4','tg','Thanksgiving dinner, 377th Food Service Squadron, Tan Son Nhut, 1968 · U.S. Air Force film, National Archives 342-USAF-45184'),
 'DOG':('/tmp/claude-0/s/076769440730/scratchpad/v2/films/dimoc27893.mpeg','dimoc','Sentry dog team, Southeast Asia, 1968 · U.S. Air Force film (DIMOC 27893)'),
}
C=lambda s,a,w,cap=None:('clip',s,a,w,cap)
K=lambda n,w:('card',n,None,w,None)
M=lambda n,w:('map',n,None,w,None)
T=lambda s,a,w:('title',s,a,w,None)
E=lambda w:('end','c07_endscreen',None,w,None)
END_TAIL=12.0
EDL={
 0:[C('R5',596,4.1)],
 1:[C('R5',600.2,4),C('R1',177,4.2)],
 2:[C('R1',192,5),C('R1',215,5),C('R5',383.5,5)],
 3:[T('R1',230,7),C('R1',40,2.7),C('R2',275,2.6,FAC),C('R1',316,2.7,TSN)],
 4:[C('R5',293,3.6)],
 5:[C('R5',310,4.1),C('R5',12,4.1)],
 6:[C('R5',23,4.2),C('R5',37,4.2),C('R1',362,4.3,TSN),C('R1',385,4.3,TSN)],
 7:[C('R2',290,5,SEA),C('R5',330,4.5)],
 8:[M('m01_bases_1966',5.2)],
 9:[C('R4',141,5),K('c01_tsn',8),C('R4',475,5.5,TSN)],
 10:[C('R4',503,4.5,TSN),C('R1',447,4.5),C('R1',432,5)],
 11:[C('R2',416,5.6)],
 12:[C('R1',490.5,1.9)],
 13:[C('R1',514,5.1)],
 14:[C('R1',534,5.5),C('R1',560,5.5),C('R1',582.5,5),C('R1',12,5.7)],
 15:[K('c02_showers',4.7)],
 16:[C('R1',33,4.8),C('R1',52.6,2.4),C('R1',56,2.5)],
 17:[C('R5',606,3)],
 18:[C('R5',618,4),C('R5',630,3.9)],
 19:[C('R5',78,5.5,TSN),C('R5',114,5,TSN),C('R4',227,5,TSN),C('R4',235,5.5,TSN),C('R4',249,5.5)],
 20:[K('c03_phanrang',8),C('R2',300,6,SEA),C('R5',52,5.9)],
 21:[C('R1',270,5),C('R3',139,5),C('R5',612,5.2)],
 22:[C('R2',445,4.4)],
 23:[C('R2',453,3.6),C('R4',578,3.6)],
 24:[C('R4',567.5,4),C('R4',597,4.5),C('R4',622,4.3),C('R2',482,4.3)],
 25:[C('R2',209,5,FAC),C('R2',267,5,FAC),C('R3',241,4.7,FAC)],
 26:[C('R5',145,2.9,TSN)],
 27:[C('R5',160,5.5,TSN),C('R4',21,5.9,SGN)],
 28:[C('R4',51,4.5,SGN),C('R4',65,5,SGN),C('R1',63,5),C('R2',94,5),C('R4',123.5,4.5)],
 29:[C('R3',14,5.2,RES)],
 30:[C('R3',58,5,RES),C('R4',293,5.5,RES),C('R4',336,3.5,RES),C('R4',343,5,RES),C('R3',530,6.6,RES)],
 31:[C('R3',296,4.5,RES),C('R3',304,4.3,RES),C('R3',554.5,4.3,RES)],
 32:[C('R4',366,3.5)],
 33:[C('R4',389,5),C('R4',403,5),C('R4',417,5),C('R4',433,5),C('R4',453,4.4)],
 34:[C('R3',171,3.8),C('R3',185,3.7),C('R3',207.5,3.8)],
 35:[C('R4',522,4.3,TSN)],
 36:[K('c04_mail',8),C('R4',527,5.5,TSN),C('R4',510,6.3,TSN)],
 37:[K('c05_pay',8.5),C('R3',155,4),C('R3',222,4.3)],
 38:[C('TG',313,4.5),C('TG',713,4.5),C('TG',803,4.4)],
 39:[C('TG',862,5),C('TG',757,5),C('R2',616,5),C('R2',524,4.5)],
 40:[K('c06_58000',8),C('R1',395,5.4,TSN),C('R5',59,5.4)],
 41:[C('R2',196,5),C('DOG',31.85,5.3)],
 42:[C('R5',636,3.9)],
 43:[C('R5',372.6,5),C('R2',340,5.2,SEA),E(END_TAIL)],
}

# Full-frame framing (4:3 film cropped to 16:9). Vertical position of the kept band in a 1440-line frame:
# 0 keeps the top, 180 is centre, 360 keeps the bottom. Chosen shot by shot so heads and key details stay in.
YDEF=120
YPOS={'01_1':40,'02_2':300,'03_1':40,'04_0':60,'05_0':60,'05_1':40,'06_0':40,'07_1':60,'09_2':0,'10_1':40,
 '12_0':0,'13_0':0,'14_0':0,'14_1':60,'14_2':30,'14_3':30,'16_0':30,'19_1':0,'21_1':40,'28_4':0,'30_3':0,
 '32_0':0,'33_0':0,'33_1':20,'33_4':0,'41_1':200,'42_0':20,'43_0':40}
