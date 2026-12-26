"""Viksit Gujarat competition entry (Saumya Shah, personal) · ONE continuous 3D camera journey, built from scratch:
water at the bottom of a seven-level stepwell (original model after the layout of Rani ki Vav) -> up the steps through the
pillared pavilions -> out into the light, crane over the whole stepwell -> tilt to the horizon where a generic skyline rises at
dusk (towers are invented, not copies of real buildings) -> slow drift toward it.
Timing comes from times.json (voice line starts), so the camera hits each beat on its line.
Modes:  still [preview] F=<frame>   |   animation chunk (env CHUNK/NCHUNK, out dir from env OUT, default frames/)
"""
import sys, os, math, json, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.environ.get("GITHUB_WORKSPACE", os.path.join(HERE, "../../..")), "otlo/toolkit/blender"))
import bpy, bmesh, time
from mathutils import Vector
import lookdev as ld

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
preview = "preview" in argv
still = "still" in argv or preview
FPS = 24
T = json.load(open(os.path.join(HERE, "times.json")))
f = lambda sec: int(round(sec * FPS)) + 1
END = f(T["end"] + 3.2)

ld.reset()
ld.render_setup(res=(270, 480) if preview else ((1080, 1920) if still else (540, 960)),
                samples=12 if preview else (128 if still else 28), noise=0.04 if preview else (0.015 if still else 0.04),
                look="AgX - Medium High Contrast", exposure=0.3, motion_blur=not still, shutter=0.4, fps=FPS, bounces=(5, 3, 2, 6))
S = bpy.context.scene; S.frame_start, S.frame_end = 1, END
res = "1k" if preview else "2k"
stone = ld.pbr("large_sandstone_blocks_01", res=res, scale=2.6)
carve = ld.pbr("large_sandstone_blocks_01", res=res, scale=5.0, name="carve")
statue_m = ld.mat_procedural("statue", (0.62, 0.47, 0.32), (0.80, 0.66, 0.48), scale=14, bump=0.5)

LEVELS, STEP_L, DROP, W = 7, 10.0, 3.0, 9.2
HW = W / 2

