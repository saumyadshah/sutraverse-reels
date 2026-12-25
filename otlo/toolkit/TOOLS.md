# Otlo creative toolkit: what's in it and when to use it (audited and tested 28 Nov 2026)

Every tool below was cloned, its licence checked and tested in this environment before it went in.

| Tool | Licence | Installed / discoverable | Tested here (28 Nov) | Used in Otlo for |
|---|---|---|---|---|
| **GSAP 3.15** + official **gsap-skills** | GSAP free incl. plugins; skills MIT | Vendored in `runtime/vendor/`; docs in `skills-ref/gsap/` | ✅ Kinetic type, count-ups, stamps, timelines render frame-exact (Laalo, Rani ki Vav, Manthan) | All Reels: `runtime/otlo-fx.js` |
| **Three.js r186** + **threejs-skills** | MIT | Vendored; docs in `skills-ref/threejs/` | ✅ WebGL via SwiftShader in headless Chromium: 3D poster card, card flip, bokeh, confetti | `runtime/otlo-3d.js` (`poster`, `flip`, `bokeh`, `confetti`) |
| **Remotion 4.0.547** + remotion skills | Free for individuals and companies of up to 3 people (Otlo qualifies; larger needs a company licence) | `toolkit/remotion/` project; `setup_extras.sh remotion` | ✅ 1080×1920 H.264 render with the session Chromium; `Feature` template (clips + lower thirds) rendered | Structured edits of real footage: Otlo Spotlight business features, event highlights from organisers' clips |
| **Manim (ManimGL 1.7.2)** | MIT | `setup_extras.sh manim` (needs libpango1.0-dev, audioop-lts, xvfb) | ✅ after 3 fixes: rendered an animated bar chart to MP4 | Data explainers (box office, timelines, maps of numbers) rendered with `--transparent` and placed as a clip; use when the maths *is* the story |
| **AniDoodle** | Apache 2.0 | Vendored in `toolkit/anidoodle/` | ✅ rendered sample stills (koi: hand-drawn flat illustration) | Hand-drawn hero illustrations for folk stories, food origins, explainers where no photo exists |
| **Huashu Art Motion** | MIT | Reference in `skills-ref/huashu-art-motion/` | n/a (a style/grammar guide, no engine) | Visual rhythm and art-style recipes for explainer Reels |
| **Lemo Opuscar 2.0** (99 film styles) | Code MIT; style docs CC BY-NC 4.0 + permission to use them for our own (incl. commercial) films; **not redistributable**, so it is **not committed** to this public repo | `setup_extras.sh lemo` clones to `/tmp/lemo-opuscar` at run time | ✅ rendered the *Dark Documentary* demo at 1080×1920 (software WebGL, ~4 s/frame); same `window.render(t)` page contract as Otlo's engine | Visual grammar for documentary Reels: `dark-documentary`, `archive-lighttable`, `map-explainer`, `newsreel`, `news-package`, `caption-news`, `comic-history`. Read the STYLE.md, author the 9:16 page in Otlo's engine. Films we make are ours, no credit needed |
| **Claude Video Effects** | MIT | Vendored in `toolkit/video-effects/` | Scripts need real footage (face tracking); not run on Otlo's animated Reels | Partner footage features: comment-box, receipt, punch-in, grade |
| **Brag** (`/brag-slim`) | MIT | Docs read; it is a workflow skill that renders with whatever is installed | n/a as an engine; its website-to-promo workflow fits Remotion/our engine | 15–20 s promo films for a partner business made from its website (only for confirmed partnerships) |

## Added 5 Dec 2026 (verified working in the cloud workspace)
- `runtime/vendor/lottie_light.min.js` (lottie-web 5.13.0): play Lottie JSON animations (icons, arrows, confetti) in
  reel.html; drive by frame with `anim.goToAndStop(frame, true)` inside the frame clock. Fetch .json assets via the
  GitHub Actions asset step (LottieFiles free animations, Lottie Simple License; credit in the caption).
- `rembg` 2.0.89 (`pip install --break-system-packages "rembg[cpu]"`, model `u2netp` downloads from GitHub): cut people
  or posters out of photos for 2.5D parallax layers. `from rembg import remove, new_session; remove(img, session=new_session('u2netp'))`.
