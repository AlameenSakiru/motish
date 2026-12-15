# Niche breakouts now: faceless US military service videos, 1950s–1970s (read 15 December 2026)

**How this was read.** On 15 Dec 2026, 02:30–02:50 UTC: 26 YouTube search pages (20 sorted by view count for "this month", 4 "this month" in default order, 3 "this week" in default order), 17 channel Videos tabs and 7 channel RSS feeds. That is about 50 requests, one at a time, with 6–10 second pauses. **No bot check or consent wall appeared.** No watch pages were opened, and no thumbnails were read. Social Blade was blocked by this environment's network proxy (HTTP 403), so the only growth figures are subscriber counts compared with the 8 Dec reads in `research/data/2026-12-08/`.

**Precision of the numbers.**
- RSS feeds give exact views and exact upload times. These are marked "exact".
- Search pages give exact views but bucketed ages ("2w ago"). For views/day I used the middle of each bucket: weeks + 3.5 days, months + 15 days. These figures are marked "~".
- Channel tabs round views (for example "156K").
- Subscriber counts are YouTube's rounded figures.
- Every sample comes from what search chose to show, so it leans toward winners.

**Raw data and scripts:** `raw_2026-12-15/` in this folder. It holds `search_dec15.jsonl`, `channels_dec15.jsonl`, `niche_dec15_combined.json` (342 niche videos after filtering), `analysis_output.txt`, and the scripts. The filter is a set of regexes on titles, so it misses some niche titles: "What Full Metal Jacket Got Wrong About Private Pyle" and "7 Marine Bases Near Da Nang, Ranked…" fell out of the tables but are cited below.

