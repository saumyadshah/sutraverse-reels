"""Cut the Blender shots to the voice: writes img/bg.mp4 (1080x1920, 30 fps). Run after vo/ and img/3d_superfm.mp4 exist."""
import subprocess, json, sys
C = [0, 4.04, 10.91, 22.31, 25.88, 37.23, 40.9, 54.55, 65.16, 80.22, 92.7, 107.82, 110.66, 117.35, 121.7]
END = float(sys.argv[1]) if len(sys.argv) > 1 else 124.1
# (source or None for black, start, length, speed)
segs = [
 ("3d_studio", 0, C[1], 1.0),
 (None, 0, C[2] - C[1], 1.0),                      # premiere pass photo covers
 ("3d_superfm", 0, 4.5, 1.0),
 ("3d_phones", 0, C[3] - C[2] - 4.5, 1.0),
 ("3d_dark", 0, C[4] - C[3], 3.37 / (C[4] - C[3])),
 ("3d_dusty", 0, 6.8, 1.0),
 ("3d_reunion", 0, C[5] - C[4] - 6.8, 1.0),
 (None, 0, C[7] - C[5], 1.0),                      # still + story curve cover
 ("3d_reunion", 0, C[8] - C[7], 5.5 / (C[8] - C[7])),   # message over the ON AIR reunion, slowed
 (None, 0, C[11] - C[8], 1.0),                     # cast cards over a blurred still
 ("3d_cinema", 0, END - C[11], 0.6),               # verdict: the cinema hall, poster on screen
]
ins, fc = [], []
for i, (src, a, d, sp) in enumerate(segs):
    if src is None:
        fc.append(f"color=c=0x060506:s=1080x1920:r=30:d={d:.3f},format=yuv420p[v{i}]")
    else:
        ins += ["-i", f"img/{src}.mp4"]; k = len(ins) // 2 - 1
        fc.append(f"[{k}:v]setpts=(PTS-STARTPTS)/{sp},fps=30,scale=1080:1920,tpad=stop_mode=clone:stop_duration=30,"
                  f"trim=duration={d:.3f},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-c:v", "libx264", "-crf", "17",
                "-pix_fmt", "yuv420p", "-r", "30", "img/bg.mp4"], check=True)
print("bg.mp4", sum(s[2] for s in segs))
