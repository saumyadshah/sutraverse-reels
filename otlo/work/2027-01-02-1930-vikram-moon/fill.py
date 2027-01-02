"""Fill comp.tpl.html -> comp.html: image slots, India state paths, window.WT = absolute word onsets (vo/words.json)."""
import json, re, wave, pathlib
d = pathlib.Path(__file__).parent; S = json.load(open(d/'script.json')); W = json.load(open(d/'vo/words.json'))
t = 0; L = {}
for ln in S['lines']:
    t += float(ln.get('pre', 0)); w = wave.open(str(d/'vo'/f"{ln['id']}.wav")); n = w.getnframes()/w.getframerate(); L[ln['id']] = t; t += n
s = (d/'comp.tpl.html').read_text()
svg = (d/'img/india.svg').read_text()
P = {m[1]: m[2] for m in re.finditer(r'<path[^>]*id="(\w+)"[^>]*\sd="([^"]*)"', svg)}
paths = ''.join(f'<path id="s{k.upper()}" d="{P[k]}" fill="#F26A21" fill-opacity="0" stroke="#F2A521" stroke-width="1.5" stroke-opacity="0"/>' for k in ('gj', 'kl'))
church = ('<svg viewBox="0 0 440 330" style="width:100%;height:100%;background:#123A4A"><g fill="none" stroke="#F6EEDF" stroke-width="6" stroke-linejoin="round">'
          '<path d="M90 280 V170 L170 110 L250 170 V280 Z"/><path d="M250 280 V120 H320 V280"/><path d="M250 120 L285 80 L320 120"/>'
          '<path d="M285 80 V50 M272 62 H298"/><path d="M150 280 V225 A20 20 0 0 1 190 225 V280"/><circle cx="170" cy="165" r="16"/>'
          '<path d="M40 280 H400" stroke-opacity=".5"/></g><text x="24" y="318" font-family="Inter" font-weight="700" font-size="15" letter-spacing="2" fill="#CFE3E0">ILLUSTRATION · NOT THE REAL FACADE</text></svg>')
ph = lambda f: f'<img class="ph" src="img/{f}.jpg" alt="">'
sub = {'PH_PRL': ph('prl'), 'PH_ATIRA': ph('atira'), 'PH_IIM': ph('iim'), 'PH_DARPANA': ph('darpana'), 'PATHS': paths, 'CH_IMG': church, 'CR_CH': '',
       'CR_PORTRAIT': 'PORTRAIT: ISRO, VIA WIKIMEDIA COMMONS',
       'CR_CARDS': 'PHOTOS / COMMONS: JAIMIL JOSHI CC BY-SA 3.0 · SRIKEIT CC BY-SA 3.0 · PERSPECTIVES, IIM-A CC BY-SA 4.0 · JIGNESHNAT CC BY-SA 4.0'}
s = re.sub(r'\{\{([A-Z_]+)\}\}', lambda m: sub[m[1]], s)
wt = {k: {re.sub(r"[,.?!'\":]", '', x['w']): round(L[k] + x['t'], 3) for x in v} for k, v in W.items()}
s = s.replace('<!--BUILD-->', '<!--BUILD-->\nwindow.WT = ' + json.dumps(wt, ensure_ascii=False) + ';', 1)
(d/'comp.html').write_text(s); print('filled', {k: round(v, 2) for k, v in L.items()}, 'end', round(t, 2))
