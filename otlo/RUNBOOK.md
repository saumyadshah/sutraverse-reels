> **10 Dec 2026: OTLO STUDIO v4 is mandatory** (visual beat every 1.5–3 s, full-frame, one depth shot, characters, research desk). Read `otlo/toolkit/STUDIO.md` §v4 first.

> **25 Dec 2026: OTLO STUDIO 4.0 is mandatory and overrides everything below where they differ. Read `otlo/toolkit/STUDIO4.md` FIRST.**
> Free tools only, no AI video, no cartoon/code-drawn/paper-cut people (real footage and photos first, photoreal Canva illustrations labelled),
> concept card + shot list before production, depth_cam.py camera moves, wordtime.py split check, QA report on the rendered file.
> Rhythm from the week of 28 Dec 2026: 5 Reels + 2 carousels a week, ONE post a day at 19:30 IST (the 10:00 slot ends after 27 Dec).
> Approval: only news/trend topics need Saumya's concept-card approval. The Kankaria 3D/2D-map rules, otlo-char.js and AniDoodle are retired.

> **8 Dec 2026: OTLO STUDIO v3 is mandatory for every Reel from 9 Dec 10:00.** Read `otlo/toolkit/STUDIO.md` §v3 first (scene plan, scene-type library, variety rule, maps/timelines/objects, gate additions).

# Otlo runbook: one post per run

Otlo (ઓટલો, Instagram **@otlo.gujarat**) is Saumya's faceless Gujarati culture, food and cinema brand.
Posts: Reels (Gujarati voice-over, English subtitles, bilingual on-screen text) and carousel slots
(bilingual slides, posted as voiced swipe-style Reels), all in the "Kankotri Press" style. Scheduled runs follow this file **exactly**, work unattended and ask
nothing. Each run handles **one slot**: the calendar row whose Date is today (Asia/Kolkata) and whose
Time (IST) is the run's slot (`13:00` = midday run, `19:30` = evening run).


> ## ✅ OTLO BRAND STANDARD v1.1 APPROVED (Saumya, 28 Nov 2026 17:28 IST): MANDATORY FOR EVERY REEL
> Every Reel is built with the brand kit in `otlo/toolkit/BRAND.md` (`body.otlo`, `brand.css`/`brand.js`): toran,
> cinematic dissolves, `"single_take": true` voice, `"score": "otlo"` music, official logos where the story names an
> organisation, real posters/photos with cutouts, maps and infographics. The reference is
> `otlo/work/2026-11-28-amul-manthan-v2` (copy its `reel.html`, `cover.html` and `script.json` structure, never its
> content). Every Reel must look like an officially produced OTLO feature; if a build can't reach that bar, make
> the backup, don't publish a weaker look. Chat Reels and static carousels stay discontinued. Never publish
> `otlo/work/2026-11-28-1930-*` (the superseded draft).

## STORYTELLING FIRST (Saumya, 17 Dec 2026: applies from the next Reel; overrides fact-list scripts)
- Every Reel is a story, not a list of facts: a hook in the first 1–2 s that opens a question, a progression that
  builds curiosity (setup → turn → escalation), a payoff that answers the hook, then one natural CTA.
- Before building, write the story spine in the work dir as `story.md` (hook question · 3–5 beats · payoff · CTA) and
  check: would someone retell this to a friend? If the script reads as "fact, fact, fact", rewrite it.
- Pick the visual form the story needs (cinematic sequence, animated map, timeline, documentary stills, a character
  scene, Gujarati family life, 3D only when it explains something). No slideshows, no random zooms, no templates.
- Voice: warm, natural Gujarati (numbers and years spoken in Gujarati words), no horror or robotic delivery.
- QA on the exported reel.mp4: story, hook timing, transitions, voice and pronunciation, audio balance, typography,
  subtitles, cropped text, logos, safe framing, cover, encode.
- **Visual standard = the posted Kankaria story Reel (Saumya, 17 Dec 23:35): real photos, proof page, 3D scenes, many visual changes.**
  The v9 flat map / time ribbon / cartoon-cast tests were rejected; see STUDIO.md top. Nothing may look simpler than Kankaria.
- APPROVED by Saumya 17 Dec 23:03 ("Approved" on the studio upgrade doc): story spine template
  `toolkit/templates/story.md` (fill it first, keep it in the work dir), the six story forms, the kits in STUDIO §v8
  (map + timeline, characters), the pronunciation pass (`vo/lexicon.py`, automatic in make_vo; add names to
  `vo/lexicon.json`), Metricool as backup publisher (8-PUBLISH), and vidIQ AI b-roll for generic cinematic shots only
  (never real people, never presented as news footage; say "AI visual" in the caption credits; at most 1 clip per Reel).

## OTLO 2.0 BRAND (Saumya, 23 Dec 2026: overrides every look rule in this file)
New Reels use the 2.0 shell, colours, type, series looks, cover template (`toolkit/templates/cover-2.0.html`) and colour grades:
`toolkit/STUDIO.md` §10. Footage first. Schedule, captions (formula v4), approvals and publishing below are unchanged.

## OTLO STUDIO v2 (Saumya, 6 Dec 2026: complete quality upgrade; overrides every older look rule, including the brand banner below)
Every Reel is built on the studio system. Read `otlo/toolkit/STUDIO.md` in full before writing anything.
- `reel.html`: `<body class="studio" data-series="culture|cinema|city|news">`, load `runtime/studio.css` after otlo.css and
  `runtime/studio.js` after otlo.js; build scenes only from the `st-*` components (kicker, head, serif, num, photo with
  data-kb, frame, cut, logo, chips, date, step, lower, credit) and end with `.scene.st-end` (ident + cue + sonic logo).
  Reference build: `otlo/work/2026-12-06-1930-garba-circle`.
- `script.json`: `"studio": true, "persona": true, "single_take": true, "voice": "<Sulafat|Aoede|Charon per the plan>" (or "speakers" for a dialogue Reel),
  "music": {"track": "otlo-culture|otlo-garba|otlo-cinema|otlo-city|otlo-explainer"}`, a `direction` for the episode's
  emotional arc. Script in spoken Amdavadi Gujarati, ~10 chars/s.
