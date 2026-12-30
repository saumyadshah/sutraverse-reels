# QA report · otlo/work/2026-12-30-1930-super-kaand-teaser · OTLO Studio 4.0 gate
Re-checked on the RENDERED reel.mp4 by the 30 Dec 14:16 IST PREP run (ready file already existed; nothing remade).

| Check | Result | Notes / fix |
|---|---|---|
| Frame 0 is a concrete event (not a title or logo) | pass (minor) | Opens on the lit studio desk and mic, no title card; headline lands at 0.5 s |
| Every scene carries a story beat; shot list followed | pass | prank → retry → kaand → poster + 1.1.2027 stamp → comment CTA → end card |
| No scene changes before its voice line ends | pass | cuts at 6.23 / 11.07 / 15.78 s match VO line ends |
| People real or photoreal, natural faces and proportions | n/a | no people drawn; only the official poster shows the cast |
| Same character looks the same in every shot | n/a | |
| Light source/direction and grade consistent | pass | one warm Blender studio, same grade throughout |
| Camera moves purposeful (no random zoom/shake) | pass | slow push from desk to mic, then hold |
| Illustrations labelled | n/a | Blender set is a prop scene, poster credited on screen |
| Gujarati proofread word by word | pass | 4 lines + cover headline checked |
| Subtitles match the voice | pass | GU line + EN line follow each VO line |
| Nothing cut, masked or overlapping | pass (by eye) | cutcheck.py cannot scan HyperFrames comps (0 moments); contact sheet clean |
| Voice neutral 9.9 letters/s; music mild; SFX sparse | pass (minor) | line 2 at 10.5 chars/s, slightly over; SFX peak 0.4 of voice |
| -14 LUFS, true peak ≤ -1.5 dBTP; reels check passed | pass | -14.0 LUFS, -1.5 dBFS peak; 1080x1920 30 fps H.264/AAC, 23.9 s |
| Cover readable at 150 px; caption v4, [keywords], 5 hashtags | pass | cover_check OK; caption_lint OK; 1,221 chars; 5 hashtags |
| Contact sheet every 0.5 s reviewed; nothing amateurish left | pass | contact_0p5s.jpg |

Reviewer verdict: READY (held: needs Saumya's yes; news/trend gate)
