#!/usr/bin/env python3
"""Tighten pauses in per-line takes: trim leading/trailing silence, shrink any inner pause longer than MAX to MAX.
Keeps the performance (no time-stretch). Usage: python3 tighten.py <vo_dir> [max_pause_s=0.42]. Originals kept as *.orig.wav"""
import sys, pathlib, wave, numpy as np
d = pathlib.Path(sys.argv[1]); MAX = float(sys.argv[2]) if len(sys.argv) > 2 else 0.42
for p in sorted(d.glob('s*.wav')):
    if p.name.endswith('.orig.wav'): continue
    orig = p.with_suffix('.orig.wav')
    src = orig if orig.exists() else p
    with wave.open(str(src)) as w: sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    if not orig.exists(): orig.write_bytes(p.read_bytes())
    win = int(sr * .02); n = len(x) // win
    rms = np.sqrt((x[:n * win].reshape(n, win) ** 2).mean(1)); thr = max(rms.max() * 10 ** (-36 / 20), 1)
    voiced = rms > thr
    if not voiced.any(): continue
    a, b = np.argmax(voiced), n - np.argmax(voiced[::-1])
    keep, i, maxw = [], a, int(MAX / .02)
    while i < b:
        if voiced[i]: keep.append(i); i += 1; continue
        j = i
        while j < b and not voiced[j]: j += 1
        gap = list(range(i, j)); keep += gap[:maxw // 2] + gap[len(gap) - (maxw - maxw // 2):] if len(gap) > maxw else gap
        i = j
    y = np.concatenate([x[k * win:(k + 1) * win] for k in keep])
    pad = np.zeros(int(sr * .06)); y = np.concatenate([pad, y, pad])
    with wave.open(str(p), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.clip(-32768, 32767).astype(np.int16).tobytes())
    print(p.name, round(len(x) / sr, 2), '->', round(len(y) / sr, 2))
