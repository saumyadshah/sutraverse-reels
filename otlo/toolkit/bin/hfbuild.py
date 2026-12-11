#!/usr/bin/env python3
"""OTLO STUDIO v6 build: voice-timed HyperFrames composition -> checked, mixed, loudness-normalised Reel.

Usage: python3 otlo/toolkit/bin/hfbuild.py <reel_dir> [--stills 1,4,9] [--no-render]

<reel_dir> holds script.json (lines with id/gu/en/tail, music.track), vo/s*.wav (one clip per line, tightened),
img/ and comp.html, the film itself, written in four marked parts:
  <!--STYLE--> css <!--/STYLE-->   <!--WORLD--> html inside the camera rig <!--/WORLD-->
  <!--HUD--> optional fixed overlay html <!--/HUD-->   <!--BUILD--> js using tl, L (line times), look/cut/enter/... <!--/BUILD-->
L.s1.s / L.s1.e are the real voice start/end of line s1, so motion is designed on the voice clock (no remap).
Steps: timings.js + subtitles -> hf/index.html -> `hyperframes check` (errors stop the build) -> `hyperframes render`
-> mix voice + ducked music -> mux -> ffmpeg-skill loudness (-14 LUFS, -1.5 dBTP) -> ffmpeg-skill check --platform reels
-> stills. Outputs reel.mp4, qa_v6.json, stills/f_<t>s.png in <reel_dir>.
"""
import json, re, shutil, subprocess, sys, wave, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]          # otlo/toolkit
FF = ROOT / 'vendor-skills/ffmpeg-skill/scripts'
d = pathlib.Path(sys.argv[1]).resolve()
args = sys.argv[2:]
S = json.load(open(d / 'script.json'))
run = lambda c, **k: subprocess.run(c, check=True, **k)

def dur(p):
    with wave.open(str(p)) as w: return w.getnframes() / w.getframerate()

# 1. timings on the voice clock
t = 0.0; lines = []
for ln in S['lines']:
    p = d / 'vo' / f"{ln['id']}.wav"
    n = dur(p); lines.append({'id': ln['id'], 's': round(t, 3), 'e': round(t + n, 3), 'gu': ln['gu'], 'en': ln['en']}); t += n
VO_END = t; TAIL = S['lines'][-1].get('tail', 2.4); DUR = round(VO_END + TAIL, 2)
END_AT = round(VO_END + .2, 2)

def chunks(gu, n):
    if n <= 1: return [gu]
    parts = [p for p in re.split(r'(?<=[.,?!:])\s+', gu) if p]
    while len(parts) > n: i = min(range(len(parts) - 1), key=lambda k: len(parts[k]) + len(parts[k + 1])); parts[i:i + 2] = [parts[i] + ' ' + parts[i + 1]]
    while len(parts) < n:
        i = max(range(len(parts)), key=lambda k: len(parts[k])); w = parts[i].split(); h = len(w) // 2
        if h == 0: break
        parts[i:i + 1] = [' '.join(w[:h]), ' '.join(w[h:])]
    return parts
subs = []
for l in lines:
    en = l['en'] if isinstance(l['en'], list) else [l['en']]
    gs = chunks(l['gu'], len(en)); en = en[:len(gs)] + [''] * (len(gs) - len(en))
    tot = sum(len(g) for g in gs); a = l['s']
    for g, e in zip(gs, en):
        b = a + (l['e'] - l['s']) * len(g) / tot; subs.append({'s': round(a, 3), 'e': round(b, 3), 'g': g, 'e2': e}); a = b
hf = d / 'hf'; hf.mkdir(exist_ok=True)
import html as _h
subs_html = ''.join(f'<div class="sub clip" id="sub{i}" data-start="{x["s"]}" data-duration="{round(x["e"] - x["s"], 3)}" data-track-index="{20 + i % 2}">'
                    f'<div class="g">{_h.escape(x["g"])}</div><div class="e">{_h.escape(x["e2"])}</div></div>' for i, x in enumerate(subs))
