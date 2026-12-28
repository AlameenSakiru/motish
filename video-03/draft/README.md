# Video 3 draft

Your clean narration (`../voice/VO3_clean.mp3`) with the 1966 Air Force film *A Day in Vietnam*, the 1968 Tan Son Nhut Thanksgiving film, cards and a map. 8:53 long, 1920x1080, 30 fps, **full frame**: the 4:3 film is cropped to fill the 16:9 screen, with the framing set shot by shot so heads and key details stay in (`edit/edl3.py`, YPOS).

- **The full video, `VIDEO3_DRAFT_FULL.mp4` (374 MB), is not in the repository** (GitHub refuses files over 100 MB). It was sent to you in the chat.
- **The 12 section files are here**, `VIDEO3_DRAFT_01.mp4` to `VIDEO3_DRAFT_12.mp4`, one per script section.
- Every shot, with its source and caption, is in `../SHOT_LIST.md`. Credits and rights: `../CREDITS.md`.

## What is in it

- **110 shots**, average 4.8 seconds.
- **Film is 88% of the running time**; cards 8.5%; map 1%; end screen 2%.
- **Sync:** one continuous voice file under one continuous picture. Every paragraph's pictures start on its first word.
- **Loudness:** −14.5 LUFS, true peak −1.9 dB. No black stretches.
- **Title:** "ONE DAY ON THE BASE" at 0:28, over A-1s in silhouette at dawn.
- **End screen:** the last 12 seconds (from 8:41). Put a video element over "WATCH NEXT" (left) and a subscribe element on "SUBSCRIBE" (right).

## Checks done

- A frame every 2 seconds through the whole video was reviewed, and these were fixed:
  - an overexposed first frame on the F-100 engine start
  - a nearly black title background (moved to the A-1 silhouettes)
  - a C-133 shot with a blur passing the lens
  - the same F-100 hangar shot appearing three times, and the same C-133 three times
  - a black frame at the start of a field-kitchen shot, and a dark frame before the rice paddy
  - the closing face shot running into an arm wipe and an empty frame
  - a nearly black closing background
- The Thanksgiving film was colour-corrected lightly; shots with white punch holes are not used.
- Every fixed shot was checked again at its start, middle and end.
- Full-frame version (28 Dec): every film shot was previewed with its kept area marked, 28 shots were reframed, and the whole video was reviewed again every 2 seconds. That review also caught and removed a 0.3 s flash of a lab scribble at the start of the latrine shot (2:04).
- The only still moments are a locked-off shot of an F-100 at 0:58 (3.5 s) and the end screen.

## Before you publish

1. Run the Content ID check in `../CONTENT_ID_TEST.md`.
2. Watch it once with sound, especially to confirm the names Tan Son Nhut and Bien Hoa.
3. Confirm your ElevenLabs plan allows commercial use.
