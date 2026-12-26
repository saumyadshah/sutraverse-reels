# OTLO Studio 4.0 skill library (installed 25 Dec 2026, approved by Saumya)

Read only the skill the current step needs. Sources and commits are in PROVENANCE.txt; licences in LICENSES/ (all MIT).
These are knowledge skills: none of them ships a runtime that OTLO runs; OTLO renders with HyperFrames + ffmpeg-skill (and bpy for 3D shots).

| Step | Read |
|---|---|
| Audience, comments, tone | read-the-room |
| Trend and topic judgement | trend-radar, seasonal-and-moment-marketing, platform-fluency |
| Why a Reel worked or flopped | content-autopsy, analytics-and-reporting |
| Growth and format choices on Instagram | instagram-growth |
| Hooks | hook-anatomy (with the account skills virality and ab-hook-tester) |
| Script and storyboard | short-form-video-script, scripting-and-storyboarding |
| Direction, framing, camera | motion-art-direction, shot-composition, editor-camera-directing, ref-cinematic-camera |
| Motion and timing | animation-principles, beat-sync-editing, ref-motion-graphics |
| Colour and grade | color-motion, editor-looks |
| Transitions, SFX, captions | editor-transitions, editor-sfx-sparse, editor-captions |
| Backgrounds and texture | motion-background |
| 3D places, objects, maps (never people) | blender-animation, video-composition |

Rules that override anything in these skills: OTLO brand (STUDIO.md §10), Saumya's preferences (mild music, slow readable text,
no scene change before a voice line ends, neutral voice pace), free tools only, no AI video, no cartoon or code-drawn people.

## Coordinated pipeline (26 Dec 2026, Saumya's Studio 4.0 brief): one owner per step, no duplicate work
| Step | Primary | Support (read only if needed) |
|---|---|---|
| Strategy, pillars, series | otlo/STRATEGY4.md | content-pillar-builder, series-planner |
| Topic discovery | TREND run + IDEABANK.md | trend-radar, vidIQ outliers/keywords, content-research, comment-mining |
| Topic scoring | STRATEGY4 §4 scorecard | going-viral (share trigger) |
| Brief | templates/production_brief.md | campaign-brief (structure only) |
| Hooks | virality + viral-hook-writer | hook-anatomy, ab-hook-tester |
| Script and storyboard | short-form-video-script, scripting-and-storyboarding | skills-ref/video-director (types/explainer.md, social-short.md) |
| Direction and camera | STUDIO4 §3, §3d | motion-art-direction, shot-composition, ref-cinematic-camera, skills-ref/video-shotcraft (shot recipe cards, reference only) |
| 3D | toolkit/blender/lookdev.py | blender-animation, video-composition |
| Motion, type, transitions | HyperFrames shell + hfbuild.py | animation-principles, editor-transitions, ref-motion-graphics |
| Sound | vo pipeline, editor-sfx-sparse | beat-sync-editing |
| Caption, SEO | RUNBOOK §7-v5 + bin/caption_lint.py | caption-and-hashtags, hashtag-keyword-research |
| Cover | STUDIO4 §5b + bin/cover_check.py | cover-thumbnail-brief |
| QA | STUDIO4 §5 + qa_report.md | skills-ref/video-director/references/polish-rounds.md, skills-ref/motion-video-director (run fetch.sh first; preview-loop and approval-before-render habits) |
| Analytics | insights.md, vidIQ analytics | content-autopsy, analytics-and-reporting, analytics-readout |
Not used by OTLO renders: the Remotion skills (kept for maps/reference), video-shotcraft's Remotion code, video-director's scripts.
