#!/usr/bin/env python3
"""OTLO reference study: break a reference video into its shots so its craft can be studied (not copied).
Usage: python3 otlo/toolkit/bin/study_ref.py <video.mp4> <out_dir>
Writes: shots.json (cut times, shot lengths), contact.jpg (one frame per shot, numbered, with timecode),
mid-shot frames shots/NN.jpg, audio.json (loudness over time, music/voice balance hint), and STUDY.md: a template
already filled with the measurable facts (pace, cuts per 10 s, hook timing, text density) for the written breakdown:
hook / scene construction / animation style / transitions / typography / colour / sound / story arc / what OTLO takes."""
import sys, os, json, subprocess, re
from PIL import Image, ImageDraw, ImageFont
vid, out = sys.argv[1], sys.argv[2]; os.makedirs(out + '/shots', exist_ok=True)
def sh(c): return subprocess.run(c, shell=True, capture_output=True, text=True)
dur = float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{vid}"').stdout.strip())
# scene cuts: ffmpeg scene score; threshold tuned for edited reels (motion graphics cut hard)
r = sh(f'ffmpeg -hide_banner -i "{vid}" -vf "select=\'gt(scene,0.28)\',showinfo" -an -f null - 2>&1')
cuts = [0.0] + [float(m) for m in re.findall(r'pts_time:([0-9.]+)', r.stdout + r.stderr)]
cuts = sorted(set(round(c, 2) for c in cuts if c < dur - 0.2))
merged = [cuts[0]]
for c in cuts[1:]:
    if c - merged[-1] >= 0.25: merged.append(c)          # ignore flicker cuts under 0.25 s
shots = [{'n': i + 1, 'start': s, 'end': (merged[i + 1] if i + 1 < len(merged) else dur)} for i, s in enumerate(merged)]
for s in shots: s['len'] = round(s['end'] - s['start'], 2)
font = None
for f in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
    if os.path.exists(f): font = ImageFont.truetype(f, 22)
thumbs = []
for s in shots:
    t = s['start'] + s['len'] / 2; p = f"{out}/shots/{s['n']:02d}.jpg"
    sh(f'ffmpeg -v error -ss {t:.2f} -i "{vid}" -frames:v 1 -vf scale=270:-2 -y "{p}"')
    if os.path.exists(p):
        im = Image.open(p).convert('RGB'); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 270, 30], fill=(0, 0, 0)); d.text((6, 4), f"{s['n']}  {s['start']:.1f}s  ({s['len']:.1f}s)", fill=(255, 210, 80), font=font)
        thumbs.append(im)
if thumbs:
    cols = 6; w, h = thumbs[0].size; rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new('RGB', (w * cols, h * rows), (20, 20, 20))
    for i, im in enumerate(thumbs): sheet.paste(im, ((i % cols) * w, (i // cols) * h))
    sheet.save(out + '/contact.jpg', quality=85)
# loudness every second (EBU R128 momentary) to see music swells, silences, voice beds
r = sh(f'ffmpeg -hide_banner -i "{vid}" -af ebur128=peak=true -f null - 2>&1')
mom = [(float(a), float(b)) for a, b in re.findall(r't:\s*([0-9.]+)\s+TARGET.*?M:\s*(-?[0-9.]+)', r.stdout + r.stderr)]
per_s = {}
for t, m in mom: per_s.setdefault(int(t), []).append(m)
loud = [{'t': k, 'lufs_m': round(sum(v) / len(v), 1)} for k, v in sorted(per_s.items())]
lens = [s['len'] for s in shots]
facts = {'duration': round(dur, 2), 'shots': len(shots), 'avg_shot': round(sum(lens) / len(lens), 2),
         'cuts_per_10s': round(len(shots) / dur * 10, 1), 'first_cut': shots[1]['start'] if len(shots) > 1 else None,
         'shortest': min(lens), 'longest': max(lens)}

# change rate: many pro reels never hard-cut; they move a camera through one world and add a label every second.
# Count seconds whose frame differs visibly from the previous second (mean abs diff on 64x114 greys).
import tempfile, glob
tmp = tempfile.mkdtemp(); sh(f'ffmpeg -v error -i "{vid}" -vf "fps=2,scale=64:114,format=gray" "{tmp}/%04d.png"')
fr = sorted(glob.glob(tmp + '/*.png')); diffs = []
for a, b in zip(fr, fr[1:]):
    A, B = Image.open(a).getdata(), Image.open(b).getdata(); diffs.append(sum(abs(x - y) for x, y in zip(A, B)) / len(A))
changes = sum(1 for d in diffs if d > 6.0)
facts['visual_changes_per_10s'] = round(changes / dur * 10, 1)
facts['mean_frame_change'] = round(sum(diffs) / max(len(diffs), 1), 2)
json.dump({'facts': facts, 'shots': shots}, open(out + '/shots.json', 'w'), indent=1)
json.dump(loud, open(out + '/audio.json', 'w'))
md = f"""# Reference study: {os.path.basename(vid)}
Measured: {facts['duration']} s · {facts['visual_changes_per_10s']} visible changes per 10 s (half-second steps) · {facts['shots']} shots · average shot {facts['avg_shot']} s · {facts['cuts_per_10s']} cuts per 10 s ·
first cut at {facts['first_cut']} s · shortest {facts['shortest']} s · longest {facts['longest']} s. Contact sheet: contact.jpg.

Write each section from the frames + a full watch (never from memory):
1. Hook (0-3 s): what is on screen at frame 0, what moves, when the claim lands, what question opens.
2. Scene construction: per shot, the layers (background / subject / type / graphics / texture) and the ONE idea.
3. Animation & motion: camera moves, easing feel, what is animated vs static, 2D/3D, characters.
4. Transitions: list each cut type (hard cut, match cut, wipe, zoom-through, mask reveal, whip) and where.
5. Typography: faces, sizes, how words appear (per word / per line / kinetic), emphasis colour.
6. Colour & look: palette, grade, grain, light.
7. Sound: music style and its drops, SFX on which actions, voice tone and pace (words/s), silence.
8. Story arc: setup → turn → payoff; where retention re-hooks happen; the ending / CTA.
9. Why it works (principles, not assets).
10. OTLO translation: which principle we adopt, how it looks in OTLO's identity, which runtime component builds it.
"""
open(out + '/STUDY.md', 'w').write(md)
print(json.dumps(facts))