- The **ready gate** (STUDIO.md §7) must be all yes, with the critical `"review"` written into the ready file.
  Below the bar = not ready: improve it, or replace it with a reserve. Never ship to fill a slot.

## WEEKLY PLAN APPROVAL (Saumya, 5 Dec 2026)
PREP runs build only from a plan file whose first lines say `Status: APPROVED`. If the plan covering the slot is not
approved, build nothing and start the final reply with "OTLO ACTION NEEDED: approve the weekly plan <monday>". Plans
for weeks starting before 7 Dec 2026 count as approved. Details: otlo/STRATEGY.md §5.

## QUALITY BAR (Saumya, 5 Dec 2026: overrides older look rules where they conflict)
> **11 Dec 2026: every new Reel is built with OTLO STUDIO v6** (`otlo/toolkit/STUDIO.md` §v6): `comp.html` on the
> HyperFrames shell, built with `python3 otlo/toolkit/bin/hfbuild.py <dir>`, reviewed every 0.5 s. The approved standard
> is `otlo/work/_samples/v6b-sattvik/` (Saumya: "Perfect and approved"). Steps 4B (reel.html) and `build.py render` are
> legacy: use them only to re-render an old Reel. Script (4A), research, captions, cover (`build.py thumb`) and publishing are unchanged.
> **15 Dec 2026: STUDIO v7 adds proof pages + pace** (`otlo/toolkit/STUDIO.md` §v7): news, box-office and city-trend Reels show at
> least one real source page captured by the job (`pages.json` → `img/page_*.png/.json`) with the spoken words marked; every visual
> ≥ 0.75 s, no page/card > 2.5 s unchanged, every list a different design. hfbuild now also checks SFX ≤ voice and repairs flash frames.
Read `otlo/STRATEGY.md` first (positioning, series, retention recipe, production standard, targets). In short:
- Topic passes 5 of the 6 questions in STRATEGY.md §10, otherwise replace it with a reserve or a better-pegged topic.
- Frame 0 is a real image already moving + the claim in ≤ 5 big words; no title card before the hook. 20–32 s.
- Art direction per series/topic (cinema dark and poster-led, city map/photo-led, culture textured); the cream toran
  look is no longer the default for every Reel. Brand lives in the badge, type and accents.
- No static image > 2 s (parallax cutouts with rembg, push-ins, reveals); vary transitions (match cut, whip, zoom);
  SplitText/DrawSVG/MotionPath/Lottie are in `otlo/toolkit/runtime/vendor/`.
- Sound design layer (whoosh, tick, riser, ducking) on every Reel.
- QA must pass with **zero** warnings, now including the deep check (text/logos cut off, off-screen or overlapping)
  and the cover grid-crop check. Then: proofread `text_inventory.txt` word by word (spelling, names, numbers, dates),
  open `previews.jpg` (full screen / feed 4:5 / grid 3:4) and fix anything unreadable at grid size. Record in the ready
  file: `"quality_bar": {"topic_test": "5/6 …", "frame0": "…", "proofread": true, "previews_checked": true}`.

## Schedule (Saumya, 26 Nov 2026 overhaul): prepared in advance, two posts every day

Two posts every day, weekends included: **Morning 10:00 IST** and **Evening 19:30 IST**. Days alternate
A (carousel slot in the morning, posted as a swipe-style Reel + Reel in the evening) and B (Reel + Reel), as the
calendar says. Each post is made by a **PREP run** well before its slot and published by a short **PUBLISH run**:

| Run | When (IST) | Does |
|---|---|---|
| PREP evening | 14:15 | makes, checks and readies tonight's 19:30 post; its final reply is the content email |
| PUBLISH evening | 19:25 | publishes the readied 19:30 post (and recovers any unconfirmed container) |
| PREP morning | 21:15 | makes, checks and readies tomorrow's 10:00 post; its final reply is the content email |
| PUBLISH morning | 09:55 | publishes the readied 10:00 post (and recovers any unconfirmed container) |

A PREP run follows **Steps 1–7** and **Step 8-PREP**; a PUBLISH run follows only **Step 8-PUBLISH** and **Step 9**.
The calendar holds one week at a time, planned every Saturday by `otlo/PLANNING.md` (backlog: `Idea bank`).

## Fixed IDs

| What | Value |
|---|---|
| Repo | `saumyadshah/sutraverse-reels` (public), branch `main` |
| Content calendar (Claude Sheet) | artifact `e89bed33-8969-476f-9b60-09a18065bbb3`, workbook node `3d2daa40-bf99`, sheet `Calendar` |
| Calendar columns | A Date · B Day · C Time (IST) · D Format (Reel / Carousel) · E Series · F Topic · G Notes and sources to check · H Status (Idea / To make / Ready / Posted / Skipped) |
| Strategy doc | https://claude.ai/artifact/LCvcv5vPVocJuHEjeKDrU9 |
| Instagram (vidIQ) | platformAccountId `29167885212872260` (username otlo.gujarat) |
| Voice | Otlo narrator = Gemini TTS voice `Sulafat` (warm, expressive) for every non-chat Reel; chat Reels use one voice per character (see 4B-chat). `direction` always `""` (instruction text gets read aloud) |

Sheets calls: `read`/`update` with `ref={"object":"node","id":"3d2daa40-bf99"}`,
`container={"kind":"project","id":"e89bed33-8969-476f-9b60-09a18065bbb3"}`, `engine="workbook"`.
Read `{"kind":"readCells","sheet":"Calendar","range":"A1:H120"}`. Write
`{"kind":"applyEdits","base":<revision>,"edits":[{"kind":"writeCells","sheet":"Calendar","topLeft":"G<row>","rows":[["<notes>","Posted"]]}]}`
(call the Docs `guide` with `topic.sheets` first if unsure).

## Creative standard v3 (Saumya's 28 Nov brief: "a professionally managed Gujarati entertainment and lifestyle media brand")