(hf / 'timings.js').write_text('window.LINES=' + json.dumps(lines, ensure_ascii=False) + ';\nwindow.SUBS=' +
    json.dumps([{'s': x['s'], 'e': x['e'], 'g': x['g'], 'e': x['e2']} for x in subs], ensure_ascii=False) +
    f';\nwindow.DUR={DUR};window.END_AT={END_AT};\n', encoding='utf-8')

# 2. compose index.html from the shell + comp.html
comp = (d / 'comp.html').read_text(encoding='utf-8')
part = lambda k: (re.search(rf'<!--{k}-->(.*?)<!--/{k}-->', comp, re.S) or [None, ''])[1]
shell = (ROOT / 'hf-template/shell.html').read_text(encoding='utf-8')
html = shell.replace('{{DUR}}', str(DUR)).replace('{{STYLE}}', part('STYLE')).replace('{{WORLD}}', part('WORLD')) \
            .replace('{{HUD}}', part('HUD')).replace('{{SUBS}}', subs_html).replace('{{BUILD}}', part('BUILD'))
(hf / 'index.html').write_text(html, encoding='utf-8')
for sub in ('vendor', 'fonts'): (hf / sub).mkdir(exist_ok=True)
for f in ('gsap.min.js', 'DrawSVGPlugin.min.js', 'MotionPathPlugin.min.js'): shutil.copy(ROOT / 'runtime/vendor' / f, hf / 'vendor' / f)
fsrc = {'anek.woff2': ROOT / 'node_modules/@fontsource-variable/anek-gujarati/files/anek-gujarati-gujarati-wdth-normal.woff2',
        'baloo800.woff2': ROOT / 'runtime/fonts/baloo-bhai-2-gujarati-800-normal.woff2',
        'fira600.ttf': ROOT / 'fonts/FiraSans-SemiBold.ttf',
        'fraunces.woff2': ROOT / 'node_modules/@fontsource-variable/fraunces/files/fraunces-latin-full-normal.woff2'}
for k, v in fsrc.items():
    if v and v.exists(): shutil.copy(v, hf / 'fonts' / k)
if (d / 'img').exists():
    if (hf / 'img').exists(): shutil.rmtree(hf / 'img')
    shutil.copytree(d / 'img', hf / 'img')
if not (hf / 'hyperframes.json').exists():
    (hf / 'hyperframes.json').write_text(json.dumps({'name': d.name, 'entry': 'index.html'}))
    (hf / 'package.json').write_text(json.dumps({'name': 'otlo-' + re.sub(r'[^a-z0-9-]', '-', d.name.lower()), 'private': True}))

# 3. HyperFrames check (layout/overflow/runtime). Errors stop the build.
chk = subprocess.run(['npx', '-y', 'hyperframes@0.10.33', 'check'], cwd=hf, capture_output=True, text=True)
rep = sorted((hf / '.hyperframes/artifacts/checks').glob('*.json'), key=lambda p: p.stat().st_mtime)
R = json.load(open(rep[-1])) if rep else {}
errs = [f for sec in ('lint', 'runtime', 'layout') for f in R.get(sec, {}).get('findings', []) if f.get('severity') == 'error']
warns = [f for sec in ('lint', 'runtime', 'layout') for f in R.get(sec, {}).get('findings', []) if f.get('severity') == 'warning']
for f in errs: print('CHECK ERROR', f.get('time'), f.get('selector'), f.get('message'), '|', f.get('text', '')[:40])
for f in warns: print('check warn ', f.get('code'), f.get('selector'), str(f.get('message'))[:110])
if errs and '--force' not in args: sys.exit('hyperframes check failed: fix the errors above (or --force for a draft)')
if '--no-render' in args: sys.exit(0)

