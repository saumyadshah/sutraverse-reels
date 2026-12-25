"""Parallax layers for the Canva paintings: fg_<id>.png (rembg cut-out of the characters) and bg_<id>.jpg (subject
painted out with OpenCV inpaint so small parallax moves never show a ghost)."""
import sys, pathlib, numpy as np, cv2
from PIL import Image
from rembg import remove, new_session
d = pathlib.Path(__file__).parent / 'img' / 'v2'
sess = new_session('isnet-general-use')
for i in ['closeup', 'ride', 'toral', 'force', 'disguise', 'confess', 'saint']:
    im = Image.open(d / f'{i}.png').convert('RGB')
    cut = remove(im, session=sess, post_process_mask=True)
    a = np.array(cut)[:, :, 3]
    a = cv2.GaussianBlur(a, (0, 0), 1.2); rgba = np.dstack([np.array(im), a]); Image.fromarray(rgba).save(d / f'fg_{i}.png')
    m = (a > 40).astype(np.uint8) * 255; m = cv2.dilate(m, np.ones((25, 25), np.uint8))
    small = cv2.resize(np.array(im)[:, :, ::-1], (540, 960)); ms = cv2.resize(m, (540, 960))
    bg = cv2.inpaint(small, ms, 9, cv2.INPAINT_TELEA); bg = cv2.resize(bg, (1080, 1920), interpolation=cv2.INTER_CUBIC)
    full = np.array(im)[:, :, ::-1].copy(); mm = cv2.GaussianBlur(m, (0, 0), 6)[:, :, None] / 255.
    out = (bg * mm + full * (1 - mm)).astype(np.uint8); cv2.imwrite(str(d / f'bg_{i}.jpg'), out, [cv2.IMWRITE_JPEG_QUALITY, 93])
    print(i, 'fg coverage %.0f%%' % ((a > 40).mean() * 100))
