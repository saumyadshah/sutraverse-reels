"""Photos -> img/bg.mp4, one purposeful move per saying, cut to the voice. Usage: make_bg.py <end seconds>"""
import subprocess, sys, json
C = [0, 5.31, 10.61, 15.49, 18.51, 23.36, 31.23]
END = float(sys.argv[1])
# (photo, move): up = crane up, in = push in, out = pull back, right = lateral track
segs = [("sunrise", "up"), ("window", "in"), ("drop", "in"), ("mango", "up"), ("walk", "right"), ("spider", "in"), ("sunrise", "out")]
bounds = C + [END]
ins, fc = [], []
for i, (ph, mv) in enumerate(segs):
    d = bounds[i + 1] - bounds[i]; n = max(2, round(d * 30))
    ins += ["-loop", "1", "-framerate", "30", "-t", f"{d:.3f}", "-i", f"img/{ph}.jpg"]
    # cover-fit into 2160x3840 then move a 1080x1920-equivalent window (zoompan works on the big frame)
    base = "scale=2376:4224:force_original_aspect_ratio=increase,crop=2376:4224,setsar=1"
    if mv == "in":   z, x, y = f"1.0+0.12*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif mv == "out": z, x, y = f"1.12-0.12*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif mv == "up":  z, x, y = "1.08", "iw/2-(iw/zoom/2)", f"(ih-ih/zoom)*(1-on/{n})"
    else:             z, x, y = "1.08", f"(iw-iw/zoom)*on/{n}", "ih/2-(ih/zoom/2)"
    fc.append(f"[{i}:v]{base},zoompan=z='{z}':x='{x}':y='{y}':d=1:s=1080x1920:fps=30,trim=duration={d:.3f},setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
# 0.3 s crossfades between sayings would shift cuts; hard cuts land exactly on the numbers instead
fc.append("".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-c:v", "libx264", "-crf", "17",
                "-g", "30", "-pix_fmt", "yuv420p", "-r", "30", "img/bg.mp4"], check=True)
print("bg.mp4", END)