**What the data says (28 Nov audit, last 12 Reels):** the two posts on real, timely subjects with real visuals won by
about 10×. *Ruff & Tuff Kanya* (official poster, a named filmmaker's quote, posted the week of release) got 1,473 plays,
6 shares and 3 comments. *Pol maze* (a "that's not a mistake, it's design" reveal) got 1,145 plays and the best skip rate (57%).
Everything generic or evergreen stalled at about 120 plays, and chat Reels skipped 72–89%. So:
- **Timely beats evergreen.** At least 1 of the 2 daily posts is tied to something happening now: a release, a
  box-office number, an announcement, an anniversary this week, an upcoming event, a festival, the weather.
- **Real visuals beat drawings for real subjects.** Films → the official poster/artwork; events → official event
  artwork; places/food → licensed photos or AniDoodle illustrations; stories → illustration and motion.
- **Named people and numbers travel.** "₹50 lakh → ₹100 crore", "Hansal Mehta said…" beat abstract claims.
- **Every Reel has a reason to exist**: write it in one line in the ready file ("why would someone send this?").
  If the answer is weak, change the angle or replace the idea. Never post filler to fill a slot (a stronger
  backup from the Idea bank beats a weak planned post).

**Motion standard (FX layer v1, see `otlo/toolkit/TOOLS.md`).** Every Reel uses at least two of: kinetic type
(`data-kinetic`), a count-up (`data-count`), a stamp (`data-stamp`), a highlighter sweep (`data-sweep`), Ken Burns on
photos (automatic on `img.photo`, wrap in `.kbframe`), a 3D poster card or a bokeh/confetti layer (`canvas.fx3d`),
custom GSAP tweens (`window.OTLO_TWEENS`). Include the FX scripts (see the Laalo example
`otlo/work/2026-11-28-1930-laalo-one-year/reel.html`). Motion must serve the story (reveal, emphasise, pay off),
never decorate it.

Every post must also meet all of these; the review in Step 6 checks each one.
1. **Hook in frame one.** The first spoken line (≤ 60 Gujarati characters) and its on-screen text start at once:
   no title card, no greeting, no "today we'll see". Open on a surprise, a rivalry, a number, a feeling or the most
   dramatic message. Write 3 hooks (viral-hook-writer), pick one (ab-hook-tester), log the other two.
2. **18–35 seconds** (hard ceiling 40). 5–7 lines, each ≤ 90 Gujarati characters; one idea per line; cut every line
   that does not move the story. End on the payoff + one short ask. **Never tease or announce another Reel.**
3. **Something changes every 1.5–2.5 s**: a new scene, a pop-in element, a bubble, a number. The engine adds the
   slide-in cuts, the push-in, whooshes, pops and message pings; you supply enough elements (2–4 per scene,
   staggered `data-in`).
4. **Voice**: the narrator `Sulafat`, written to be spoken: short sentences, contractions, "!" and "?" where a person
   would use them. Chat Reels: character voices, no narrator except the final ask.
5. **Subtitles and safe zones**: subtitles are automatic (large, white on indigo, about y 1,380–1,480). All other
   text stays between **y 240 and 1,480**, and **left of x 912 below y 1,000** (Instagram's buttons). The 3:4
   profile grid shows y 240–1,680: the hook must read there too. The builder fails any text outside these zones.
6. **Visuals must show the real subject** and fill their space. Pick per topic (Saumya, 28 Nov): films → the
   official poster/promotional artwork (`wiki_poster` / `og` / `url` sources in `script.json` `images`, credit in
   the caption); events → official event artwork; food/places → Commons photos (licensed) or AniDoodle/AI
   illustrations; stories/explainers → illustration, motion graphics, 3D. Never a fake AI poster when the real
   one exists, never AI images of real people, no clip art. Art and images end above y 1,366.
7. **Cover** (replaced 26 Dec 2026): the cover is a separate designed image (STUDIO4.md §5b), set explicitly at publish time. The video's first frame is the hook, never a cover card.
8. **Shareability test** before building: would a Gujarati viewer send this to their family group, save it, or
   comment? If none, change the angle (rivalry, surprise, nostalgia, a "that's my Ba" moment, a useful list).

## Hard rules (never break)

1. **One post per run, only this slot's row.** If there is no row for today + this slot, or its Status is
   `Posted`/`Skipped`, or `otlo/logs/<today>.md` already records this slot as POSTED, stop and log why.
2. **Facts.** Every factual claim (dates, tithis, history, numbers, release dates, box office) needs two
   independent reliable sources found today with WebSearch/WebFetch (start from column G). Drop any claim you
   cannot confirm. If the topic's core cannot be confirmed, mark the row `Skipped` with the reason and post nothing.
   Religious practice is described as belief/tradition ("it is believed", "many families"), never as fact or advice.
3. **Cinema (updated 28 Nov).** Official posters, promotional artwork and official stills from the production
   house, distributor or the film's official listings ARE allowed, credited in the caption ("Poster: <studio>,
   official"), used to report on the film. Still no film/trailer video clips, no song audio, no film dialogue, no
   fan edits. *Loko Shu Kahe Chhe?* reports what named critics and audiences said (attributed); Otlo gives **no
   verdict on a film it has not watched**. Box office numbers only with a named source, labelled
   "reported"/"estimated". Tag the official accounts (studio, production house, director, cast) when posting.
4. **People and communities.** No real private individuals. No caste, communal, political or religious
   ridicule; no stereotypes beyond gentle, affectionate food rivalry. *Family Group Chat* is original comedy with
   invented characters (Ba, Mummy, Pappa, Fai, the NRI cousin).
5. **Copyright.** No song lyrics, film dialogue or third-party audio. Third-party images only as rule 3/6 allow
   (official promotional artwork with credit; Commons with an open licence and credit). Everything else is ours:
   SVG, AniDoodle, AI-generated illustration, GSAP/Three.js motion. Never copy another creator's post; take the
   format or idea and make an original Otlo version.
6. **Images must match the subject.** Khaman must look like khaman, a kite like a kite. Draw it carefully.
7. **Partnerships (28 Nov).** Otlo invites collaborations (see `otlo/PLANNING.md` → *Collaboration formats*), but
   no paid or sponsored post is ever made without Saumya confirming the deal in chat. A paid post is labelled
   in the first caption line ("Paid partnership with …" / #ad) and uses Instagram's paid-partnership label.
   Editorial posts never take money and say so when the subject could look promotional ("Not sponsored").
   Still no automated replies/DMs and no deleting posts.
8. **Mandatory for every post: highest-quality export, a designed thumbnail/cover, the full caption formula v5 (§7-v5: editorial, no production notes; detailed, one source per line, "Full story in the caption" cue in the Reel)
   (with the [keywords] block and exactly 5 hashtags), and the skills listed below.** A post missing any of these is not posted.
9. **When in doubt, skip the topic, not the slot** (Saumya, 22 Nov), **but never post weak content** (28 Nov). If this
   slot's topic fails rule 2, 3 or 4, mark its row `Skipped` with the reason and make a **backup** from the weekly
   plan's reserve list or the `Idea bank`: a fact-based documentary Reel whose sources you CAN confirm today. Add it
   as a new calendar row (same date and time) and post it, even up to 60 minutes late. **Never use a chat Reel as a
   backup (chat Reels are discontinued).** If no backup meets the quality review, leave the slot empty and say why.
10. **Language posts (Gujlish Shabdkosh, Shabdkosh Cards):** the two sources may be one Gujarati dictionary
   (GujaratiLexicon, Bhagavadgomandal, Rekhta Gujarati) plus one published usage example from a reputable
   Gujarati outlet or book; say "commonly used to mean" rather than claiming a dictionary definition you could
   not read.

## Skills to use (Saumya: "take into account all the skills we have")
Load each with the Skill tool at the step it belongs to and follow it, inside Otlo's rules (these hard rules win
if a skill says otherwise). If a skill is not available in the run, apply its idea from this table and note it in the log.

| Step | Skills |
|---|---|
| Video craft (always, before a Reel) | `anthropic-skills:video-making`, `anthropic-skills:virality`, `anthropic-skills:going-viral` |
| Hook (4A line 1) | `anthropic-skills:viral-hook-writer` (write 3), `anthropic-skills:ab-hook-tester` (pick the stronger); `anthropic-skills:hook-mining` only if a hooks CSV exists in `otlo/data/` |
| Script + scenes (4A/4B) | `anthropic-skills:reel-scripter`, `anthropic-skills:reel-builder`, `anthropic-skills:on-screen-text-writer`, `anthropic-skills:frontend-design` (layout/typography of the HTML) |
| Ending ask | `anthropic-skills:cta-writer` |
| Thumbnail | `anthropic-skills:cover-thumbnail-brief` |
| Carousel (4C) | `anthropic-skills:carousel-builder`, `anthropic-skills:frontend-design`; `anthropic-skills:viral-carousel` only in the weekly plan (it spends vidIQ credits) |
| Caption (7) | `anthropic-skills:caption-and-hashtags`, `anthropic-skills:hashtag-keyword-research` (keywords block + the 5 hashtags) |
| Research (3) | `anthropic-skills:content-research` / `anthropic-skills:trend-spotter` for angles (free tools only in daily runs) |
| Motion and visuals (4B) | `otlo/toolkit/TOOLS.md` (read it): GSAP docs `otlo/toolkit/skills-ref/gsap/`, Three.js docs `otlo/toolkit/skills-ref/threejs/`, art-motion grammar `otlo/toolkit/skills-ref/huashu-art-motion/`, illustrations `otlo/toolkit/anidoodle/SKILL.md` |
| Series and formats | `anthropic-skills:series-planner` (weekly plan), the series bible in `otlo/PLANNING.md` |
| Quality review (6) | Saumya's 13 questions (PLANNING.md → Quality review), answered in the ready file |

Not used, because they break Otlo rules: `comment-responder`, `dm-script-writer`, `content-factory` (auto-DMs and
3 posts a day), `collab-outreach` / `creator-outreach` / `influencer-partnerships` / `ugc-creator-brief` (no
outreach or sponsorship without Saumya), `sutraverse` (the old brand). vidIQ credits are limited (150/month):
daily runs use only free vidIQ tools (upload, publish, post list); paid research belongs to the weekly plan,
at most 15 credits a week.

## Steps

### 1. Set up
```
cd $HOME && (test -d sutraverse-reels/.git && git -C sutraverse-reels pull -q || git clone -q https://github.com/saumyadshah/sutraverse-reels)
```
(If clone or push is refused, use add_repo with owner `saumyadshah`, repo `sutraverse-reels`, access `push`.)
Work dir: `otlo/work/<YYYY-MM-DD>-<HHMM>-<short-slug>/`.

### 2. Read the calendar
Read `A1:H120`. Find this slot's row, and the next row (for the "Next:" line on the end card / last slide).

### 3. Research
Follow hard rule 2. Keep a source list (outlet + URL). Note 8–12 search phrases people would type for this topic
(English and Gujarati) for the keyword block.

### 4A. Reel: script → `script.json`
```json
{"voice":"Kore","direction":"",
 "thumb":{"chip_gu":"…","chip_en":"…","gu":"<2–3 word Gujarati title>","en":"<promise, ≤ 32 chars>",
          "ribbon_gu":"…","ribbon_en":"…","art_t":<sec in the original timeline where the best art is on screen>,
          "art_clip":[x,y,w,h]},
 "lines":[
  {"id":"s1","gu":"<hook, ≤ 90 chars>","en":["subtitle chunk","subtitle chunk"]},
  … 5–7 lines in total; the last is always:
  {"id":"sN","gu":"ગુજરાતની વાતો, ઓટલા પર. ઓટલોને ફોલો કરો.","en":["Stories of Gujarat, on the otlo.","Follow Otlo."]}
]}
```
- Natural, warm, spoken Gujarati, ≤ 90 characters per line (hook ≤ 60); 18–35 s in total; voice `Sulafat`.
- Line 1 is the hook: a paradox, a felt question or a reveal (see the reference patterns below).
- `en`: faithful plain-English subtitle chunks of ≤ 55 characters each, covering the whole line.
- **Thumbnail (mandatory):** the cover must say the subject in 2–3 big Gujarati words plus a short English
  promise, and show the subject's art. `art_clip` is the region of the Reel frame at `art_t` that holds the art
  (usually around `[40, 1000, 1000, 800]`). It is rendered by `templates/thumb.html` and becomes the Reel's first
  frame, which Instagram uses as the cover.

### 4B. Reel: scenes → `reel.html`
Copy `otlo/toolkit/templates/reel-skeleton.html`. One `.scene` per script line, same order. Keep the END CARD
and set its "Next:" text. Brand classes (`.chip .gu .en .kick .body .box .art`) and colours (ivory #F3E9D6,
indigo #1B2A4A, red #A8322A, haldi #E3A21A, rani #C2185B sparingly, leaf #3C7A3A for art only). Each scene:
Gujarati headline + English headline + optional short body + SVG art of the real subject. Keep the bottom 260 px
free (subtitles). Quality bar: `otlo/toolkit/examples/2026-11-21-tulsi-vivah/`.

### 4B-chat. DISCONTINUED (Saumya, 28 Nov 2026)
**No chat-style Reels, WhatsApp/message-exchange formats or artificial conversations, in any slot, as a backup or
in the weekly plan.** `bin/chat_reel.py` stays in the repo only so old work dirs can be rebuilt. Relatable humour is
done as narrated observational Reels instead.

### 4B-doc. Documentary look (default for facts, history, cinema, food origins, places)
`<body class="doc">` + `runtime/doc.css`: real photographs full-bleed (`<div class="docbg"><img class="kb" src="img/<id>.jpg"></div>`,
`.shade`, `.grain`), gold kicker, white Gujarati headline, gold English line, GSAP motion (kinetic words, count-ups,
timelines, stamps) and Three.js where it earns it (3D poster card, card flip). Images from `script.json` `images`:
official artwork first, then Commons photos, then photoreal AI (`"source":"ai","style":"photo"`) only for scenes no
photograph shows, **always labelled on screen** ("Illustrative reconstruction (AI)") and in the caption. Lemo
Opuscar styles (`setup_extras.sh lemo`; dark-documentary, archive-lighttable, map-explainer, newsreel) are the
visual-grammar reference. Examples: `otlo/work/2026-11-28-1230-rani-ki-vav-note/`, `otlo/work/2026-11-28-1930-manthan-farmers/`.
Fast path: queue `"<dir> assets"` (cloud fetches images + voice), pull, then render in the session with
`python3 otlo/toolkit/bin/build.py render <dir>` and commit the outputs.

### 4C. Carousel ideas → multi-scene explainer Reels (Saumya, 28 Nov: no static carousels)
Carousel concepts (lists, comparisons, cheat sheets, rankings, watchlists) are now built as **animated
explainer Reels with 4A/4B** (`reel.html`), not as slides: one scene per item, each with a strong visual (poster,
photo, illustration), kinetic type, a count/number or stamp, and a transition. Keep the carousel's save-value:
the second-to-last scene is the summary people screenshot; the last is one ask. 25–40 s; if a list has more
than 6 items, cut it to the best 5 or split it into two Reels on different days. The old swipe-style path below
stays only for emergencies (a build failure an hour before the slot).

(Old path, emergencies only.) Carousel slot → swipe-style Reel (`carousel.html` + `script.json`):
- `carousel.html` from `otlo/toolkit/templates/carousel-skeleton.html`: 6–9 slides, 1080×1350:
  cover (hook + big bilingual title + subject art; it is also the Reel's cover, so design it as the thumbnail)
  → one idea per slide (number, Gujarati + English headline, 1–2 short lines, art) → second-to-last: the summary
  people screenshot → last: one ask + follow. Every slide bilingual. Save-worthy: cheat sheet, comparison, map,
  word list, checklist or results.
- `script.json`: **one voice line per slide**, same order (same format as 4A, no `thumb` needed), 40–110
  Gujarati characters each, the last line ending "ઓટલોને ફોલો કરો." Subtitles `en` as in 4A.
- The builder shows each slide on the branded stage with a slow push-in and a slide-in between slides,
  timed to the voice, with subtitles under the slide.

### 5. Build (GitHub Actions does voice + render + export)
```
echo "otlo/work/<dir>" > otlo/toolkit/queue.txt
git add -A otlo && git commit -m "Otlo: <date> <slot> <slug>" && git pull --rebase && git push
```
Poll every 30 s (`git pull`) for up to 25 min until `otlo/work/<dir>/build.log` has `BUILD OK` or
`BUILD FAILED` / `NO_KEY` / `VOICE FAILED`. (If the push did not change queue.txt, start the run with
`gh api -X POST repos/saumyadshah/sutraverse-reels/actions/workflows/otlo-build.yml/dispatches -f ref=main`.)

Export settings are fixed in `bin/build.py` (do not lower them): Reels 1080×1920, 30 fps, H.264 High 4.2,
12 Mb/s CBR, BT.709, AAC 256 kb/s 48 kHz, −14 LUFS, lossless PNG frames, thumbnail as first frame.
Swipe-style Reels: same video settings; slides rendered 1080×1350 lossless.

### 6. Review (must pass all)
- Read `contact.jpg` (and for Reels `thumb.jpg`) with the Read tool: text fits, nothing overlaps, Gujarati
  renders, art matches the subject, subtitles sit under the art, the thumbnail reads at a glance.
- `qa.json`: `ok` true, no `warnings` (this includes the safe-zone and length checks). Reels: 1080×1920,
  bit_rate ≥ 10,000,000, lufs ≈ −14, 15–40 s.
- Read `contact_safezones.jpg`: nothing important under the red (Instagram UI) zones; the hook readable inside the
  blue 3:4 frame. Read `thumb.jpg`: subject + 2–3 big words readable at phone-grid size.
- Watch the hook: frame two must already show the hook text; the voice starts within 0.2 s.
- A chars/sec warning means the voice may have read something extra or cut off: delete `vo/*.wav`, fix the
  line, re-queue. Layout problems: fix the HTML, re-queue (voice is reused).
- At most 2 rebuilds. Still failing → row `Skipped`, log, stop.

### 7-v5. Caption formula v5 (Saumya, 26 Dec 2026: overrides v4 below where they differ; STRATEGY4.md §8)
- **Audience-facing editorial only.** A caption NEVER mentions how the Reel was made: no tools or software (Blender,
  Canva, HyperFrames, ffmpeg, Gemini, any AI), no "3D", "render", "CGI", "animation", "motion graphics", "AI-generated",
  "stock", "footage", "template", "design reference", file names (.jpg, .mp4, ci012, cc015), asset labels, image-source
  notes or editing instructions. Honesty labels ("3D reconstruction", "Illustration") live ON SCREEN in the Reel, not in
  the caption. Photo credits stay, because the licences require them, written as plain credits:
  `📷 Photos: <Author> / Wikimedia Commons (CC BY-SA 4.0) · …`; posters and logos: `<Title> poster © <owner>`. Pixabay and
  Pexels need no credit, so they are not listed. Drop the "🖼️ Image & Design Credits" and "🎨 … design & score" lines.
- **Search intent first.** Before writing, list what people would type to find this: Gujarati script, Gujlish (romanised
  Gujarati), Hindi and English phrases, long-tail questions ("hum dil de chuke sanam shooting location"), the place, the
  person, the year. Use the strongest 2-3 naturally in the first two lines and the headings; the rest go in the
  [keywords] line (10-15, specific to this post; never a generic block reused from another post).
- **Opening line**: the hook as a question or a surprising claim, ≤ 90 characters, with the main search phrase in it.
- **Hashtags**: exactly 5, chosen for this topic (1 broad, 2 topic, 1 place, #Otlo); never the same set twice in a row.
- **Ask**: one specific prompt that fits the post (send-to, save-for, a question with a real answer); no "like and follow" bait.
- Spellings of Gujarati names, places and titles checked against two sources; Gujarati proofread word by word.
- **Lint before READY**: `python3 otlo/toolkit/bin/caption_lint.py <dir>/caption.txt` must print OK.

### 7. Caption → `caption.txt` (≤ 2,200 characters) — the Otlo formula v4 (Saumya, 29 Nov 2026; replaces v3)
Saumya's rules: the caption is **detailed and adds information the Reel doesn't have**, **every source on its own
line**, and the Reel says **"more in the caption"** wherever the caption carries more. Her model caption is
`otlo/work/2026-11-28-amul-manthan-v2/caption.txt` — follow its shape exactly:
```
<emoji> <Hook line: the Reel's surprising fact as a question + answer, ≤ 90 chars>
<One line on why the story is remarkable.>
<2–3 sentences: the core story with concrete names, dates, places, numbers.> <one emoji at most>

<emoji> <Section heading 1, e.g. "The Story Behind …">
<2–4 sentences of real context the Reel had no room for: who, when, how, why.>

<emoji> <Section heading 2>
<2–4 sentences: a second angle, a detail, a quote ("…") or a consequence.>

<emoji> <Section heading 3 (optional), e.g. "From Gujarat to Cannes" / "Today">
<2–3 sentences bringing it to now.>

✨ <One-line takeaway, can be three short sentences.>

💬 Your Turn!
<One specific question that fits this post (vary it every time).>
Tell us in the comments! 👇
<@verified handles, if any>
━━━━━━━━━━━━━━
📚 Sources & References:
* <Source 1 (outlet or official site, and the page/article in a few words)>
* <Source 2>
* <… one per line, every source used for a fact in the Reel or caption>

🖼️ Image & Design Credits:
* <each photo/poster/logo on its own line: what it is, author/owner, licence, where from>
* <logos: "… logos are used solely for identification." when logos appear>

🗺️ Map: DataMeet (MIT License).            (only when a map is used)
🎨 Original research, creative direction, design & score: OTLO
Not sponsored.                              (when the subject could look promotional)
━━━━━━━━━━━━━━
[<10–15 SEO keywords and phrases, comma-separated: English + Gujarati script, topic + year, related searches>]

#<EXACTLY 5 hashtags, last one always #Otlo>
```
- **Detail**: aim for 1,600–2,100 characters in total. **Hard limit 2,200 (Instagram rejects longer); check with `python3 -c "print(len(open('caption.txt').read()))"` and trim prose or keywords, never sources.** Every added fact needs two sources, like the Reel.
- **Sources and credits**: one per line, a `* ` bullet each, never several on one line.
- **Tags**: from `otlo/handles.md` or verified with `vidiq_ig_profile` only; never guess a handle.
- **Exactly 5 hashtags (Saumya's rule).** Keywords block in square brackets above them.
- **"More in the caption" cue in the Reel (mandatory whenever the caption adds context, i.e. almost always):**
  the end card carries a small line under the CTA: `📖 પૂરી વાત કેપ્શનમાં · Full story in the caption`
  (Rasa/Fira, ~34 px, haldi colour on night cards), and the voice may say "વધુ વિગતો કેપ્શનમાં" in the last line when
  the script has room. Keep it inside the safe zone.

### 8-PREP. Ready it and send the content email (PREP runs)
- **Already readied in advance** (the slot's row is `Ready` and `otlo/ready/<date>-<HHMM>.json` exists, e.g. made
  in chat): don't make a new post. Pull, open the files, re-check QA, `thumb.jpg` and `contact_safezones.jpg`, and that
  the topic is still current, then send the email package below for it.
- Write `otlo/ready/<YYYY-MM-DD>-<HHMM>.json`: `{"dir": "otlo/work/<dir>", "time": "<YYYY-MM-DD>T<HH:MM>+05:30",
  "caption_file": "otlo/work/<dir>/caption.txt", "row": <calendar row>, "approved": "auto: planned Reel (standing rule,
  Saumya 11 Dec 2026)"}` (for a news/trend Reel write `"needs_approval": true` instead of `approved`; see 8-PUBLISH);
  set the calendar Status to `Ready`;
  commit and push.
- If QA failed after 2 rebuilds: make the backup (rule 9) instead; if that also fails, write no ready file and say so.
- **Your final reply is emailed to Saumya.** Make it exactly this package (plain text, no tool chatter):
  `OTLO READY: <title> · <date> <time> IST`
  1. Final Reel: https://raw.githubusercontent.com/saumyadshah/sutraverse-reels/main/otlo/work/<dir>/reel.mp4
  2. Cover (separate designed image, STUDIO4.md §5b): https://raw.githubusercontent.com/saumyadshah/sutraverse-reels/main/otlo/work/<dir>/cover.jpg
  3. Caption: the full caption text, including the [keywords] block and the 5 hashtags
  4. Scheduled: <date>, <time> IST, Instagram @otlo.gujarat
  5. Concept and objective: 2–3 lines (the idea, the hook, the action it aims for: share / save / comment)
  6. Quality check: hook, voice, subtitles, safe zones (9:16 and 3:4), thumbnail, caption, export: passed (list
     anything not perfect)

### 8-PUBLISH. Publish the readied post (PUBLISH runs)
- **17 Dec 2026: vidIQ removed `vidiq_instagram_publish_reel`. Every publish now uses the social-post tools below.**
- First, recovery: for any `otlo/ready/*.json` of the last 2 days with a `vidiq_post` (or `vidiq_scheduled_post`) but
  no `permalink`, call `vidiq_social_post_status` with that postId. Completed → write the permalink and record it.
  Submitted/in progress → check again every ~10 s (max 10 min). Failed → `vidiq_social_post_publish` with that postId,
  the failed publicationId and the stored revision (a retry of the same post, never a new draft). A legacy
  `container` field is from the old tool: log it and do not try to continue it.
- Then this slot: read `otlo/ready/<today>-<HHMM>.json`. Missing → log "NOT READY", set the row `Skipped`, stop.
  Already has a `permalink` → stop.
- **Approval gate (Saumya, 11 Dec 2026 20:47, replaces the 10 Dec "approve every Reel" rule): only NEWS/TREND
  Reels need her approval.** A news/trend Reel is one made from a TREND-run proposal or breaking news, or any ready
  file with `"needs_approval": true`. Every other Reel (planned items from the APPROVED weekly plan, their reserves,
  evergreen and event Reels) posts automatically once QA passes: the PREP run writes
  `"approved": "auto: planned Reel (standing rule, Saumya 11 Dec 2026)"` itself and still emails the READY package
  so she can stop it.
  For a news/trend Reel: PREP writes `"needs_approval": true` and never adds `approved`. If the ready file has
  `needs_approval` but no `approved` → do NOT upload or publish: log "HELD: awaiting Saumya's approval" in
  otlo/logs/<today>.md, push, and end the run's reply with "OTLO ACTION NEEDED: <slot> news Reel is ready but not
  approved. Open the Otlo chat and say 'Post it' (or what to change)." Only a chat session where Saumya approved adds
  `approved` to a news/trend Reel. A ready file with `"hold"` is never published.
- **Already scheduled in Metricool (26 Dec 2026):** a ready file with `metricool_post` is never uploaded or published again by
  vidIQ or Metricool. PUBLISH and CATCH-UP runs call Metricool `getScheduledPosts` for that day, find the post by id/uuid,
  record the permalink and status, and only if Metricool shows it FAILED follow 8-PUBLISH normally.
- **Cover rule (Saumya, 26 Dec 2026; STUDIO4.md §5b).** Every post carries its designed `cover.jpg`; never rely on the first
  frame. vidIQ's Instagram destination has no cover field, Metricool does (`videoThumbnailUrl`). So: if Metricool
  `getBrandSettings` shows Instagram connected for @otlo.gujarat, publish through Metricool as the PRIMARY path
  (`createScheduledPost`, providers instagram, instagramData {"type":"REEL","showReelOnFeed":true}, media [raw URL of
  reel.mp4], `videoThumbnailUrl` = raw URL of cover.jpg, text = caption, autoPublish true, date = slot time) and record
  `metricool_post`. If Metricool is not connected, publish with vidIQ as below and end the run's reply with
  "OTLO ACTION NEEDED: set the Reel cover to <raw URL of cover.jpg> in Instagram (Edit, then cover), and connect Instagram in
  Metricool (https://app.metricool.com/brands/connections?blogId=7486477) so covers are set automatically."
- At the slot time: reuse the ready file's `vidiq_upload` if it has one, else `vidiq_video_upload` with the raw URL of
  `reel.mp4`. Then `vidiq_social_post_draft_create` (text = the caption from `caption_file`; media = that uploadId as
  video; destination INSTAGRAM, platformAccountId `29167885212872260`; NO publishAt, so it goes out now).
  **If the ready file has `collaborators` (each one approved by Saumya), pass that list as `collaborators` in the INSTAGRAM destination.**
  If vidIQ refuses the post because of a collaborator, remove only the collaborator from the draft, publish on time and log it.
  **Write `vidiq_post` (postId) and `vidiq_revision` into the ready file and push before publishing.** Then
  `vidiq_social_post_publish` (postId, revision), then `vidiq_social_post_status` every ~10 s until completed; write
  `permalink` into the ready file. A ready file that already has `vidiq_post` is never drafted again (go to recovery).
  If the account cannot publish, log "RECONNECT NEEDED".
- Do not rely on vidIQ's own publishAt scheduling for the slot: on 17 Dec it never started a 19:30 post. Publish at
  the slot time instead (8-VIDIQ-SCHEDULED still applies to posts that were scheduled that way).

### Voice split check (1 Dec 2026)
- A QA warning "sN: chars/s high/low" means the single take was split in the wrong place (a sentence lands in the next
  scene). Map the pauses in vo/take.wav (≥ 0.3 s, < −40 dB), match them to the script's sentences, re-cut s1…sN at
  the right pauses, delete vo_fast_*, re-render. Never publish with that warning unexplained.

### 8-CONNECTION. Instagram connection check (every PREP run, first thing; Saumya, 29 Nov 2026)
- Call `vidiq_social_account_list` (platform INSTAGRAM). If account 29167885212872260 has `canPublish` false or
  `connectionActive` false, start the run's final reply with "OTLO ACTION NEEDED: reconnect Instagram in vidIQ"
  (open the chat and ask to reconnect, or app.vidiq.com), then carry on preparing the post. Meta access can expire;
  only Saumya can renew it.

### 8-VIDIQ-SCHEDULED. Posts already scheduled inside vidIQ (3 Dec 2026)
- If a ready file has `"vidiq_scheduled_post"` (a vidIQ postId), the post was scheduled on vidIQ's own servers so it goes
  out even when Claude runs are down (usage limits). **PUBLISH and CATCH-UP runs must NOT upload or publish it again.**
  Instead call `vidiq_social_post_status` with that postId: if completed, write the permalink into the ready file and
  record as usual; if still scheduled/in progress, log that and stop; only if it FAILED, follow 8-PUBLISH normally.
- Prefer this for any post built ahead of time: build → `vidiq_video_upload` → `vidiq_social_post_draft_create`
  (INSTAGRAM, publishAt = slot time) → `vidiq_social_post_publish` → store postId + revision in the ready file.

### 8-CATCH-UP. No missed slots (Saumya, 29 Nov 2026)
- **Backup publisher (Saumya approved 17 Dec 2026): Metricool.** Only when vidIQ cannot post (upload, draft or publish fails twice, or
  the account cannot publish): call Metricool `getBrandSettings`; if an Instagram account for @otlo.gujarat is connected, call
  `createScheduledPost` (blogId from that result; date = now + 3 min, Asia/Kolkata; providers [{"network":"instagram"}];
  instagramData {"type":"REEL","showReelOnFeed":true}; media [raw.githubusercontent URL of reel.mp4]; text = the caption;
  autoPublish true). Write `metricool_post` (its id/plannerUrl) into the ready file and push. Never use both for one slot: a ready
  file with `vidiq_post` that is still running is not sent to Metricool. Since 26 Dec 2026 Metricool blog 7486477 (brand "Otlo") has
  Instagram otlo.gujarat connected: it is the PRIMARY publisher because it sets the designed cover (see the cover rule in 8-PUBLISH).
- Catch-up runs fire at 10:25 and 19:55 IST. If the slot's ready file has no permalink, they publish it late
  (continuing an existing container, never a second one) and record "posted late". If they still can't, they email
  Saumya "OTLO ACTION NEEDED" with the failed step. A PUBLISH run that is blocked must log the exact step and push,
  so the catch-up can finish it.

### 9. Record (PUBLISH runs; PREP runs record Ready)
- Calendar: Status → `Posted` (or `Skipped`), and append the permalink (or the reason) to column G.
- Append to `otlo/logs/<YYYY-MM-DD>.md`: slot, row, POSTED/SKIPPED, permalink, sources, QA numbers, anything odd.
- Empty `otlo/toolkit/queue.txt`; commit and push (`git pull --rebase` first).
- Finish with one line: what was posted (with link) or why not.

## Reference patterns (studied 21 Nov 2026)
- **Dukaan Didi** (143K): caption opens with a paradox question ("Bestseller pe zero profit?"), then a named
  person + the money detail, then the named concept, then "Follow @…". Brand hashtag first.
- **Balakheji** (172K): opens with a felt question the viewer has lived ("Kabhi yeh kehte-kehte…?"), then the
  small family moment in two lines, then one gentle truth.
- **Manka Daily** (85.5K): opens with a challenge or exact promise ("Your whole Lakshmi Puja, in 12 steps. Save
  it for Sunday evening."), gives exact dates/times and named sources in the caption, ends with
  "comment your question" or "send this to…". Its save-worthy step-by-step posts get the most comments.

## Feedback loop (every PREP run)
Before writing, read the last 3 published posts' insights (`vidiq_instagram_owner_insights` with their media ids:
free): skip rate, average watched %, watch time, shares, saves, comments. Append one line per post to
`otlo/insights.md` (date, title, format, hook type, length, skip %, watched %, shares/saves/comments) and one
lesson. Apply it: repeat hook types and formats that beat the running average; drop ones that trail it.


## Skills to use at each step (Saumya, 1 Dec 2026)
Load the skill (Skill tool, or read its SKILL.md) at the step it serves. They sharpen the work; this RUNBOOK and
otlo/toolkit/BRAND.md still win on any conflict (brand, caption v4, hard rules).
| Step | Skill | Use it for |
|---|---|---|
| Topic choice | `anthropic-skills:trend-spotter`, `anthropic-skills:going-viral`, `anthropic-skills:virality` | Is it timely, which emotion drives it, sit-out or go |
| Research / outliers | `anthropic-skills:content-research`, `anthropic-skills:reel-analyzer`, `anthropic-skills:competitor-teardown` | What already works on Gujarati/Indian pages; patterns, never copying |
| Hook | `anthropic-skills:viral-hook-writer`, then `anthropic-skills:ab-hook-tester` | 5 hooks → pick 2 → choose the one with the number/name/conflict in frame one |
| Script | `anthropic-skills:reel-scripter` | 25–35 s beat structure; Gujarati VO stays ours |
| On-screen text | `anthropic-skills:on-screen-text-writer` | Short, silent-viewer-proof overlays |
| Motion / build | `remotion-best-practices` (+ `remotion-elements`, `remotion-captions`, `remotion-maps`, `remotion-multimedia`) in `.claude/skills/` | Only when a scene is built in the Remotion template (otlo/toolkit/remotion); the GSAP brand engine stays the default |
| Cover | `anthropic-skills:cover-thumbnail-brief` | Cover text and visual before writing cover.html |
| Caption, CTA, keywords | `anthropic-skills:caption-and-hashtags`, `anthropic-skills:cta-writer`, `anthropic-skills:hashtag-keyword-research` | Inputs only; output must follow caption v4 and exactly 5 hashtags |
| After posting | `anthropic-skills:analytics-readout`, `anthropic-skills:comment-mining`, `anthropic-skills:content-audit` (weekly) | Turn numbers and comments into the next changes in insights.md |
| Series / calendar | `anthropic-skills:series-planner`, `anthropic-skills:content-calendar` | Weekly plan |
| Collabs | `anthropic-skills:collab-outreach`, `anthropic-skills:influencer-partnerships` | Drafts only; never send DMs without Saumya |
Remotion licence: free for individuals and companies of up to 3 people; check `remotion-license` before any company use.