def mesh_from(name, bm, mat, uv=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    if uv:
        bpy.context.view_layer.objects.active = o; o.select_set(True)
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cube_project(cube_size=2.0)
        bpy.ops.object.mode_set(mode="OBJECT"); o.select_set(False)
    ld.assign(o, mat); return o

def boxes(name, specs, mat):
    bm = bmesh.new()
    for (sx, sy, sz), (cx, cy, cz) in specs:
        r = bmesh.ops.create_cube(bm, size=1.0)
        for v in r["verts"]:
            v.co.x = v.co.x * sx + cx; v.co.y = v.co.y * sy + cy; v.co.z = v.co.z * sz + cz
    return mesh_from(name, bm, mat)

print("T", '# ---- floor', time.time()); sys.stdout.flush()
# ---- floor: landings + flights
fl = []
for k in range(LEVELS + 1):
    z = -DROP * k; y0 = STEP_L * k
    fl.append(((W, 5.0, 1.0), (0, y0 + 2.5, z - 0.5)))
    if k < LEVELS:
        for i in range(10):
            fl.append(((W, 0.5, 1.0), (0, y0 + 5.0 + 0.5 * i + 0.25, z - 0.3 * (i + 1) - 0.5)))
boxes("Floor", fl, stone)
END_Y = STEP_L * (LEVELS + 1)

print("T", '# ---- walls', time.time()); sys.stdout.flush()
# ---- walls, cornices, niches + a small carved figure in every niche (low relief silhouettes read as sculpture)
wl, nc = [], []
ZB = -DROP * LEVELS - 1.0
FIG = []   # figure placements; built in one go with from_pydata (bmesh ops on one growing mesh are O(n^2))
def figure(_bm, x, y, z, s, side, seed):
    FIG.append((x, y, z, side, seed))
for s in (-1, 1):
    wl.append(((1.2, END_Y + 8, -ZB + 0.6), (s * (HW + 0.6), END_Y / 2 - 2, (ZB + 0.6) / 2)))
    for t in range(LEVELS + 1):
        zc = -DROP * t
        wl.append(((0.5, END_Y + 8, 0.28), (s * (HW - 0.2), END_Y / 2 - 2, zc - 0.14)))
        wl.append(((0.32, END_Y + 8, 0.16), (s * (HW - 0.3), END_Y / 2 - 2, zc - 0.4)))
        wl.append(((0.22, END_Y + 8, 0.10), (s * (HW - 0.25), END_Y / 2 - 2, zc - 0.62)))
    n = 0
    for t in range(LEVELS):
        zc = -DROP * t - 1.75
        y = 0.8
        while y < END_Y + 1:
            nc.append(((0.16, 0.95, 1.9), (s * (HW - 0.08), y, zc)))
            nc.append(((0.10, 0.55, 0.22), (s * (HW - 0.17), y, zc + 1.05)))
            nc.append(((0.10, 0.70, 0.12), (s * (HW - 0.14), y, zc - 0.95)))
            figure(None, s * (HW - 0.2), y, zc - 0.05, 1.0, s, n); n += 1
            y += 1.3
boxes("Walls", wl, carve)
boxes("Niches", nc, carve)
def _sphere(segs=10, rings=7):
    vs = [(0, 0, -1)] + [(math.sin(math.pi * r / rings) * math.cos(2 * math.pi * k / segs), math.sin(math.pi * r / rings) * math.sin(2 * math.pi * k / segs), -math.cos(math.pi * r / rings)) for r in range(1, rings) for k in range(segs)] + [(0, 0, 1)]
    fs = [(0, 1 + (k + 1) % segs, 1 + k) for k in range(segs)]
    for r in range(rings - 2):
        for k in range(segs):
            a_ = 1 + r * segs + k; b_ = 1 + r * segs + (k + 1) % segs
            fs.append((a_, b_, b_ + segs, a_ + segs))
    top = len(vs) - 1; base = 1 + (rings - 2) * segs
    fs += [(base + k, base + (k + 1) % segs, top) for k in range(segs)]
    return vs, fs
SV, SF = _sphere()
V, F_ = [], []
for (x, y, z, side, seed) in FIG:
    rnd = random.Random(seed); lean = rnd.uniform(-0.12, 0.12); arm = rnd.uniform(0.2, 0.55); d = side * 0.06
    for sx, sy, sz, cx, cy, cz in ((0.07, 0.11, 0.11, x - d, y + lean * 0.3, z + 0.62), (0.08, 0.16, 0.30, x - d, y + lean * 0.15, z + 0.22),
                                   (0.07, 0.14, 0.32, x - d, y - lean * 0.2, z - 0.32), (0.05, 0.05, 0.20, x - d, y + 0.2, z + 0.25 + arm * 0.2),
                                   (0.05, 0.05, 0.18, x - d, y - 0.19, z + 0.12), (0.06, 0.2, 0.05, x - d, y, z - 0.62)):
        o_ = len(V)
        V.extend((vx * sx + cx, vy * sy + cy, vz * sz + cz) for vx, vy, vz in SV)
        F_.extend(tuple(i + o_ for i in fc) for fc in SF)
me = bpy.data.meshes.new("Statues"); me.from_pydata(V, [], F_); me.update()
for p in me.polygons: p.use_smooth = True
st_o = bpy.data.objects.new("Statues", me); bpy.context.collection.objects.link(st_o); ld.assign(st_o, statue_m)

print("T", '# ---- pavilions', time.time()); sys.stdout.flush()
# ---- pavilions with carved rings
pv = []
for k in range(1, LEVELS + 1):
    z0 = -DROP * k; yc = STEP_L * k + 2.5
    for st in range(k):
        zs = z0 + DROP * st
        for x in (-HW + 0.45, -1.5, 1.5, HW - 0.45):
            pv.append(((0.62, 0.62, 0.35), (x, yc, zs + 0.175)))
            pv.append(((0.42, 0.42, 1.9), (x, yc, zs + 0.35 + 0.95)))
            for zz in (0.75, 1.0, 1.25, 1.75, 2.05):
                pv.append(((0.5, 0.5, 0.07), (x, yc, zs + zz)))
            pv.append(((0.48, 0.48, 0.3), (x, yc, zs + 1.5)))
            pv.append(((0.56, 0.56, 0.22), (x, yc, zs + 2.36)))
            pv.append(((0.9, 0.36, 0.14), (x, yc, zs + 2.54)))
        pv.append(((W, 0.7, 0.32), (0, yc, zs + 2.77)))
        pv.append(((W, 0.5, 0.1), (0, yc, zs + 2.97)))
boxes("Pavilions", pv, carve)

print("T", '# ---- the well', time.time()); sys.stdout.flush()
# ---- the well and water
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=5.0, depth=26, location=(0, END_Y + 4.5, -DROP * LEVELS + 2))
cyl = bpy.context.object; cyl.name = "Well"
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.flip_normals(); bpy.ops.uv.cylinder_project(); bpy.ops.object.mode_set(mode="OBJECT")
ld.assign(cyl, stone)
wat = ld.mat_water(tint=(0.30, 0.48, 0.40), depth=2.0, rough=0.02)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, END_Y - 2, -DROP * LEVELS - 0.6)); wp = bpy.context.object; wp.scale = (W, 22, 1)
bpy.ops.object.modifier_add(type="WAVE"); wv = wp.modifiers[-1]; wv.height = 0.015; wv.width = 0.9; wv.speed = 0.04; wv.start_position_y = 6
bpy.ops.object.modifier_add(type="SUBSURF"); wp.modifiers[-1].levels = 4; wp.modifiers[-1].render_levels = 5; wp.modifiers[-1].subdivision_type = "SIMPLE"
ld.assign(wp, wat)

