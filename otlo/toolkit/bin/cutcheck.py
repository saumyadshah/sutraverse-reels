# OTLO v5 gate: scans a page every 0.1 s (design clock, window.render + window.DUR) for any visible text that is off-stage or clipped by an overflow box. Must print no findings. Usage: python3 cutcheck.py file:///abs/path/page.html
# every 3rd frame: find text elements whose rendered box is partially outside the stage or clipped by an ancestor with overflow
import asyncio, sys
from playwright.async_api import async_playwright
JS = '''(() => { const out = []; const els = [...document.querySelectorAll('body *')].filter(e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()));
 for (const e of els) { const cs = getComputedStyle(e); if (+cs.opacity === 0) continue; let op = 1, a = e; while (a && a !== document.body) { op *= +getComputedStyle(a).opacity; a = a.parentElement; } if (op < 0.35) continue;
   const r = e.getBoundingClientRect(); if (r.width < 2) continue;
   if (r.left < -2 || r.right > 1082 || r.top < -2 || r.bottom > 1922) out.push(['offstage', e.textContent.trim().slice(0, 20)]);
   let p = e.parentElement; while (p && p !== document.body) { const pc = getComputedStyle(p); if (pc.overflow !== 'visible') { const q = p.getBoundingClientRect(); if (r.left < q.left - 1 || r.right > q.right + 1 || r.top < q.top - 1 || r.bottom > q.bottom + 1) { out.push(['clipped', e.textContent.trim().slice(0, 20)]); break; } } p = p.parentElement; } }
 return out; })()'''
async def m(url):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto(url, wait_until='domcontentloaded'); await pg.wait_for_timeout(800); dur = await pg.evaluate('window.DUR || (window.ORIG ? window.ORIG[window.ORIG.length-1][1] : 0)'); bad = {}
        t = 0.0
        while t < dur:
            await pg.evaluate(f'window.render({t})'); r = await pg.evaluate(JS)
            for k in r: bad.setdefault(tuple(k), []).append(round(t, 1))
            t += 0.1
        for k, v in bad.items(): print(k, v[:6], len(v))
        print('checked', round(dur / .1), 'moments'); await b.close()
asyncio.run(m(sys.argv[1]))
