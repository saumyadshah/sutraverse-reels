#!/usr/bin/env python3
"""Presenter audition: the SAME explainer paragraph, the SAME presenter brief, one take per Gemini voice.
Usage: python3 audition.py <dir>   (reads <dir>/audition.json {"text","brief","voices":[...],"models":[...]})
Writes <dir>/<voice>.mp3 and audition_log.txt."""
import sys, os, json, base64, wave, pathlib, subprocess, time, requests
d = pathlib.Path(sys.argv[1]).resolve(); cfg = json.load(open(d / 'audition.json')); key = os.environ['GEMINI_API_KEY']; log = []
for v in cfg['voices']:
    done = False
    for m in cfg.get('models', ['gemini-3.1-flash-tts-preview', 'gemini-2.5-flash-preview-tts']):
        for attempt in range(3):
            r = requests.post(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent', params={'key': key}, timeout=180,
                json={'contents': [{'parts': [{'text': cfg['brief'] + '\n\n' + cfg['text']}]}],
                      'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': v}}}}})
            if r.status_code == 429: time.sleep(30); continue
            try:
                pcm = base64.b64decode(r.json()['candidates'][0]['content']['parts'][0]['inlineData']['data'])
                w = d / f'{v}.wav'
                with wave.open(str(w), 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(24000); f.writeframes(pcm)
                subprocess.run(f'ffmpeg -v error -i "{w}" -af loudnorm=I=-16 -y "{d / (v + ".mp3")}"', shell=True); w.unlink()
                log.append(f'{v} ok via {m}'); done = True
            except Exception as e: log.append(f'{v} {m} HTTP {r.status_code} {str(e)[:80]}')
            break
        if done: break
    time.sleep(3)
(d / 'audition_log.txt').write_text('\n'.join(log)); print('\n'.join(log))
