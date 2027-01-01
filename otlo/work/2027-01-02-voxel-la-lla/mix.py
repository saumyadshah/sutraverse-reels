"""Charan Kanya audio: voice take (untouched, word for word) + a very low music bed ducked under the voice + a few CC0 effects in the gaps.
python3 mix.py  ->  mix.wav (48 kHz stereo, 50.8 s)"""
import numpy as np, soundfile as sf, scipy.signal as ss, os
H = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(H, '..', '_library'); SR = 48000; DUR = 46.6
def load(p, gain=1.0):
    a, sr = sf.read(p, always_2d=True); a = a.mean(1)
    if sr != SR: a = ss.resample_poly(a, SR, sr)
    return a * gain
out = np.zeros(int(DUR * SR))
def put(a, t, fade_out_at=None, fade=.4):
    a = a.copy()
    if fade_out_at is not None:
        n0 = int((fade_out_at - t) * SR); n1 = n0 + int(fade * SR)
        if 0 < n0 < len(a): a[n0:min(n1, len(a))] *= np.linspace(1, 0, min(n1, len(a)) - n0); a[min(n1, len(a)):] = 0
    i = int(t * SR); j = min(len(out), i + len(a)); out[i:j] += a[:j - i]
vo = load(os.path.join(H, 'vo', 'take.wav'))
# music: very low, ducked further while the voice speaks
mus = load(os.path.join(LIB, 'music', 'otlo-garba.wav'))[:len(out)]
env = np.abs(vo); win = int(.25 * SR); env = np.convolve(env, np.ones(win) / win, 'same'); env = np.pad(env, (0, max(0, len(out) - len(env))))[:len(out)]
speaking = np.clip(env / (env.max() * .08), 0, 1)
base = np.where(np.arange(len(out)) / SR > 25.2, .15, .09); duck = base * (1 - .4 * speaking); duck = np.convolve(duck, np.ones(win) / win, 'same')
mus = mus * duck[:len(mus)]; mus[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR)); fo = int(1.4 * SR); mus[-fo:] *= np.linspace(1, 0, fo)
out[:len(mus)] += mus
sfx = lambda n, g: load(os.path.join(LIB, 'sfx', n), g)
for t in [2.2, 4.6, 7.0, 9.1, 12.75, 14.8, 16.8, 19.5, 20.6, 21.75]: put(sfx('pop.wav', .22), t)      # each word pops in
for t in [2.88, 5.94, 11.66, 13.6, 15.84, 17.8, 20.58]: put(sfx('whoosh_2.wav', .18), t - .1)          # cuts between objects
put(sfx('thud.wav', .35), 0.42)                                                                        # jaggery lands
put(sfx('thud_2.wav', .3), 4.35); put(sfx('clap.wav', .2), 4.85, fade_out_at=5.8)                     # kick, goal!
put(sfx('buzz.wav', .3), 10.0, fade_out_at=10.6); put(sfx('buzz.wav', .22), 31.15, fade_out_at=31.7)  # NO bad words
for t in [16.8, 35.33, 35.9, 36.38, 36.62]: put(sfx('dhol.wav', .35), t, fade_out_at=t + .45, fade=.15)
put(sfx('pour.wav', .3), 19.3, fade_out_at=20.4); put(sfx('pour.wav', .25), 37.85, fade_out_at=38.6)
put(sfx('boing.wav', .2), 12.8); put(sfx('boing_2.wav', .2), 33.3)                                    # hair bounce
put(sfx('pop_2.wav', .25), 24.3); put(sfx('firework.wav', .18), 41.4, fade_out_at=43)               # confetti
put(load(os.path.join(H, '..', '..', 'toolkit', 'runtime', 'brand2', 'otlo-sonic-logo.wav'), .3), 45.3)
out[:len(vo)] += vo
peak = np.abs(out).max(); out = out / peak * .89 if peak > .89 else out
sf.write(os.path.join(H, 'mix.wav'), np.stack([out, out], 1), SR)
print('mix.wav', round(len(out) / SR, 2), 's, peak', round(float(np.abs(out).max()), 3))
