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
- Rhythm: **7 Reels a week, no carousels** (Saumya, 26 Dec 2026; replaces 5 Reels + 2 carousels), one post a day at 19:30 IST (from the week of 28 Dec 2026).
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
  Saumya that beat first. When 3D, realistic CG or a drawn illustration is used, it must meet the Visual Production
  Bible (3d): technique chosen for the beat, professional look-dev, one grade with the rest of the Reel.
- Reference build: `otlo/work/2027-01-09-1930-kite-explainer/` (comp.tpl.html builds the kite, cane, pictograms,
  stack and ring in code).

## 3d. Visual Production Bible: studio-grade 3D, illustration and explainer craft (Saumya, 26 Dec 2026)
Saumya's standing direction: every model, environment, character, sketch and explainer should reach the quality of a
professional animation and VFX studio, while staying authentic, clear and true to OTLO. **Technique follows the beat**:
choose what the scene needs, never every effect. The explainer (3c) stays the spine of a Reel; the techniques below
decide how well each layer is made.

### The look standard (what "studio grade" means here)
- Believable materials: physically based (PBR) albedo / roughness / normal, real-world scale, no uniform plastic surfaces;
  wear, dust, tarnish and edge variation where life would put them.
- Motivated light: one key direction per sequence that matches the real photos around it; global illumination, soft
  contact shadows and ambient occlusion so nothing floats; atmospheric perspective for depth.
- Cinematic camera: real focal lengths and f-stops, eased camera paths with a motive, motion blur on movement.
- One grade: AgX view transform, a sequence look (day / golden hour / dusk / lamp-lit interior / night), the same grain
  and vignette over CG, footage and graphics so they read as one film.
- Clarity first: realism never hides the explanation. Labels, arrows and numbers sit on top in OTLO type.

### Pipeline for every 3D or illustrated shot (nothing skipped)
1. **Reference board**: 4-8 real photos of the subject (Commons / Pixabay via scout), noting scale, materials, light.
2. **Blockout + animatic**: grey shapes, camera path and timing against the voice line (Workbench or 8-sample preview).
3. **Look-dev still**: one frame at full quality (materials, light, fog, lens, grade). The first 3D or CG-character beat of
   any Reel goes to Saumya as a still before animation is rendered.
4. **Light + atmosphere pass**, then **render** in parallel chunks (otlo-blender), then **composite** into the HyperFrames
   comp (CG with transparent film or a shadow catcher under the graphics), then **grade** with the rest of the Reel.

### Technique menu by scene type
| Scene | Techniques to reach for | Avoid / instead |
|---|---|---|
| Architecture: stepwell, haveli, temple, pol, fort | procedural modelling (lathe pillars, arrays, geometry-node repetition of jalis, steps, arches), photoscan PBR stone and plaster (Poly Haven, ambientCG), Nishita physical sky or HDRI, volumetric light shafts through openings, atmospheric perspective, 24-35 mm crane or dolly reveal, AO and GI for crevices | fake-clean walls; true displacement on CPU (use bump + bevelled geometry) |
| Objects, crafts, food (lota, matka, kite, thali) | lathe / curve modelling, PBR metals with tarnish and micro-scratches, subsurface scattering for food, wax, skin of fruit, 85-100 mm macro with f/2-4 depth of field, area-light softbox key + rim, slow turntable or push-in | caustics (slow on CPU), perfect symmetry with no wear |
| Landscapes, regions, 3D maps | terrain from real elevation (Copernicus DEM GLO-30, free with credit), geometry-node scattering of trees, rocks, crops (instancing), physical sky, haze volume with height falloff, aerial 18-24 mm drone path, map labels as 2D overlay | hand-sculpted fake terrain for real places |
| Water: sea, river, stepwell pool, rain | Ocean modifier or displaced plane, water shader (IOR 1.333, volume absorption for depth colour), realistic reflections, rain as instanced streaks with motion blur, wet-surface roughness drop, ripples as animated normal | full fluid simulation unless the beat is the splash (Mantaflow only short and low-res) |
| Fire, smoke, dust, weather | real CC0 fire / smoke footage screen-blended over CG (layer R), dust motes, volumetric fog, dynamic weather by grade + particles + sky change | long smoke simulations on CPU |
| Characters | prefer real photos for faces (layer C). CG people: MPFB2 human generator + Rigify rig, motion from CMU motion-capture BVH, expressions via MPFB shape keys, short cloth bakes for a dupatta or saree edge, hair as curves; stage them in wide or medium shots, silhouettes, hands at work, crowds by instancing | close-up CG faces (uncanny), stiff T-pose idles, plastic skin |
| Sketches, illustrations, explainers | art direction first: perspective grid, 3-plane depth (foreground / midground / background parallax), one light direction with cast shadow and rim on flat shapes, dimensional graphics (extruded or isometric diagrams, shadowed cards), precise type on a baseline grid (Anek Gujarati / Baloo Bhai 2 + Inter), 2D/3D integration (a Blender render under SVG labels), motion principles: anticipation, overshoot, follow-through, eased curves, no linear moves | flat clip-art, centre-everything layouts, random easing |

