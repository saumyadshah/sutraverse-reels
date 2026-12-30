"""Fill comp.tpl.html -> comp.html: {{sN:offset}} = absolute time of line sN + offset; window.WT = absolute word onsets (vo/words.json)."""
import json, re, wave, pathlib
d = pathlib.Path(__file__).parent; S = json.load(open(d/'script.json')); W = json.load(open(d/'vo/words.json'))
t = 0; L = {}
for ln in S['lines']:
    t += float(ln.get('pre', 0)); w = wave.open(str(d/'vo'/f"{ln['id']}.wav")); n = w.getnframes()/w.getframerate(); L[ln['id']] = t; t += n
s = (d/'comp.tpl.html').read_text()
s = re.sub(r'\{\{(s\d+):([\d.]+)\}\}', lambda m: f"{L[m[1]] + float(m[2]):.2f}", s)
wt = {k: {re.sub(r"[,.?!'\"]", '', x['w']): round(L[k] + x['t'], 3) for x in v} for k, v in W.items()}
s = s.replace('<!--BUILD-->', '<!--BUILD-->\nwindow.WT = ' + json.dumps(wt, ensure_ascii=False) + ';', 1)
(d/'comp.html').write_text(s); print('filled', {k: round(v, 2) for k, v in L.items()})
