"""OTLO photo upscaler (17 Dec 2026). Free and local: Real-ESRGAN x4plus weights (BSD-3, xinntao) run through spandrel
on CPU, tiled. Usage: upscale.py <reel_dir>  -> every image in <reel_dir>/img whose long side is under 1400 px is upscaled
x4 then resized so its long side is 2000 px. The original is kept in <reel_dir>/img/orig/. Logs to <reel_dir>/img/upscale_log.txt.
Skips images that already have an original kept (so a re-run costs nothing). Never upscales logos/posters smaller than 120 px."""
import sys, pathlib, urllib.request
import numpy as np
from PIL import Image

W_URL = "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth"
CACHE = pathlib.Path.home() / ".cache/otlo/RealESRGAN_x4plus.pth"
LONG, TARGET, TILE, PAD = 1400, 2000, 256, 16

def model():
    import torch, spandrel
    if not CACHE.exists():
        CACHE.parent.mkdir(parents=True, exist_ok=True); urllib.request.urlretrieve(W_URL, CACHE)
    m = spandrel.ModelLoader().load_from_file(str(CACHE)).eval()
    torch.set_num_threads(4); return m

def up(m, img):
    import torch
    a = np.asarray(img.convert("RGB"), np.float32) / 255.0; h, w, _ = a.shape; s = 4
    out = np.zeros((h * s, w * s, 3), np.float32)
    with torch.no_grad():
        for y in range(0, h, TILE):
            for x in range(0, w, TILE):
                y0, x0 = max(y - PAD, 0), max(x - PAD, 0); y1, x1 = min(y + TILE + PAD, h), min(x + TILE + PAD, w)
                t = torch.from_numpy(a[y0:y1, x0:x1].transpose(2, 0, 1)).unsqueeze(0)
                r = m(t).squeeze(0).clamp(0, 1).numpy().transpose(1, 2, 0)
                ty, tx = (y - y0) * s, (x - x0) * s; hh, ww = min(TILE, h - y) * s, min(TILE, w - x) * s
                out[y * s:y * s + hh, x * s:x * s + ww] = r[ty:ty + hh, tx:tx + ww]
    return Image.fromarray((out * 255 + .5).astype(np.uint8))

def main():
    d = pathlib.Path(sys.argv[1]) / "img"; orig = d / "orig"; log = open(d / "upscale_log.txt", "a"); m = None
    for p in sorted(d.iterdir()):
        if p.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp") or (orig / p.name).exists(): continue
        im = Image.open(p); w, h = im.size
        if max(w, h) >= LONG or min(w, h) < 120: continue
        try:
            m = m or model(); big = up(m, im); k = TARGET / max(big.size)
            big = big.resize((round(big.width * k), round(big.height * k)), Image.LANCZOS)
            orig.mkdir(exist_ok=True); p.rename(orig / p.name)
            if im.mode == "RGBA": big.putalpha(im.getchannel("A").resize(big.size, Image.LANCZOS))
            big.save(p, quality=92) if p.suffix.lower() in (".jpg", ".jpeg") else big.save(p)
            print("UP", p.name, f"{w}x{h} -> {big.width}x{big.height}", file=log, flush=True)
        except Exception as e:
            print("FAIL", p.name, repr(e)[:300], file=log, flush=True)
main()