Search URLs used (examples):
- [vietnam veteran, month by views](https://www.youtube.com/results?search_query=vietnam+veteran&sp=CAMSBAgEEAE%3D)
- [basic training 1960s, month by views](https://www.youtube.com/results?search_query=basic+training+1960s&sp=CAMSBAgEEAE%3D)
- [airman 1960s, month by views](https://www.youtube.com/results?search_query=airman+1960s&sp=CAMSBAgEEAE%3D)
- [korat udorn air base, month](https://www.youtube.com/results?search_query=korat+udorn+air+base&sp=EgQIBBAB)
- [strategic air command, month by views](https://www.youtube.com/results?search_query=strategic+air+command&sp=CAMSBAgEEAE%3D)
- [1960s boot camp, week](https://www.youtube.com/results?search_query=1960s+boot+camp&sp=EgQIAxAB)
- [stationed on okinawa 1960s, month](https://www.youtube.com/results?search_query=stationed+on+okinawa+1960s&sp=EgQIBBAB)
- [stationed in germany 1960s army, month](https://www.youtube.com/results?search_query=stationed+in+germany+1960s+army&sp=EgQIBBAB)
- [american air base england 1960s, month](https://www.youtube.com/results?search_query=american+air+base+england+1960s&sp=EgQIBBAB)
- [cold war soldier life, month by views](https://www.youtube.com/results?search_query=cold+war+soldier+life&sp=CAMSBAgEEAE%3D)

Each search URL is stored in `search_dec15.jsonl`.

## Q1. Which subjects have the highest median views/day among videos uploaded in the last 60 days, and how does that compare with 8 December?

### Takeaway
Since 8 Dec, the winners have moved toward a few hook subjects:
- **Hollywood vs. reality** (Full Metal Jacket, R. Lee Ermey)
- **words and slang**
- **"fake veterans" and veterans today**
- **horror and POW content** (off-limits for this channel)

The older "service life" subjects are in the middle: coming home, boot camp, Air Force postings, Navy. Air Force postings fell from about 654 to about 332 median views/day. New Air Force uploads from the last 14 days have a median of only about 45 views/day.

### Cited Findings

**Top recent videos by views/day.** Uploaded 1 Oct to 15 Dec 2026; subscriber counts where the channel page was read.

| Video | Channel (subs 15 Dec) | Views | Age | Length | Views/day | Views ÷ subs |
|---|---|---|---|---|---|---|
| [He Enlisted at 14 and Died in Vietnam at 15. His Squad Never Knew](https://www.youtube.com/watch?v=8s6n2iIAYqg) | Firebase Journal (1,040) | 156,628 exact | 3.4 d (11 Dec) | 22 min | 45,900 | 151× |
| [What The Vietnamese Did To American POWs Will Haunt You](https://www.youtube.com/watch?v=Dyjx4nBRnSM) | Vietnam Untold (2,410) | 233,095 exact | 8.3 d (6 Dec) | 36 min | 27,950 | 97× |
| [What R. Lee Ermey Really Did in Vietnam (Real Records)](https://www.youtube.com/watch?v=09wg4z9fVZI) | Saluting Distance (1,290) | 93,074 exact | 3.6 d (11 Dec) | 11 min | 25,781 | 72× |
| [What Parris Island Did to a Recruit Who Hit His Drill Instructor in 1966](https://www.youtube.com/watch?v=ozUls1e3HbU) | Old Corps Days (1,940) | 408,753 | ~17.5 d | 20 min | ~23,357 | 211× |
| [What It Was Like to Be the New Guy in a Vietnam Rifle Platoon (TERRIFYING)](https://www.youtube.com/watch?v=JEmxjaxtDmk) | The Iron Decades + 2 more (joint upload) | 98,175 | ~7 d | **113 min** | ~14,025 | – |
| [9 Things Vietnam Veterans Still WON'T Do And Their Families Never Knew Why](https://www.youtube.com/watch?v=zT9t0-oHV-8) | The 'Nam Archive + WW2 Tales (joint) | 96,869 | ~7 d | 19 min | ~13,838 | – |
| [Full Metal Jacket vs the Real Parris Island (Actual 1966 Footage)](https://www.youtube.com/watch?v=9PACCNAVSf8) | Saluting Distance | 150,969 exact | 11.3 d (3 Dec) | 10 min | 13,355 | 117× |
| [Army vs. Marine Gear in Vietnam: Who Was Equipped Worse?](https://www.youtube.com/watch?v=iPLAKR7kggw) | Forgotten US Military (2,050) | 209,970 | ~17.5 d | 11 min | ~11,998 | 102× |
| [Why Marine Drill Instructors Talk Like That](https://www.youtube.com/watch?v=_rZq-67hCGI) | Saluting Distance | 57,036 exact | 5.2 d | 11 min | 11,022 | 44× |
| ["Di Di Mau," "Dinky Dau," "It Don't Mean Nothin'": Words Vietnam Veterans Still Use](https://www.youtube.com/watch?v=SvgVOXZ7l-Q) | The Service Years (2,830) | 265,385 | ~24.5 d | 12 min | ~10,832 | 94× |
| [9 Words Only Vietnam Vets Understood (And Still Use)](https://www.youtube.com/watch?v=ICcT7j08GtE) | Foxhole Files (4,090) | 189,541 | ~17.5 d | 24 min | ~10,831 | 46× |
| [What Parris Island Did to Recruits Who Couldn't Keep Up (Real 1969 Footage)](https://www.youtube.com/watch?v=ma4f7hTsPQA) | Saluting Distance | 45,241 exact | 4.3 d | 30 min | 10,526 | 35× |
| [10 Things That Instantly Expose a Fake Vietnam Veteran](https://www.youtube.com/watch?v=IVTe2Fks8EQ) | Travis Kincaid (not read) | 234,160 | ~24.5 d | 22 min | ~9,558 | – |
| [13 Words Every Vietnam Veteran Still Uses That NOBODY Back Home Understood](https://www.youtube.com/watch?v=Bgvm_IUdf-E) | The 'Nam Archive + WW2 Tales (joint) | 159,123 | ~17.5 d | 25 min | ~9,093 | – |
| [Liberty Expires at 2400: One Night in Olongapo for a 1960s Navy Sailor on WestPac](https://www.youtube.com/watch?v=SxJE016B3xE) | Reveille & Taps (1,580) | 153,566 | ~17.5 d | 37 min | ~8,775 | 97× |
| [What Happened to Marine Recruits Who Failed at Parris Island? (Vietnam Era)](https://www.youtube.com/watch?v=95DFOx2M1jU) | The Plan of the Day (86) | 40,044 exact | 5.4 d (9 Dec) | 21 min | 7,470 | **466×** |
| [9 Things That Kept Vietnam Vets Out of the VFW](https://www.youtube.com/watch?v=NJXYGfCh0bk) | Foxhole Stories + Foxhole Files (joint) | 79,413 | ~11 d | 24 min | ~7,219 | – |
| [Home From Vietnam, 1968: The Party Where He Didn't Belong](https://www.youtube.com/watch?v=y_d-4eQaeaE) | Foxhole Files | 49,944 | ~7 d | 23 min | ~7,135 | 12× |
| [How HARD Was Each 1960s U.S. Military Boot Camp](https://www.youtube.com/watch?v=lQkV1Y2kGpA) | LZ Hot + WW2 Tales (joint) | 90,022 | ~13 d | 24 min | ~6,925 | – |
| [Vietnam War Slang Quiz: How Many of These 50 Words Do You Still Know?](https://www.youtube.com/watch?v=NMY6N7w5SlM) | Hollis Military Quizzes + Forgotten US Military (joint) | 19,753 | ~3 d | 19 min | ~6,584 | – |

Sources for the table:
- Firebase Journal: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCDgEG9oN2tM1F2OytC9Odzg) and [channel](https://www.youtube.com/channel/UCDgEG9oN2tM1F2OytC9Odzg/videos)
- Vietnam Untold: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCNT4gbywNQqfgK5D_szqNzg)
- Saluting Distance: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCvbWOnejp_mHo63o6zgmRUw)
- The Plan of the Day: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCkirJCoCA8Ohu-TtfOsdccg)
- Other rows: the search pages above and the [Forgotten US Military](https://www.youtube.com/channel/UCOLpP7l5Bmne_8M8goAjPqg/videos), [Foxhole Files](https://www.youtube.com/channel/UCNw0QY-xjO1vM0bAPCZw_hA/videos), [The Service Years](https://www.youtube.com/channel/UC39JvhDidinj2_-3btAhu2Q/videos), [Old Corps Days](https://www.youtube.com/channel/UCQ30JSxjqfGBAHDIbK7jnCw/videos) and [Reveille & Taps](https://www.youtube.com/channel/UC5Z2NcVbCM4CNuqhnIIhhbg/videos) channel pages

**Subject table, 15 Dec vs. 8 Dec.** Both data sets were scored with the same title classifier and the same metric (median views/day, videos 1–60 days old). The 8 Dec figures were recomputed from `research/data/2026-12-08/deep/cluster_classified.json`. The query sets differ, so read the direction, not the exact values.

| Subject | 15 Dec: videos / channels / median views/day / median views / 10k+ | 8 Dec: videos / median views/day / median views | Last 14 days only (15 Dec): videos / median views/day / median views |
|---|---|---|---|
| Hollywood film vs. reality (Full Metal Jacket, Ermey, Hartman) | 4 / 1 / **8,026** / 48,526 / 2 | 3 / 17,620 / 83,442 | 4 / 8,026 / 48,526 |
| Words and slang | 8 / 5 / **4,313** / 34,876 / 7 | 11 / 316 / 3,829 | 2 / 8,803 / 38,394 |
| Horror / POW / executions | 18 / 2 / **2,193** / 12,618 / 11 | 2 / 332 / 11,550 | 12 / 2,940 / 12,618 |
| Fake veterans / veterans today | 10 / 8 / **1,172** / 24,300 / 5 | 6 / 1,594 / 19,135 | 4 / 3,924 / 41,594 |
| Coming home / going home | 36 / 12 / 373 / 9,150 / 17 | 38 / 338 / 4,382 | 8 / 225 / 2,028 |
| Boot camp (Army, Marine, Navy) | 42 / 18 / 357 / 4,670 / 16 | 74 / 118 / 1,499 | 20 / 264 / 1,737 |
| **Air Force postings, base life, jobs** | 30 / 18 / **332** / 9,150 / 15 | 17 / **654** / 15,819 | 10 / **45** / **210** |
| Navy ship and port life | 49 / 16 / 264 / 5,823 / 20 | 51 / 179 / 3,000 | 16 / 140 / 796 |
| Ranked by danger or casualties | 6 / 4 / 256 / 5,000 / 2 | 19 / 466 / 6,287 | 1 / 104 / 770 |
| Air Force basic (Lackland) | 19 / 4 / 248 / 6,042 / 5 | 15 / 394 / 6,600 | 4 / 213 / 2,275 |
| Draft and enlisting | 9 / 5 / 214 / 9,700 / 4 | 27 / 22 / 169 | 4 / 155 / 1,169 |
| Grunt field life (gear, patrols, jobs) | 36 / 14 / 100 / 1,800 / 10 | 105 / 27 / 564 | 10 / 88 / 496 |
| Overseas bases outside Vietnam (Germany, Okinawa, Korea, Japan) | 4 / 3 / 3 / 30 / 0 | 1 / 23 / 401 | 2 / 1 / 8 |

Source: `raw_2026-12-15/analysis_output.txt`, built from the pages cited above.

**Air Force evidence, item by item:**
- [American Air Force Back Then](https://www.youtube.com/channel/UChXXq7_-Zzwm8l6D_HA0tJg/videos) still has no upload since about 3 weeks ago (latest: "Drafted or the Air Force?…", 30,000). Its Clark Air Base video is at 64,379 (it was 58,778 on 8 Dec, per UPDATE_2026-12-08.md). Subscribers went from 1,110 to 1,140.
- Air Force videos new in the last 14 days, from search:
  - LZ Hot's "15 Things Air Force Recruits Did at LACKLAND in the 1960s That Are GONE Today": 530 in ~6 d (32 min)
  - "30 Hours Inside a B-52 Bomber": 241 in ~6 d
  - "LIMA SITE 85: The Secret Base in Laos the Air Force Couldn't Admit Existed — 1968": 303 in ~6 d (39 min)
  - Boots Back Then's "12 Things in the Duffel Bag" (Lackland): 2,250 in ~9 d
  - Source: [airman 1960s search](https://www.youtube.com/results?search_query=airman+1960s&sp=CAMSBAgEEAE%3D) and [korat udorn search](https://www.youtube.com/results?search_query=korat+udorn+air+base&sp=EgQIBBAB)
- Exceptions on the Air Force side:
  - [Lackland 1970 vs 1979: Ten Years at the Same Gate](https://www.youtube.com/watch?v=etpOc37iM3g) (Boots Back Then): 5,500 in 3 days (~1,833/day), 13 min — [channel](https://www.youtube.com/channel/UCgY0av1HqYPJ9vo6NfQClSQ/videos)
  - [9 Things Nobody Told the Men Who Served in Thailand During Vietnam](https://www.youtube.com/watch?v=03FITflzta4) (Foxhole Stories + Foxhole Files, joint): 14,855 in ~12 d (~1,238/day), 24 min
  - [Every Major U.S. Air Base in Vietnam, Ranked From Safest to Deadliest](https://www.youtube.com/watch?v=xkX2vJGbsDc) (NAMTRACE, 260 subs): 13,591 exact at 19.2 d — [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCx9MfqGqYxuax9lJdLXwCWQ)
  - [The BEST (and Worst) Air Force Jobs to Have in Vietnam](https://www.youtube.com/watch?v=RHlqjKp79mo) (Forgotten US Military): 16,111 at ~2 weeks — see the [channel page](https://www.youtube.com/channel/UCOLpP7l5Bmne_8M8goAjPqg/videos)
- **Flight Line Years' own video 1,** [The US Air Bases in Thailand That Officially Weren't American (1968)](https://www.youtube.com/watch?v=xEgdqY83KJs): 179 views exact at 1.7 days (uploaded 13 Dec), 23 min. Channel created 8 Dec 2026, 1 subscriber. It ranks #1 for "korat udorn air base" (this month) and #2 for "stationed in thailand vietnam war" (this month, by views; only 2 results) — [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCK7vZN7AxCCnn73TklRbZYA), [search](https://www.youtube.com/results?search_query=stationed+in+thailand+vietnam+war&sp=CAMSBAgEEAE%3D).
- **Correction to the 8 Dec notes:** the Thailand subject was not unclaimed. The Foxhole Stories/Files Thailand video was uploaded about 3 Dec. The 8 Dec searches did not surface it.

**Strategic Air Command and Cold War Air Force:**
- The views go to long, aircraft-centred documentaries on established channels:
  - DroneScapes "How Kelly Johnson's Skunk Works Created the SR-71" (65 min, streamed): 47,575
  - DroneScapes "Six Turning, Four Burning… B-36, SAC" (87 min): 20,076 in ~8 d
  - Forgotten Bases "Pease AFB" (37 min): 18,921
  - Royal Wing Files + Royal Fleet Files "Inside Britain's 4-Minute Nuclear Alert: How RAF V-Bomber Crews Lived Ready to Scramble (1962)" (25 min): 19,744 in ~10 d
  - AAFBT "Life on a SAC Bomber Base in 1960": 11,875
  - Source: [strategic air command search](https://www.youtube.com/results?search_query=strategic+air+command&sp=CAMSBAgEEAE%3D)

**Overseas bases outside Vietnam and Thailand are nearly empty and get almost no views:**
- Back in Basic "Stationed on Okinawa in 1965…" (30 min): 0 views at ~3 d
- Back in Basic "American Soldier in Germany 1960s…": 15 views at ~6 d
- Cold War Barracks "…Guarding the Fulda Gap": 188 at ~3 w
- Forgotten Bases "Inside the American Military Towns of Cold War Germany" (37 min): 1,565
- Kaserne Road base-remains videos: 45–209
- Source: [okinawa search](https://www.youtube.com/results?search_query=stationed+on+okinawa+1960s&sp=EgQIBBAB), [germany search](https://www.youtube.com/results?search_query=stationed+in+germany+1960s+army&sp=EgQIBBAB), [cold war soldier life search](https://www.youtube.com/results?search_query=cold+war+soldier+life&sp=CAMSBAgEEAE%3D)
- England: no narrated 1960s US-airman video appeared. The results were RAF Lakenheath live streams and base-history videos — [england search](https://www.youtube.com/results?search_query=american+air+base+england+1960s&sp=EgQIBBAB).

**Asian ports framed as one serviceman's liberty or arrival still work:**
- Olongapo: 153,566
- "Don't Drink. Don't Argue. Don't Be a Hero." Shore Patrol night in Olongapo: 20,800 at ~6 d
- Cubi Point: 20,000 at ~8 d
- Yokosuka weekend: 7,832 at ~12 d
- [In 1966 a Navy Suit Cost $35 in Hong Kong…](https://www.youtube.com/watch?v=eyk1dJqz23U): about 4,000 at about 7 hours (channel page, rounded)
- AAFBT Clark Air Base arrival: 64,379
- Source: [Reveille & Taps](https://www.youtube.com/channel/UC5Z2NcVbCM4CNuqhnIIhhbg/videos)

### Inferences
- Subjects rise and fall within one to two weeks. Air Force postings were the best subject on 8 Dec, mostly because of one channel (AAFBT). With that channel inactive, new Air Force uploads are weak: median 210 views in the last 14 days, from 10 videos on 10 channels, mostly tiny ones.
- The demand that existed was for **a young airman's personal arrival or experience at a named place** (Clark, Lackland, Da Nang, Thailand). Base-history and aircraft-spec angles draw a different, more aviation-minded audience. These are judgment calls from small samples.
- Thailand now has one competing video (14,855). Its framing is "9 Things Nobody Told the Men Who Served in Thailand". That shows there is an audience for the subject, and also that Flight Line Years is no longer first.
- The jumps in words/slang and in horror are partly sample effects: many new videos from a few channels, Vietnam Untold uploading daily, and joint uploads.

### Gaps
- No exact upload dates for search-only videos, so their views/day are estimates (± half a week).
- Thumbnails were not read: the image host was not used, and earlier notes say it is not reachable from this environment.
- Joint uploads ('Nam Archive, LZ Hot, Iron Decades, Foxhole Stories, Hollis, Royal Wing Files) carry no channel ID in search results, so their subscriber counts were not read.
- Air Force subject samples are small (10 videos in the last 14 days).

## Q2. Which small or new channels (under ~20k subscribers) had a video far outperform their size recently, and on what subject?

### Takeaway
Six small channels had breakouts of 35× to 466× their subscriber count in the last three weeks:
- The Plan of the Day (86 subs): failed Parris Island recruits
- Firebase Journal (1,040): a 14-year-old soldier
- Saluting Distance (1,290): Full Metal Jacket, Ermey and drill instructors
- Tertisk (184): first week home
- NAMTRACE (260): units and bases ranked by deaths
- Vietnam Untold (2,410): horror and POWs

Every breakout is about Marines, boot camp, Vietnam combat or coming home. **None is about the Air Force.**

### Cited Findings

**Subscriber changes, 8 Dec to 15 Dec** (8 Dec from `research/data/2026-12-08/channels_dec8.jsonl` and `new_channels.jsonl`; 15 Dec from the channel pages linked):

| Channel | 8 Dec | 15 Dec | Change |
|---|---|---|---|
| [Saluting Distance](https://www.youtube.com/channel/UCvbWOnejp_mHo63o6zgmRUw/videos) (created 22 Nov 2026) | 276 | 1,290 | +1,014 (4.7×) |
| [US Mission](https://www.youtube.com/channel/UCsZDXQnlD3cX1lO5b7DSyiA/videos) | 2,040 | 3,090 | +1,050 |
| [Foxhole Files](https://www.youtube.com/channel/UCNw0QY-xjO1vM0bAPCZw_hA/videos) | 3,570 | 4,090 | +520 |
| [Firebase Journal](https://www.youtube.com/channel/UCDgEG9oN2tM1F2OytC9Odzg/videos) (created 26 Oct 2026) | 732 | 1,040 | +308 (+42%) |
| [Boots Back Then](https://www.youtube.com/channel/UCgY0av1HqYPJ9vo6NfQClSQ/videos) | 808 | 1,040 | +232 |
| [Reveille & Taps](https://www.youtube.com/channel/UC5Z2NcVbCM4CNuqhnIIhhbg/videos) | 1,380 | 1,580 | +200 |
| [Old Corps Days](https://www.youtube.com/channel/UCQ30JSxjqfGBAHDIbK7jnCw/videos) | 1,780 | 1,940 | +160 |
| [Forgotten US Military](https://www.youtube.com/channel/UCOLpP7l5Bmne_8M8goAjPqg/videos) | 2,000 | 2,050 | +50 |
| [American Air Force Back Then](https://www.youtube.com/channel/UChXXq7_-Zzwm8l6D_HA0tJg/videos) | 1,110 | 1,140 | +30 (no new uploads) |
| [The Service Years](https://www.youtube.com/channel/UC39JvhDidinj2_-3btAhu2Q/videos) | 2,830 | 2,830 | 0 (new 7–11 min videos get 290–1,200) |

**Breakouts on small channels:**
- **The Plan of the Day.**
  - Channel created 2 Dec 2026. 9 videos, 86 subscribers.
  - "What Happened to Marine Recruits Who Failed at Parris Island? (Vietnam Era)": 40,044 exact in 5.4 days, 21 min. That is 466× its subscribers, against a median of 490 for its other 8 videos.
  - Its follow-ups "…Who Failed the Test? (1965)" (4,339 in 3.3 d) and "…Who Was Too Heavy?" (92 in 4.3 d) fell off quickly.
  - It positions itself on original records ("One Day in the Service, From the Original Logs"; "Life Aboard a Navy Destroyer in 1961: From Midwatch to Bread and Water", 2,287).
  - Source: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCkirJCoCA8Ohu-TtfOsdccg), [channel](https://www.youtube.com/channel/UCkirJCoCA8Ohu-TtfOsdccg/videos)
- **Firebase Journal.**
  - Created 26 Oct 2026. 31 videos, uploading about daily, 20–30 min each.
  - "He Enlisted at 14 and Died in Vietnam at 15. His Squad Never Knew": 156,628 in 3.4 days, against a median of about 852 for its other 14 RSS videos.
  - Other recent videos: "8 Rules Tunnel Rats Followed…" 6,230; "8 Rules Every Point Man Lived By…" 4,185 in 1.4 d.
  - Its ranked-casualty videos did poorly: "Every Year of the Vietnam War Ranked by How Many Never Came Home" 782; "Every Helicopter Job… Ranked…" 681.
  - Source: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCDgEG9oN2tM1F2OytC9Odzg)
- **Saluting Distance.**
  - Created 22 Nov 2026. 12 videos, all 10–17 min except one of 30 min. Median views across its 12 videos: about 24,600.
  - Hits: Full Metal Jacket vs. the Real Parris Island 150,969; What R. Lee Ermey Really Did in Vietnam 93,074; Why DIs Wear That Hat 88,649; Has Marine Boot Camp Gone Soft? 58,111; Why Marine Drill Instructors Talk Like That 57,036.
  - Misses: Why the M16 Jammed in Vietnam 433 (8.3 d); Full Metal Jacket vs the Real Battle of Hue 629 (3.3 d).
  - Source: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCvbWOnejp_mHo63o6zgmRUw)
- **Tertisk.**
  - Created 8 Nov 2026. 184 subscribers, 6 videos of 29–31 min.
  - "The First Week Home From Vietnam — What Returning Soldiers Actually Faced": 35,205 exact (30.5 d, 191×).
  - "Vietnam Veterans Had Their Own Language — So What Did It Mean?": 10,393.
  - The later videos got 740, 1,441 and 65.
  - Source: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCk9HylMlQgXRCpYvc_s0TdA)
- **NAMTRACE.**
  - 260 subscribers, 16 videos. The account was created in 2019, so it may be a repurposed account.
  - Ranked series: "7 Marine Bases Near Da Nang, Ranked From Safest to Deadliest" 31,091 (9.3 d); "U.S. Divisions in Vietnam, Ranked by How Many Never Came Home" 26,256; provinces 14,029; air bases 13,591.
  - The newest ranked video, "Vietnam's Most Dangerous U.S. Navy Bases, Ranked…", has 422 at 2.2 d.
  - Source: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCx9MfqGqYxuax9lJdLXwCWQ)
- **Vietnam Untold.**
  - 2,410 subscribers, 43 videos. RSS gives the account a 2006 creation date, so it is likely repurposed.
  - Daily uploads of 31–46 min, all horror titles. Median of its last 15 videos: 11,420. Top: "What The Vietnamese Did To American POWs Will Haunt You", 233,095.
  - This is tragedy content, which the channel brief excludes.
  - Source: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCNT4gbywNQqfgK5D_szqNzg)
- **Old Corps Days.** "What Full Metal Jacket Got Wrong About Private Pyle": about 53,000 at 7 d. "What a Dishonorable Discharge Did to a Vietnam Marine in 1969": about 21,000 at 10 d — [channel](https://www.youtube.com/channel/UCQ30JSxjqfGBAHDIbK7jnCw/videos).
- **Foxhole Files** switched to story-led single-man titles:
  - "Home From Vietnam, 1968: The Party Where He Didn't Belong": 49,944 at ~7 d
  - "He Left Vietnam on Sunday. On Monday He Was Home.": about 11,000 at 4 d
  - "One Man's Year in Vietnam, Part 1/2": about 3,200 and 988
  - Source: [channel](https://www.youtube.com/channel/UCNw0QY-xjO1vM0bAPCZw_hA/videos)
- **Boots Back Then is back on Air Force subjects.** The 8 Dec update said it had switched to religious Shorts. It has since posted "Lackland 1970 vs 1979" (about 5,500 at 3 d), "The Rise and Fall of Amarillo Air Force Base" (about 1,800 at 6 d) and "How the 1960s Air Force Mess Hall Was Different" (about 4,700 at 10 d) — [channel](https://www.youtube.com/channel/UCgY0av1HqYPJ9vo6NfQClSQ/videos).

**Joint-upload networks keep launching spin-offs.** British versions now exist:
- Royal Wing Files + Royal Fleet Files, "Inside Britain's 4-Minute Nuclear Alert…": 19,744
- Kitbag Files + Royal Wing Files, "Why 1970s Guards Recruits at Pirbright Trained for 20 Weeks…": 11,841
- Royal Fleet Files solo: 2,804 and 767
- Source: [strategic air command search](https://www.youtube.com/results?search_query=strategic+air+command&sp=CAMSBAgEEAE%3D), [vietnam veterans 1960s military, week](https://www.youtube.com/results?search_query=vietnam+veterans+1960s+military&sp=EgQIAxAB)

### Inferences
- A breakout on a small channel is usually **one video, followed by steep decay**, even when the follow-ups use the same title:
  - The Plan of the Day: 40,044, then 4,339, then 92
  - Tertisk: 35,205, then 10,393, then under 1,500
  - NAMTRACE: 31,091, then 422
- The wins that last come from channels that find a new hook every few videos. Saluting Distance went from drill instructors' hats to Full Metal Jacket to Ermey's real records.
- A new channel's first breakout typically arrived after 4 to 15 uploads:
  - The Plan of the Day: about video 4
  - Firebase Journal: about video 28
  - Saluting Distance: video 2
  - Tertisk: video 1

### Gaps
- No Social Blade or daily growth data (the host is blocked here), so growth rests on two readings 7 days apart.
- Subscriber counts for the joint-upload channels were not read.
- I found no Air Force-only channel under 20k subscribers with a breakout in the last 14 days.

## Q3. Which title patterns and lengths are the winners using?

### Takeaway
What wins now:
- a **specific surprising hook** (real records or real footage against a movie; a named individual; "what happened to recruits who failed"); or
- **insider language** (words, slang, quizzes, "fake veteran" tells).

The patterns that launched the niche have cooled: "first 24 hours / a young airman's", "how 1960s X was different: N things you'll never see again", "X vs. Y" comparisons and place-and-year titles. On length, 17–25 min is still the safest band (50% reach 10k+). Very short 10–12 min explainers win on one channel style (Saluting Distance, Forgotten US Military). 35–60 min works for Navy narratives and horror.

### Cited Findings

**Title formats** (median views/day; all 1–60 days, then last 14 days only):

| Format | 1–60 days: videos / median views/day / median views / 10k+ | Last 14 days: videos / median views/day / median views / 10k+ |
|---|---|---|
| Film vs. reality, or "real footage / real records" in the title | 6 / **11,941** / 69,158 / 4 | 5 / 10,526 / 45,241 / 3 |
| Words / slang / quiz | 9 / **6,584** / 50,000 / 8 | 3 / 6,584 / 19,753 / 2 |
| Single-person story hook ("He…", "The nurse who…", "The party where…") | 11 / 1,805 / 5,139 / 5 | 8 / 1,109 / 4,747 / 3 |
| Horror superlatives ("Most TERRIFYING", "Will Haunt You"), 1 channel | 21 / 800 / 10,812 / 11 | 10 / 2,940 / 10,456 / 5 |
| "A young airman/sailor's first 24 hours / first week" | 18 / 623 / 28,265 / 13 | 2 / **146** / 1,406 / 0 |
| Ranked (best/worst, safest/deadliest) | 20 / 510 / 12,296 / 11 | 3 / **122** / 681 / 0 |
| Veterans today / fake vets / "won't do" | 10 / 503 / 5,187 / 4 | 4 / 3,924 / 41,594 / 2 |
| "What X did to a recruit who…" / "What happened to…" | 11 / 449 / 11,000 / 6 | 5 / 1,324 / 4,339 / 2 |
| X vs. Y / who had it worse | 23 / 347 / 5,500 / 8 | 9 / **188** / 1,881 / 1 |
| "How 1960s X was different: N things you'll never see again" / "gone today" | 23 / 220 / 6,900 / 8 | 5 / 474 / 4,745 / 1 |
| Other numbered lists | 48 / 145 / 2,750 / 17 | 12 / 82 / 844 / 1 |
| Place and year ("Life at Fort Ord in 1966", "Stationed on Okinawa in 1965") | 30 / 121 / 2,518 / 10 | 13 / **50** / 249 / 2 |
| "Why…" explainers | 21 / 70 / 1,200 / 2 | 9 / 52 / 433 / 0 |

**Length bands** (videos 1–60 days old):

| Length | Videos | Median views/day | Median views | 10k+ |
|---|---|---|---|---|
| Under 8 min | 3 | 32 | 36 | 0% |
| 8–12 min | 35 | 286 | 8,300 | 43% |
| 12–17 min | 58 | 175 | 3,202 | 33% |
| 17–25 min | 121 | 360 | 9,800 | **50%** |
| 25–35 min | 57 | 238 | 3,300 | 32% |
| 35–60 min | 49 | 595 | 11,420 | 51% |
| 60 min and over | 3 | 14,025 | 138,506 | 100% (podcasts and compilations) |

Source for both tables: `raw_2026-12-15/analysis_output.txt`, from the pages cited in Q1 and Q2.

**Examples:**
- Real-record or real-footage tags in brackets, from Saluting Distance:
  - "(Real Records)": 93,074
  - "(Actual 1966 Footage)": 150,969
  - "(Real 1969 Footage)": 45,241
  - "(A Tragic Story Led To It)": 88,649
  - Source: [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCvbWOnejp_mHo63o6zgmRUw)
- An era tag in brackets on a question title: "What Happened to Marine Recruits Who Failed at Parris Island? (Vietnam Era)", 40,044 — [RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCkirJCoCA8Ohu-TtfOsdccg)
- A long compilation: "What It Was Like to Be the New Guy in a Vietnam Rifle Platoon (TERRIFYING)", 113 min, 98,175 at ~7 d (joint upload) — [vietnam veteran search](https://www.youtube.com/results?search_query=vietnam+veteran&sp=CAMSBAgEEAE%3D)
- Within-channel decay of the "different / never see again" format (Boots Back Then, Air Force basic training videos; channel-page rounded views, newest first): 4,700; 9,700; 9,000; 2,600; 3,800; 6,000; 11,000; 4,200. The earlier videos in the series had 51,000 and 16,000 — [channel](https://www.youtube.com/channel/UCgY0av1HqYPJ9vo6NfQClSQ/videos).
- AAFBT's "A Young Airman's…" titles (13 videos, all 20–24 min) range from 7,600 to 73,000 — [channel](https://www.youtube.com/channel/UChXXq7_-Zzwm8l6D_HA0tJg/videos). A copy of the pattern in the last 14 days, Boots Back Then's "How the First 24 Hours at Lackland Were Different in 1965", has about 2,300 at 13 d.

**Thumbnails:** not read in this pass (see Gaps). On 8 Dec, winners and losers used the same AI-photo, 2–4 big words, emotional-face style (BEST_IDEAS_2026-12-08.md §5).

### Inferences
- The best title for the Air Force lane now (judgment) pairs one checkable surprise with a real-source tag and a named place and year. For example: "[Surprising fact] at [Base], [Year] (Real Air Force Records)". Avoid "A Young Airman's First 24 Hours…", "…Things You'll Never See Again" and plain "Stationed at X in 1966" titles: these formats have last-14-day medians of 146, 474 and 50 views/day.
- 17–25 min remains the default length, and Flight Line Years' 23 min fits it. A 10–12 min explainer is a credible second format, if each video has one sharp hook.

### Gaps
- Small samples per format (3–23 videos); the classification is regex-based.
- No click-through or retention data; nothing visible from outside.
- Thumbnails were not fetched.

## Q4. Are any subjects saturated now (many copies, falling views)?

### Takeaway
Yes:
- **Marine and 1960s boot camp:** 20 new videos from 12 channels in 14 days, median 1,737 views, 8 under 1,000.
- **Comparison titles:** last-14-day median 1,881.
- **"How X was different / never see again" lists.**
- **"A young airman's first…" POV titles.**
- **Ranked-by-casualties lists**, which went from 31k and 26k to under 800 within about two weeks.

Words/slang and fake-veteran titles are still strong but are being copied quickly (at least 6 channels). Air Force postings are not crowded. Their problem is low demand for new uploads, not copies.

### Cited Findings
- **Boot camp.** Videos 15–60 days old: 22 videos, median 11,846 views, 12 over 10k. Last 14 days: 20 videos from 12 channels, median 1,737, 4 over 10k, 8 under 1k. Examples from the last 14 days:
  - US Mission "12 Things Marine Boot Camp Did in the 1960s That Are Banned Today": 5,002
  - Walt Mercer "Army Drill Sergeant vs. Marine Drill Instructor in 1966": 1,881
  - LZ Hot "Army Basic vs Marine Boot Camp in the 1960s": 1,593
  - Pops Mahoney "A Recruit Punched His Drill Instructor in 1966…" (a copy of Old Corps Days' 408k title): 571
  - The Untold War Files "How Hard Was 1960s Boot Camp?…": 194
  - Reveille Years "What Happened If You Failed Marine Boot Camp in the 1960s": 0
  - Sources: [basic training 1960s search](https://www.youtube.com/results?search_query=basic+training+1960s&sp=CAMSBAgEEAE%3D), [1960s boot camp week search](https://www.youtube.com/results?search_query=1960s+boot+camp&sp=EgQIAxAB), `analysis_output.txt`
- **Comparison ("vs.") titles.** Last 14 days: 9 videos from 8 channels, median 1,881, 1 over 10k (same sources).
- **Ranked by casualties or danger.** NAMTRACE 31,091 and 26,256, then 422. Firebase Journal 782 and 681. Last 14 days: 3 ranked videos, median 681, none over 10k — [NAMTRACE RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCx9MfqGqYxuax9lJdLXwCWQ), [Firebase Journal RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCDgEG9oN2tM1F2OytC9Odzg).
- **Full Metal Jacket / Hollywood vs. reality.** It spread from Saluting Distance to Old Corps Days (Private Pyle, about 53,000) within about a week, while Saluting Distance's fourth Full Metal Jacket title got 629 — [Saluting Distance RSS](https://www.youtube.com/feeds/videos.xml?channel_id=UCvbWOnejp_mHo63o6zgmRUw), [Old Corps Days](https://www.youtube.com/channel/UCQ30JSxjqfGBAHDIbK7jnCw/videos).
- **Words and slang.** At least 6 channels in 60 days:
  - The Service Years: 265,385 and 50,000
  - Foxhole Files: 189,541
  - 'Nam Archive: 159,123
  - Tertisk: 10,393
  - Hollis quiz: 19,753
  - Old Corps Days "12 Words Old Marines Still Say…": about 4,900 at 2 d
  - The Service Years "Army vs. Marines in Vietnam: The Words They Never Agreed On": about 3,900
  - Sources: Q1 and Q2 links
- **Coming home.** 15–60 days: median 10,500 (28 videos). Last 14 days: median 2,028 (8 videos, 4 under 1k). The exception is story-led titles (Foxhole Files "The Party Where He Didn't Belong", 49,944).
- **Air Force.** Not crowded: 10 videos from 10 channels in 14 days. But weak: median 210 views. Lackland "different" lists are being copied (Boots Back Then, LZ Hot, Forgotten US Military), with recent ones at 530–4,700.
- **Mass-upload newcomers still get nothing:**
  - Back in Basic: 0–15 views
  - Reveille Years: 0–3
  - THE CLASSIC YEARS OF LOST NOSTALGIA: 5
  - The Huey Years: 18
  - True War Stories TV: 9
  - Source: [vietnam veterans 1960s military, week](https://www.youtube.com/results?search_query=vietnam+veterans+1960s+military&sp=EgQIAxAB)

### Inferences
- On the measured cycles, a hook here stays productive for about **1–3 weeks** before copies pull the median under 2,000. Plan to test new hooks rather than repeat a pattern that has worked.
- For Flight Line Years (judgment): the Air Force lane is open but quiet. Growth probably depends on borrowing a proven hook (real records or footage, a story, insider words) and applying it to Air Force subjects, not on the subject alone. Possible titles:
  - "Words Only 1960s Airmen Understood"
  - "What the Air Force Did to an Airman Who… (Real Records)"
  - "Thailand 1968: What Nobody Told the Airmen" (but note the Foxhole Thailand video)

### Gaps
- Two readings only (8 and 15 Dec), with different query sets. Saturation is inferred from medians by age band, not from tracking the same videos over time (apart from a few named ones).
- Horror content was measured but is outside this channel's rules; it was not assessed further.
