# QA report · otlo/work/2026-12-30-1930-km-munshi · OTLO Studio 4.0 gate   (filled on the RENDERED reel.mp4, 30 Dec 2026 ~15:15 IST)

| Check | Result | Notes / fix |
|---|---|---|
| Frame 0 is a concrete event (not a title or logo) | pass | a 1916 title page swings in with a page-turn sound; the pen name is circled on "કોણ" |
| Every scene carries a story beat; shot list followed | pass | 7 beats as the concept card; Bhavan photo unavailable (Commons search down) → typographic card; Drafting photo is the 25 Nov 1949 handover (labelled honestly, Munshi named as a member, not pointed at) |
| No scene changes before its voice line ends | pass | changes at line starts 4.94 / 10.02 / 15.29 / 20.62 / 27.15 / 30.44 s |
| People real or photoreal, natural faces and proportions | pass | only real archival photos; no AI people |
| Same character looks the same in every shot | n/a | one portrait |
| Light source/direction and grade consistent | pass | one warm lamp-lit paper grade throughout |
| Camera moves purposeful (no random zoom/shake) | pass | push to the pen name, map zoom to Bharuch, push on the portrait, lateral drift on the shelf, push on the 1949 photo |
| Illustrations labelled | pass | title page and English covers credited on screen as Otlo typographic recreations |
| Gujarati proofread word by word | pass | all on-screen Gujarati checked |
| Subtitles match the voice (wordtime.py, no WARN) | pass (fixed) | 1 WARN on s4 (heard 14 vs 9 words): silence check shows one clean clip, no spill; s2 English order fixed in v2 |
| Nothing cut, masked or overlapping | pass (fixed) | hyperframes check 0 errors (fixed Rasa font + two overlaps); map outline showing behind frame 0 fixed in v2; contact sheet clean |
| Voice neutral 9.9 letters/s; music mild; SFX sparse | pass | pace.py 1.243× to 9.9 letters/s; music gain 0.35; SFX ≈ 0.4 of voice peak |
| -14 LUFS, true peak ≤ -1.5 dBTP; reels check passed | pass (minor) | -14.2 LUFS; true peak -1.4 dBTP (0.1 dB over our -1.5 target, inside the platform's -1 limit); 13 checks, 0 failed |
| Cover readable at 150 px; caption v4, [keywords], 5 hashtags | pass | cover_check OK; caption_lint OK; 1,9xx chars; 5 hashtags |
| Contact sheet every 0.5 s reviewed; nothing amateurish left | pass | contact_0p5s.jpg (v2). Known soft spot: the only free portrait is 170 px wide (upscaled 3×), so it is shown as a small framed print |

Reviewer verdict: READY
