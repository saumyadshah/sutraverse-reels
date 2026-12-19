import asyncio,sys,pathlib
from playwright.async_api import async_playwright
d=pathlib.Path(__file__).resolve().parent;o=pathlib.Path(sys.argv[1]);ts=[float(x) for x in sys.argv[2].split(',')]
import subprocess,time
srv=subprocess.Popen([sys.executable,'-m','http.server','8766','--bind','127.0.0.1'],cwd=d/'hf',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files','--use-gl=swiftshader','--enable-unsafe-swiftshader']);g=await b.new_page(viewport={'width':1080,'height':1920})
        g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else None);g.on('pageerror',lambda e:print('E',e))
        await g.goto('http://127.0.0.1:8766/index.html');await g.wait_for_function('!!window.ROAD3D_DRAW',timeout=60000);await g.wait_for_timeout(1500)
        for t in ts:
            await g.evaluate('t=>{void window.__timelines.main.seek(t);window.ROAD3D_DRAW(t)}',t);await g.wait_for_timeout(80);await g.screenshot(path=str(o/f's_{t:05.2f}.jpg'),type='jpeg',quality=85)
        await b.close()
try:asyncio.run(m())
finally:srv.kill()
