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
