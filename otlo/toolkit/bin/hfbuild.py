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
    t += float(ln.get('pre', 0))   # comedy timing (15 Dec 2026): a held beat of silence before this line
    n = dur(p); lines.append({'id': ln['id'], 's': round(t, 3), 'e': round(t + n, 3), 'gu': ln['gu'], 'en': ln['en'], 'who': ln.get('who', '') or ln.get('speaker', '')}); t += n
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
        b = a + (l['e'] - l['s']) * len(g) / tot; subs.append({'s': round(a, 3), 'e': round(b, 3), 'g': g, 'e2': e, 'who': (S.get('cast') or {}).get(l['who'], {}).get('gender', '') if l['who'] else ''}); a = b
hf = d / 'hf'; hf.mkdir(exist_ok=True)
import html as _h
subs_html = ''.join(f'<div class="sub clip" id="sub{i}" data-who="{x.get("who", "")}" data-start="{x["s"]}" data-duration="{round(x["e"] - x["s"], 3)}" data-track-index="{20 + i % 2}">'
                    f'<div class="g">{_h.escape(x["g"])}</div><div class="e"><span>{_h.escape(x["e2"])}</span></div></div>' for i, x in enumerate(subs))
(hf / 'timings.js').write_text('window.LINES=' + json.dumps(lines, ensure_ascii=False) + ';\nwindow.SUBS=' +
    json.dumps([{'s': x['s'], 'e': x['e'], 'g': x['g'], 'e': x['e2']} for x in subs], ensure_ascii=False) +
    f';\nwindow.SUBSTYLE={json.dumps(S.get("subs_style", "plate"))};window.DUR={DUR};window.END_AT={END_AT};\n' +
    # v7 proof pages: captured page metadata (size + phrase boxes) from img/page_*.json; a blocked page is never loaded
    'window.PAGES=' + json.dumps({pj.stem[5:]: json.load(open(pj)) for pj in sorted((d / 'img').glob('page_*.json'))
                                  if not json.load(open(pj)).get('blocked')} if (d / 'img').exists() else {}, ensure_ascii=False) + ';\n', encoding='utf-8')

# 2. compose index.html from the shell + comp.html
comp = (d / 'comp.html').read_text(encoding='utf-8')
part = lambda k: (re.search(rf'<!--{k}-->(.*?)<!--/{k}-->', comp, re.S) or [None, ''])[1]
# OTLO 2.0 (approved by Saumya 23 Dec 2026): shell.html is the 2.0 brand. script.json "shell": "shell-v8.html" re-renders an older Reel on the old ink stage.
SHELL = S.get('shell', 'shell.html'); BRAND2 = SHELL in ('shell.html', 'shell-personal.html'); PERSONAL = SHELL == 'shell-personal.html'
shell = (ROOT / 'hf-template' / SHELL).read_text(encoding='utf-8')
html = shell.replace('{{DUR}}', str(DUR)).replace('{{STYLE}}', part('STYLE')).replace('{{WORLD}}', part('WORLD')) \
            .replace('{{HUD}}', part('HUD')).replace('{{SUBS}}', subs_html).replace('{{BUILD}}', part('BUILD'))
(hf / 'index.html').write_text(html, encoding='utf-8')
for sub in ('vendor', 'fonts'): (hf / sub).mkdir(exist_ok=True)
for f in ('gsap.min.js', 'DrawSVGPlugin.min.js', 'MotionPathPlugin.min.js', 'd3-array.min.js', 'd3-geo.min.js'): shutil.copy(ROOT / 'runtime/vendor' / f, hf / 'vendor' / f)
shutil.copy(ROOT / 'runtime/geo/gujarat.js', hf / 'vendor/gujarat.js'); shutil.copy(ROOT / 'runtime/otlo-char.js', hf / 'vendor/otlo-char.js')
for _m in ('otlo-map.js', 'otlo-time.js'): shutil.copy(ROOT / 'runtime' / _m, hf / 'vendor' / _m)   # v9 kits
if 'scene3d(' in comp:     # v8 3D scenes: Three.js r186 (MIT) + the OTLO 3D module, loaded only when a comp uses them
    for f in ('three.module.js', 'three.core.js'): shutil.copy(ROOT / 'runtime/vendor' / f, hf / 'vendor' / f)
    shutil.copy(ROOT / 'runtime/otlo-3d8.js', hf / 'vendor/otlo-3d8.js')