### Camera and lens language
| Intent | Lens | Aperture | Move |
|---|---|---|---|
| Establish a place | 18-28 mm | f/8 (deep) | crane down or slow dolly in, 3-5 s |
| Story medium | 35-50 mm | f/4 | lateral dolly or push with motive |
| Hero object / detail | 85-100 mm | f/2-2.8 | slow push-in or rack focus |
| Aerial / map flight | 18-24 mm | f/8 | eased path, horizon level |
Shutter 180° (motion_blur_shutter 0.5); handheld noise only for documentary feel; ease-in / ease-out on every key;
one camera language per Reel (written in the direction card).

### Light, render and budgets (GitHub Actions CPU, no GPU)
- Cycles CPU with adaptive sampling (noise 0.01-0.03), OpenImageDenoise with albedo + normal, light tree, glossy blur,
  caustics off, bounces 6 / 3 / 4 / 8. AgX view transform; Medium High Contrast look for day, Base Contrast for night.
- Worlds: Nishita physical sky (strength ~0.2-0.35, low sun 5-12° for golden hour) or a Poly Haven HDRI (CC0). A sun lamp on
  the same angle when a controllable key shadow is needed.
- Volumes: fog domain must start below the ground (a volume face on the ground plane blacks it out); volume_step_rate 2-4.
- Measured 26 Dec 2026 (lookdev proof, 1080x1920, 128 samples, fog volume + 250 motes): 13 min for ONE frame on one
  runner. So: hero stills may be full quality; animated shots render at 540x960 (upscale with Real-ESRGAN), 32-64
  samples, fog faked with the Mist pass in comp instead of a volume, 12 chunks. Target ≤ 25 s per frame per runner;
  time one test frame before queueing a shot. Drafts 270x480 at 16 samples (about 5 s on 2 cores).
- Deterministic animation only (no live particle sims across chunks): keyed or geometry-node motion, so chunks never
  flicker against each other.

### Compositing and grade
- Passes when needed: Mist (depth fog in comp), AO, Shadow Catcher (CG object over a real photo plate), Cryptomatte.
- Lens: fog-glow bloom on highlights, ≤0.5% chromatic dispersion, vignette, grain matched to the real footage.
- Match CG to photos: same black level, white balance and grain; check side by side on the contact sheet.

### Tools (all free; see section 4)
`otlo/toolkit/blender/lookdev.py` (render_setup, sky_nishita, world_hdri, pbr, ph_model, mat_metal, mat_procedural,
mat_water, lathe, rock, scatter, fog_volume, dust_motes, camera, move, handheld, area_light, grade, render_chunk);
proof scene `examples/lookdev_demo.py`. Blender 4.5 LTS: Cycles, Geometry Nodes, Rigify, Ocean, Mantaflow, compositor.
Poly Haven (CC0 HDRIs, 8k photoscan textures, hyperreal models; the API credit "Powered by Poly Haven" lives in
toolkit/blender/README.md, never in captions), ambientCG (CC0 PBR), MPFB2 (GPL-3, CC0 assets), CMU motion-capture database (free), Copernicus DEM
(free with credit), Depth Anything V2 + LaMa (depth_cam), Real-ESRGAN, HyperFrames + GSAP for 2D and type.

### Extra QA for CG and illustration (add to section 5)
No floating objects (contact shadow under everything); real scale; no uniform roughness or plastic metal; no clean CG
edges (bevel or wear); no fireflies, noise or chunk flicker; motion blur on fast moves; focus on the subject's eye or
leading edge; CG and photos share one grade; every CG reconstruction labelled ("Illustration" / "3D reconstruction").

