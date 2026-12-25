#!/usr/bin/env python3
"""OTLO Studio 4.0 · depth_cam: a still photo or photoreal image -> a directed 2.5D camera shot (MP4), free and on CPU.

How: Depth Anything V2 Small (Apache-2.0) estimates depth -> the subject is cut out on its depth edge ->
the background behind it is filled by LaMa (Apache-2.0, ONNX) so the move never shows a ghost -> each layer
moves by its depth (near layers move more) while a virtual camera pushes, dollies or cranes; optional rack focus blurs
the far layer. Output: H.264 1080x1920 at 30 fps, ready to sit in a HyperFrames comp as a <video>.

usage: python3 depth_cam.py IN.png OUT.mp4 --move push|pull|dolly-left|dolly-right|crane-up|crane-down
         [--dur 4.0] [--strength 1.0] [--focus 0.5,0.45] [--rack near|far] [--zoom 1.12]
       --focus = the point the camera frames (fractions of width, height); --strength scales the parallax.
Models download once from Hugging Face (Depth-Anything-V2-Small-hf, Carve/LaMa-ONNX) and are cached."""
import argparse, subprocess, numpy as np, cv2
from PIL import Image

W, H, FPS = 1080, 1920, 30

def depth_map(img):
    from transformers import pipeline
    dp = pipeline('depth-estimation', model='depth-anything/Depth-Anything-V2-Small-hf', device='cpu')
    d = np.array(dp(Image.fromarray(img))['depth'].resize((img.shape[1], img.shape[0]))).astype(np.float32)
    d = cv2.GaussianBlur(d, (0, 0), 3)
    return (d - d.min()) / max(1e-6, d.max() - d.min())          # 1 = nearest

def lama_fill(img, mask):
    """fill mask>0 with LaMa at 512 px, paste back only inside the (feathered) mask"""
    from huggingface_hub import hf_hub_download
    import onnxruntime as ort
    sess = ort.InferenceSession(hf_hub_download('Carve/LaMa-ONNX', 'lama_fp32.onnx'))
    im = cv2.resize(img, (512, 512), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.
    m = (cv2.resize(mask, (512, 512), interpolation=cv2.INTER_NEAREST) > 127).astype(np.float32)
    out = sess.run(None, {'image': im.transpose(2, 0, 1)[None], 'mask': m[None, None]})[0][0].transpose(1, 2, 0)
    out = np.clip(out if out.max() > 1.5 else out * 255, 0, 255).astype(np.uint8)
    out = cv2.resize(out, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC)
    a = cv2.GaussianBlur(mask, (0, 0), 6).astype(np.float32)[..., None] / 255.
    return (out * a + img * (1 - a)).astype(np.uint8)

def build_layers(img, d):
    """two clean planes: the subject (nearer than an Otsu split of the depth) and a LaMa-filled background plate.
    (A three-way split put parts of one figure on two planes, which shows as a ghost when they move apart.)"""
    d8 = (d * 255).astype(np.uint8)
    thr, _ = cv2.threshold(d8, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    near = (d8 >= thr).astype(np.uint8) * 255
    n, lab, st, _ = cv2.connectedComponentsWithStats(near)                     # keep large regions only
    keep = np.zeros_like(near)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 0.01 * near.size: keep[lab == i] = 255
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    bg = lama_fill(img, cv2.dilate(keep, np.ones((41, 41), np.uint8)))
    return [(bg, np.full(d.shape, 255, np.uint8), .2), (img, cv2.GaussianBlur(keep, (0, 0), 2.5), 1.0)]

MOVES = {'push': (0, 0, 1.0, 1.10), 'pull': (0, 0, 1.10, 1.0), 'dolly-left': (60, 0, 1.06, 1.06),
         'dolly-right': (-60, 0, 1.06, 1.06), 'crane-up': (0, 70, 1.06, 1.08), 'crane-down': (0, -70, 1.08, 1.06)}

def render(inp, outp, move='push', dur=4.0, strength=1.0, focus=(.5, .45), rack=None, zoom=None):
    img = np.array(Image.open(inp).convert('RGB').resize((W, H), Image.LANCZOS))
    d = depth_map(img); layers = build_layers(img, d)
    dx, dy, z0, z1 = MOVES[move]
    if zoom: z1 = zoom
    fx, fy = focus[0] * W, focus[1] * H
    n = int(round(dur * FPS))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', outp], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / max(1, n - 1); e = t * t * (3 - 2 * t)                        # smoothstep: purposeful, no jolts
        frame = np.zeros((H, W, 3), np.float32)
        for k, (rgb, a, depthw) in enumerate(layers):
            par = 1 + (depthw - .5) * .10 * strength                         # near layers grow and travel more
            s = (z0 + (z1 - z0) * e) * (1 + (par - 1) * e)
            tx = dx * depthw * strength * (e - .5) * 2; ty = dy * depthw * strength * (e - .5) * 2
            M = np.float32([[s, 0, fx - s * fx + tx], [0, s, fy - s * fy + ty]])
            lr = cv2.warpAffine(rgb, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            la = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=255 if k == 0 else 0)
            if rack and k == 0:
                b = 6 * (e if rack == 'near' else 1 - e)
                if b > .3: lr = cv2.GaussianBlur(lr, (0, 0), b)
            al = la.astype(np.float32)[..., None] / 255.
            frame = lr * al + frame * (1 - al)
        ff.stdin.write(frame.clip(0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
    return outp

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('inp'); ap.add_argument('out'); ap.add_argument('--move', default='push', choices=list(MOVES))
    ap.add_argument('--dur', type=float, default=4.0); ap.add_argument('--strength', type=float, default=1.0)
    ap.add_argument('--focus', default='0.5,0.45'); ap.add_argument('--rack', choices=['near', 'far']); ap.add_argument('--zoom', type=float)
    a = ap.parse_args()
    render(a.inp, a.out, a.move, a.dur, a.strength, tuple(float(v) for v in a.focus.split(',')), a.rack, a.zoom)
    print('depth_cam ok', a.out)
