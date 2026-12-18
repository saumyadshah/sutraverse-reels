#!/usr/bin/env python3
"""Check every sound effect for spoken words and approve the clean ones (18 Dec 2026, after a 'rubber stamp' voice reached Reels).
Needs: pip install --break-system-packages faster-whisper. Usage: python3 otlo/toolkit/sfx/vet_sfx.py
Writes otlo/work/_library/sfx/vetted.json (sha256 per clean take). hfbuild never plays a take that is not listed there."""
import glob, hashlib, json, os, pathlib, subprocess
import numpy as np
from faster_whisper import WhisperModel
d = pathlib.Path(__file__).resolve().parents[2] / 'work/_library/sfx'; p = d / 'vetted.json'
V = json.load(open(p)); cred = json.load(open(d / 'credits.json')); m = WhisperModel('small', device='cpu', compute_type='int8'); new = {}
for f in sorted(glob.glob(str(d / '*.wav'))):
    n = os.path.basename(f); h = hashlib.sha256(open(f, 'rb').read()).hexdigest()
    if V['vetted'].get(n) == h: new[n] = h; continue
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', 'apad=pad_dur=0.5', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    said = [s.text.strip() for s in m.transcribe(x, language='en', condition_on_previous_text=False)[0] if s.no_speech_prob < .4]
    if said or cred.get(n, {}).get('provider') == 'wikimedia_audio': print('NOT APPROVED, speech:', n, said)
    else: new[n] = h; print('approved', n)
V['vetted'] = new; json.dump(V, open(p, 'w'), ensure_ascii=False, indent=1)
