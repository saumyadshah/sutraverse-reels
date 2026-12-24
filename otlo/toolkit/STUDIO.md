# OTLO STUDIO 3.0 (PILOT, 23 Dec 2026; Saumya: "completely transform the way our reels are conceptualised ... produced"). NOT the standard until Saumya approves the three pilots.
Playbook (the full method): https://claude.ai/artifact/C1rhZHUVJECFrJ1bN1msEg . Pilots: plan 2026-12-21 #10 (archive, male), #11 (sensory food, female), #12 (two-host).
### 11.1 Start from a treatment card (before any script)
Question · feeling · ONE metaphor object that runs first beat to last · share line naming a person · treatment · narrator · structure · hook type.
Write the last five into script.json "experiment": {...} and the ready file; the weekly read compares them.
### 11.2 Eight treatments (never the same twice running): documentary feature · archive reconstruction · sensory food film · data story ·
two-host conversation · character story · map journey · myth-bust. Table with narrator, look, signature move and sound: playbook §Treatments.
### 11.3 Voice cast (script.json "cast"): {"M": {"voice": <male>, "gender": "M"}, "F": {"voice": <female>, "gender": "F"}}; each line has "speaker".
One speaker -> one single take in that voice. Two speakers -> "dialogue_mode": "per_host" (one take per host, lines played in script order).
Subtitles colour the plate edge by speaker (brass = M, kesudo = F). Casting result and voice IDs: §11.7.
### 11.4 New helpers in hf-template/shell.html (all deterministic)
jwipe(at, x, y, z) jharokha window chapter wipe (max 2) · barwipe(at, x, y, z) two-step bar wipe for a turn (max 2) · whip(at, x, y, z) blur whip ·
zoomthru(at, fx, fy, x, y, z) push into a detail and out in the next zone (1) · slam(sel, at) payoff hit with flash + impact (1-2) ·
lt3(sel, at, out) lower third (.lt3 with <b> + <small>) · oldfilm(sel, a, b) + .arch/.archfx archive look · hush(at, dur) bed drops before a reveal ·
karaoke subtitles: script.json "subs_style": "karaoke" (each Gujarati word lights as spoken).
### 11.5 Sound: script.json "ambience": street|crowd|kitchen|night|temple|room (vetted CC0 bed at about -30 dB, ducked under the voice);
new cues impact, swish, reverse, typewriter, clock (real vetted takes when present, synthesized otherwise); hush before the payoff.
### 11.6 Gate additions: voice at 0.0 s; name/number/conflict by 1.5 s; metaphor object first to last; re-hook 8-12 s; ends on the payoff;
experiment tags in the ready file. Everything in §10 and the Kankaria standard still applies.
### 11.7 Voice casting (23 Dec 2026): male narrator **Charon**, female narrator **Autonoe** (Gemini TTS, 3.1 Flash first). Chosen from 16 auditions
(otlo/voicetest/2026-12-23-cast-male|female) on pitch variety (Charon 7.2 st, the most expressive male; Autonoe 5.7 st, the most expressive female),
smooth phrasing (no pause over 0.6 s for Autonoe) and the 10 Dec judge's 10/10 Gujarati pronunciation for both. Sadaltager stays the fallback male.

# OTLO 2.0 BRAND (approved by Saumya, 23 Dec 2026: "Make it the brand"). Overrides every older look rule below, including STUDIO v2's ink stage.
Brand guide: OTLO 2.0 brand guide page (Saumya has the link); kit files: `toolkit/runtime/brand2/`; sources and scripts: Saumya's project folder `otlo/brand-2.0/`.
### 10.1 What every Reel carries (built into `hf-template/shell.html`)
- Real photos or footage lead every frame (her 23 Dec brief): animation, maps and 3D only support; an AI reconstruction is labelled on screen;
  never a photo that only looks related; if nothing true fits, ask Saumya for footage. Credit every photo (caption, and on screen where shown).
- Jharokha corner mark top right from 0.35 s to the end card (`.cmark`, automatic). Do not place anything under it (right 70-260 px, top 226-344 px).
- Colours, one job each: indigo #1B2F6B (brand, news) · sandstone #F6EEDF (type on dark, end card) · kesudo #F26A21 (the one accent: asks,
  highlights, food) · brass #C8962E (lines, step) · madder #A8322D (festivals) · teal #0F5C5F (history) · ink #1E1A17 (body on sandstone).
  CSS vars: --indigo --kesudo --brass --madder --teal --sand --inkt; old names still work (--haldi = kesudo, --kumkum = madder, --ivory = sand).
- Type: Anek Gujarati only for Gujarati, numerals and ₹ (headlines 760 weight at font-stretch 86%; body 600 at 100%); Inter 600/700 only for
  English lines and tracked labels. Fira, Fraunces, Baloo are no longer used in new Reels (Baloo stays allowed by her 10 Dec rule but the 2.0
  look does not need it). Subtitles: Anek 700 54 px + Inter 30 px on an indigo-night plate (automatic).
- OTLA step = brass bar over a longer kesudo bar (`.step`, helper `step()`); it closes headlines and the end card.
- End card: sandstone, the window logo rises, ઓટલો settles on the first note of the 2.0 sonic logo, step on the second, then
  "ગુજરાતની વાતો, ઓટલા પર", @OTLO.GUJARAT and the caption cue. Automatic; give the last line `"tail": 2.8`.
