import sys, pathlib, asyncio
HERE = pathlib.Path(__file__).parent; sys.path.insert(0, str(HERE.parents[1] / 'toolkit' / 'characters'))
from jesal_toral import jesal, toral, svg

html = f'''<!doctype html><html lang="gu"><head><meta charset="utf-8"><link rel="stylesheet" href="../../toolkit/runtime/otlo2.css">
<style>html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#140c22}}
.p{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}}
.sh{{position:absolute;left:0;right:0;top:980px;bottom:0;background:linear-gradient(180deg,rgba(20,12,34,0),rgba(20,12,34,.94) 42%)}}
.k{{position:absolute;left:80px;top:1120px;padding:10px 24px 6px;border-radius:10px;background:#C8462B;color:#fff;font:600 40px/1.2 'Anek Gujarati'}}
.k span{{font:700 28px 'Inter';letter-spacing:3px;margin-left:10px}}
.h1{{position:absolute;left:76px;top:1200px;font:760 180px/1.08 'Anek Gujarati';font-stretch:86%;color:#FFC857;white-space:nowrap;text-shadow:0 8px 30px rgba(0,0,0,.7)}}
.h2{{position:absolute;left:80px;top:1405px;font:760 84px/1.15 'Anek Gujarati';font-stretch:86%;color:#F6EEDF;white-space:nowrap}}
.en{{position:absolute;left:84px;top:1525px;font:700 28px 'Inter';letter-spacing:4px;color:#F3E6CC}}
.tg{{position:absolute;right:70px;top:310px;padding:6px 16px;border-radius:8px;background:rgba(15,10,25,.8);font:700 22px 'Inter';letter-spacing:3px;color:#FFC857}}</style></head><body>
<img class="p" src="img/v2/force.png"><div class="sh"></div>
<div class="k">લોકકથા<span>KUTCH LEGEND</span></div>
<div class="h1">જેસલ–તોરલ</div>
<div class="h2">જેને કોઈ રાજા ન રોકી શક્યો…</div>
<div class="en">THE OUTLAW STOPPED BY ONE WOMAN'S BHAJAN</div>
<div class="tg">ચિત્રાંકન · ILLUSTRATED</div>
</body></html>'''
(HERE / 'cover.html').write_text(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920}); await pg.goto('file://' + str(HERE / 'cover.html'))
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(900); await pg.screenshot(path=str(HERE / 'thumb.png')); await b.close()
asyncio.run(main())
