#!/usr/bin/env python3
"""OTLO cutout: remove the background from a photo so the subject can sit IN FRONT of headlines (depth / parallax).
Usage: python3 otlo/toolkit/bin/cutout.py <work_dir> <image_id> [<image_id> ...]
Writes img/<id>_cut.png at the SAME size as img/<id>.jpg (so layers align exactly). Model: rembg isnet-general-use
(downloaded once from GitHub releases into ~/.u2net). Check the result by eye: hair/fur edges, no missing limbs."""
import sys, os
from PIL import Image, ImageFilter
from rembg import remove, new_session
wd, ids = sys.argv[1], sys.argv[2:]
s = new_session('isnet-general-use')
for i in ids:
    src = os.path.join(wd, 'img', i + '.jpg')
    im = Image.open(src).convert('RGB')
    cut = remove(im, session=s, alpha_matting=False)
    a = cut.getchannel('A').filter(ImageFilter.GaussianBlur(0.6))   # soften the matte edge a touch
    cut.putalpha(a)
    out = os.path.join(wd, 'img', i + '_cut.png'); cut.save(out, optimize=True)
    cov = sum(1 for p in a.getdata() if p > 128) / (im.size[0] * im.size[1])
    print(f'{i}: {out} {im.size} subject covers {cov:.0%} of the frame')
