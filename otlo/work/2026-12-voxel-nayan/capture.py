"""Capture frames from the voxel Three.js scene with headless Chromium.
python3 capture.py still <out.png> [query]      | python3 capture.py frames <outdir> <t0> <t1> [fps] [query]"""
import asyncio, sys, os, http.server, threading, functools, base64
from playwright.async_api import async_playwright
WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web')

def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=WEB)
    h.log_message = lambda *a: None
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h); threading.Thread(target=s.serve_forever, daemon=True).start(); return s.server_address[1]

async def main():
    mode = sys.argv[1]; port = serve()
    q = sys.argv[3] if mode == 'still' and len(sys.argv) > 3 else (sys.argv[6] if mode == 'frames' and len(sys.argv) > 6 else '')
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.on('console', lambda m: print('[page]', m.text) if m.type in ('error', 'warning') else None)
        pg.on('pageerror', lambda e: print('[pageerror]', e))
        await pg.goto(f'http://127.0.0.1:{port}/index.html?{q}')
        await pg.wait_for_function('window.READY === true', timeout=300000)
        if mode == 'still':
            t = float(os.environ.get('T', '0'))
            await pg.evaluate(f'window.renderAtTime({t})')
            data = await pg.evaluate("document.querySelector('canvas').toDataURL('image/png')")
            open(sys.argv[2], 'wb').write(base64.b64decode(data.split(',')[1]))
        else:
            out, t0, t1 = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); fps = float(sys.argv[5]) if len(sys.argv) > 5 else 30
            os.makedirs(out, exist_ok=True); n0, n1 = round(t0 * fps), round(t1 * fps)
            for n in range(n0, n1):
                await pg.evaluate(f'window.renderAtTime({n / fps})')
                data = await pg.evaluate("document.querySelector('canvas').toDataURL('image/jpeg', 0.93)")
                open(os.path.join(out, f'f_{n:05d}.jpg'), 'wb').write(base64.b64decode(data.split(',')[1]))
                if n % 30 == 0: print('frame', n, flush=True)
        await b.close()
asyncio.run(main())
