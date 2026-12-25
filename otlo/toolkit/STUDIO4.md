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
  with credit, partner/organiser clips, Pexels with the free key); (2) photoreal illustrations made in Canva (free),
  with consistent faces (make a character reference first, then pass it as imageReferences for every scene),
  labelled on screen "ચિત્રાંકન · ILLUSTRATION". Saumya does not shoot footage.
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

## 4. Tools (free, tested 25 Dec 2026)
| Need | Tool |
|---|---|
| Parallax / dolly / push / crane / rack focus on a still or photo | `python3 otlo/toolkit/img/depth_cam.py IN OUT.mp4 --move push|pull|dolly-left|dolly-right|crane-up|crane-down --dur 4 --focus x,y [--rack near|far]` (Depth Anything V2 Small + LaMa, CPU, ~40 s per 4 s shot) |
| Word timing, subtitle sync, split check | `python3 otlo/toolkit/vo/wordtime.py <dir>` (faster-whisper small, CPU) |
| 3D places, objects, maps, title elements (never people) | `<dir>/blender.py` + lab job `<dir> blender` (Blender 4.5 LTS in GitHub Actions; Cycles CPU ≈14 s/frame at 540x960: render short shots small, upscale with img/upscale.py; frames land in `<dir>/blender_out/`) |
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
