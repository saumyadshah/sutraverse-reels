#!/usr/bin/env python3
"""Writes comp.html for P1228A-1 from comp.tpl.html, inlining the Middle East map (mideast.json, Natural Earth via world-atlas,
public domain, projected with d3-geo Mercator)."""
import json, pathlib
d = pathlib.Path(__file__).parent
m = json.load(open(d / 'mideast.json'))
s = (d / 'comp.tpl.html').read_text()
P = m['pts']
s = s.replace('%LAND%', m['land']).replace('%SA%', m['countries']['Saudi Arabia'])
for k, (x, y) in P.items():
    s = s.replace(f'%{k}.x%', str(x)).replace(f'%{k}.y%', str(y))
(d / 'comp.html').write_text(s)
print('comp.html', len(s))