print("T", '# ---- ground', time.time()); sys.stdout.flush()
# ---- ground: paved rim around the stepwell + a wide plain to the horizon
gl = [((8, END_Y + 7, 0.4), (s * (HW + 1.2 + 4), (END_Y + 7) / 2, -0.2)) for s in (-1, 1)]
gl.append(((W + 2.4 + 16, 14, 0.4), (0, -7, -0.2)))
gl.append(((W + 2.4 + 16, 14, 0.4), (0, END_Y + 14, -0.2)))
boxes("Rim", gl, stone)
plain = ld.mat_procedural("plain", (0.07, 0.10, 0.035), (0.17, 0.19, 0.08), scale=0.02, bump=0.15, detail=12)
HX, Y0, Y1 = HW + 1.0, -5.0, END_Y + 2.0
boxes("Plain", [((3000, 6000, 0.2), (-(HX + 1500), 1500, -0.35)), ((3000, 6000, 0.2), (HX + 1500, 1500, -0.35)),
                ((2 * HX, 3000 + Y0, 0.2), (0, (Y0 - 3000) / 2 - 1500 + 1500 + Y0 / 2 - Y0 / 2 - 1500 / 1 + 1500, -0.35)) if False else ((2 * HX, 1500, 0.2), (0, Y0 - 750, -0.35)),
                ((2 * HX, 4500, 0.2), (0, Y1 + 2250, -0.35))], plain)
print("T", '# trees', time.time()); sys.stdout.flush()


print("T", '# ---- the skyline', time.time()); sys.stdout.flush()
# ---- the skyline: invented glass towers far ahead (+y); they rise during line s4
glass = bpy.data.materials.new("glass_tower"); glass.use_nodes = True
N = glass.node_tree.nodes; L = glass.node_tree.links; b = N["Principled BSDF"]
b.inputs["Base Color"].default_value = (0.08, 0.12, 0.18, 1); b.inputs["Roughness"].default_value = 0.22; b.inputs["Metallic"].default_value = 0.35
tc = N.new("ShaderNodeTexCoord"); br = N.new("ShaderNodeTexBrick")
br.inputs["Scale"].default_value = 1.0; br.inputs["Mortar Size"].default_value = 0.25; br.offset = 0.0
br.inputs["Color1"].default_value = (1.0, 0.78, 0.45, 1); br.inputs["Color2"].default_value = (0.2, 0.15, 0.1, 1)
br.inputs["Mortar"].default_value = (0, 0, 0, 1)
mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.25, 0.25, 0.28)
L.new(tc.outputs["Object"], mp.inputs[0]); L.new(mp.outputs[0], br.inputs["Vector"])
L.new(br.outputs["Color"], b.inputs["Emission Color"])
glow = N.new("ShaderNodeValue"); glow.outputs[0].default_value = 0.0; glow.name = "glow"
L.new(glow.outputs[0], b.inputs["Emission Strength"])
city = []
rnd = random.Random(11)
spots = [(-260, 0, 210), (-120, 60, 260), (0, 0, 330), (95, 40, 240), (210, -20, 190), (-330, 90, 150), (330, 80, 160),
         (-190, 160, 130), (160, 170, 140), (40, 220, 180), (-60, -60, 150), (260, 120, 120), (-420, 30, 110), (420, 10, 105),
         (-10, 140, 280), (130, -90, 140)]
for i, (x, dy, h) in enumerate(spots):
    w = rnd.uniform(40, 62); d = rnd.uniform(40, 62); h = h * 1.25
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x * 1.1, 1000 + dy, 0))
    o = bpy.context.object; o.name = f"Tower{i}"; o.scale = (w, d, h)
    bpy.ops.object.transform_apply(scale=True)
    for v in o.data.vertices: v.co.z += h / 2          # origin at the base
    bpy.ops.object.modifier_add(type="BEVEL"); o.modifiers[-1].width = 1.2; o.modifiers[-1].segments = 2
    ld.assign(o, glass); city.append(o)
    if i % 2 == 1:
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x * 1.1, 1000 + dy, h + h * 0.08)); up = bpy.context.object; up.scale = (w * 0.62, d * 0.62, h * 0.16)
        up.parent = o; up.matrix_parent_inverse = o.matrix_world.inverted(); ld.assign(up, glass)
    if i % 3 == 0:   # a crown / spire on some
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=2.0, depth=h * 0.18, location=(x * 1.1, 1000 + dy, h + h * 0.09))
        sp = bpy.context.object; sp.parent = o; sp.matrix_parent_inverse = o.matrix_world.inverted(); ld.assign(sp, glass)