- Sound: `sfx('sting')` now plays `runtime/brand2/otlo-sonic-logo.wav` (knock + two santoor-like notes, made in-house). Music stays very mild.
### 10.2 Series looks (set `--accent` in STYLE and use the element)
| Series | --accent | Element | Kicker tag |
|---|---|---|---|
| Save lists (food, places, prices) | kesudo | numbered window tabs (pointed arch), brass price tags, summary card held 4 s | સેવ કરો લિસ્ટ · SAVE THE LIST |
| Festivals | madder | toran line across the top | તહેવાર · FESTIVAL |
| History | teal | vav (stepwell) stepped frame | ઇતિહાસ · HISTORY |
| Guides ("what it costs") | indigo on sandstone | chhaap seal / "ચકાસેલું · CHECKED" stamp | ખરેખર કેટલો ખર્ચ? · WHAT IT COSTS |
| Now (news, cinema today) | kesudo | round mudra badge, "OTLO હમણાં" label | OTLO હમણાં · NOW |
Reference renders of each template (covers, title card, lower third, list item, summary, end card, 16:9 thumbnail, highlight covers) are in
the brand guide; match them.
### 10.3 Covers
Copy `toolkit/templates/cover-2.0.html` to `<dir>/cover.html`, set `<body class="list|festival|history|guide|now">`, swap photo, kicker and
the two headline lines. Readable content stays between y 300 and 1600 (grid 3:4 and feed 4:5 crops). Fonts via `runtime/otlo2.css`.
### 10.4 Colour grades
`runtime/brand2/grade/otlo-day.cube`, `otlo-night.cube`, `otlo-food.cube` (33-point). Grade every real clip or photo before it goes in:
`ffmpeg -i in.jpg -vf lut3d=otlo/toolkit/runtime/brand2/grade/otlo-food.cube out.jpg` (same filter on video). Day for outdoor daylight,
night for evening streets and lights, food for dishes; faces must stay natural.
### 10.5 Old brand
Kept, not deleted: `hf-template/shell-v8.html` (ink stage). Re-render an older Reel on it with `"shell": "shell-v8.html"` in its script.json.
Test build of the 2.0 shell: `otlo/work/_samples/v10-otlo2-kankaria/` (lab demo).

# REFERENCE STANDARD (Saumya, 17 Dec 23:35): `otlo/work/2026-12-17-1930-kankaria-story/` (posted https://www.instagram.com/reel/DhDXNLryrcT/).
**Match it: a story told through real photos, a proof page, 3D scenes (Three.js, v8.1) and many visual changes.** Saumya called the v9 kit
test videos "very bad": the flat 2D map, the time ribbon and the cartoon cast (otlo-char rigs) must NOT carry a Reel. Use them at most
as a 2-second accent inside a Kankaria-level Reel, or not at all; for place, use `map3d` (v8.1); for time, use real photos + 3D.
Keep from v9: the story spine (story.md) and the Gujarati pronunciation pass. Never ship anything that looks simpler than Kankaria.

# OTLO STUDIO v9 (17 Dec 2026). Adds to v8; nothing there changes. Kit tests REJECTED by Saumya (see above):
`otlo/work/_samples/v9-map-timeline/` and `otlo/work/_samples/v9-characters/` are examples of what NOT to ship.
### v9.0 Story first
- Fill `toolkit/templates/story.md` in the work dir BEFORE script.json: form, hook question, two hooks (different mechanisms), 3–5 beats,
  payoff, CTA, retell test. Pick ONE of six forms: documentary-proof · map-journey · timeline · character-scene · data-story · cinematic.
- Voice: `vo/lexicon.py` runs inside make_vo on every take: digits, years, ₹ amounts (7.65 કરોડ → સાત કરોડ પાંસઠ લાખ), % and names
  in `vo/lexicon.json` become Gujarati words. Subtitles keep the script's own text. `LEXICON WARN` = Latin word left: add it to lexicon.json.
### v9.1 Map journey (`runtime/otlo-map.js`, now loaded in the v6 shell)
- `<div class="st-map" data-at="5.6" style="left:40px;top:330px;width:1000px;height:1040px">` with children
  `<i class="zoom" data-ll="lat,lon" data-k="3.4" data-at data-dur>`, `<i class="pin" data-ll data-at data-out? data-label data-sub data-side="r|l">`,
  `<i class="route" data-from="lat,lon" data-to="lat,lon" data-at>`. State outline draws on, districts are texture (2011 lines: never
  label them). Pins are kumkum. Use `data-out` to clear a pin before a nearer one lands (pins closer than ~60 px collide).
- At zoom > 5 the map has little detail: cut to a photo of the place right after the pin lands.
### v9.2 Time ribbon (`runtime/otlo-time.js`)
- `<div class="st-time" data-from="1280" data-to="2150" data-span="230" data-at style="left:0;top:470px;width:1080px;height:900px">`
  with `<i class="ev" data-y="1451" data-at="24.2" data-label="…" data-sub="…" data-img="img/x.jpg"?>`. The diamond travels to each
  year on its spoken word, the big running year counts in Gujarati numerals at the top of the box, cards alternate above/below.
  Keep `from`/`to` at least span/2 beyond the first/last event so the playhead stays centred. Max 4 events; one with a photo.
### v9.3 Characters (`runtime/otlo-char.js`)
- Rigged cast (dada, ba, yuvak, yuvati, baal): `<div class="st-char" data-look="ba" data-who="masi" data-at data-flip="1"
  data-gesture="nod@6.3,think@10,shock@30.4">`. `data-who` = the script.json `who` tag: the mouth and head move on every line that
  speaker says (no typed ranges). Idle breathing + blinks run the whole Reel. Gestures: wave, point, think, shrug, nod, laugh, shock,
  facepalm, lean, hop. Characters never stand in for real named people.
- Image puppet from supplied art (Sheru Bhai): `<div class="st-pup" data-who="sheru" data-poses="img/namaste.png@.1,img/smug.png@8.4,…">`.
  Poses swap with a squash and settle, he bobs on his own lines. Keep poses the same crop (all upper-body or all full-body) and hide the
  bottom edge behind furniture.

# OTLO STUDIO v8 (17 Dec 2026, Saumya: "improve the content studio", "more animations, 3d scenes, upgrading otlo studio"). Adds to v6/v7; nothing there changes.
Every tool here is free. Her rules still hold: Sadaltager voice, warm and natural (never dramatic), Anek Gujarati + Baloo Bhai 2 only,
camera moves only with a reason, no cut-off text. Test video of every new shot: `otlo/work/_samples/v8-3d-demo/` (NOT a Reel to post).
### v8.1 3D shots (Three.js r186, `runtime/otlo-3d8.js`, deterministic on the HyperFrames seek clock)
- Markup: `<div class="s3d" id="m3" style="left:0;top:210px;width:1080px;height:1180px"></div>` (keep it in the content band).
  BUILD: `scene3d('#m3', at, dur, {type, ...})`. It fades the host in and out and adds the sound. hfbuild copies Three.js only when used.
