#!/usr/bin/env python3
"""OTLO voice expression test (17 Dec 2026). Same script through several ways of directing the voice, plus free open engines.
Usage (GitHub Actions, queue line "<dir> expression"): python3 otlo/toolkit/vo/expression_test.py <dir>
Reads <dir>/expression.json; writes <dir>/<variant>.mp3 (whole script as one take, -16 LUFS so they compare fairly),
<dir>/expression_log.txt and <dir>/LISTEN.md. Engines: gemini (GEMINI_API_KEY, single take, optional inline [cue] tags),
parler (AI4Bharat Indic Parler-TTS, Apache-2.0, CPU, line by line). Never prints keys."""
import sys, os, json, base64, subprocess, pathlib, wave, time, requests
wd = pathlib.Path(sys.argv[1]).resolve(); cfg = json.load(open(wd / 'expression.json')); log = []
def sh(c): return subprocess.run(c, shell=True, capture_output=True, text=True)
def to_mp3(wav, name):
    sh(f'ffmpeg -v error -i "{wav}" -ar 24000 -ac 1 -af loudnorm=I=-16:TP=-1.5 -b:a 128k -y "{wd / (name + ".mp3")}"')
def text_for(v):
    return '\n\n'.join((f"[{l['tag']}] " if v.get('tags') and l.get('tag') else '') + l['gu'] for l in cfg['lines'])
gk = os.getenv('GEMINI_API_KEY')
for v in cfg['variants']:
    if v['engine'] != 'gemini': continue
    if (wd / (v['name'] + '.mp3')).exists(): log.append(f"{v['name']}: kept"); continue
    if not gk: log.append(f"{v['name']}: no GEMINI_API_KEY"); continue
    body = {'contents': [{'parts': [{'text': v['direction'].strip() + '\n\n' + text_for(v)}]}],
            'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': v['voice']}}}}}
    done = False
    for rnd in range(4):
        for m in cfg.get('gemini_models', ['gemini-3.1-flash-tts-preview']):
            r = requests.post(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',
                              headers={'x-goog-api-key': gk, 'Content-Type': 'application/json'}, json=body, timeout=300)
            if r.status_code != 200: log.append(f"{v['name']} {m} HTTP {r.status_code}"); continue
            part = r.json()['candidates'][0]['content']['parts'][0]['inlineData']; raw = base64.b64decode(part['data']); rate = 24000
            for tok in part.get('mimeType', '').split(';'):
                if tok.strip().startswith('rate='): rate = int(tok.split('=')[1])
            p = wd / f"_{v['name']}.wav"
            with wave.open(str(p), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(raw[44:] if raw[:4] == b'RIFF' else raw)
            secs = (len(raw)) / 2 / rate; chars = sum(len(l['gu']) for l in cfg['lines'])
            log.append(f"{v['name']} ok via {m}: {secs:.1f} s, {chars / secs:.1f} chars/s" + ('  (slow: check that no cue was read aloud)' if chars / secs < 9 else ''))
            to_mp3(p, v['name']); p.unlink(); done = True; break
        if done: break
        time.sleep(40)
    if not done: log.append(f"{v['name']} FAILED")
pv = [v for v in cfg['variants'] if v['engine'] == 'parler' and not (wd / (v['name'] + '.mp3')).exists()]
if pv:
    try:
        import torch, numpy as np, soundfile as sf
        from parler_tts import ParlerTTSForConditionalGeneration
        from transformers import AutoTokenizer
        model = ParlerTTSForConditionalGeneration.from_pretrained('ai4bharat/indic-parler-tts')
        tok = AutoTokenizer.from_pretrained('ai4bharat/indic-parler-tts'); dtok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
        sr = model.config.sampling_rate
        for v in pv:
            parts = []
            for i, l in enumerate(cfg['lines']):
                torch.manual_seed(7 + i); t0 = time.time()
                d = dtok(v['description'], return_tensors='pt'); pr = tok(l['gu'], return_tensors='pt')
                with torch.no_grad():
                    g = model.generate(input_ids=d.input_ids, attention_mask=d.attention_mask, prompt_input_ids=pr.input_ids, prompt_attention_mask=pr.attention_mask)
                a = g.cpu().numpy().squeeze().astype('float32'); parts += [a, np.zeros(int(sr * .35), 'float32')]
                log.append(f"{v['name']} line {l['id']}: {len(a) / sr:.1f} s audio in {time.time() - t0:.0f} s")
            p = wd / f"_{v['name']}.wav"; sf.write(str(p), np.concatenate(parts), sr); to_mp3(p, v['name']); p.unlink()
    except Exception as e: log.append(f"parler FAILED: {type(e).__name__}: {str(e)[:300]}")
(wd / 'expression_log.txt').write_text('\n'.join(log) + '\n'); print('\n'.join(log))
md = ['# Voice expression test: listen in this order', '', 'Same Sattvik script for every take. Pick by ear: which sounds most like a warm, natural presenter?', '']
for v in cfg['variants']:
    ok = (wd / (v['name'] + '.mp3')).exists()
    md.append(f"- **{v['name']}.mp3**{'' if ok else ' (not made, see expression_log.txt)'}: {v['what']}")
(wd / 'LISTEN.md').write_text('\n'.join(md) + '\n')
