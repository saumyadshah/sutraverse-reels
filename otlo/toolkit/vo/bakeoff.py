#!/usr/bin/env python3
"""OTLO voice bake-off: the same Gujarati lines through every available engine, for Saumya to judge by ear.
Usage (GitHub Actions, "<dir> voicetest"): python3 otlo/toolkit/vo/bakeoff.py <dir>   reads <dir>/bakeoff.json
Engines run only if their key/package is present: Gemini (GEMINI_API_KEY), Microsoft neural gu-IN via edge-tts (free),
Sarvam Bulbul v3 (SARVAM_API_KEY), ElevenLabs (ELEVEN_API_KEY). Writes <dir>/bakeoff/<engine>.mp3 (all lines, 0.8 s
apart) and bakeoff_log.txt. Never prints keys."""
import sys, os, json, base64, subprocess, pathlib, time, wave, requests, asyncio
wd = pathlib.Path(sys.argv[1]).resolve(); cfg = json.load(open(wd / 'bakeoff.json')); out = wd / 'bakeoff'; out.mkdir(exist_ok=True)
log = []
def sh(c): return subprocess.run(c, shell=True, capture_output=True, text=True)
def join(engine, files):
    lst = out / f'{engine}.txt'; gap = out / 'gap.wav'
    if not gap.exists(): sh(f'ffmpeg -v error -f lavfi -i anullsrc=r=24000:cl=mono -t 0.8 -y "{gap}"')
    parts = []
    for f in files: parts += [f, gap]
    lst.write_text(''.join(f"file '{p}'\n" for p in parts))
    sh(f'ffmpeg -v error -f concat -safe 0 -i "{lst}" -ar 24000 -ac 1 -af loudnorm=I=-16 -y "{out / (engine + ".mp3")}"'); lst.unlink()
def to_wav24(src, dst): sh(f'ffmpeg -v error -i "{src}" -ar 24000 -ac 1 -y "{dst}"')
lines = cfg['lines']
# 1 Gemini: each line alone, with a short natural-language performance note (the Gemini TTS way to steer emotion)
gk = os.getenv('GEMINI_API_KEY')
for model in cfg.get('gemini_models', ['gemini-2.5-pro-preview-tts']):
    if not gk: log.append('gemini: no key'); break
    files = []
    for i, l in enumerate(lines):
        body = {'contents': [{'parts': [{'text': f"{l['note']}\n\n{l['gu']}"}]}],
                'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': l['gemini']}}}}}
        try:
            r = requests.post(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent', params={'key': gk}, json=body, timeout=120).json()
            pcm = base64.b64decode(r['candidates'][0]['content']['parts'][0]['inlineData']['data'])
            p = out / f'g_{model}_{i}.wav'
            with wave.open(str(p), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
            files.append(p)
        except Exception as e: log.append(f'gemini {model} line {i}: {str(e)[:120]} {str(r)[:200] if "r" in dir() else ""}')
    if files: join('gemini-' + model.replace('gemini-', '').replace('-preview-tts', '').replace('-tts', ''), files)
# 2 Microsoft neural (free, via edge-tts)
try:
    import edge_tts
    files = []
    for i, l in enumerate(lines):
        p = out / f'e_{i}.mp3'
        asyncio.run(edge_tts.Communicate(l['gu'], l['edge'], rate=l.get('edge_rate', '+0%'), pitch=l.get('edge_pitch', '+0Hz')).save(str(p)))
        w = out / f'e_{i}.wav'; to_wav24(p, w); files.append(w)
    join('microsoft-neural', files)
except Exception as e: log.append(f'edge-tts: {str(e)[:200]}')
# 3 Sarvam Bulbul v3
sk = os.getenv('SARVAM_API_KEY')
if sk:
    files = []
    for i, l in enumerate(lines):
        try:
            r = requests.post('https://api.sarvam.ai/text-to-speech', headers={'api-subscription-key': sk},
                              json={'text': l['gu'], 'target_language_code': 'gu-IN', 'model': 'bulbul:v3', 'speaker': l['sarvam'],
                                    'pace': l.get('pace', 1.0), 'speech_sample_rate': 24000}, timeout=120).json()
            p = out / f's_{i}.wav'; p.write_bytes(base64.b64decode(r['audios'][0])); files.append(p)
        except Exception as e: log.append(f'sarvam line {i}: {str(e)[:120]} {str(r)[:200]}')
    if files: join('sarvam-bulbul-v3', files)
else: log.append('sarvam: no SARVAM_API_KEY secret yet')
# 4 ElevenLabs
ek = os.getenv('ELEVEN_API_KEY')
if ek:
    files = []
    for i, l in enumerate(lines):
        try:
            r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{l['eleven']}", headers={'xi-api-key': ek},
                              json={'text': l.get('eleven_text', l['gu']), 'model_id': cfg.get('eleven_model', 'eleven_v3'), 'language_code': 'gu'}, timeout=120)
            p = out / f'x_{i}.mp3'; p.write_bytes(r.content); w = out / f'x_{i}.wav'; to_wav24(p, w); files.append(w)
        except Exception as e: log.append(f'eleven line {i}: {str(e)[:150]}')
    if files: join('elevenlabs', files)
else: log.append('elevenlabs: no ELEVEN_API_KEY secret yet')
(wd / 'bakeoff_log.txt').write_text('\n'.join(log) or 'ok'); print('\n'.join(log))
for f in out.glob('*'):
    if f.suffix in ('.wav',) or f.name.startswith(('e_', 'x_')): f.unlink()