## 4. Tools (free, tested 25 Dec 2026)
| Need | Tool |
|---|---|
| Parallax / dolly / push / crane / rack focus on a still or photo | `python3 otlo/toolkit/img/depth_cam.py IN OUT.mp4 --move push|pull|dolly-left|dolly-right|crane-up|crane-down --dur 4 --focus x,y [--rack near|far]` (Depth Anything V2 Small + LaMa, CPU, ~40 s per 4 s shot) |
| Word timing, subtitle sync, split check | `python3 otlo/toolkit/vo/wordtime.py <dir>` (faster-whisper small, CPU) |
| 3D places, objects, cut-aways, maps (never people) | Parallel: one line `<dir> <script.py> <out_dir> <chunks>` in `otlo/toolkit/blender_queue.txt` runs the "Otlo blender" workflow (each chunk renders its share from env CHUNK/NCHUNK/OUT; a collect job commits all frames). 336 frames at 540x960 in 12 chunks ≈ 10 min. A failed chunk can be re-rendered in the session (`CHUNK=n NCHUNK=12 OUT=... python3 script.py`, bpy installed). Single job: lab `<dir> blender`. Test stills: `TEST=30,240 PCT=50 SAMPLES=8 python3 script.py`. Booleans leave a flat face on the cut plane and empty material slots: delete cut faces, reset materials (see work/2026-12-umbadiyu-s4/umb3d.py) |
| Studio-grade 3D look-dev (PBR, sky/HDRI, fog, instancing, lens, grade) | `otlo/toolkit/blender/lookdev.py` (import in any Blender script; assets cached from Poly Haven API); proof `blender/examples/lookdev_demo.py` (preview: `-- preview`) |
| Real footage and photos | `<dir>/scout.json` + lab `<dir> scout`: kinds commons_category, commons_image, commons_video, openverse_image, pixabay_photo, pixabay_video (key set), pexels_* (no key) |
| Gujarat maps | `.st-map` with zoom/route/pin children (runtime/otlo-map.js, 2011 districts never labelled) |
| Composition, type, grade, transitions, render, loudness, platform check | HyperFrames 0.10.33 + GSAP + ffmpeg-skill via `bin/hfbuild.py` |
| Cut-outs, upscaling | rembg, Real-ESRGAN (`img/upscale.py`) |
| Photoreal illustrations | Canva generate-image (free) with character references |
| Craft knowledge | `toolkit/skills-4/INDEX.md` (which skill for which step) |

## 5b. The cover is a separate deliverable (Saumya, 26 Dec 2026: mandatory, permanent)
- The video's first frame is NOT the cover. The video opens on its own 1-2 s hook (an event, not a title card). The cover is
  designed separately for the profile grid and the Reels tab: `<dir>/cover.html` (copy `toolkit/templates/cover-2.0.html`)
  rendered to `<dir>/cover.jpg`, 1080x1920.
- Design: one clear subject (a real photo of the person, place, dish or film), a curiosity headline of 2-5 Gujarati words
  (big) with a short English line, the series chip, OTLO corner mark; one idea only; high contrast. Everything that must
  read sits inside y 300-1600 (grid 3:4 crop is y 240-1680; feed 4:5 crop is y 285-1635). Never a misleading promise.
- Check: `python3 otlo/toolkit/bin/cover_check.py <dir>` must print OK (size, not the first frame), then look at
  `cover_check.jpg`: readable at 150 px, nothing important cut by the crops. Use the cover-thumbnail-brief skill for
  three headline options; pick the clearest.
- Publishing sets the cover explicitly (RUNBOOK 8-PUBLISH, cover rule). Deliver cover.jpg with every READY package.

## 5. QA gate (all must pass on the rendered file; record in qa_report.md)
Story: frame 0 event; every scene a beat; shot list followed; no scene change before its line ends.
Image: people real or photoreal with natural proportions and expressions; same face across shots; consistent light and
grade; purposeful camera; illustrations labelled.
Type and language: Gujarati proofread word by word (text_inventory.txt); Anek Gujarati or Baloo Bhai 2 only;
subtitles match the voice; nothing cut, masked or overlapping (cutcheck.py prints nothing).
Sound: voice neutral 9.9 letters/s; music mild; -14 LUFS, true peak ≤ -1.5 dBTP.
Delivery: ffmpeg-skill reels check passes; cover_check.py OK and cover readable at 150 px (§5b); caption_lint.py OK (formula v5: no production notes, sources, [keywords] line, 5 hashtags).
CG and illustration: the extra checks in 3d.
Final look: a contact sheet every 0.5 s reviewed by eye. Anything amateurish, generic or artificial → fix and re-render.
A Reel is not done because it rendered.