- `card3d {img}`: a real photo or official poster rises from a tilt and settles facing us; a light sweeps across. Use for the hero image.
- `diorama {layers:[{img,z,x,y,w}], push:.18}`: photos at different depths, one slow dolly in. Use for "step into this place".
- `map3d {to:[lon,lat]}`: extruded Gujarat with district lines; the camera dives from the whole state to a kumkum pin. Use once per
  Reel, when the place matters (put the place name as an HTML title, never in 3D). Lon/lat from a real source.
- `stack3d {n, kind:'coin'|'block'|'cup', color, cols:6}`: n objects drop into a stack while the camera rises with it. Use for a
  quantity or money said in the voice (pair it with `count()` on an HTML number). n up to 400; 1 object = a round unit, say so in text.
- `petals {n:140}`: marigold petals fall across the frame. Payoffs and festivals only, at most once per Reel, never under a warning.
- Max two 3D shots per Reel; the rest stays the drawn world, photos and proof pages. No text, faces or logos are ever built in 3D.
### v8.2 More motion helpers (shell.html)
- `reveal(sel, at, 'l'|'r'|'u'|'d')` photo uncovers like a turned page. `pop(sel, at)` small badges land with overshoot + pop.
- `ticks('.item', [t1, t2, ...])` checklist, each tick on its spoken word. `footage(sel, at, {out})` a real clip rises into a frame.
### v8.3 Real footage (free)
- script.json `images`: `{"id":"clip1","source":"commons_video","query":"Kankaria lake","seconds":6}` (CC0/PD/CC BY/CC BY-SA,
  credited) or `"pexels_video"` (needs a free Pexels API key saved as the GitHub secret PEXELS_API_KEY; skipped until then).
  Output `img/clip1.mp4`, H.264 1080 wide, 30 fps, muted. Markup: `<div class="foot" id="f1" style="left:90px;top:300px;width:900px;
  height:1000px"><video class="clip" src="img/clip1.mp4" muted playsinline data-start="12.4" data-duration="5.5" data-track-index="5">
  </video></div>` then `footage('#f1', 12.4, {out: 17.7})`. Never play, pause or seek a video from script. Look at the clip first.
### v8.4 Sharper photos
- `"upscale": true` in script.json: the build upscales every photo under 1400 px (Real-ESRGAN x4plus, free, on the build server),
  keeps the original in `img/orig/`. Use for small Commons photos; never on posters with text (it can smear letters).
### v8.5 Sound
- **18 Dec 2026, Saumya: no English voice in the effects.** `stamp.wav` was a person saying "rubber stamp" (in every Reel with a stamp built since
  17 Dec); it and the shouted applause takes are deleted. hfbuild now plays only takes in `sfx/vetted.json` (checked for speech by
  `toolkit/sfx/vet_sfx.py`); run that after fetching any new take. Final check: transcribe the finished reel.mp4; only the script's words may be heard.
- Real recorded CC0 effects in `work/_library/sfx` (Openverse, 22 kinds, up to 3 takes each, credits.json). hfbuild uses a real take
  for every sfx() cue it has and rotates takes; it falls back to the synthesized sound otherwise. `"sfx": "synth"` forces the old sound.
  The sonic logo (sting, chime) stays synthesized. New kinds: coin, shutter, tick, pop, paper, page, bell, clap, dhol, rise and more.
- Music: Google shut Lyria RealTime down on 15 Dec 2026 and Lyria 3 has no free tier, so new beds are real instrumental tracks from
  Openverse (CC0 or CC BY), `work/_library/music/music_cc.json` -> lab job `musiclib`. 6 new beds came in on 17 Dec (otlo-culture-2 Solyuga, culture-3 kRaga3, cinema-2, city-2 Lofy,
  city-3 Piya-Vaggo, comedy-2), all CC BY; a song and a bhangra track were dropped as off-brand. Food, explainer and garba found
  nothing usable, so those keep the old bed. New beds are opt-in: set `music.track` to one by name; vary day to day. A CC BY bed prints a
  `MUSIC CREDIT` line (also in qa_v6.json `music_credit`) that must go in the caption. Listen first: never a bed with singing.
### v8.6 Voice expression (test, 17 Dec)
- make_vo.py accepts an optional `"tag"` per line (one or two plain words: curious, warmly, impressed, smiling, cheerfully, clearly).
  Gemini 3.1 Flash TTS performs the tag and does not read it; older models would read it aloud, so tagged scripts use 3.1 only.
  Dark tags (whisper, dramatic, suspense, serious, sad, deep...) are dropped automatically. **Not on by default**: Saumya picks after
  listening to `otlo/voicetest/2026-12-17-expression/LISTEN.md` (A current, B tags, C scene brief). Indic Parler-TTS was dropped: it
  would not install on the free build server (torch clash), and Sadaltager stays the presenter anyway.
### v8.7 Lab jobs (never block a Reel build)
- `.github/workflows/otlo-lab.yml`, queue `otlo/toolkit/lab_queue.txt` (`<dir> expression|sfxlib|musiclib|upscale|demo`). Push the queue to run.
  Lab and any render job need Node 22+ (HyperFrames 0.10.33); otlo-build.yml still pins Node 20 and only fetches assets.

# OTLO STUDIO v6 + v7 (v6 11 Dec, v7 proof pages + pace 15 Dec 2026): ONE WORLD, ONE CAMERA, VOICE-CLOCKED. Mandatory for every new Reel; v5 voice rules still apply.
Built after Saumya's 11 Dec brief (audit of 10 tools, professional motion design, one explainer identity).
**Approved standard (Saumya, 11 Dec 2026 12:54, "Perfect and approved"): `otlo/work/_samples/v6b-sattvik/`** (comp.html + reel.mp4 + qa_v6.json). Match it. Build: `python3 otlo/toolkit/bin/hfbuild.py <dir>`.

### 11.8 Pace and timing (24 Dec, Saumya: 1.2x was "too fast", slides changed before the voice finished)
- Pace target 9.9 letters/s (pace.py default; `"pace_per_line": true` when a take is stitched from several TTS models).
- A scene NEVER leaves before its line is spoken: every exit, wipe and camera move starts at the NEXT line's start `s(next)`, never `s(next) - x`.
- Hook: frame 0 already moving and recognisable, claim builds by 1.5 s, an on-screen event (stamp, reveal) before 3 s, about the viewer ("you").
- Each Reel gets one metaphor drawn on screen (e.g. language = cooking, grammar = recipe) and one share trigger (a chat bubble from "that friend").