fsrc = {'anek.woff2': ROOT / 'node_modules/@fontsource-variable/anek-gujarati/files/anek-gujarati-gujarati-wdth-normal.woff2',
        'baloo800.woff2': ROOT / 'runtime/fonts/baloo-bhai-2-gujarati-800-normal.woff2',
        'fira600.ttf': ROOT / 'fonts/FiraSans-SemiBold.ttf',
        'fraunces.woff2': ROOT / 'node_modules/@fontsource-variable/fraunces/files/fraunces-latin-full-normal.woff2'}
for k, v in fsrc.items():
    if v and v.exists(): shutil.copy(v, hf / 'fonts' / k)
if BRAND2:   # OTLO 2.0 kit: logos, corner mark, Anek Gujarati (Gujarati + Latin + ₹ subsets) and Inter
    if (hf / 'brand').exists(): shutil.rmtree(hf / 'brand')
    shutil.copytree(ROOT / 'runtime/brand2', hf / 'brand', ignore=shutil.ignore_patterns('*.wav', 'grade'))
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

ff = ['ffmpeg', '-v', 'error', '-y']
# 5. audio: broadcast voice chain + music bed ducked under the voice + synthesized sound design from window.SFX
import numpy as np
SR = 48000
def rd(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()
N = int(DUR * SR); t = np.arange(N) / SR
vo = np.zeros(N, np.float32)
_SL = {ln['id']: ln for ln in S['lines']}
def _phone(x):   # speakerphone colour (15 Dec 2026, Sheru trial): 350-3400 Hz band, light saturation
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / np.sqrt(1 + (350 / np.maximum(f, 1)) ** 8) / np.sqrt(1 + (f / 3400) ** 8); y = np.fft.irfft(X * g, len(x)).astype(np.float32)
    return np.tanh(y * 3) / 3 * 1.4
_cast = S.get('takes') == 'per_line' and len({ln.get('voice') for ln in S['lines']}) > 1
for l in lines:
    x = rd(d / 'vo' / f"{l['id']}.wav")
    if _cast:   # several voices recorded separately: match each line's loudness (speech RMS) before the shared chain
        sp = np.abs(x) > .02; r = np.sqrt(np.mean(x[sp] ** 2)) if sp.any() else 1; x = x * (.12 / max(r, 1e-4))
    if _SL[l['id']].get('fx') == 'phone': x = _phone(x)
    i = int(l['s'] * SR); n = min(len(x), N - i); vo[i:i + n] += x[:n]
tmp = d / '_vo_raw.wav'; tmp2 = d / '_vo_chain.wav'
import wave as _w
def wr(p, x, ch=1):
    x = np.clip(x, -1, 1); w = _w.open(str(p), 'wb'); w.setnchannels(ch); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
wr(tmp, vo / (np.abs(vo).max() + 1e-9) * .9)
chain = ("highpass=f=80,equalizer=f=180:t=q:w=1:g=2,equalizer=f=420:t=q:w=1.4:g=-2.5,equalizer=f=3300:t=q:w=1.2:g=3,"
         "equalizer=f=10000:t=h:w=1:g=2.5,deesser=i=0.35,acompressor=threshold=-21dB:ratio=3.2:attack=6:release=140:makeup=3,"
         "aecho=0.85:0.6:18|31:0.07|0.04,alimiter=limit=0.95")
run(['ffmpeg', '-v', 'error', '-y', '-i', str(tmp), '-af', chain, '-ar', str(SR), '-ac', '1', str(tmp2)])
v = rd(tmp2)[:N]; v = np.pad(v, (0, N - len(v))); v /= np.abs(v).max() + 1e-9
mus = S.get('music', {}).get('track'); m = np.zeros(N, np.float32)
_mc = ROOT.parent / 'work/_library/music/music_credits.json'      # v8: Openverse beds; a CC BY bed needs its credit line in the caption
MUSIC_CREDIT = (json.load(open(_mc)).get(mus, {}).get('credit_line', '') if _mc.exists() and mus else '')
if MUSIC_CREDIT: print('MUSIC CREDIT (put this line in the caption):', MUSIC_CREDIT)
mp = ROOT.parent / 'work/_library/music' / f'{mus}.wav' if mus else None
if mp and mp.exists():
    x = rd(mp); off = int(float(S.get('music', {}).get('start', 0)) * SR); x = x[off:off + N]; x = np.pad(x, (0, N - len(x)))
    m = x / (np.abs(x).max() + 1e-9) * np.minimum(1, np.minimum(t / .6, (DUR - t) / 2.2))
env = np.convolve(np.abs(v), np.ones(2400) / 2400, 'same'); env = np.clip(env / .05, 0, 1); env = np.convolve(env, np.ones(9600) / 9600, 'same')
music = m * (1 - .72 * env) * .5 * float(S.get('music', {}).get('gain', 1)) * (1 + .35 * (t >= END_AT))   # music.gain: Saumya wants the bed very mild          # ducks ~11 dB under the voice, lifts for the ident
# sound design cues from the page (window.SFX), synthesized so they are original and always identical
import asyncio
from playwright.async_api import async_playwright
async def cues():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto((hf / 'index.html').as_uri()); await pg.wait_for_timeout(600)
        r = await pg.evaluate('JSON.stringify(window.SFX || [])'); await b.close(); return json.loads(r)
ev = asyncio.run(cues()); rng = np.random.default_rng(7); fx = np.zeros(N, np.float32)
def add(at, y):
    i = int(at * SR); n = min(len(y), N - i)
    if 0 <= i < N: fx[i:i + n] += y[:n]
for kind, at in [e for e in ev if str(e[0]).startswith('file:')]:   # recorded cues (e.g. crowd reactions): file:<path in reel dir>[@gain]
    nm, _, gn = kind[5:].partition('@'); y = rd(d / nm) * float(gn or 1); add(at, y)
ev = [e for e in ev if not str(e[0]).startswith('file:')]
# STUDIO 3.0 hush: the bed drops away for a beat just before a reveal (hush(at, dur) in the comp -> 'hush:<dur>' cues)
for kind, at in [e for e in ev if str(e[0]).startswith('hush:')]:
    hd = float(kind[5:]); i0 = max(0, int((at - .15) * SR)); i1 = min(N, int((at + hd) * SR)); r = int(.12 * SR)
    g = np.ones(N, np.float32); g[i0:i1] = .12
    g[max(0, i0 - r):i0] = np.linspace(1, .12, i0 - max(0, i0 - r)); g[i1:min(N, i1 + r)] = np.linspace(.12, 1, min(N, i1 + r) - i1)
    music = music * g
ev = [e for e in ev if not str(e[0]).startswith('hush:')]
# 17 Dec 2026: REAL recorded cues (CC0, otlo/work/_library/sfx, fetched by sfx/fetch_sfx.py) replace the synthesized ones when present.
# Repeated cues rotate through the takes (<kind>.wav, <kind>_2.wav, <kind>_3.wav) so no Reel hits the same whoosh ten times.
# script.json "sfx": "synth" keeps the old synthesized set. sting + chime always stay synthesized (OTLO sonic logo).
# Each kind is scaled to the same peak as its synthesized cue, so the v7 SFX-under-voice check still holds.
SFXLIB = ROOT.parent / 'work/_library/sfx'
PEAK = {'whoosh': .30, 'pop': .28, 'paper': .20, 'stamp': .45, 'tick': .14, 'marker': .10, 'grain': .30, 'scratch': .20, 'boing': .22,
        'buzz': .16, 'page': .20, 'shutter': .22, 'coin': .22, 'sizzle': .16, 'pour': .16, 'bell': .20, 'crowd': .12, 'clap': .18,
        'firework': .22, 'dhol': .34, 'rise': .20, 'thud': .40, 'impact': .45, 'swish': .26, 'reverse': .22, 'typewriter': .16, 'clock': .14}
LEAD = {'whoosh': .25, 'rise': None, 'reverse': None, 'swish': .12}           # seconds the cue starts before its moment (rise ends on it)
_use = {}; _real = 0
# 18 Dec 2026 gate: only takes checked for spoken words (sfx/vet_sfx.py -> vetted.json, matched by sha256) may play; others use the synth cue.
import hashlib
_vp = SFXLIB / 'vetted.json'; VETTED = json.load(open(_vp))['vetted'] if _vp.exists() else {}
def vetted(f): return f.exists() and VETTED.get(f.name) == hashlib.sha256(f.read_bytes()).hexdigest()
def real_cue(kind, at):
    global _real
    if S.get('sfx', 'real') == 'synth' or kind not in PEAK: return False
    takes = [f for f in (SFXLIB / f'{kind}.wav', SFXLIB / f'{kind}_2.wav', SFXLIB / f'{kind}_3.wav') if vetted(f)]
    if not takes: return False
    k = _use.get(kind, 0); _use[kind] = k + 1
    y = rd(takes[k % len(takes)]); pk = np.abs(y).max()
    if pk < 1e-4: return False
    y = y / pk * PEAK[kind]; lead = LEAD.get(kind, 0)
    if lead is None: lead = len(y) / SR
    add(at - lead, y); _real += 1; return True
for kind, at in ev:
    if real_cue(kind, at): continue
    if kind == 'whoosh':
        n = int(.55 * SR); x = np.arange(n) / SR; nz = np.convolve(rng.standard_normal(n), np.ones(18) / 18, 'same')
        add(at - .2, .30 * nz * np.sin(np.pi * np.clip(x / .55, 0, 1)) ** 2)
    elif kind == 'pop':
        n = int(.09 * SR); x = np.arange(n) / SR; add(at, .30 * np.sin(2 * np.pi * (900 - 5000 * x) * x) * np.exp(-x * 45))
    elif kind == 'paper':
        n = int(.22 * SR); x = np.arange(n) / SR; nz = np.convolve(rng.standard_normal(n), np.ones(6) / 6, 'same')
        add(at, .20 * nz * np.minimum(1, x / .02) * np.exp(-x * 16))
    elif kind == 'stamp':
        n = int(.28 * SR); x = np.arange(n) / SR
        add(at, .50 * np.sin(2 * np.pi * (140 - 260 * x) * x) * np.exp(-x * 18) + .10 * rng.standard_normal(n) * np.exp(-x * 120))
    elif kind == 'chime':      # soft santoor-like pluck for reveals (Bhoopali notes)
        n = int(1.2 * SR); x = np.arange(n) / SR
        add(at, .16 * sum(np.sin(2 * np.pi * 587.33 * h * x) * (.5 ** h) for h in (1, 2, 3)) * np.exp(-x * 4) * np.minimum(x / .003, 1))
    elif kind == 'grain':      # dry grains pouring: dense soft clicks
        n = int(1.1 * SR); x = np.arange(n) / SR; cl = (rng.random(n) > .985) * rng.standard_normal(n)
        add(at, .5 * np.convolve(cl, np.ones(3) / 3, 'same') * np.sin(np.pi * np.clip(x / 1.1, 0, 1)))
    elif kind == 'buzz':       # phone vibrating in a steel glass (comedy, 15 Dec 2026)
        n = int(.5 * SR); x = np.arange(n) / SR; gate = (np.sin(2 * np.pi * 9 * x) > 0).astype(np.float32)
        add(at, .16 * (np.sign(np.sin(2 * np.pi * 172 * x)) * .5 + np.sin(2 * np.pi * 1890 * x) * .5) * gate * np.clip(1 - x / .5, 0, 1))
    elif kind == 'scratch':    # record scratch
        n = int(.38 * SR); x = np.arange(n) / SR; nz = rng.standard_normal(n); nz = nz - np.convolve(nz, np.ones(4) / 4, 'same')
        f = 900 + 1400 * np.sin(2 * np.pi * 5.5 * x); ph = 2 * np.pi * np.cumsum(f) / SR
        add(at, .2 * (np.sin(ph) * .5 + nz * .5) * np.minimum(1, x / .01) * np.clip(1 - x / .38, 0, 1))
    elif kind == 'boing':      # comedic spring
        n = int(.45 * SR); x = np.arange(n) / SR; f = 220 + 160 * np.sin(2 * np.pi * 7 * x) * np.exp(-x * 4)
        add(at, .22 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 5))
    elif kind == 'gold':       # sparkle shimmer
        n = int(.7 * SR); x = np.arange(n) / SR; y = np.zeros(n)
        for k_, fr in enumerate([2093, 2637, 3136, 3951, 4186]):
            st = int(k_ * .06 * SR); y[st:] += np.sin(2 * np.pi * fr * x[:n - st]) * np.exp(-x[:n - st] * 7)
        add(at, .05 * y)
    elif kind == 'marker':     # felt marker sweeping over a phrase (v7 proof pages)
        n = int(.42 * SR); x = np.arange(n) / SR; nz = rng.standard_normal(n); nz = nz - np.convolve(nz, np.ones(14) / 14, 'same')
        add(at, .10 * nz * (.6 + .4 * np.sin(2 * np.pi * 38 * x) ** 2) * np.minimum(1, x / .01) * np.clip(1 - x / .42, 0, 1) ** 1.2)
    elif kind == 'impact':     # STUDIO 3.0 payoff hit: low sub drop + short noise body
        n = int(1.1 * SR); x = np.arange(n) / SR
        add(at, .5 * np.sin(2 * np.pi * (70 - 30 * x) * x) * np.exp(-x * 4.5) + .12 * np.convolve(rng.standard_normal(n), np.ones(40) / 40, 'same') * np.exp(-x * 22))
    elif kind == 'swish':      # STUDIO 3.0 quick air swish for whips
        n = int(.3 * SR); x = np.arange(n) / SR; nz = rng.standard_normal(n); nz = nz - np.convolve(nz, np.ones(10) / 10, 'same')
        add(at - .12, .26 * nz * np.sin(np.pi * np.clip(x / .3, 0, 1)) ** 3)
    elif kind == 'reverse':    # STUDIO 3.0 reverse swell that ends on the reveal
        n = int(1.0 * SR); x = np.arange(n) / SR; nz = np.convolve(rng.standard_normal(n), np.ones(30) / 30, 'same')
        add(at - 1.0, .22 * nz * (x / 1.0) ** 3)
    elif kind == 'typewriter': # STUDIO 3.0 key clacks for typed dates and documents (8 keys)
        for k_ in range(8):
            n = int(.03 * SR); x = np.arange(n) / SR; nz = rng.standard_normal(n); nz = nz - np.convolve(nz, np.ones(5) / 5, 'same')
            add(at + k_ * .085, .16 * nz * np.exp(-x * 160))
    elif kind == 'tick':       # tiny counter tick
        n = int(.014 * SR); x = np.arange(n) / SR; nz = rng.standard_normal(n); nz = nz - np.convolve(nz, np.ones(8) / 8, 'same')
        add(at, .16 * nz * np.exp(-x * 400))
    elif kind == 'sting' and PERSONAL:
        pass
    elif kind == 'sting' and BRAND2 and (ROOT / 'runtime/brand2/otlo-sonic-logo.wav').exists():
        y = rd(ROOT / 'runtime/brand2/otlo-sonic-logo.wav'); add(at, y / max(np.abs(y).max(), 1e-6) * .42)   # OTLO 2.0 sonic logo: knock + two santoor-like notes
    elif kind == 'sting':      # OTLO sonic logo (same recipe as build.py): santoor S-G-P-S' + low dhum
        for k_, (f_, dt) in enumerate([(293.66, 0), (369.99, .11), (440.0, .22), (587.33, .36)]):
            n = int(1.8 * SR); x = np.arange(n) / SR
            add(at + dt, .22 * sum(np.sin(2 * np.pi * f_ * h * x) * (.55 ** h) for h in (1, 2, 3)) * np.exp(-x * (3.2 - k_ * .4)) * np.minimum(x / .003, 1))
        n = int(.9 * SR); x = np.arange(n) / SR; add(at, .45 * np.sin(2 * np.pi * (95 - 40 * x) * x) * np.exp(-x * 5))
