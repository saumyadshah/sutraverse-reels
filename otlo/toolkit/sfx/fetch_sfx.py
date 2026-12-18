#!/usr/bin/env python3
"""Fetch real CC0 sound effects for OTLO from Openverse (17 Dec 2026). Runs in GitHub Actions (queue line "<dir> sfxlib").
Usage: python3 otlo/toolkit/sfx/fetch_sfx.py otlo/work/_library/sfx
Reads otlo/toolkit/sfx/sfx_list.json; for each kind keeps up to 3 CC0 takes in the duration window, trims leading silence,
caps length, fades the tail, writes 48 kHz mono <kind>.wav, <kind>_2.wav, <kind>_3.wav + credits.json + sfx_log.txt.
Existing takes are kept (delete a file to refetch it). CC0 only, so no on-screen or caption credit is needed."""
import sys, json, pathlib, re, subprocess, time, requests
out = pathlib.Path(sys.argv[1]).resolve(); out.mkdir(parents=True, exist_ok=True)
L = json.load(open(pathlib.Path(__file__).with_name('sfx_list.json')))['kinds']
cred_p = out / 'credits.json'; cred = json.load(open(cred_p)) if cred_p.exists() else {}
# 18 Dec 2026: 'rubber stamp' returned a person SAYING the words (Lingua Libre). No word recordings, no blocked ids, ever.
vet_p = out / 'vetted.json'; BLOCKED = set(json.load(open(vet_p)).get('blocked_ids', {})) if vet_p.exists() else set()
SPOKEN = re.compile(r'^LL-Q|pronunciation|spoken|speaker:|\bvoice\b|\bsays?\b|\bsaying\b', re.I)
def is_speech(it): return it.get('provider') == 'wikimedia_audio' or it.get('id') in BLOCKED or bool(SPOKEN.search(f"{it.get('title') or ''} {it.get('creator') or ''}"))
log = []; H = {'User-Agent': 'otlo-studio-sfx/1.0'}
def name(kind, k): return f'{kind}.wav' if k == 0 else f'{kind}_{k + 1}.wav'
for kind, c in L.items():
    have = [k for k in range(3) if (out / name(kind, k)).exists()]
    if len(have) == 3: log.append(f'{kind}: kept 3'); continue
    seen = {v.get('id') for v in cred.values()}; got = len(have); cands = []
    for q in c['q']:
        try:
            r = requests.get('https://api.openverse.org/v1/audio/', params={'q': q, 'license': 'cc0', 'page_size': 20}, headers=H, timeout=30)
            if r.status_code != 200: log.append(f'{kind} "{q}": HTTP {r.status_code}'); time.sleep(3); continue
            for it in r.json().get('results', []):
                d = (it.get('duration') or 0) / 1000
                if is_speech(it): continue
                if it.get('id') in seen or not it.get('url') or not (c['min'] <= d <= c['max'] * 1.6): continue
                cands.append(it); seen.add(it['id'])
        except Exception as e: log.append(f'{kind} "{q}": {str(e)[:120]}')
        time.sleep(1.5)
    for it in cands:
        if got >= 3: break
        k = next(k for k in range(3) if not (out / name(kind, k)).exists())
        try:
            raw = out / f'_dl_{kind}'; raw.write_bytes(requests.get(it['url'], headers=H, timeout=60).content)
            mx = c['max']
            res = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-af',
                f'silenceremove=start_periods=1:start_threshold=-45dB,atrim=0:{mx},afade=t=out:st={max(0.01, mx - 0.12)}:d=0.12,aresample=48000',
                '-ac', '1', '-sample_fmt', 's16', str(out / name(kind, k))], capture_output=True, text=True)
            raw.unlink(missing_ok=True)
            if res.returncode or not (out / name(kind, k)).exists() or (out / name(kind, k)).stat().st_size < 2000:
                (out / name(kind, k)).unlink(missing_ok=True); log.append(f'{kind}: could not convert {it.get("title")}'); continue
            cred[name(kind, k)] = {'id': it['id'], 'title': it.get('title'), 'creator': it.get('creator'), 'license': it.get('license'),
                                   'provider': it.get('provider'), 'page': it.get('foreign_landing_url')}
            got += 1; log.append(f'{kind}: {name(kind, k)} <- {it.get("title")} ({it.get("provider")}, {it.get("license")})')
        except Exception as e: log.append(f'{kind}: download failed {str(e)[:100]}')
    if got == 0: log.append(f'{kind}: NONE FOUND (synth fallback stays)')
json.dump(cred, open(cred_p, 'w'), ensure_ascii=False, indent=1)
(out / 'sfx_log.txt').write_text('\n'.join(log) + '\n'); print('\n'.join(log))
print('NEW TAKES ARE NOT PLAYED until otlo/toolkit/sfx/vet_sfx.py has checked them for speech')