## v7 PROOF PAGES + PACE (15 Dec 2026, Saumya: "integrate this kit in Otlo"). Adds to v6; nothing in v6 changes.
Source: the Square Explainer (fast cut) kit Saumya sent (Remotion + Claude Code). Talking-head parts (face track, punch-ins, HDR) do not
apply to a faceless page and were left out; its glitch cuts and Anton X-ray words clash with OTLO's warm brand and Gujarati font rule.
What came in (rebuilt for HyperFrames, no kit code copied):
### v7.1 Proof pages (real source on screen, marked on the spoken word)
- `pages.json` in the work dir: `{"pages":[{"name","url","phrases":[≤2 exact phrases],"scroll_to"?,"hide"?:[css]}]}`. The GitHub job
  (queue line `<dir> assets` or `<dir> pages`) runs `otlo/toolkit/img/capture_pages.py`: 900×1000 viewport at 2× → `img/page_<name>.png`
  (1800×2000) + `img/page_<name>.json` (title, url, captured_at, phrase boxes in still px, `blocked`). Cookie/consent bars, sticky
  pop-ups and ads are hidden; timers and animations frozen. The session cannot reach news sites, so capture always runs in the job.
- **Look at every still before using it**: right page (read its title), the phrase really says what the voice says, no banner, no
  "verify you are human". A `blocked: true` page is never used (the build skips it). Never bypass a paywall, login or bot check.
- In comp.html: `<div class="proof" id="pf1" style="left:90px;top:..."></div>` (or `class="proof torn"` = ivory torn clipping with
  washi tape), then in BUILD `proof('#pf1', at, {page, crop:[x,y,w,h], w:900, site:'deshgujarat.com', date:'14 DEC 2026',
  marks:[{p:'phrase', at, style:'marker'|'underline'|'loop'}], zoom:true, tilt:-1.6, out})`. Marks land 0–0.1 s before the word
  (`L.sN.s + offset`), **max 2 per page**. Haldi marker by default; kumkum underline/loop for the second mark.
- Alternate the treatment: clean window, then torn clipping; `zoom:true` on every other page only (the camera eases onto the marked
  words, capped 1.4×). A zoomed page carries no extra label over it.
- Where it fits: news/trend Reels, box office, city/government announcements, weather, any number the voice says that comes from a
  page. **One proof page per Reel minimum for news, box-office and city-trend Reels; 0–1 for Ae Kem?/culture** (Commons photos and the
  drawn world stay the main visuals there). Credit: the site + date chip under the page is automatic; list the URL in the caption.
