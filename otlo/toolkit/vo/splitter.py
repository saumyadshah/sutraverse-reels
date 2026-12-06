"""Split one single-take recording into its script lines (6 Dec 2026).
Chooses, in order, one pause per line boundary by dynamic programming: close to the expected position (by text
length), longer pauses preferred (sentence ends beat commas), and in dialogue takes a pitch change across the pause is
required exactly where the speaker changes (Charon is far lower than Sulafat/Aoede), so lines never drift."""
import numpy as np

def _f0(seg, rate):
    fr = int(rate * .04); hop = fr // 2; out = []
    if len(seg) < fr: return 0.0
    thr = np.percentile(np.abs(seg), 90) * .3 + 1e-9
    for i in range(0, len(seg) - fr, hop):
        x = seg[i:i + fr]
        if np.sqrt(np.mean(x ** 2)) < thr * .5: continue
        x = x - x.mean(); ac = np.correlate(x, x, 'full')[fr - 1:]
        lo, hi = int(rate / 400), int(rate / 70)
        if hi >= len(ac): continue
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] > .3 * ac[0]: out.append(rate / k)
    return float(np.median(out)) if out else 0.0

def low_ratio(seg, rate):
    """Share of 75-175 Hz energy in 75-1000 Hz: high for the male host (Charon), near zero for the female hosts."""
    if len(seg) < 2048: return None
    S = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2; f = np.fft.rfftfreq(len(seg), 1 / rate)
    return float(S[(f > 75) & (f < 175)].sum() / (S[(f > 75) & (f < 1000)].sum() + 1e-9))

def voice_class(seg, rate):
    """'m' / 'f' by voiced 0.5 s windows (majority), None if unclear."""
    w = int(.5 * rate); votes = []
    for i in range(0, len(seg) - w, w // 2):
        x = seg[i:i + w]
        if np.sqrt(np.mean(x ** 2)) < 300: continue
        r = low_ratio(x, rate); votes.append('m' if r > .15 else 'f')
    if not votes: return None
    m = votes.count('m') / len(votes)
    return 'm' if m >= .6 else 'f' if m <= .4 else None

def cuts(pcm, rate, lines, gaps):
    """pcm: float array; gaps: [(centre_s, length_s)]; returns sorted cut times (len(lines)-1) or None."""
    n = len(lines) - 1
    if n <= 0: return []
    tot = len(pcm) / rate; L = [len(l["gu"]) for l in lines]; exp = np.cumsum(L)[:-1] / sum(L) * tot
    G = sorted(g for g in gaps if .4 < g[0] < tot - .4)
    if len(G) < n: return None
    spk = [l.get("speaker") for l in lines]; dialog = any(spk) and len(set(spk)) > 1
    chg = []
    for c, ln in G:
        a, b = int((c - ln / 2) * rate), int((c + ln / 2) * rate)
        v1, v2 = voice_class(pcm[max(0, a - int(1.2 * rate)):a], rate), voice_class(pcm[b:b + int(1.2 * rate)], rate)
        chg.append(bool(v1 and v2 and v1 != v2))
    def cost(k, j):
        c, ln = G[j]; s = abs(c - exp[k]) - 1.5 * min(ln, 1.0)
        if dialog: s += -4.0 if chg[j] == (spk[k] != spk[k + 1]) else 4.0
        return s
    INF = 1e18; D = np.full((n, len(G)), INF); P = np.zeros((n, len(G)), int)
    for j in range(len(G)): D[0, j] = cost(0, j)
    for k in range(1, n):
        best, arg = INF, -1
        for j in range(len(G)):
            if j > 0 and D[k - 1, j - 1] < best: best, arg = D[k - 1, j - 1], j - 1
            if arg >= 0: D[k, j] = best + cost(k, j); P[k, j] = arg
    j = int(np.argmin(D[n - 1])); out = []
    for k in range(n - 1, -1, -1): out.append(G[j][0]); j = P[k, j]
    return sorted(out)

def verify(pcm, rate, lines, cutlist, gender):
    """Dialogue check: every line must sound like its host's gender ({'A': 'f', 'B': 'm'}). Returns list of problems."""
    edges = [0.0] + list(cutlist) + [len(pcm) / rate]; bad = []
    for k, l in enumerate(lines):
        want = gender.get(l.get("speaker"))
        if not want: continue
        seg = pcm[int(edges[k] * rate):int(edges[k + 1] * rate)]; got = voice_class(seg, rate)
        if got != want and (got or len(seg) / rate >= 2.5):   # an unclear verdict on a full-length line is a fail too
            bad.append(f"{l['id']}: expected {want}, heard {got or 'mixed'}")
    return bad
