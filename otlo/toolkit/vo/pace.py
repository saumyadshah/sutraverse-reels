#!/usr/bin/env python3
"""OTLO pace (Studio 3.0, 24 Dec 2026; Saumya: "the voiceover is too slow, make it normal neutral").
Speeds every line of a voice take up to a normal, neutral reading pace WITHOUT changing the pitch (ffmpeg atempo),
after tighten.py. Target: 10.8 Gujarati letters (spaces and punctuation not counted) per second, about 13.5 by the hfbuild count with spaces. Slows a take down to 0.92x at most (0.85-0.9x per line in per-line mode). Target 9.9 since 24 Dec v3 (10.8 read as too fast).
Usage: python3 otlo/toolkit/vo/pace.py <work_dir> [target=script pace_target or 9.9] [max_factor=1.25]
Keeps the untouched clips in vo/pre_pace/ (runs again from those, so it is safe to repeat)."""
import sys, json, re, shutil, subprocess, pathlib
wd = pathlib.Path(sys.argv[1]); import json as _j
_sj = wd / 'script.json'
target = float(sys.argv[2]) if len(sys.argv) > 2 else float((_j.load(open(_sj)).get('pace_target', 9.9)) if _sj.exists() else 9.9)
cap = float(sys.argv[3]) if len(sys.argv) > 3 else 1.25
S = json.load(open(wd / 'script.json')); vo = wd / 'vo'; keep = vo / 'pre_pace'; keep.mkdir(exist_ok=True)
dur = lambda p: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)],
                                    capture_output=True, text=True).stdout)
chars = {l['id']: len(re.sub(r'[\s,.!?\'"…:;-]', '', l['gu'])) for l in S['lines']}
tot_c = sum(chars.values()); tot_d = 0
for l in S['lines']:
    src = keep / f"{l['id']}.wav"
    if not src.exists(): shutil.copy(vo / f"{l['id']}.wav", src)
    tot_d += dur(src)
# one factor for the whole take keeps the voice consistent (a per-line factor makes some lines sound rushed)
f = max(0.92, min(cap, target / (tot_c / tot_d)))
# per-line mode (script "pace_per_line": true) for takes stitched from several TTS models, whose lines arrive at uneven speeds:
# each line moves halfway from the global factor toward its own, bounded, so no line sounds rushed or dragged
per = S.get('pace_per_line', False)
for l in S['lines']:
    src = keep / f"{l['id']}.wav"; out = vo / f"{l['id']}.wav"; fl = f
    if per: fl = max(0.9, min(cap, (f + max(0.85, min(cap, target / (chars[l['id']] / dur(src))))) / 2))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-af', f'atempo={fl:.4f}', str(out)], check=True)
    if per: print(f"  {l['id']}: {chars[l['id']] / dur(src):.1f} -> {chars[l['id']] / dur(src) * fl:.1f} (x{fl:.3f})")
print(f'pace: {tot_c / tot_d:.1f} -> {tot_c / tot_d * f:.1f} chars/s (atempo {f:.3f}, target {target})')