- Which pages: the official page first (government, IMD, AMC, the film's own page), then a reputable outlet. Free, public pages only.
  Sacnilk and similar data pages are fine. Never a social-media screenshot of a private person.
### v7.2 Pace (from the kit, adapted to a voiced faceless Reel)
- Something new lands every ~1.5 s (a mark, a card, a count, a camera move). **Every visual stays at least 0.75 s** (shorter cannot be
  read on a phone). **No single page or card holds the screen more than ~2.5 s** without a mark, zoom or change on it (lists up to ~4.5 s).
- Runs of names said in one breath = **one list block** that adds each item as it is said (not a cut per name), and **every list in a
  Reel gets a different design** (chips, numbered cards, ticked checklist, timeline, counter).
- A big number gets a count-up held ~2 s so its unit can be read.
### v7.3 Two new automatic checks in hfbuild (qa_v6.json)
- `sfx_to_voice_peak` ≤ 0.70: sound effects are never louder than the voice (50 ms peaks); the build pulls the SFX bus down if needed.
- `flash_frames_repaired`: a single frame much darker/brighter than both neighbours (neighbours alike) is a render glitch; the build
  replaces it with the frame before and lists it. Deliberate one-frame effects go in script.json `"flash_ok": [seconds]`.
- New sound cues for `sfx()`: `marker` (felt marker, used by proof marks automatically) and `tick` (counters).
### v7.4 Tested
- `otlo/work/_samples/v7-proof-test/` (15 Dec): window + marker + underline + zoom, torn clipping + loop; capture tested on a local page
  with a fixed cookie bar (bar hidden, phrase boxes exact); flash repair tested on a clip with one black frame (found, replaced).

## v6.1 Pipeline (each tool has one job)
| Stage | Tool | Job |
|---|---|---|
| Research, facts | OTLO research desk + web | two sources per fact; dates checked on official pages |
| Script + voice | `vo/make_vo.py` (Gemini, presenter **Sadaltager**, single take, v5.1 brief) + `vo/tighten.py 0.35` | one consistent explainer voice; lines split at real pauses (check chars/s 11–14) |
| Creative direction | **Bang Motion** method (`vendor-skills/bang-motion/`, MIT) | anti-PPT laws, explainer styles, one continuous world, camera rig, accretion per phrase |
| Composition | **HyperFrames** 0.10.33 (`vendor-skills/hyperframes/`, Apache-2.0) via `hf-template/shell.html` | deterministic HTML + GSAP 3.15 → MP4; subtitles as timed clips; OTLO ident |
| Layout gate | `hyperframes check` (inside hfbuild) | overlaps, text hidden/cut, overflow, runtime errors: **0 errors or no build** |
| Mix | ffmpeg (inside hfbuild) | voice + library music ducked by sidechain, faded |
| Delivery | **ffmpeg-skill** (`vendor-skills/ffmpeg-skill/`, MIT) `loudness.py` + `check.py --platform reels` + `look.py` | -14 LUFS / -1.5 dBTP, 1080×1920 30 fps H.264 yuv420p bt709, contact sheet |
| Character / 3D stories (when the story needs it) | Remotion + three.js (refs: `vendor-skills/refs/animated-shorts-*`) | 2D characters in a 3D world; render cost is high on 2 CPUs: plan it, don't default to it |

## v6.2 Laws (from Bang Motion, adapted to OTLO; check the code, not the feeling)
1. **A video, not slides.** One world bigger than the frame (`#world` 2160×3840 in `#cam`). Beats change because the CAMERA
   travels the world (`look()`), never because sections fade in and out. 3+ full-frame scenes swapped by opacity = rebuild.
2. **Camera with a reason.** Open a beat in close-up on its first object (z 1.3–1.55), glide to the next object as the voice
   names it, settle at the zone HOME (z 1), then HOLD. Text appears only after the settle. Transitions = push-through/travel
   across the same surface (`look(next zone, ~1 s, power2.inOut)`). No random zooms, no shakes, no breathing camera, no
   Ken Burns as the only motion. This REPLACES v5.2's locked camera: the camera now moves, but only along this pattern; v5.2's bans on random zooms, pans and shakes stay.
3. **Max two text tiers per beat**: one big line + one label. Calendars, stamps, documents, tickets of ≤3 short lines count as
   OBJECTS. Kicker + headline + body + chips = PPT.
4. **Accretion per phrase.** Each phrase of the voice ADDS one element; old ones stay. A beat ends with 3–5 elements:
   subject (photo/cut-out) + proof (document/clipping/official artwork) + scale (number or a grid of repeats) + date/place
   block + mark. Repetition shows scale (60 stalls = 60 awnings).
5. **Every named entity is on screen** (person = real face, place = photo/map, product = pack shot, dish = photo labelled
   "example" if not the exact one). Order: Commons/official artwork → photos Saumya sends → none (never AI faces).
6. **Style comes from the topic** (pick one per Reel and write it in comp.html's header): paper table / journalism collage /
   catalogue cut-outs on white / vintage sketchbook / continuous action / stage cartoon / night stage (cinema). Two Reels in
   a row never share style, palette and transition family.
7. **Deterministic.** Everything is a function of timeline time: tween DOM properties (camera = tween on `#cam`; counters =
   tween `innerText` with snap + modifiers). Never rely on onUpdate/call callbacks (seeks suppress them).
8. **Mobile legibility** (1080 px stage): titles ≥100 px, labels ≥34 px, credits ≥30 px, no text below 30 px. Content band
   y 210–1390; subtitles 1420+ (Baloo Bhai 2 54 px + Fira 32 px on a dark plate on light worlds).
9. **Fonts**: Anek Gujarati + Baloo Bhai 2 only (v5.2c); Fira Sans for English labels; Fraunces only for Latin numerals.
   Counters use Gujarati numerals (`Intl.NumberFormat('gu-IN-u-nu-gujr')`).

## v6.3 Gates before Saumya sees it
`hfbuild.py` prints: `hyperframes check` 0 errors (warnings about off-frame world elements are expected) · ffmpeg-skill
`check.py --platform reels` 0 failed · chars/s 11–14 per line · then look at `sheet.png` AND 8+ full-size frames
(hook frame, each zone HOME, the overview, the CTA, the ident). Proofread every Gujarati word on screen. Facts: every number
on screen has its year and source in the caption. Then send to Saumya and post only after "Post it" (RUNBOOK 8-PUBLISH gate).

## v6.4 Pitfalls already hit (11 Dec test)
- The shell is the OTLO brand stage (ink, ivory, series accent, grain, vignette, jaali, kicker, OTLA step, ident + sonic logo).
  Never put a light/unbranded world in it again (the first Sattvik test was off-brand). Reference: `_samples/v6b-sattvik`.
- Never reuse brand class names in comp.html (`.tag`, `.step`, `.kick`, `.sub`): a jar `.tag` once restyled the kicker.
- Anek Gujarati's default line box is huge: set `line-height` on every Gujarati text block or `hyperframes check` reports overlaps.
- Move things with x/y/scale, never left/top or letter-spacing (they snap to whole pixels and stutter in the render).
- Fade a zone's text out before the camera travels away, so nothing slides off the frame edge half-read.
- Sound design is part of the comp: call `sfx(kind, at)` (whoosh, paper, stamp, pop, chime, grain, sting); hfbuild
  synthesises them, runs the broadcast voice chain and ducks the library bed ~11 dB under the voice.
- Never put `{{PLACEHOLDER}}` names inside an HTML comment in the shell: an injected `<!-- -->` ends the comment and duplicates the world.
- `page.evaluate(tl.seek(...))` returns the timeline and hangs Playwright: wrap in `void`.
- A label under a photo can collide with a fixed credit line: credits live at y 222 (top-left) and only before the headline.
- `nagli` IS ragi (finger millet): check grain/dish names against a botanical source before scripting.

# OTLO STUDIO v5 (Saumya, 10 Dec 2026 11:17): PROFESSIONAL EXPLAINER IDENTITY. Overrides anything below that conflicts.
Saumya rejected the 10 Dec pilot: voice "like a horror/suspense video", "random zooming, awkward panning, artificial
camera shakes". Nothing is sent to her until it passes this section.

## v5.1 Voice profile (one presenter, one tone)
- **OTLO presenter = Gemini voice `Sadaltager`** (chosen 10 Dec after a measured audition of 8 voices: `otlo/voicetest/presenter/judge.md`). Google's character for it: Knowledgeable. Medium pitch (~156 Hz, not deep), most pitch variety of the male voices, top AI-listener scores for clarity, pronunciation and consistency, no long pauses. Female alternate only if Saumya asks: `Erinome` (Clear). Rejected: Charon (112 Hz, too deep: the 'horror' voice), Achird (dropped a syllable in 'Porbandar'), Sulafat (flattest). Every Reel uses Sadaltager unless Saumya says otherwise.
- script.json for a presenter Reel: {"voice": "Sadaltager", "single_take": true, "persona": false, "direction": <the brief below>}
- Brief (the only performance direction allowed): "A confident, warm professional presenter explaining an interesting
  story to a friend: conversational, clear, steady medium pace, natural Gujarati pronunciation, light smile in the voice,
  emphasis only on the key number or name." Recorded as ONE take for the whole script (consistent tone), split at pauses.
- FORBIDDEN in notes and scripts: whisper, low, dark, night, mysterious, suspense, dramatic pauses, "..." ellipses,
  shouting, overly deep. No per-line emotional notes. Pauses inside a line ≤ 0.35 s (`vo/tighten.py`).
- Dialogue Reels only when Saumya asks for one.

## v5.2 Motion language (motion design, not camera tricks)
- **Locked camera.** No punch-ins, no x/y pans, no shakes, no zoom beats. At most ONE slow push per scene
  (≤ 3%, sine.inOut) and only on photographs.
- **Objects carry the motion.** Elements enter with purpose and direction (power3/expo.out, 0.45–0.7 s), staggered
  0.06–0.12 s, and EXIT animated (never just vanish). Hold every finished frame ≥ 0.8 s so it can be read.
- **Transitions connect the story:** shared-element morph (the poster card becomes the cinema screen; a seat becomes a
  chat bubble) with GSAP Flip, masks/iris from the object being discussed, or a clean push of the whole layout. No
  generic step-wipe as the default. Max 1 transition style family per Reel.
- **Kinetic typography:** words/numbers reveal in sync with the voice (number roll-overs, word-by-word on key lines),
  one accent colour.
- **Sound follows motion:** soft whoosh on transitions, tick on number roll, no stingers on every tag.
- Change rate is a diagnostic, not a target: never add motion just to raise it.

## v5.2b No cut text, ever (Saumya 11:44)
- No mask/overflow reveals on text (they show half-letters mid-animation). Text enters/exits with fade + small move.
- No overshoot (back.out) on anything inside a clipping box. Faded-out text goes to opacity 0, never a ghost behind other text.
- `bin/cutcheck.py` scans every 0.1 s for clipped or off-stage text: must print nothing.

## v5.2c Typography and people (Saumya, 10 Dec 23:14)
- **Gujarati fonts: ONLY Anek Gujarati (headlines, labels) and Baloo Bhai 2 (subtitles, big display words).** Shrikhand,
  Farsan, Mogra, Rasa and Noto Serif Gujarati are discontinued: their files are deleted and the names now alias to Anek,
  so old reel.html files cannot load them. Do not add any other Gujarati face. Latin: Fira Sans for labels, Fraunces only
  for numerals.
- **Show the people the story is about.** A Reel about named artists, actors or public figures shows their real faces:
  licensed photos (Wikimedia Commons CC-BY/CC-BY-SA with credit, cut out with `bin/cutout.py`) or official artwork/tour
  posters used for news with credit. A Reel about people with no faces on screen is not appealing; never ship one.
  Saumya stopped the 11 Dec concerts Reel for this.

## v5.3 Review before Saumya sees anything
Watch the full export twice (once muted). Reject if: any camera move without a reason, any element popping in
without easing, any tone shift in the voice, any pause that feels dramatic, any cut-off text, any frame held < 0.8 s
that carries text.

# OTLO STUDIO v4 (Saumya, 10 Dec 2026): media-company production. Applies to every Reel from 10 Dec.
v4 sits on top of v3 and v2 below. Reference build: `otlo/work/2026-12-10-1000-gir-lions` (rebuilt in v4).
Samples: `otlo/work/_samples/v4-characters` (character kit), `_samples/v3-map-test` (maps).

## v4.1 What was wrong with v3 output (measured, 10 Dec)
- `bin/study_ref.py` on our own Gir Reel: 4 visual cuts in 34 s (one per 8.5 s). Professionally edited explainers
  change the picture every 1.5–3 s. Our scenes animated inside one frame for 5–6 s = "slides".
- Most scenes used only the top 40% of the frame; the rest was empty texture. One photo per Reel.

## v4.2 Rules (all mandatory; the ready gate checks them)
1. **Visual beat every 1.5–3 s.** Each voice line is 2–3 BEATS, not one scene: a camera cut, a reframe (punch-in
   1.25×), a new layer arriving, a map camera move, a photo swap. `study_ref.py` on our own export must show
   ≥ 8 cuts per 30 s (use `data-trans="cut"` sub-scenes or in-scene reframes).
2. **Full frame.** The hero element sits in the middle band (y 560–1400). Nothing important only in the top third.
   Backgrounds are never empty: `.st-backdrop` (dimmed, blurred photo), illustration, or a texture WITH a subject.
3. **Depth.** At least one depth shot per Reel: `.st-depth` with `bin/cutout.py` (subject cut out of the photo;
   headline or giant word BETWEEN background and subject; layers move at different speeds). Check the cutout edge
   by eye; if the source photo crops the subject (flat edge), mask it (`mask-image` radial) or don't use it.
4. **Purpose-built visuals by topic** (v3 table) plus now: **characters** (`runtime/otlo-char.js`: dada, ba, yuvak,
   yuvati, baal; talk/wave/point/think/shrug) for everyday-life, comedy, family and explainer dialogue Reels;
   characters never stand in for real named people.
5. **Sound follows picture:** every beat change has a cue (whoosh on cuts, stamp on numbers, paper on frames,
   pop on chips); music ducks under voice, swells on the payoff.
6. **One display face per Reel, one accent colour, OTLO kick + step + ident unchanged** (brand stays constant;
   the treatment changes by topic).

## v4.3 Reference videos (Saumya uploads them)
`python3 otlo/toolkit/bin/study_ref.py <video> otlo/refs/<name>/` → shots.json, contact.jpg, per-shot frames,
loudness curve, STUDY.md template. Then WATCH it fully and write all 10 sections of STUDY.md (hook, scene
construction, animation, transitions, typography, colour, sound, arc, why it works, OTLO translation). Add each
adopted technique to `otlo/refs/TECHNIQUES.md` with the runtime component that builds it. Never reuse their assets,
music, characters, layouts or wording: principles only.

## v4.4 Research desk (free; replaces paid vidIQ lookups)
Queue `otlo/research/<date>-<topic> research` with research.json {"seeds": [...], "geo": "IN-GJ", "days": 30}.
Output research_out.md: YouTube + Google autocomplete (gu/en), Google Trends 90-day interest + rising queries in
Gujarat, and (with the free YT_API_KEY secret) recent top YouTube videos ranked by outlier score. Use it for every
trend proposal and weekly plan; cite what it found in the proposal.

## v4.5 From the reference study (10 Dec: AmdaVaat pizza list, Otlo Talks bandhani) — see otlo/refs/
- **Change rate ≥ 9 visible changes per 10 s** on our own export (`study_ref.py` → visual_changes_per_10s). Refs:
  9.9 and 11.9. Ours were 3.0 (Gir v4) and 4.6 (kamurta). Below 9 = not ready.
- **One world, one motif.** Decide the Reel's world (a street, an otlo, a cinema lobby, a kitchen) or its motif (a
  dot, a kite string, a ticket) before scenes; scenes grow out of it and transitions travel through it.
- **Sticker tags** (`.st-tag`, red/yellow/cream) land on the object as each key word is spoken, every 1–2 s.
- **Bilingual subtitles** by default: `"subs": "bilingual"` in script.json (Gujarati Baloo Bhai 2 + small English).
- **Arc:** hook (emotion or surprise about something the viewer knows) → process/story → a twist people repeat →
  a practical test or list (utility) → share/save CTA with a reason → ident from the motif.
- **End:** summary card for saves when the Reel is a list; "next Reel" tease when a series continues.

# OTLO STUDIO v3 (Saumya, 8 Dec 2026): designed scenes, not slides. Applies from 9 Dec 10:00 onwards.
v3 sits ON TOP of v2 below (identity, voice cast, sound, ready gate all still apply). Reference build:
`otlo/work/2026-12-09-1000-ambaa-raam-mori` (map, 3D book, medal stamp, sliding timeline, letterbox, bubble).
Component test page: `otlo/work/_samples/v3-map-test`.

## v3.1 The rule: every scene is a designed set-piece that SHOWS the sentence
- Before writing HTML, write a one-line **scene plan** per voice line: `line → scene type → the one visual idea`.
  If the idea is "photo + headline", think again: what object, place, number or moment makes the point?
- **Scene-type library** (pick by what the line says, never by habit):
  | The line is about | Build |
  |---|---|
  | a place, route, spread, "where" | `.st-map` animated map: Gujarat draws itself, camera flies in, pins + labels, routes |
  | years, sequence, "then… now" | a sliding timeline (axis draws, items pop at their year, the strip moves) |
  | a number, rank, money, count | `.st-num` count-up + a scale/meter/comparison object, never a bare number on a card |
  | a book, film, document, award | a built object: 3D book that opens, poster/ticket/newspaper card, medal that stamps |
  | a person | real credited photo, framed/polaroid, with a role lower-third; never AI faces |
  | a belief, idea, sky, festival | custom SVG illustration (zodiac wheel, kites, diya, mandap) with motion paths |
  | a contrast / myth vs fact | split screen, stamp ("ખોટું" / "સાચું"), strike-through drawn by marker |
  | the ask | a designed prop (speech bubble, ticket, chat card), then the ident |
- **Variety:** no two consecutive scenes of the same type; at most 2 photo-led scenes per Reel; at least one map OR
  timeline OR built object in every Reel; at least one hand-drawn marker moment (`.st-mark`).
- **Layering (depth):** background texture/photo → midground object → headline → annotation marks → grain.
  Every scene has a foreground, a subject and a background. Nothing sits flat on an empty field.
- **Camera:** something on screen is always moving (Ken Burns, map camera, strip slide, object idle drift),
  and each scene has ONE hero move timed to the key word of its line.

## v3.2 New components (runtime, tested 8 Dec)
- `runtime/otlo-map.js` + `runtime/geo/gujarat.js` (d3-geo; state outline from datameet, districts 2011 for texture
  only, never labelled) — `<div class="st-map" data-at>` with `<i class="zoom|pin|route">` children. Pins take
  `data-ll="lat,lon"`; check every coordinate on two sources; label a village you cannot pin exactly as "near X".
- `runtime/otlo-rough.js` (rough.js + DrawSVG): `<div class="st-mark" data-shape="ellipse|underline|box|arrow" data-at>`
  draws an editor's marker around the key word or object.
- Vendor GSAP 3.15 plugins (all free): DrawSVG, MotionPath, MorphSVG, SplitText (split Gujarati by WORDS/lines only,
  never chars: it breaks conjuncts), ScrambleText (Latin digits only), Flip, Physics2D, Text, CustomEase. Register
  any plugin you use: `gsap.registerPlugin(X)`.
- Display faces with Gujarati glyphs (`runtime/fonts`): **Shrikhand** (cinema poster words, max 2 words per scene),
  **Rasa Guj** (heritage serif, culture series), **Farsan** (playful, city/food), **Baloo Bhai 2** 800 (bold labels).
  Anek Gujarati stays the headline face. One display face per Reel.
- Script `"tail": 2.6` on the last line holds the end card so the ident and tagline settle before the cut.
- Class names: never reuse `.tl` (the ident tagline uses it); prefix custom classes per Reel.

## v3.3 Story
- **Arc:** hook question or surprising claim (0–2 s) → who/where (map/person) → the turn (number, object, contrast,
  8–12 s re-hook) → payoff that answers the hook → one ask. The hook's promise is paid in the last 5 s.
- **Write for the ear:** short spoken Gujarati, how people talk on the otla; Hindi/English words where Gujaratis say
  them; numbers said the way people say them. Dialogue Reels: the curious host asks what the viewer is thinking.
- **Accuracy:** every on-screen fact traceable to the caption's sources; beliefs framed as belief; no invented
  details about a person's work (if a source doesn't say it, it doesn't go on screen).

## v3.4 Gate additions (all yes, written into the ready file `quality_bar.treatment`)
1. Scene plan written; no scene is "photo + headline" only; variety rule met.
2. At least one map/timeline/built object and one marker moment.
3. Stills at every scene mid-point AND the final frame checked: end card ident, tagline and cue fully settled.
4. `text_inventory.txt`: only mid-scroll "off-screen" notes allowed (timelines); no overlaps anywhere.

# OTLO STUDIO v2: creative direction (Saumya, 6 Dec 2026; overrides BRAND.md v1.1 wherever they differ)

OTLO is being built into a Gujarati media and entertainment company. Every Reel must look and sound like it came from
one credible, premium studio that film producers, festivals, restaurants and brands would want to work with.
Nothing ships that looks assembled from random images and effects. Applies to every Reel from 6 Dec 2026.

## 1. The idea
**"ઓટલો: the stage where Gujarat talks."** The otla is the front step where a Gujarati neighbourhood gathers in the
evening to share what's new. OTLO is that conversation, produced with the craft of a premium editorial studio.
Where Gujarati Instagram today means cluttered TV-news reels or personality comedy, OTLO's lane is
**design-led, researched, warm and witty**, in the spirit of the best editorial explainers, original in look and voice.

## 2. Identity system (implemented in `runtime/studio.css` + `runtime/studio.js`; use it, never hand-roll)
- **Stage:** ink black `#0E0D12`, ivory type `#F4EAD7`, muted labels `#A79F8F`, film grain + vignette on every scene,
  an optional geometric jaali texture (`.st-tex`).
- **One accent per series** (`<body class="studio" data-series>`): culture = haldi `#E8A317` (+ kumkum `#C7362B`),
  cinema = haldi, city = peacock `#2BB3A6`, news = haldi (+ kumkum). Never more than one accent on a frame.
- **Signature device, the OTLA STEP:** a two-tier bar (`.st-step`) that draws under the key line, sits in the end
  ident, and is the scene transition (the step wipe with the ઓટલો mark). Every Reel has it; nothing else replaces it.
- **Type:**
  - Headlines: Anek Gujarati condensed 800 (`.st-head`, masked line-by-line rise), ≤ 6 words, one accent word.
  - Emotional or editorial lines: Noto Serif Gujarati (`.st-serif`).
  - Numbers: Fraunces 900 (`.st-num`).
  - Labels and English: Fira Sans, tracked caps for kickers (`.st-kick`, with a Gujarati series tag).
  - At most 2 type styles plus 1 label on a frame.
- **Kicker on every scene** (`.st-kick`): Gujarati tag + English label, top-left at y 250. It works as a chapter
  marker and keeps the brand consistent.
- **End ident** (`.scene.st-end`): ઓટલો wordmark + step + "GUJARAT'S STORIES · @OTLO.GUJARAT" + the caption cue, with
  the sonic logo. Identical every Reel, ≤ 2.2 s, after the payoff.

## 3. Visual storytelling
- **Authentic visuals first:** official posters/stills/logos (credited), Commons/press photos, real places, real data.
  AI images only for illustrations that cannot exist as photos, and never for people, posters, logos or text.
- **Composition per frame:** one subject, one idea. Subject in the centre band (y 600–1300); headline top
  (y 300–560); subtitles own y 1400–1500; nothing important right of x 912 below y 1000.
- **Photos** are graded (`.st-photo`) and always moving (`data-kb` Ken Burns, `data-par` parallax). No photo is
  ever static for more than 2 s. **Cutouts** (`.st-cut`, rembg) with the ivory sticker edge make collage depth.
  **Framed cards** (`.st-frame`) for documents, posters, archive photos. **Logo plates** (`.st-logo`) for official marks.
- **Data** is designed (`.st-num` count-ups, meters, maps, timelines), never a sentence on a card.
- **Never:** blurred-photo-as-filler backgrounds behind text, clip-art, stock emoji as illustration, more than 2 photos
  on one frame, text over a busy photo without a shade, placeholder shapes.

## 4. Motion and editing
- **Motion language:** "snap and settle" (power4.out, 0.45–0.65 s). Type rises from a mask; numbers count; steps draw;
  cards drop and settle; photos drift. One motion idea per element.
- **Transitions:** the step wipe (default) or a hard cut on a beat (`data-trans="cut"`) for punch. No dissolves, no
  slides, no random effects.
- **Rhythm:** something meaningful changes every 2–3 s; each scene matches one spoken sentence.

## 5. Sound
- **Voice cast (Saumya, 6 Dec 2026):** three recognisable OTLO hosts, picked by the story's tone, performed from
  `vo/persona.md` in one single take, then run through the broadcast chain in build.py:
  - **Jhanvi = Sulafat** (female): warm and heartfelt. Culture, heritage, festivals, emotional and nostalgic stories.
  - **Riya = Aoede** (female): bright and breezy. City guides, food, entertainment buzz, playful and trending topics.
  - **Kavan = Charon** (male): calm and authoritative. News explainers, numbers and box office, civic and serious topics.
  - **Dialogue Reels:** two hosts in ONE multi-speaker take: `"speakers": {"A": "Aoede", "B": "Charon"}` and
    `"speaker": "A"|"B"` on every line (4–8 short lines, natural back-and-forth: one asks or reacts, the other
    reveals). Subtitles colour host B in haldi. Use dialogues for Q&A explainers (Ae Kem?), Friday ni Film debates and
    guess-the-number games. Aim for a mix every week: female-host, male-host and 2–3 dialogue Reels.
  - The weekly plan assigns a voice to every Reel; never use a voice outside this cast.
- **Music:** library beds only (`otlo/work/_library/music/`, original Lyria tracks), chosen per series and mood:
  culture/garba, cinema, city, explainer. The music ducks under the voice and swells on reveals.
- **Sound design:** whoosh on the step wipe, paper on cards, thump on numbers/logos, pop on chips, the OTLO sonic logo
  on the ident. Loudness −14 LUFS.

## 6. Writing
- **Hook:** a surprise, a name, a number or a conflict in the first line, on screen and spoken at t = 0.
- **Spine:** setup → turn → reveal → meaning → one action. Each line earns the next; nothing is a list read aloud.
- **Voice:** spoken Amdavadi Gujarati, short sentences, natural particles (ને, તો, હવે), humour where it is kind
  and true. Facts are exact and sourced (two sources, or one primary source such as UNESCO, PIB or the studio).
- **Ending:** a felt payoff, then one action (share with a specific person / save / one-word comment).

## 7. The ready gate (a Reel is NOT ready until every answer is yes)
1. Would a film producer or brand manager watching this think "this is a professional studio"?
2. Is the story clear with the sound off, and does the first frame make you stop?
3. Is every frame on the studio system (stage, accent, kicker, step, ident), with no hand-rolled look?
4. Is every visual authentic or a real illustration, with credits in the caption?
5. Is the voice the right OTLO host for the tone (Jhanvi / Riya / Kavan, or a dialogue), warm, natural Gujarati, with no robotic line?
6. QA zero warnings; `text_inventory.txt` proofread; `previews.jpg` checked (full screen, feed 4:5, grid 3:4).
7. A critical review written into the ready file under `"review"`: the 3 weakest moments, and what was done about them.
If any answer is no, fix it or replace the topic. Never ship below this bar to fill a slot.
