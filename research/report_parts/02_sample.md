## Step 2. The sample

**1,453 channels and 33,124 videos, measured from 374 YouTube search pages across 187 keywords.**

- **No API key was available**, so I read public pages: the search page for each keyword, each channel's Videos tab, and each channel's public feed. Requests ran one at a time with a pause between them. YouTube never showed a bot check.
- **Round 1:** 145 keywords in 32 niches, two search pages each (videos uploaded this month, and this year). From each page I took the first channels with a video over 8 minutes: up to 5 from the month page and 3 from the year page. That gave 1,124 usable channels.
- **Round 2:** 42 more keywords in the seven lanes that led after round 1, giving 329 more channels. Cross-niche tables use round 1 only, so the extra keywords do not tilt the comparison.
- **Round 3** (added after you asked for shorter videos and higher views): 60 more keywords aimed at formats and lanes the first rounds had only touched, giving 463 more usable channels. It is used only in the section "Round 3: what a new account has to do" and in the decision; Steps 3 to 7 stay on rounds 1 and 2 so they describe one fixed sample. All three rounds together: 494 search pages, 247 keywords, 1,916 usable channels.
- **For every channel:** name, link, subscribers, total videos, account creation date, and its latest videos (up to 30) with views, upload age and length. The latest 15 videos carry exact views and dates from the feed; older ones carry YouTube's rounded figures.
- **Channel age** is taken from the oldest listed video when the whole catalogue is visible, using the upper bound of YouTube's rounded ages. The account creation date is recorded separately, and the two often disagree.
- 16 channels returned no usable data and 52 hide their subscriber count. 826 of the channels have under 20,000 subscribers.

Files, all in this folder:

- `data/channels.csv`: one row per channel.
- `data/channel_videos.csv`: one row per video.
- `data/titles.csv`: the titles used in Step 7.
- `data/search_results.jsonl` and `data/channels_raw.jsonl`: the raw pages as read.
- `data/keywords.csv`: every keyword and its niche.
- `out/tables.md`: every table in full. `out/channels_by_lane.md` and `out/new_channels_by_niche.md` list the channels behind them.
- `scripts/`: the collector, the analysis and the report builder.
