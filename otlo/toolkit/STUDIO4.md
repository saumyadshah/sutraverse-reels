# OTLO STUDIO 4.0 · the production standard (approved by Saumya, 25 Dec 2026)

This file is the single source of truth for making OTLO Reels and carousels. It overrides STUDIO.md v2–v8, Studio 3.0
and any older note where they disagree. Brand (STUDIO.md §10: jharokha mark, palette, Anek Gujarati + Inter, end card,
sonic logo) and the caption formula v4 (RUNBOOK §7) are unchanged.

Why: on 25 Dec 2026 Saumya stopped production because character designs and visual quality were below OTLO's standard
(code-drawn rigs, paper-cut figures, cartoon looks). Every Reel must now look professionally directed, shot and edited.

## 1. Decisions (Saumya, 25 Dec 2026)
- **Free tools only. No AI video generation, no paid credits.**
- **No cartoon, code-drawn, paper-cut or plastic-looking people.** Retired: otlo-char.js, characters/jesal_toral.py,
  characters/papercut.py, AniDoodle (for OTLO).
- People come from, in this order: (1) real footage and real photos (Wikimedia Commons, official film/event material
  with credit, partner/organiser clips, Pixabay video and photos via the PIXABAY_API_KEY secret; Pexels keys are paused); (2) photoreal Canva
  illustrations (free), consistent faces (character reference first, passed as imageReferences for every scene),
  labelled on screen "AI IMAGE · ILLUSTRATIVE". Realistic characters approved by Saumya (25 Dec 2026): at most one
  per Reel, where a person makes the story human; they never speak or lip-sync. Saumya does not shoot footage.
- Rhythm: **5 Reels + 2 carousels a week**, one post a day at 19:30 IST (from the week of 28 Dec 2026).
- Approval: only **news and trend** topics need Saumya's approval of a concept card before production.
  Everything else follows the weekly plan, the QA gate and show-me-first where she asks for it.

## 2. Workflow (nothing skipped)
1. Research and topic (trend-radar, seasonal-and-moment-marketing, EVENTS.md, research desk).
2. Concept card: `templates/concept_card.md` (hooks A/B, story beats, shot list, look, assets, sound). News/trend → wait
   for Saumya's approval.
3. Script + storyboard: one row per shot (framing, camera move and its motive, what we see, the line it covers).
4. Assets: real media first; Canva photoreal stills for reconstructions (export: create-design with the image as the only
   element, then export PNG 1080x1920 and download the URL).
5. Voice: Gemini TTS (free), tighten.py, pace.py (9.9 letters/s, neutral), then `vo/wordtime.py` (word timing +
   split check; fix any WARN before building).
6. Preview: contact sheet of every shot + a 4–5 s test of the hardest shot. Compare with the concept card.
7. Production: HyperFrames comp (hfbuild.py). Camera moves on photos/stills via `img/depth_cam.py` clips.
8. QA gate (§5), `templates/qa_report.md` filled in the work dir.
9. Delivery: reel.mp4, cover, caption, ready file; then analytics at 48 h and 7 days into insights.md.

## 3. Direction rules
- Frame 0 is a concrete event: a face, a hand, an action, a reveal. Never a title card or logo.
- Every shot carries a story beat. Plan framings like a film: establishing wide → medium → close-up → insert/detail.
- Camera moves need a motive: push in to a face for emotion, dolly to reveal, crane down to arrive, rack focus to shift
  attention. No random zooms, pans or shakes (Saumya, Dec 2026).