s4a, s4b = T["s4"]
for i, o in enumerate(city):
    a = f(s4a + 0.3 + (i % 6) * 0.35); bdur = int(FPS * 2.4)
    o.scale = (1, 1, 0.001); o.keyframe_insert("scale", frame=a)
    o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=a + bdur)
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "BEZIER"; kp.easing = "EASE_OUT"
glow.outputs[0].default_value = 0.0; glow.outputs[0].keyframe_insert("default_value", frame=f(s4a))
glow.outputs[0].default_value = 1.1; glow.outputs[0].keyframe_insert("default_value", frame=f(s4b))

print("T", '# ---- sky', time.time()); sys.stdout.flush()
# ---- sky: golden morning in the stepwell -> dusk at the skyline (sun elevation + lamp animate)
ld.sky_nishita(elev=20, rot=160, strength=0.42, dust=2.0, sun_lamp=True, sun_power=3.0)
sky = bpy.context.scene.world.node_tree.nodes["Sky Texture"]; bgn = bpy.context.scene.world.node_tree.nodes["Background"]
sun = bpy.data.objects["Sun"]
def skykey(fr, elev, strength, power):
    sky.sun_elevation = math.radians(elev); sky.keyframe_insert("sun_elevation", frame=fr)
    bgn.inputs["Strength"].default_value = strength; bgn.inputs["Strength"].keyframe_insert("default_value", frame=fr)
    sun.data.energy = power; sun.data.keyframe_insert("energy", frame=fr)
    sun.rotation_euler = (math.radians(90 - elev), 0, math.radians(160 + 90)); sun.keyframe_insert("rotation_euler", frame=fr)
skykey(1, 20, 0.42, 3.0)
skykey(f(T["s3"][0]), 18, 0.42, 3.0)
skykey(f(s4a + 1.0), 4, 0.5, 1.2)
skykey(END, 1.5, 0.45, 0.6)

print("T", '# ---- haze', time.time()); sys.stdout.flush()
ld.area_light((0, 60, 6), (0, 66, -20), size=10, power=9000, color=(1.0, 0.85, 0.62), name='DeepFill')
# ---- haze inside the trench only (keeps the aerial frames fast)
ld.fog_volume(size=(W + 2, END_Y + 10, 24), center=(0, END_Y / 2, -12.5), density=0.012, anisotropy=0.65, color=(1.0, 0.92, 0.82))

print("T", '# ---- camera', time.time()); sys.stdout.flush()
# ---- camera path (one take). Pavilion crossings at mid-storey heights z = -1.6 - 3m (clear of every beam).
cam, tgt = ld.camera((0, 72, -20.2), (0, 40, -12), lens=18, fstop=None, clip=(0.05, 6000))
t1, t2, t3 = T["s1"][0], T["s2"][0], T["s3"][0]
keys = [
    (f(0.0),        (0.0, 74.0, -20.4), (0.0, 30.0, -6.0)),    # at the water, looking back up the steps
    (f(t2 - 0.4),   (0.0, 63.5, -16.9), (0.0, 20.0, -4.0)),    # rising, through pavilion 6 (z -16.6)
    (f(t2 + (t3 - t2) * 0.5), (0.0, 42.5, -10.6), (0.0, 0.0, 2.0)),
    (f(t3 - 0.2),   (0.0, 22.5, -4.6), (0.0, -10.0, 4.0)),     # pavilion 2
    (f(t3 + (s4a - t3) * 0.55), (0.0, 4.0, 14.0), (0.0, 45.0, -12.0)),  # crane up and over, looking down the whole stepwell
    (f(s4a + 0.2),  (0.0, -18.0, 34.0), (0.0, 52.0, -10.0)),
    (f(s4a + 2.6),  (0.0, -14.0, 46.0), (0.0, 1000.0, 150.0)), # tilt up to the horizon: the skyline rises
    (END,           (0.0, 260.0, 70.0), (0.0, 1000.0, 170.0)),  # slow drift toward it
]
for fr, p, q in keys:
    cam.location = p; cam.keyframe_insert("location", frame=fr)
    tgt.location = q; tgt.keyframe_insert("location", frame=fr)
for o in (cam, tgt):
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "BEZIER"; kp.easing = "AUTO"; kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"
ld.handheld(cam, amount=0.0025, speed=30)
ld.grade(bloom=0.45, vignette=0.36, gain=(1.1, 0.98, 0.8), gamma=(1.0, 1.0, 1.05))

import time; print("BUILD DONE", time.time()); sys.stdout.flush()
if "buildonly" in argv: sys.exit(0)
if still:
    fr = int(os.environ.get("F", "1"))
    ld.render_still(os.path.join(HERE, f"vg_still_{fr}.png"), frame=fr)
else:
    ld.render_chunk(os.path.join(HERE, os.environ.get("OUT", "frames")))
