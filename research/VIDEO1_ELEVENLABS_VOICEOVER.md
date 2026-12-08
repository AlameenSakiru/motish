# ElevenLabs voiceover: Flight Line Years, video 1

Written 8 December 2026. ElevenLabs changes often. Eleven v4 came out on 28 September 2026. Its settings below come from ElevenLabs' own help pages, which I read through search results because the site blocks automated readers here. If a menu or slider in the app looks different, trust the app.

## The short version

1. Create one narrator voice with **Voice Design**, using the prompt below. Keep it for every video: the same voice is part of the channel's identity.
2. Upload `elevenlabs_pronunciation_flightline.pls` as a pronunciation dictionary.
3. Generate with **Eleven v4**, one part at a time, from `VIDEO1_NARRATION_ELEVENLABS_V4.txt`.
4. Listen for the problems in the checklist and redo only the paragraphs that fail.
5. Generate the final audio on a **paid plan**. ElevenLabs' help page says audio made on the free plan cannot be used commercially, and a monetized channel is commercial.

---

## 1. Voice Design prompt (copy and paste)

```
A mature American man in his late fifties with a warm, low, slightly weathered voice and a neutral General American accent. He is narrating a calm, respectful history documentary about U.S. Air Force airmen in the 1960s. His pace is slow and measured, his diction is clear, and his tone is steady and grounded, with quiet authority and warmth. Never theatrical, never salesy, never a dramatic movie-trailer style. Close-mic studio recording, clean and dry, with no background noise, no music and no reverb.
```

Why this voice: the audience is mostly veterans in their late 70s and 80s and their families. A calm, mature narrator suits a history documentary for them, and "slow and measured" matters because Eleven v4 has no speed slider.

Don't name a real actor or narrator in the prompt. The voice should be original, not an imitation of someone.

**Preview text** (paste into the preview box; it has no Thai names, so you are judging only the voice):

```
On the first of September, 1965, Thailand's interior minister told reporters in Bangkok that the United States was not bombing other countries from bases in Thailand. That same year, American squadrons were flying from those bases to strike North Vietnam. By 1968, close to thirty-six thousand American airmen were stationed in Thailand. And officially, not one of those bases was American.
```

Voice Design gives three options. Pick the one that:
- sounds like a real person talking, not someone reading an advert;
- stays calm on "And officially, not one of those bases was American" without going dramatic;
- has no accent drift and no hiss or room echo.

If none fits, generate again; don't settle. Save it as **Flight Line Narrator**.

## 2. Pronunciation dictionary

Upload `elevenlabs_pronunciation_flightline.pls` wherever your ElevenLabs workspace keeps pronunciation dictionaries, and switch it on for this project. It covers the Thai names: Korat, Takhli, Ubon, Udorn, Nakhon Phanom, U-Tapao, Sattahip, Don Muang, Mekong, Nong Khai, Thanon Mittraphap, Thanom Kittikachorn, farang, and Khe Sanh. It uses "alias" rules, which ElevenLabs says work on every model. The aircraft codes are already spelled out in the narration files ("F one-oh-five", "B fifty-two").

If a name still comes out wrong after the dictionary is on, tell me which one. I'll respell it directly in the text.

## 3. Model and settings

| Setting | Value | Why |
|---|---|---|
| Model | **Eleven v4** | ElevenLabs' newest model, which it pitches for audiobooks and voiceovers. It takes up to 10,000 characters a go; the longest part here is about 4,500 |
| Stability | **60** to start | Steadier delivery across a 22-minute script. If it sounds flat, try 50. If the tone or pace changes between parts, try 70 |
| Similarity | **75** | Keeps it close to the designed voice |
| Style, Speed | Not available on v4 | ElevenLabs says v4 has neither slider. Pace comes from the voice and the text |
| Download | The highest-quality format your plan offers (WAV if available) | Cleaner for editing |

These numbers are starting points, not tested results. Generate part 1, listen, then adjust once before doing the rest. Keep the same settings for all nine parts.

**If Eleven v4 sounds too emotional or too fast:** switch to Eleven Multilingual v2 with the same voice. Set Speed to about 0.9 and Stability to about 50, and generate from the plain file, `VIDEO1_NARRATION_THAILAND_1968.txt`. Don't use the tagged file with v2, because it may read the brackets aloud.

## 4. The delivery directions in the script

`VIDEO1_NARRATION_ELEVENLABS_V4.txt` is the narration split into nine parts, with a few audio tags in square brackets. Eleven v4 treats these as directions, not words. A tag carries on until the next one, so there are only fifteen in the whole script:

| Where | Tag |
|---|---|
| Opening | [calm, measured, documentary narrator] |
| "And officially, not one of those bases was American." | [slower, with quiet weight] |
| Most section starts | [calm, measured] or [steady, measured] |
| The map | [calm, clear, steady pace] |
| The night Udorn was hit | [serious, steady, restrained] |
| The secret missions | [quiet, measured] |
| How they lived | [warm, relaxed] |
| "Then came the biggest change of all." (the bombing halt) | [serious, slower] |
| The VA note for veterans | [gentle, sincere] |
| The close | [warm, sincere, unhurried] |

Paste one part at a time: everything from just under a `####` line to the next `####` line. Never paste the `####` lines. Nine parts come to about 19,400 characters; allow roughly double that in credits for retakes.

ElevenLabs says v4 doesn't support pause tags. Leave the pauses to the edit (see step 6).

## 5. Listening checklist (redo any paragraph that fails)

- **Names:** Korat, Udorn, U-Tapao, Nakhon Phanom, Thanom Kittikachorn, Khe Sanh.
- **Aircraft:** "F one-oh-five", "B fifty-two", "E C one twenty-one", "A C one thirty".
- **Numbers:** "forty-one thousand", "four hundred and sixteen thousand", "seven hundred and two million".
- **Quotes** sound like quotes, especially "Today is Sunday", "free cheer at the nearest bar", and "highly unlikely that such operations could remain secret indefinitely".
- **The Udorn attack** sounds serious and calm, not like a thriller.
- **No artefacts** at the start or end of a part: clicks, breaths cut short, or a sudden change in volume.
- **The same voice throughout.** Play the end of part 3 next to the start of part 7. They should sound like the same man in the same room.

Redo only the paragraph that fails, using the same settings. Don't regenerate a whole part for one bad word.

## 6. In the editor

- **Between parts:** about 1 to 1.5 seconds of silence, plus the footage beats marked 🎞 in the script.
- **Before a key line:** about half a second before "And officially, not one of those bases was American" and before "Then came the biggest change of all."
- **Loudness:** bring the voice to about −14 LUFS overall, which is roughly where YouTube plays audio back.
- **Music:** if you use any, keep it well under the voice, and use only music you have the rights to. The script's footage rules apply here too: no music lifted from the old films.
- **Captions:** upload `VIDEO1_CAPTIONS_TRANSCRIPT.txt` to YouTube as a transcript and let YouTube sync the timings. It has the real spellings ("F-105", "Korat"), not the voice-only ones in the narration files.
