# Video 5 narration

- `VO5_original_as_recorded.mp3`: the ElevenLabs recording as sent (13:57.1).
- `VO5_clean.mp3`: **use this one** (14:35.1, -14.8 LUFS, true peak -2.2 dB).

## What changed

1. **One stray line cut.** At 11:22 in the original the voice says "Would the draft board call your number?". It is not in this script; it is a line from video 4. Confirmed on four separate clips, then cut inside the silence on each side.
2. **Pauses added** at all 75 paragraph breaks: 1.6 s before each "Number..." entry, 1.1 s before teaser lines and big turns, 0.85 s elsewhere. 40.5 s in all.
3. **Levelled** with a gentle limiter.

## Checks

- The original and the clean file were each transcribed and compared with the script word by word. Apart from the stray line, the only differences are spellings and numerals.
- Same voice as video 4 by measurement (spectrum match 0.992; median pitch 99 Hz against 105 Hz).
- The user listened to the names (1 January 2027): all fine except Cam My, which is read as "my". That sentence is being recorded again without the name ("...caught in the jungle, and its wounded..."). Show "near Cam My" on screen instead. **`VO5_clean.mp3` still has the old sentence until the new take is dropped in.**
- `../edit/paras.json` holds the start time of every paragraph in the clean file. `clean_vo.py` is the script used.
