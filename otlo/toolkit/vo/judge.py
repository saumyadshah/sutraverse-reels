#!/usr/bin/env python3
"""Objective presenter evaluation for the audition: for each <voice>.mp3 in <dir>,
1) Gemini (audio understanding, text model) transcribes the Gujarati verbatim  -> character error rate vs the script
2) Gemini scores it 1-10 on: presenter_fit, warmth, clarity, natural_gujarati_pronunciation, consistency, energy_fit,
   and flags: dramatic/suspense tone, robotic, mispronounced words (listed)
3) local acoustics: speaking rate (chars/s), pause stats, pitch variety (semitone std of voiced frames)
Writes <dir>/judge.json and judge.md. Usage: python3 judge.py <dir>"""
import sys, os, json, base64, pathlib, subprocess, time, requests, re, numpy as np
d = pathlib.Path(sys.argv[1]).resolve(); key = os.environ['GEMINI_API_KEY']
ref = json.load(open(d / 'audition.json'))['text']
def cer(a, b):
    a, b = re.sub(r'[\s,.!?।]', '', a), re.sub(r'[\s,.!?।]', '', b)
    dp = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        prev, dp[0] = dp[0], i
        for j, cb in enumerate(b, 1):
            prev, dp[j] = dp[j], min(dp[j] + 1, dp[j - 1] + 1, prev + (ca != cb))
    return round(dp[-1] / max(len(b), 1), 3)
def acoustics(mp3):
    raw = subprocess.run(f'ffmpeg -v error -i "{mp3}" -ac 1 -ar 16000 -f s16le -', shell=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32); sr = 16000; dur = len(x) / sr
    win = 640; n = len(x) // win; fr = x[:n * win].reshape(n, win); rms = np.sqrt((fr ** 2).mean(1)); thr = rms.max() * 10 ** (-35 / 20)
    voiced = rms > thr; pauses, run = [], 0
    for v in voiced:
        if not v: run += 1
        else:
            if run: pauses.append(run * win / sr)
            run = 0
    f0 = []
    for k in np.where(voiced)[0][::2]:
        seg = fr[k] - fr[k].mean(); ac = np.correlate(seg, seg, 'full')[win - 1:]; lo, hi = sr // 400, sr // 70
        if ac[0] <= 0: continue
        lag = lo + int(np.argmax(ac[lo:hi])); 
        if ac[lag] / ac[0] > .4: f0.append(sr / lag)
    f0 = np.array(f0); st = 12 * np.log2(f0 / np.median(f0)) if len(f0) else np.array([0])
    return {'dur': round(dur, 2), 'speech_rate_cps': round(len(re.sub(r'\s', '', ref)) / max(voiced.sum() * win / sr, 1), 1),
            'long_pauses_over_0.6s': sum(1 for p in pauses if p > .6), 'max_pause': round(max(pauses) if pauses else 0, 2),
            'pitch_median_hz': round(float(np.median(f0)), 0) if len(f0) else 0, 'pitch_variety_semitones': round(float(np.std(st)), 2)}
PROMPT = """You are a senior Gujarati voice director casting a presenter for a professional Gujarati explainer channel.
The brief: "a confident, warm professional presenter explaining an interesting story to a friend: conversational, clear,
steady medium pace, natural Gujarati pronunciation, light smile in the voice; NOT dramatic, suspenseful, whispery, robotic,
monotonous, overly deep or exaggerated."
Listen to the audio and return ONLY JSON:
{"transcript": "<exact Gujarati words you hear>",
 "scores": {"presenter_fit":1-10,"warmth":1-10,"clarity":1-10,"natural_gujarati_pronunciation":1-10,"consistency":1-10,"engagement":1-10},
 "flags": {"dramatic_or_suspense": true/false, "robotic_or_flat": true/false, "accent_not_gujarati": true/false},
 "mispronounced": ["word", ...], "one_line_verdict": "<English>"}"""
res = {}
for mp3 in sorted(d.glob('*.mp3')):
    v = mp3.stem; b64 = base64.b64encode(mp3.read_bytes()).decode()
    out = None; errs = []
    for m in ['gemini-2.5-flash', 'gemini-flash-latest', 'gemini-2.5-flash-lite', 'gemini-3.1-flash-lite']:
        try:
            r = requests.post(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent', params={'key': key}, timeout=180,
                json={'contents': [{'parts': [{'inlineData': {'mimeType': 'audio/mp3', 'data': b64}}, {'text': PROMPT}]}],
                      'generationConfig': {'responseMimeType': 'application/json', 'temperature': 0.2}})
            t = r.json()['candidates'][0]['content']['parts'][0]['text']; out = json.loads(t); out['model'] = m; break
        except Exception as e:
            errs.append(f'{m}: {r.status_code} {r.text[:160]}'); out = {'error': errs}; time.sleep(4)
    a = acoustics(mp3); res[v] = {'ai': out, 'acoustics': a}
    if out and 'transcript' in out: res[v]['cer'] = cer(out['transcript'], ref)
    time.sleep(3)
json.dump(res, open(d / 'judge.json', 'w'), ensure_ascii=False, indent=1)
rows = ['| voice | fit | warmth | clarity | pron. | consist. | engage | CER | rate c/s | pitch var st | long pauses | flags | verdict |', '|' + '---|' * 13]
for v, r in res.items():
    s = (r['ai'] or {}).get('scores', {}); f = (r['ai'] or {}).get('flags', {}); a = r['acoustics']
    rows.append(f"| {v} | {s.get('presenter_fit','')} | {s.get('warmth','')} | {s.get('clarity','')} | {s.get('natural_gujarati_pronunciation','')} | {s.get('consistency','')} | {s.get('engagement','')} | {r.get('cer','')} | {a['speech_rate_cps']} | {a['pitch_variety_semitones']} | {a['long_pauses_over_0.6s']} | {','.join(k for k, x in f.items() if x)} | {(r['ai'] or {}).get('one_line_verdict', r['ai'])} |")
(d / 'judge.md').write_text('\n'.join(rows)); print('\n'.join(rows))
