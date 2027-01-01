# Writes CREDITS.md, CONTENT_ID_TEST.md and SHOT_LIST.md from the rendered plan, so they always match the edit.
import json,sys,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import edl5 as E
plan=json.load(open(E.S+'build/'+sys.argv[1]+'/plan.json')); here='/home/user/motish/video-05/'
mm=lambda t:f'{int(t//60)}:{int(t%60):02d}'
INFO={'PAL':('Pilot rescue near Khe Sanh','1 June 1968','US Air Force','111-DD-181-68'),'JOL':('Air rescue operations','released April 1967','US Air Force','111-DD-109-67'),
'RES':('Air rescue operations','released March 1967','US Air Force','111-DD-66-67'),'THA':('Air rescue crew','1968','US Air Force','111-DD-18-68'),
'L1':('*A Day in the War in Vietnam*, reel 1','dated August 1965','US Air Force','342-USAF-40111C'),'L2':('same, reel 2','dated August 1965','US Air Force','342-USAF-40111C'),
'L4':('same, reel 4','dated August 1965','US Air Force','342-USAF-40111C'),'L5':('same, reel 5','dated August 1965','US Air Force','342-USAF-40111C'),
'RUN':('Runway construction, Cam Ranh Bay','October 1965','**US Navy**','428-NPC-35934'),'T66':('Tan Son Nhut, morning after the attack (non-graphic stretches only)','December 1966','US Air Force','342-USAF-41804A'),
'DNG':('Sentry dogs near Da Nang','November 1967','**US Navy**','428-NPC-39254'),'ATT':('Operation Attleboro, Dau Tieng (crash and casualties left out)','November 1966','US Air Force','342-USAF-42030'),
'PSY':('Air Force leaflet flights, AC-47','December 1968','**US Navy**','428-NPC-41768'),'KS':('Airstrips and camps (not Kham Duc; captioned so)','early 1968','**US Marine Corps**','127-R-5102'),
'CCT':('*Combat Control Team*, a later film (captioned so)','date uncertain','US Air Force','330-DIMOC-52762DF')}
T=collections.Counter()
for s in plan:
    if s['src']=='L2F': s=dict(s,src='L2')
    if s['src'] in INFO: T[s['src']]+=s['frames']/30
ph=[k for k in dict.fromkeys(s['src'] for s in plan if s['kind'].startswith('photo'))]
o=['# Video 5 credits and rights','','Every picture is a US government work, as the National Archives record describes it, or a graphic made for this video. Captions give what the record gives.','','## Films','','| Key | Film | Date | Maker | National Archives | On screen |','|---|---|---|---|---|---|']
o+=[f'| {k} | {INFO[k][0]} | {INFO[k][1]} | {INFO[k][2]} | {INFO[k][3]} | {round(v)} s |' for k,v in T.most_common()]
o+=['','## Photographs and documents','']+['- '+E.PHOTOS[k][1]+'.' for k in ph]
o+=['- Annotated photograph of Kham Duc, from Joe M. Jackson’s Medal of Honor papers (National Archives 595530). The recommendation (595521) says the attached annotated photograph was taken while his plane, Bookie 771, was on the ground. The yellow marks are ours.',
'- Citation for Joe M. Jackson (595524).','- Defense Department newsfilm release 233-66, 14 October 1966 (102043198). The yellow highlight is ours.','',
'## Graphics, audio, fonts','','- Cards, maps, titles and end screen: made for this video (`edit/gfx5.py`). Maps from Natural Earth (public domain).','- Narration: ElevenLabs voice. No music and no film sound.','- Fonts: Inter (SIL Open Font License).','',
'## Limits','','- No film was found of Kham Duc on 12 May 1968, of RED HORSE training, or of Levitow’s aircraft. Those parts use photographs, documents, maps and captioned film of similar subjects.',
'- Four photographs show William Pitsenbarger himself, on 7 March 1966 at Bien Hoa. They are not from his last mission on 11 April 1966, and the captions give the date.' ,'- Photographs were cropped, enlarged and sharpened only. Film was cropped to fill the screen and corrected for brightness and colour.','']
open(here+'CREDITS.md','w').write('\n'.join(o))
c=['# Video 5: Content ID check','','Same process as video 2 (`../video-02/CONTENT_ID_TEST.md`, including the dispute text). No automated claim check can be run before upload.','','| Source | Screen time | Risk | Why |','|---|---|---|---|','| Narration (the only sound) | whole video | None expected | No film sound, no music |']
c+=[f'| {INFO[k][3]} ({k}) | {round(v)} s | Low to medium | US government film. Stock sellers resell many National Archives reels, and I did not check whether they sell this one |' for k,v in T.most_common()]
c+=['','**Before publishing:** upload as Private and wait for the Copyright check. If a claim appears, send the timestamps: `SHOT_LIST.md` shows which shot is there, and it can be swapped.','']
open(here+'CONTENT_ID_TEST.md','w').write('\n'.join(c))
l=['# Video 5 shot list','','| Time | Length | Source | In | On screen |','|---|---|---|---|---|']
for s in plan: l.append(f"| {mm(s['t'])} | {s['frames']/30:.1f} s | {s['src']} | {mm(s['a']) if s['a'] is not None else ''} | {(s.get('ov') or '')+(' · ' if s.get('ov') else '')}{s.get('cap') or 'graphic'} |")
open(here+'SHOT_LIST.md','w').write('\n'.join(l)+'\n')
print({k:round(v) for k,v in T.most_common()})