# v7 check (from the Square Explainer kit): sound effects never louder than the voice. Compare 50 ms peaks; pull the SFX bus down if needed.
def _pk(x, w=2400):
    n = len(x) // w * w
    return np.abs(x[:n]).reshape(-1, w).max(1) if n else np.zeros(1)
vpk = float(np.max(_pk(v * .9))); fpk = float(np.max(_pk(fx * .8))) if np.any(fx) else 0.0
fx_gain = 1.0
if fpk > .7 * vpk:
    fx_gain = .7 * vpk / fpk; print(f'SFX bus pulled down {20 * np.log10(fx_gain):.1f} dB (SFX peak {fpk:.2f} > 70% of voice peak {vpk:.2f})')
SFX_PEAK_RATIO = round(fpk * fx_gain / max(vpk, 1e-9), 2)
amb = np.zeros(N, np.float32)
_ak = S.get('ambience'); _af = SFXLIB / f'amb_{_ak}.wav' if _ak else None
if _af and _af.exists() and vetted(_af):
    _y = rd(_af); _y = _y / max(np.abs(_y).max(), 1e-6) * .06 * float(S.get('ambience_gain', 1)); _r = np.tile(_y, N // max(len(_y), 1) + 1)[:N]
    amb = (_r * (1 - .5 * env)).astype(np.float32); print('AMBIENCE', _ak)
elif _ak: print('AMBIENCE', _ak, 'not in the vetted library: skipped')
out = v * .9 + music + fx * .8 * fx_gain + amb; out /= np.abs(out).max() * 1.05
st = np.stack([out, np.roll(out, 90)], 1).reshape(-1)
wr(d / 'mix.wav', st, 2)
for p in (tmp, tmp2): p.unlink(missing_ok=True)
run(ff + ['-i', str(d / 'video.mp4'), '-i', str(d / 'mix.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
          '-ar', '48000', '-movflags', '+faststart', '-t', str(DUR), str(d / 'reel_raw.mp4')])
print('sound design cues:', len(ev), '| real recorded:', _real)

# 6. ffmpeg-skill: loudness to Reels target, platform compliance, contact sheet
run(['python3', str(FF / 'loudness.py'), str(d / 'reel_raw.mp4'), '-I', '-14', '--tp', '-1.5', '-o', str(d / 'reel.mp4'), '--overwrite'])
# delivery encode: HyperFrames writes a very high bitrate; re-encode the picture once at CRF 20 capped at 8 Mb/s (grain is otherwise incompressible), audio copied
run(['ffmpeg', '-v', 'error', '-y', '-i', str(d / 'reel.mp4'), '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '8M', '-bufsize', '16M', '-pix_fmt', 'yuv420p',
     '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'copy', '-movflags', '+faststart', str(d / 'reel_c.mp4')])
(d / 'reel_c.mp4').replace(d / 'reel.mp4')
# v7 check (from the Square Explainer kit): single flash/dropped frames. One frame much darker or brighter than BOTH neighbours while
# the neighbours agree is a render glitch, not design (light leaks and cuts change over several frames or stay changed). Replace it
# with the frame before. Intended single-frame effects: list their seconds in script.json "flash_ok": [t, ...].
_lf = d / '_luma.txt'
subprocess.run(['ffmpeg', '-v', 'error', '-i', str(d / 'reel.mp4'), '-vf', f'scale=108:192,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file={_lf}',
                '-f', 'null', '-'], check=True)
import re as _re
_y = [float(x) for x in _re.findall(r'YAVG=([\d.]+)', _lf.read_text())]; _lf.unlink(missing_ok=True)
_fps = 30
_ok = [float(x) for x in S.get('flash_ok', [])]
def _odd(i):
    a_, b_, c_ = _y[i - 1], _y[i], _y[i + 1]
    return abs(a_ - c_) < 2.5 and abs(b_ - (a_ + c_) / 2) > max(6.0, .18 * (a_ + c_) / 2)
FLASH = [i for i in range(1, len(_y) - 1) if _odd(i) and not any(abs(i / _fps - t_) < .1 for t_ in _ok)]
if FLASH:
    print('flash frames repaired:', [round(i / _fps, 3) for i in FLASH])
    n_ = len(FLASH)
    fc = f'[0:v]split={n_ + 1}[s0]' + ''.join(f'[r{k_}]' for k_ in range(n_)) + ';'
    for k_, i in enumerate(FLASH):
        fc += f'[s{k_}][r{k_}]freezeframes=first={i}:last={i}:replace={i - 1}[s{k_ + 1}];'
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(d / 'reel.mp4'), '-filter_complex', fc.rstrip(';'), '-map', f'[s{n_}]', '-map', '0:a', '-c:v', 'libx264',
         '-preset', 'medium', '-crf', '20', '-maxrate', '8M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709',
         '-colorspace', 'bt709', '-c:a', 'copy', '-movflags', '+faststart', str(d / 'reel_f.mp4')])
    (d / 'reel_f.mp4').replace(d / 'reel.mp4')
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
      'chars_per_sec': [round(len(l['gu']) / max(.1, l['e'] - l['s']), 1) for l in lines],
      'sfx_to_voice_peak': SFX_PEAK_RATIO, 'music_credit': MUSIC_CREDIT, 'flash_frames_repaired': [round(i / _fps, 3) for i in FLASH]}
json.dump(qa, open(d / 'qa_v6.json', 'w'), ensure_ascii=False, indent=1)
for p in ('video.mp4', 'reel_raw.mp4', 'vo_all.wav', 'mix.wav', 'vo_list.txt'): (d / p).unlink(missing_ok=True)
print(json.dumps({k: qa[k] for k in ('duration', 'check_errors', 'check_warnings', 'platform_report', 'chars_per_sec', 'sfx_to_voice_peak', 'flash_frames_repaired')}, ensure_ascii=False))
