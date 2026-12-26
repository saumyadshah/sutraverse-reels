"""Original music bed for the Viksit Gujarat entry (composed in code for this Reel; no samples, no third-party audio).
Tanpura-style drone on D (Sa) with jawari buzz, slow santoor-like plucks in a Yaman-flavoured scale for the stepwell half,
and from the skyline (line s4) a warm rising string pad and a soft low frame-drum pulse. 48 kHz stereo WAV.
Usage: python3 music.py <times.json> <out.wav>"""
import sys, json, numpy as np, wave
T = json.load(open(sys.argv[1])); out = sys.argv[2]
SR = 48000; DUR = T["end"] + 3.4; N = int(DUR * SR); t = np.arange(N) / SR
rng = np.random.default_rng(7)
SA = 146.83
def env_ad(n, a, d):
    x = np.arange(n) / SR; return np.minimum(1, x / max(a, 1e-4)) * np.exp(-x / d)
L = np.zeros(N); R = np.zeros(N)
def add(sig, at, pan=0.0, g=1.0):
    i = int(at * SR); j = min(N, i + len(sig)); s = sig[:j - i] * g
    L[i:j] += s * np.sqrt(0.5 * (1 - pan)); R[i:j] += s * np.sqrt(0.5 * (1 + pan))

# 1. tanpura: Pa - Sa' - Sa' - Sa cycle every 4.8 s, each string rich in harmonics with a slow-moving 'jawari' brightness
def tanpura_string(f, n):
    x = np.arange(n) / SR; s = np.zeros(n)
    bright = 0.55 + 0.45 * np.sin(2 * np.pi * 0.35 * x + rng.uniform(0, 6))
    for h in range(1, 18):
        amp = (1 / h ** 1.1) * (bright if h > 3 else 1.0)
        s += amp * np.sin(2 * np.pi * f * h * (1 + 0.0004 * rng.standard_normal()) * x + rng.uniform(0, 6))
    return s * np.minimum(1, x / 0.02) * np.exp(-x / 3.2) * np.minimum(1, (x[-1] - x) / 0.8)
cyc = 4.8; pat = [SA * 1.5 / 2, SA, SA, SA / 2]
k = 0; at = 0.0
while at < DUR:
    f = pat[k % 4]; add(tanpura_string(f, int(5.5 * SR)), at, pan=(-0.35, 0.2, 0.3, -0.1)[k % 4], g=0.05); at += cyc / 4; k += 1

# 2. santoor-like plucks (hammered, two detuned strings, fast decay), slow phrases in Yaman: S R G M# P D N
scale = [1, 9 / 8, 5 / 4, 45 / 32, 3 / 2, 5 / 3, 15 / 8, 2]
def pluck(f, n=int(2.6 * SR)):
    x = np.arange(n) / SR; s = np.zeros(n)
    for det in (1.0, 1.0025):
        for h, a in ((1, 1), (2, .5), (3, .28), (4, .12), (5, .06)):
            s += a * np.sin(2 * np.pi * f * det * h * x) * np.exp(-x * (1.6 + h * 0.9))
    return s * np.minimum(1, x / 0.002)
phr = [(0, 4), (0.6, 5), (1.2, 7), (2.0, 6), (3.4, 4), (4.0, 3), (4.6, 2), (5.6, 4),
       (7.4, 4), (8.0, 5), (8.6, 6), (9.2, 7), (10.4, 5), (11.6, 4), (12.2, 2), (13.0, 0)]
start = 0.6
for rep in range(2):          # stepwell half: phrases through s1..s3
    for dt, deg in phr:
        tt = start + rep * 11.5 + dt
        if tt < T["s4"][0] - 0.5:
            add(pluck(SA * 2 * scale[deg]), tt, pan=0.25 * np.sin(deg), g=0.06)

# 3. from the skyline: warm pad (saw-ish stack, slow attack) rising Sa -> Pa -> Sa', and a soft low pulse
s4 = T["s4"][0]
def pad(fr, n):
    x = np.arange(n) / SR; s = np.zeros(n)
    for det in (-0.004, 0, 0.005):
        for h in range(1, 9):
            s += (1 / h) * np.sin(2 * np.pi * fr * (1 + det) * h * x + h)
    a = np.minimum(1, x / 2.5); r = np.minimum(1, (x[-1] - x) / 2.0)
    return s * a * r
for at_, fr_, d_ in ((s4, SA, 7.5), (s4 + 6, SA * 4 / 3, 7.0), (s4 + 12, SA * 3 / 2, 8.0), (s4 + 19, SA * 2, DUR - (s4 + 19))):
    if at_ < DUR: add(pad(fr_, int(max(1, d_) * SR)), at_, pan=0, g=0.012)
def dhum(n=int(1.2 * SR)):
    x = np.arange(n) / SR; f = 62 + 40 * np.exp(-x * 18)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 4.5)
b = s4 + 1.0
while b < T["end"] + 1.5:
    add(dhum(), b, g=0.10); b += 2.4

# 4. final: everything swells gently into the end card, then a last santoor Sa
fade = np.ones(N); e0 = T["end"]; fade[t > e0 + 2.4] = np.clip(1 - (t[t > e0 + 2.4] - e0 - 2.4) / 1.0, 0, 1)
add(pluck(SA * 2), T["s7"][0] + 0.3, g=0.08); add(pluck(SA * 3), T["s7"][0] + 0.32, g=0.05)
L *= fade; R *= fade
m = max(np.abs(L).max(), np.abs(R).max()); L /= m * 1.12; R /= m * 1.12
data = (np.stack([L, R], 1) * 32767).astype(np.int16)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())
print("music", out, round(DUR, 2), "s")