# 4. render picture
if not ('--reuse-video' in args and (d / 'video.mp4').exists()):
    run(['npx', '-y', 'hyperframes@0.10.33', 'render', '-o', str(d / 'video.mp4')], cwd=hf)

# 5. audio: voice in order + music ducked under it, faded out
ff = ['ffmpeg', '-v', 'error', '-y']
vo_list = d / 'vo_list.txt'; vo_list.write_text(''.join(f"file '{(d / 'vo' / (l['id'] + '.wav')).as_posix()}'\n" for l in lines))
run(ff + ['-f', 'concat', '-safe', '0', '-i', str(vo_list), '-ar', '48000', '-ac', '2', str(d / 'vo_all.wav')])
mus = S.get('music', {}).get('track')
mp = ROOT.parent / 'work/_library/music' / f'{mus}.wav' if mus else None
if mp and mp.exists():
    run(ff + ['-i', str(d / 'vo_all.wav'), '-stream_loop', '-1', '-i', str(mp), '-filter_complex',
        f"[1:a]atrim=0:{DUR},volume=0.30,afade=t=in:d=0.8,afade=t=out:st={DUR - 2.2}:d=2.2,aresample=48000[m];"
        f"[0:a]apad=whole_dur={DUR},asplit=2[vo1][vo2];[m][vo1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];"
        f"[vo2][md]amix=inputs=2:normalize=0:duration=first[a]", '-map', '[a]', '-t', str(DUR), str(d / 'mix.wav')])
else:
    run(ff + ['-i', str(d / 'vo_all.wav'), '-af', f'apad=whole_dur={DUR}', '-t', str(DUR), str(d / 'mix.wav')])
run(ff + ['-i', str(d / 'video.mp4'), '-i', str(d / 'mix.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
          '-ar', '48000', '-movflags', '+faststart', '-t', str(DUR), str(d / 'reel_raw.mp4')])

# 6. ffmpeg-skill: loudness to Reels target, platform compliance, contact sheet
run(['python3', str(FF / 'loudness.py'), str(d / 'reel_raw.mp4'), '-I', '-14', '--tp', '-1.5', '-o', str(d / 'reel.mp4'), '--overwrite'])
c = subprocess.run(['python3', str(FF / 'check.py'), str(d / 'reel.mp4'), '--platform', 'reels'], capture_output=True, text=True)
print(c.stdout[-1400:])
stills = next((a.split('=', 1)[1] for a in args if a.startswith('--stills=')), None)
ats = [float(x) for x in stills.split(',')] if stills else [round(l['s'] + (l['e'] - l['s']) * .7, 2) for l in lines] + [round(DUR - .8, 2)]
(d / 'stills').mkdir(exist_ok=True)
look = ['python3', str(FF / 'look.py'), str(d / 'reel.mp4'), '-o', str(d / 'stills' / 'f.png'), '--width', '2160', '--safe', 'reels', '--overwrite']
for a in ats: look += ['--at', str(a)]
subprocess.run(look, capture_output=True, text=True)
qa = {'engine': 'hyperframes 0.10.33 + ffmpeg-skill', 'duration': DUR, 'lines': lines, 'check_errors': len(errs),
      'check_warnings': [w.get('code') for w in warns], 'platform_check': 'FAIL' not in c.stdout.split('checks,')[-1] if 'checks,' in c.stdout else None,
      'platform_report': c.stdout.strip().splitlines()[-1] if c.stdout.strip() else '',
      'chars_per_sec': [round(len(l['gu']) / max(.1, l['e'] - l['s']), 1) for l in lines]}
json.dump(qa, open(d / 'qa_v6.json', 'w'), ensure_ascii=False, indent=1)
for p in ('video.mp4', 'reel_raw.mp4', 'vo_all.wav', 'mix.wav', 'vo_list.txt'): (d / p).unlink(missing_ok=True)
print(json.dumps({k: qa[k] for k in ('duration', 'check_errors', 'check_warnings', 'platform_report', 'chars_per_sec')}, ensure_ascii=False))
