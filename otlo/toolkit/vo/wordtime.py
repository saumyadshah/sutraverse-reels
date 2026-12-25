#!/usr/bin/env python3
"""OTLO Studio 4.0 · wordtime: word-level timing of each voice line + a check that each clip holds its own line.
faster-whisper (MIT, model 'small', CPU int8) hears the Gujarati take (it writes Devanagari, which is fine: only the
timing and the word count are used). For each line it writes vo/words.json {id: [{w, t}]} with the SCRIPT's words placed
on the heard word onsets, and prints a WARN when the heard word count differs from the script by more than 45%
(the sign of a clip cut at the wrong pause, as happened on 25 Dec). usage: python3 wordtime.py <work_dir>"""
import sys, json, wave, pathlib, numpy as np
import scipy.signal as ss
from faster_whisper import WhisperModel

wd = pathlib.Path(sys.argv[1]); S = json.load(open(wd / 'script.json'))
m = WhisperModel('small', device='cpu', compute_type='int8')
out, bad = {}, 0
for ln in S['lines']:
    w = wave.open(str(wd / 'vo' / f"{ln['id']}.wav")); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    x = ss.resample_poly(x, 16000, sr).astype(np.float32)
    segs, _ = m.transcribe(x, language='gu', word_timestamps=True)
    heard = [round(float(v.start), 2) for s in segs for v in s.words]
    words = ln['gu'].split()
    if not heard: heard = [0.0]
    if abs(len(heard) - len(words)) > .45 * len(words):
        bad += 1; print(f"WARN {ln['id']}: script has {len(words)} words, the clip has {len(heard)}; check the split")
    # place script words on heard onsets (linear map when the counts differ)
    idx = np.linspace(0, len(heard) - 1, len(words)).round().astype(int)
    out[ln['id']] = [{'w': wd_, 't': heard[i]} for wd_, i in zip(words, idx)]
json.dump(out, open(wd / 'vo' / 'words.json', 'w'), ensure_ascii=False, indent=1)
print('wordtime ok', len(out), 'lines,', bad, 'warnings')