- Cut on a sentence end. **A scene never changes before its voice line finishes** (Saumya's standing preference);
  a cut inside a long line only at a full-stop pause (find it with wordtime.py).
- Light has a source and direction that match from shot to shot; one grade per sequence (day / dusk / night / interior
  lamp); see color-motion and editor-looks.
- On-screen text: few words, slow and readable (Saumya), Gujarati big + English small, never covering a face.
- Music very mild under the voice; SFX sparse and motivated (editor-sfx-sparse).

## 3b. The five visual layers (approved by Saumya, 25 Dec 2026; first full use: Umbadiyu)
Every voice line is one beat; each beat takes the layer that explains it best. A Reel normally uses four or five layers
and no layer carries more than half the running time. Never only photos, never only animation.
| Layer | Job | Made with |
|---|---|---|
| R · Real evidence | proves the place, food, people, event exist | Commons/Openverse/Pixabay photos and clips, depth_cam moves, graded |
| 3D · Reconstruction | shows a process or moment no camera caught (inside, underground, the past, steps) | Blender (`otlo-blender` workflow, parallel), 2.5D scenes |
| G · Explanation | places, numbers, steps, comparisons, names at a glance | st-map (otlo-map.js), counters, labelled cards, diagrams, timelines |
| C · Character | a human face for a real community or job | Canva photoreal still (labelled), depth push, real smoke/fire layers |
| T · Type, sound, finish | carries the story on mute, sets mood | kinetic Gujarati type, voice, mild music, motivated SFX, grade |
- **Direction card per Reel** (in the concept card): story shape, one visual metaphor, colour world, camera language,
  sound palette. Example: Umbadiyu = then-and-now mystery, "the flip", night fire.
- **Beat rule**, asked in order for every line: a genuine photo or clip that proves it? a hidden process to reveal?
  a number, place or step to explain? is a person needed? The answers pick the layers; a beat may stack two
  (real footage with a map on top, a 3D shot with real flames screen-blended over it).
- Inserts that land on a spoken word (an inset card, a map pin, an ingredient) are not scene changes; the scene
  itself still changes only at a line end.
- Real footage at 720 px (scout downloads) works as overlays (fire, smoke, light) and blurred backgrounds, not as a
  hero shot. Check every screen-blended overlay on the contact sheet: smoke clips can show as a blob.


## 3c. Default style: the motion-graphics explainer (Saumya, 26 Dec 2026)
Saumya rejected the kite Reel that leaned on a Canva character and Blender 3D ("the Canva image, its 3D looks bad") and
approved the rebuilt explainer as "Perfect". From now on the default Reel is a motion-graphics explainer:
- Every beat explains with a drawn graphic that lands on its spoken word: exploded diagrams with numbered labels,
  route maps (India: svg-maps/india, CC BY 4.0; Gujarat: st-map), step-by-step builds with a numbered badge row and a
  big step name, counters, pictogram rows, a worked calculation, gauges, rings and timelines.
- Real photos and footage stay, as soft plates (blur, veil, slow zoom) or one clear closing image; never depth-warped.
- No AI characters and no Blender by default. Use them only when a beat cannot be explained any other way, and show
  Saumya that beat first.
- Reference build: `otlo/work/2027-01-09-1930-kite-explainer/` (comp.tpl.html builds the kite, cane, pictograms,
  stack and ring in code).

## 4. Tools (free, tested 25 Dec 2026)
| Need | Tool |
|---|---|
| Parallax / dolly / push / crane / rack focus on a still or photo | `python3 otlo/toolkit/img/depth_cam.py IN OUT.mp4 --move push|pull|dolly-left|dolly-right|crane-up|crane-down --dur 4 --focus x,y [--rack near|far]` (Depth Anything V2 Small + LaMa, CPU, ~40 s per 4 s shot) |
| Word timing, subtitle sync, split check | `python3 otlo/toolkit/vo/wordtime.py <dir>` (faster-whisper small, CPU) |
| 3D places, objects, cut-aways, maps (never people) | Parallel: one line `<dir> <script.py> <out_dir> <chunks>` in `otlo/toolkit/blender_queue.txt` runs the "Otlo blender" workflow (each chunk renders its share from env CHUNK/NCHUNK/OUT; a collect job commits all frames). 336 frames at 540x960 in 12 chunks ≈ 10 min. A failed chunk can be re-rendered in the session (`CHUNK=n NCHUNK=12 OUT=... python3 script.py`, bpy installed). Single job: lab `<dir> blender`. Test stills: `TEST=30,240 PCT=50 SAMPLES=8 python3 script.py`. Booleans leave a flat face on the cut plane and empty material slots: delete cut faces, reset materials (see work/2026-12-umbadiyu-s4/umb3d.py) |
| Real footage and photos | `<dir>/scout.json` + lab `<dir> scout`: kinds commons_category, commons_image, commons_video, openverse_image, pixabay_photo, pixabay_video (key set), pexels_* (no key) |
| Gujarat maps | `.st-map` with zoom/route/pin children (runtime/otlo-map.js, 2011 districts never labelled) |
| Composition, type, grade, transitions, render, loudness, platform check | HyperFrames 0.10.33 + GSAP + ffmpeg-skill via `bin/hfbuild.py` |
| Cut-outs, upscaling | rembg, Real-ESRGAN (`img/upscale.py`) |
| Photoreal illustrations | Canva generate-image (free) with character references |
| Craft knowledge | `toolkit/skills-4/INDEX.md` (which skill for which step) |

## 5. QA gate (all must pass on the rendered file; record in qa_report.md)
Story: frame 0 event; every scene a beat; shot list followed; no scene change before its line ends.
Image: people real or photoreal with natural proportions and expressions; same face across shots; consistent light and
grade; purposeful camera; illustrations labelled.
Type and language: Gujarati proofread word by word (text_inventory.txt); Anek Gujarati or Baloo Bhai 2 only;
subtitles match the voice; nothing cut, masked or overlapping (cutcheck.py prints nothing).
Sound: voice neutral 9.9 letters/s; music mild; -14 LUFS, true peak ≤ -1.5 dBTP.
Delivery: ffmpeg-skill reels check passes; cover readable at 150 px; caption v4 with sources, [keywords] line, 5 hashtags.
Final look: a contact sheet every 0.5 s reviewed by eye. Anything amateurish, generic or artificial → fix and re-render.
A Reel is not done because it rendered.
