#!/usr/bin/env python3
"""Cover check (Studio 4.0 §5b, Saumya 26 Dec 2026). Usage: cover_check.py <work dir>
The cover is a separate deliverable: <dir>/cover.jpg, 1080x1920, designed for the grid and the Reels tab.
Checks size and aspect, that it is NOT the video's first frame, and writes <dir>/cover_check.jpg with the views
Instagram shows (Reels tab 9:16, profile grid 3:4 = y 240-1680, feed 4:5 = y 285-1635, each at phone size) for review."""
import sys, subprocess, pathlib
from PIL import Image, ImageChops, ImageStat, ImageDraw
d = pathlib.Path(sys.argv[1]); c = d / 'cover.jpg'; bad = []
if not c.exists(): print('FAIL\n- no cover.jpg'); sys.exit(1)
im = Image.open(c).convert('RGB')
if im.size != (1080, 1920): bad.append(f'cover is {im.size}, needs 1080x1920')
im = im.resize((1080, 1920))
reel = d / 'reel.mp4'
if reel.exists():
    f0 = d / '.frame0.png'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(reel), '-frames:v', '1', str(f0)], check=False)
    if f0.exists():
        a = Image.open(f0).convert('L').resize((108, 192)); b = im.convert('L').resize((108, 192))
        diff = sum(ImageStat.Stat(ImageChops.difference(a, b)).mean)
        f0.unlink()
        if diff < 12: bad.append(f'cover looks like the video first frame (diff {diff:.1f}); design it separately')
views = [('Reels tab 9:16', im), ('Grid 3:4', im.crop((0, 240, 1080, 1680))), ('Feed 4:5', im.crop((0, 285, 1080, 1635)))]
W = 20 + sum(int(v.width * 480 / v.height) + 20 for _, v in views) + 190; sheet = Image.new('RGB', (W, 560), 'white'); x = 20
dr = ImageDraw.Draw(sheet)
for name, v in views:
    r = v.resize((int(v.width * 480 / v.height), 480)); sheet.paste(r, (x, 50)); dr.text((x, 20), name, fill='black'); x += r.width + 20
small = im.crop((0, 240, 1080, 1680)).resize((150, 200)); sheet.paste(small, (W - 170, 50)); dr.text((W - 170, 20), '150 px grid', fill='black')
sheet.save(d / 'cover_check.jpg', quality=90)
print('OK (now look at cover_check.jpg: headline readable at 150 px, subject and text inside the grid crop)' if not bad else 'FAIL\n- ' + '\n- '.join(bad))
sys.exit(1 if bad else 0)