- GSAP 3.15 plugins already vendored: SplitText (kinetic type), DrawSVGPlugin (maps/lines), MotionPathPlugin, CustomEase.
- build.py QA: deep check (cut-off / off-screen / overlapping text and logos, sampled twice per scene),
  `text_inventory.txt` (all on-screen text for proofreading), `cover_check.json` (cover inside the 3:4 grid crop),
  `previews.jpg` (full screen with UI shaded, feed 4:5, grid 3:4 at real size).

## Image sources (img/get_images.py, runs in GitHub Actions)
Order of preference, written into `script.json` `"images"`:
1. **Official artwork** for films and events: `wiki_poster` (reads the film's Wikipedia infobox poster), `og` (the share image of an official, District or BookMyShow page), `url` (a direct official image URL). Credit goes in the caption.
2. **Licensed photos**: `commons` (CC0 / PD / CC BY / CC BY-SA only; credits written to `img/credits.json`).
3. **Generated**: `ai` (Gemini first; if its quota fails, the free Pollinations/Flux API) for illustrations and mood scenes. **Never** a fake poster, a real person, a logo or text.
4. **Drawn**: AniDoodle stills or inline SVG.

Repeat an id with a second source to make a fallback, e.g. `wiki_poster` then `og`.

## Documentary look (28 Nov, second brief)
`runtime/doc.css` + `<body class="doc">`: full-bleed real photographs (`.docbg img.kb`, Ken Burns), dark cinematic
shade, film grain, vignette, gold type. Every AI image is labelled on screen ("Illustrative reconstruction (AI)").
Examples: `otlo/work/2026-11-28-1230-rani-ki-vav-note/`, `otlo/work/2026-11-28-1930-manthan-farmers/`.

## 11 Dec 2026 audit of 10 requested repositories (Saumya's OTLO Studio upgrade brief)
| Repo | What it really is | Status before | Decision | Role in OTLO |
|---|---|---|---|---|
| heygen-com/hyperframes (v0.10.33, Apache-2.0) | HTML+CSS+GSAP → deterministic MP4 framework + CLI + 9 agent skills | not installed | **Adopted** (`npx hyperframes@0.10.33`, skills vendored in `vendor-skills/hyperframes/`) | v6 composition + render + `check` layout gate; `measure`/`reverse` for studying reference Reels; catalog blocks for charts/maps |
| bangtutorial/bang-motion (MIT) | Motion-design skill: anti-PPT laws, camera rig, 6 explainer styles, starters (single index.html, GSAP) | not installed | **Adopted** as the creative-direction method (`vendor-skills/bang-motion/`; docs are in Indonesian, laws translated into STUDIO v6.2) | concept, world, camera, accretion, legibility rules |
| kajisho5/ffmpeg-skill (MIT; the brief's `kajishho5` is a typo) | 41 typed ffmpeg tools + MCP + platform checks | not installed | **Adopted** (`vendor-skills/ffmpeg-skill/`; `npx ffmpeg-skill doctor` ok: 94 capabilities) | loudness (-14 LUFS), `check --platform reels`, contact sheets; later: captions mux, report |
| remotion-dev/skills (Remotion 4.0.549 skills) | Remotion best-practice skills | **already available** (remotion-* skills in sessions; `toolkit/remotion/` template, tested 28 Nov) | kept, not reinstalled | footage edits; three.js character pieces |
| OpenMontageInc/OpenMontage (AGPL-3.0) | Full agent production studio (pipelines, 100+ skills) | **already used** as the SutraVerse overlay (`toolkit/` at repo root, from calesthio/OpenMontage) | not added to OTLO (duplicates OTLO's own pipeline; 165 MB) | stays the SutraVerse engine |
| mromidev/claude-animated-shorts (MIT) | three.js + Remotion 2D-characters-in-3D-world shorts (55–70 s), measured style bible | not installed | **Reference only** (`vendor-skills/refs/animated-shorts-*`); runtime not installed: needs ~1.3 GB public assets and GPU-class rendering, too slow on 2 CPUs for daily Reels | character-led history/folk stories, planned one-offs |
| nateherkai/herk-edit-kit (MIT) | HyperFrames kit for editing your own talking-head footage | not installed | **Rejected as a tool** (OTLO is faceless; 790 MB); `MOTION_PHILOSOPHY.md` kept in refs | motion principles reference |
| Vincentwei1021/video-shotcraft (Apache-2.0) | Remotion product-promo studio from website screenshots, 150 shot recipes | not installed | **Rejected for now**: built for product/SaaS promos; its Remotion runtime (≈760 MB) duplicates HyperFrames | gallery is a shot-idea reference only |
| Vincentwei1021/video-talkcraft | Narration-locked Remotion talking-video studio (108 recipe cards) | not installed | **Rejected: PolyForm Noncommercial licence** (commercial use needs the author's permission; OTLO is commercial) | — (ask the author if ever needed) |
| Vincentwei1021/anything2explainer | 2–8 min 16:9 English/Chinese explainers, 1–3 h agent runs | not installed | **Rejected: PolyForm Noncommercial licence + wrong format** (long landscape, no Gujarati) | — |

## 17 Dec 2026: OTLO STUDIO v8 (free tools added; details in STUDIO.md v8)
- Three.js r186 (MIT, already vendored) now drives 3D shots through `runtime/otlo-3d8.js` (card3d, diorama, map3d, stack3d, petals).
- Openverse CC0 sound effects (`toolkit/sfx/fetch_sfx.py`, lab job), Real-ESRGAN x4plus via spandrel (`toolkit/img/upscale.py`, BSD-3),
  Wikimedia Commons video + Pexels video (free key) in `get_images.py`, Openverse CC0/CC BY music beds (`music/fetch_music.py`).
- Lyria RealTime (make_music.py) stopped working on 15 Dec 2026; Lyria 3 is paid only ($0.04 a clip): not used.
- Voice test: Gemini 3.1 Flash TTS inline tags vs Indic Parler-TTS (Apache-2.0, Gujarati voices Yash/Neha). IndicF5 (MIT) can clone a
  voice but needs a consenting speaker's clip: not used. Sarvam Bulbul is paid after a small signup credit: not used (free-only rule).

## 25 Dec 2026: OTLO STUDIO 4.0 audit (Saumya's production reset; details in STUDIO4.md and the proposal doc)
| Item | Licence | Tested here | Decision |
|---|---|---|---|
| skills-4/ (25 knowledge skills from scrollmark/social-skills, pavelhov/social-media-skills, iart-ai/motion-design-skills, aminghaseminia/blender-animation-skill; 2 reference skills from Liamrjohnston/remotion-motion-graphics-skill) | MIT | read; index in skills-4/INDEX.md | **Adopted** (knowledge only; no runtimes) |
| Depth Anything V2 Small (HF transformers) + LaMa ONNX (Carve/LaMa-ONNX) → `img/depth_cam.py` | Apache-2.0 | ✅ 4 s 1080x1920 dolly/push with rack focus in ~40 s on CPU, no ghosting | **Adopted** |
| faster-whisper small → `vo/wordtime.py` | MIT | ✅ Gujarati word onsets in ~4 s per line; flags wrong voice splits | **Adopted** |
| Blender 4.5 LTS (lab job `blender`) / bpy 5.3 | GPL (tool only, output ours) | ✅ bpy runs; Cycles 1080x1920 ~52 s/frame here; GitHub Actions test 25 Dec: Blender 4.5.18, 48 frames 540x960 at 24 samples in 661 s (≈14 s/frame); render 3D shots at 540x960 and upscale with Real-ESRGAN | **Adopted for 3D places/objects/maps only, never people** |
| Spotlight-Revenue/social-content-planner, mattypark/Motion-graphics-skill | no licence | read | **Rejected** (cannot be used) |
| SunCl8/video-shotcraft-skill | Apache-2.0 | read | **Rejected** (product promos; same as 11 Dec decision) |
| AI video (vidIQ etc.) | paid credits | priced | **Not used** (Saumya: free only) |
| otlo-char.js, characters/*.py (jesal_toral, papercut), AniDoodle | ours / Apache | — | **Retired for OTLO** (below the standard) |
| Account skills content-factory, reel-builder, going-viral, viral-hook-writer, hook-mining, reel-scripter, reel-analyzer, content-research, content-repurposer, series-planner, story-sequencer, ugc-creator-brief, b-roll-shot-list, video-making | — | — | **Retired for OTLO** (overlap; Saumya may delete them in her Claude settings) |
