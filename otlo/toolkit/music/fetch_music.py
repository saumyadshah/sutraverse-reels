#!/usr/bin/env python3
"""More OTLO music beds, free (17 Dec 2026). Google shut down Lyria RealTime on 15 Dec 2026 and its successor Lyria 3 has no
free tier, so new beds come from Openverse: real instrumental tracks under CC0 (no credit) or CC BY (credit line required).
Runs in GitHub Actions (lab queue line "otlo/work/_library/music musiclib"). Usage: fetch_music.py <dir>
Reads <dir>/music_cc.json {"tracks":[{"name","q":[queries]}]}; keeps the first track 60-400 s long (CC0 preferred), cuts 90 s
with a 3 s fade-out, levels it to -20 LUFS, writes <dir>/<name>.wav (48 kHz stereo) + music_credits.json + musiclib_log.txt.
Existing tracks are kept. LISTEN before use: a track with singing is never used under the voice."""
import sys, json, pathlib, subprocess, time, requests
d = pathlib.Path(sys.argv[1]).resolve(); cfg = json.load(open(d / 'music_cc.json'))
cp = d / 'music_credits.json'; cred = json.load(open(cp)) if cp.exists() else {}
H = {'User-Agent': 'otlo-studio-music/1.0'}; log = []
used = {v.get('id') for v in cred.values()}
for tr in cfg['tracks']:
    out = d / f"{tr['name']}.wav"
    if out.exists(): log.append(f"{tr['name']}: kept"); continue
    pick = None
    for lic in ('cc0', 'by'):
        for q in tr['q']:
            try:
                r = requests.get('https://api.openverse.org/v1/audio/', headers=H, timeout=30,
                                 params={'q': q, 'license': lic, 'category': 'music', 'page_size': 20})
                if r.status_code != 200: log.append(f"{tr['name']} '{q}' {lic}: HTTP {r.status_code}"); time.sleep(3); continue
                for it in r.json().get('results', []):
                    dur = (it.get('duration') or 0) / 1000; t = (it.get('title') or '').lower()
                    if it['id'] in used or not it.get('url') or not 60 <= dur <= 400 or any(w in t for w in ('vocal', 'song', 'feat', 'remix', 'lyrics')): continue
                    pick = it; break
            except Exception as e: log.append(f"{tr['name']} '{q}': {str(e)[:100]}")
            time.sleep(1.2)
            if pick: break
        if pick: break
    if not pick: log.append(f"{tr['name']}: NONE FOUND"); continue
    try:
        raw = d / f"_dl_{tr['name']}"; raw.write_bytes(requests.get(pick['url'], headers=H, timeout=120).content)
        res = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '4', '-i', str(raw), '-t', '90', '-af',
                              'afade=t=out:st=87:d=3,loudnorm=I=-20:TP=-2:LRA=11,aresample=48000', '-ac', '2', '-sample_fmt', 's16', str(out)],
                             capture_output=True, text=True)
        raw.unlink(missing_ok=True)
        if res.returncode or not out.exists(): log.append(f"{tr['name']}: convert failed {res.stderr[-160:]}"); out.unlink(missing_ok=True); continue
        lic = (pick.get('license') or '').lower()
        cred[tr['name']] = {'id': pick['id'], 'title': pick.get('title'), 'creator': pick.get('creator'), 'license': lic,
                            'license_url': pick.get('license_url'), 'provider': pick.get('provider'), 'page': pick.get('foreign_landing_url'),
                            'credit_line': '' if lic == 'cc0' else f"Music: {pick.get('title')} by {pick.get('creator')} (CC BY, {pick.get('provider')})"}
        used.add(pick['id']); log.append(f"{tr['name']}: <- {pick.get('title')} by {pick.get('creator')} ({pick.get('provider')}, {lic})")
    except Exception as e: log.append(f"{tr['name']}: download failed {str(e)[:100]}")
json.dump(cred, open(cp, 'w'), ensure_ascii=False, indent=1)
(d / 'musiclib_log.txt').write_text('\n'.join(log) + '\n'); print('\n'.join(log))
