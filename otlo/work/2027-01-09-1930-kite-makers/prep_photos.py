"""crop each chosen photo to 9:16 around its subject, upscale small crops with Real-ESRGAN (local weights), save img/<id>.jpg 1080x1920"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / 'toolkit' / 'img'))
from PIL import Image
import esrgan as U
PICK = {'sky': ('scout/cc008.jpg', .5), 'thread': ('scout/ov015.jpg', .62), 'spools': ('scout/cc013.jpg', .55), 'festival': ('scout/ov019.jpg', .62)}
for k, (f, cx) in PICK.items():
    im = Image.open(f).convert('RGB'); w, h = im.size; cw = min(w, int(h * 9 / 16)); ch = int(cw * 16 / 9)
    if ch > h: ch = h; cw = int(h * 9 / 16)
    x0 = int(min(max(cx * w - cw / 2, 0), w - cw)); y0 = (h - ch) // 2
    c = im.crop((x0, y0, x0 + cw, y0 + ch))
    if c.width < 1080: c = U.up(c)
    c.resize((1080, 1920), Image.LANCZOS).save(f'img/{k}.jpg', quality=93); print(k, im.size, '->', c.size)
