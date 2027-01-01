"""Charan Kanya audio: voice take (untouched, word for word) + a very low music bed ducked under the voice + a few CC0 effects in the gaps.
python3 mix.py  ->  mix.wav (48 kHz stereo, 50.8 s)"""
import numpy as np, soundfile as sf, scipy.signal as ss, os
H = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(H, '..', '_library'); SR = 48000; DUR = 50.8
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
mus = load(os.path.join(LIB, 'music', 'otlo-culture.wav'))[:len(out)]
env = np.abs(vo); win = int(.25 * SR); env = np.convolve(env, np.ones(win) / win, 'same'); env = np.pad(env, (0, max(0, len(out) - len(env))))[:len(out)]
speaking = np.clip(env / (env.max() * .08), 0, 1)
duck = 0.11 * (1 - .45 * speaking); duck = np.convolve(duck, np.ones(win) / win, 'same')
mus = mus * duck[:len(mus)]; mus[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR)); fo = int(1.4 * SR); mus[-fo:] *= np.linspace(1, 0, fo)
out[:len(mus)] += mus
sfx = lambda n, g: load(os.path.join(LIB, 'sfx', n), g)
roar = sfx('roar.wav', 1.0); roar = roar / np.abs(roar).max()
put(roar * .55, 8.02, fade_out_at=8.95, fade=.35)          # after "સાવજ!", before the next line
put(roar * .32, 17.95, fade_out_at=18.5, fade=.2)          # a growl between lines 3 and 4
put(roar * .22, 22.6, fade_out_at=23.25, fade=.25)         # an echo from the hills
put(sfx('impact_2.wav', .5), 7.3)                          # સાવજ! lands
put(sfx('whoosh.wav', .4), 18.3)                           # whip-pan: ક્યાં ક્યાં?
put(sfx('swish.wav', .35), 30.8)                           # the stick goes up
put(sfx('impact.wav', .45), 32.95, fade_out_at=34.2)       # ત્રાડ
put(sfx('whoosh_2.wav', .35), 39.25)                       # it runs
put(sfx('pop.wav', .25), 40.85); put(sfx('pop_2.wav', .2), 41.0)   # confetti
put(load(os.path.join(H, '..', '..', 'toolkit', 'runtime', 'brand2', 'otlo-sonic-logo.wav'), .3), 49.2)
out[:len(vo)] += vo
peak = np.abs(out).max(); out = out / peak * .89 if peak > .89 else out
sf.write(os.path.join(H, 'mix.wav'), np.stack([out, out], 1), SR)
print('mix.wav', round(len(out) / SR, 2), 's, peak', round(float(np.abs(out).max()), 3))
