"""SUPER FM 98.6 rooftop neon sign over a night city, with an FM tower. 135 frames (4.5 s), slow crane-up push to the sign.
Run: blender -b -P superfm.py  (env TEST="1,70,135" renders stills to /tmp/sf_<f>.png; LOW=1 for quick samples)."""
import sys, os, math, random
ROOT = os.environ.get("GITHUB_WORKSPACE") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))
sys.path.insert(0, os.path.join(ROOT, "otlo/toolkit/blender"))
import bpy
import lookdev as ld
from mathutils import Vector

TEST = os.environ.get("TEST", ""); LOW = os.environ.get("LOW")
ld.reset()
ld.render_setup(res=(540, 960) if LOW else (1080, 1920), samples=12 if LOW else 40, noise=0.04, bounces=(4, 2, 3, 2))
S = bpy.context.scene; S.frame_start, S.frame_end = 1, 135
FONT = bpy.data.fonts.load(os.path.join(ROOT, "otlo/toolkit/fonts/FiraSans-SemiBold.ttf"))

# world: deep blue night with a faint horizon glow
w = bpy.data.worlds.new("Night"); S.world = w; w.use_nodes = True
nt = w.node_tree; bg = nt.nodes["Background"]
tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); ramp = nt.nodes.new("ShaderNodeValToRGB")
nt.links.new(tc.outputs["Generated"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
ramp.color_ramp.elements[0].position = 0.48; ramp.color_ramp.elements[0].color = (0.10, 0.07, 0.12, 1)
ramp.color_ramp.elements[1].position = 0.62; ramp.color_ramp.elements[1].color = (0.006, 0.010, 0.030, 1)
nt.links.new(ramp.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 1.0

# wet street
road = ld.mat_basic("Road", (0.015, 0.016, 0.02), rough=0.12, spec=0.6)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 40, 0)); g = bpy.context.object; g.scale = (60, 120, 1); ld.assign(g, road)

def bldg_mat(name, seed, warm=True, strength=1.6, lit=0.55):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; N = t.nodes; L = t.links.new
    b = N["Principled BSDF"]; b.inputs["Base Color"].default_value = (0.018, 0.02, 0.028, 1); b.inputs["Roughness"].default_value = 0.55
    co = N.new("ShaderNodeTexCoord"); sx = N.new("ShaderNodeSeparateXYZ"); L(co.outputs["Object"], sx.inputs[0])
    def M(op, a, b_=None, v=None):
        n = N.new("ShaderNodeMath"); n.operation = op
        L(a, n.inputs[0]) if not isinstance(a, (int, float)) else n.inputs[0].__setattr__("default_value", a)
        if b_ is not None:
            L(b_, n.inputs[1]) if not isinstance(b_, (int, float)) else n.inputs[1].__setattr__("default_value", b_)
        return n.outputs[0]
    u = M("MULTIPLY", M("ADD", sx.outputs["X"], sx.outputs["Y"]), 0.85)
    z = M("MULTIPLY", sx.outputs["Z"], 0.42)
    win = M("MULTIPLY", M("LESS_THAN", M("FRACT", u), 0.58), M("LESS_THAN", M("FRACT", z), 0.5))
    cmb = N.new("ShaderNodeCombineXYZ"); L(M("FLOOR", u), cmb.inputs[0]); L(M("FLOOR", z), cmb.inputs[1]); cmb.inputs[2].default_value = seed * 1.7
    wn = N.new("ShaderNodeTexWhiteNoise"); wn.noise_dimensions = "3D"; L(cmb.outputs[0], wn.inputs["Vector"])
    on = M("LESS_THAN", wn.outputs["Value"], lit)
    rp = N.new("ShaderNodeValToRGB"); L(wn.outputs["Value"], rp.inputs["Fac"])
    rp.color_ramp.elements[0].color = (1.0, 0.62, 0.30, 1) if warm else (0.62, 0.78, 1.0, 1)
    rp.color_ramp.elements[1].color = (1.0, 0.85, 0.6, 1) if warm else (0.9, 0.95, 1.0, 1)
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"; mix.inputs["Factor"].default_value = 1.0
    L(rp.outputs["Color"], mix.inputs[6]); fac = M("MULTIPLY", win, on)
    cm = N.new("ShaderNodeCombineColor"); L(fac, cm.inputs[0]); L(fac, cm.inputs[1]); L(fac, cm.inputs[2]); L(cm.outputs[0], mix.inputs[7])
    L(mix.outputs[2], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = strength
    return m

rnd = random.Random(7); mats = [bldg_mat(f"B{i}", i, warm=(i % 3 != 0)) for i in range(6)]
def box(x, y, w_, d_, h, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, h / 2)); o = bpy.context.object; o.scale = (w_, d_, h)
    bpy.ops.object.transform_apply(scale=True); ld.assign(o, mat); return o
# two rows of buildings flanking the street, receding
for side in (-1, 1):
    y = 4.0
    while y < 95:
        wd = rnd.uniform(5, 9); h = rnd.uniform(10, 34) * (1.25 if y > 30 else 1.0)
        box(side * rnd.uniform(9.5, 12.5), y + wd / 2, rnd.uniform(6, 9), wd, h, rnd.choice(mats)); y += wd + rnd.uniform(0.6, 2.5)
# far skyline wall
for i in range(26):
    box(rnd.uniform(-60, 60), rnd.uniform(110, 140), rnd.uniform(5, 12), rnd.uniform(5, 10), rnd.uniform(15, 55), rnd.choice(mats))

# hero building at the end of the street, carrying the sign
HX, HY, HH = 0.0, 62.0, 30.0
hero = box(HX, HY, 20, 14, HH, ld.mat_basic("Hero", (0.03, 0.032, 0.04), rough=0.5))
bm = bldg_mat("HeroWin", 11, warm=True, strength=1.2, lit=0.5)
box(HX, HY - 7.05, 19.6, 0.1, HH - 0.4, bm)

# the sign: dark panel, neon border, mic badge, SUPER / FM 98.6 lettering
SZ = HH + 5.6
panel = box(HX, HY - 6.5, 19.5, 0.35, 9.4, ld.mat_basic("Panel", (0.01, 0.012, 0.03), rough=0.35))
panel.location.z = SZ
for st in range(2):  # struts
    s_ = box(HX + (-6 if st == 0 else 6), HY - 6.2, 0.35, 0.35, 5.0, ld.mat_basic("Strut", (0.08, 0.08, 0.09), rough=0.4, metal=1.0)); s_.location.z = HH + 1.2
neon_red = ld.mat_basic("NeonRed", (1, 0.1, 0.05), emission=(1.0, 0.12, 0.05), strength=14)
neon_blue = ld.mat_basic("NeonBlue", (0.2, 0.5, 1), emission=(0.15, 0.55, 1.0), strength=16)
neon_white = ld.mat_basic("NeonWhite", (1, 1, 1), emission=(1.0, 0.95, 0.9), strength=10)
neon_yel = ld.mat_basic("NeonYel", (1, 0.8, 0.2), emission=(1.0, 0.72, 0.15), strength=14)
# border: rounded rectangle curve with bevel
cu = bpy.data.curves.new("Border", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.11; cu.bevel_resolution = 4
sp = cu.splines.new("POLY"); W2, H2, R = 9.3, 4.35, 0.8; pts = []
for cx, cz, a0 in ((W2 - R, H2 - R, 0), (-W2 + R, H2 - R, 90), (-W2 + R, -H2 + R, 180), (W2 - R, -H2 + R, 270)):
    for k in range(7):
        a = math.radians(a0 + k * 15); pts.append((cx + R * math.cos(a), 0, cz + R * math.sin(a)))
sp.points.add(len(pts) - 1)
for p, q in zip(sp.points, pts): p.co = (*q, 1)
sp.use_cyclic_u = True
bo = bpy.data.objects.new("Border", cu); S.collection.objects.link(bo); bo.location = (HX, HY - 6.75, SZ); ld.assign(bo, neon_red)

def text(s, size, loc, mat, align="CENTER", extrude=0.06):
    td = bpy.data.curves.new("T", "FONT"); td.body = s; td.font = FONT; td.size = size; td.extrude = extrude
    td.align_x = align; td.align_y = "CENTER"
    o = bpy.data.objects.new("T_" + s, td); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (math.radians(90), 0, 0)
    ld.assign(o, mat); return o
t1 = text("SUPER", 3.1, (HX + 2.2, HY - 6.8, SZ + 1.35), neon_blue)
t2 = text("FM 98.6", 2.2, (HX + 2.2, HY - 6.8, SZ - 1.75), neon_yel)
# mic badge (circle ring + capsule)
cu2 = bpy.data.curves.new("Ring", "CURVE"); cu2.dimensions = "3D"; cu2.bevel_depth = 0.1
sp2 = cu2.splines.new("POLY"); n = 40; sp2.points.add(n - 1)
for i, p in enumerate(sp2.points):
    a = 2 * math.pi * i / n; p.co = (2.35 * math.cos(a), 0, 2.35 * math.sin(a), 1)
sp2.use_cyclic_u = True
ring = bpy.data.objects.new("Ring", cu2); S.collection.objects.link(ring); ring.location = (HX - 6.0, HY - 6.75, SZ); ld.assign(ring, neon_red)
bpy.ops.mesh.primitive_cylinder_add(radius=0.62, depth=0.2, location=(HX - 6.0, HY - 6.8, SZ + 0.35)); cap = bpy.context.object
cap.scale = (1, 1, 1); cap.rotation_euler = (math.radians(90), 0, 0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.62, location=(HX - 6.0, HY - 6.8, SZ + 0.95)); top = bpy.context.object
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.62, location=(HX - 6.0, HY - 6.8, SZ - 0.25)); bot = bpy.context.object
bpy.ops.mesh.primitive_cylinder_add(radius=0.62, depth=1.2, location=(HX - 6.0, HY - 6.8, SZ + 0.35)); body = bpy.context.object
for o in (top, bot, body): ld.assign(o, neon_white)
bpy.data.objects.remove(cap)
stand = text("U", 1.9, (HX - 6.0, HY - 6.8, SZ - 0.4), neon_white)
bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=0.9, location=(HX - 6.0, HY - 6.8, SZ - 1.55)); ld.assign(bpy.context.object, neon_white)
# sign glow light
sl = ld.area_light((HX, HY - 11, SZ), (HX, HY, SZ), size=14, power=2500, color=(1.0, 0.35, 0.45), name="SignGlow")

# FM transmission tower on the hero roof (lattice of cylinders) with blinking red beacon
def rod(a, b, r=0.07, mat=None):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d.length, location=(a + b) / 2, vertices=8); o = bpy.context.object
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y"); ld.assign(o, mat); return o
steel = ld.mat_basic("Steel", (0.25, 0.26, 0.28), rough=0.35, metal=1.0)
TX, TY, TB, TT = HX + 6.5, HY + 3.0, HH, HH + 26
lv = 9
for i in range(lv):
    z0 = TB + (TT - TB) * i / lv; z1 = TB + (TT - TB) * (i + 1) / lv
    r0 = 1.6 * (1 - i / lv) + 0.15; r1 = 1.6 * (1 - (i + 1) / lv) + 0.15
    c0 = [(TX + r0 * math.cos(a), TY + r0 * math.sin(a), z0) for a in (0, 2.094, 4.189)]
    c1 = [(TX + r1 * math.cos(a), TY + r1 * math.sin(a), z1) for a in (0, 2.094, 4.189)]
    for k in range(3):
        rod(c0[k], c1[k], 0.08, steel); rod(c0[k], c1[(k + 1) % 3], 0.035, steel)
beacon_m = ld.mat_basic("Beacon", (1, 0.05, 0.02), emission=(1, 0.05, 0.02), strength=40)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.35, location=(TX, TY, TT + 0.3)); bc = bpy.context.object; ld.assign(bc, beacon_m)
bl = ld.point_light((TX, TY, TT + 0.3), power=900, color=(1, 0.1, 0.05), radius=0.3, name="BeaconL")
em = beacon_m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for f in range(1, 136, 30):
    for ff, v, pw in ((f, 40, 900), (f + 12, 40, 900), (f + 13, 0.2, 0), (f + 29, 0.2, 0)):
        em.default_value = v; em.keyframe_insert("default_value", frame=ff); bl.data.energy = pw; bl.data.keyframe_insert("energy", frame=ff)
# neon flicker-on at the start (SUPER first, then FM 98.6)
for mat, f0 in ((neon_red, 8), (neon_blue, 16), (neon_yel, 24), (neon_white, 20)):
    inp = mat.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; full = inp.default_value
    for ff, v in ((1, 0), (f0, 0), (f0 + 1, full), (f0 + 3, 0.5), (f0 + 5, full), (f0 + 6, 1.0), (f0 + 8, full)):
        inp.default_value = v; inp.keyframe_insert("default_value", frame=ff)
# street lamps
lamp_m = ld.mat_basic("Lamp", (1, 0.8, 0.5), emission=(1, 0.75, 0.45), strength=25)
for side in (-1, 1):
    for y in range(6, 60, 12):
        rod((side * 6.5, y, 0), (side * 6.5, y, 6.5), 0.09, steel)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(side * 6.1, y, 6.5)); ld.assign(bpy.context.object, lamp_m)
        ld.point_light((side * 6.1, y, 6.2), power=600, color=(1, 0.7, 0.4), radius=0.4)
# moon fill
ld.area_light((-30, 20, 60), (0, 60, 0), size=30, power=1500, color=(0.55, 0.65, 1.0), name="Moon")

# camera: street level, cranes up and pushes toward the sign
c, tg = ld.camera((0.4, -14, 1.6), (0, 60, 14), lens=24, fstop=8.0, name="Cam")
ld.move(c, [(1, (0.4, -14, 1.6)), (135, (0.2, 30, 26))]); ld.move(tg, [(1, (0, 60, 14)), (135, (HX, HY, SZ))])
ld.grade(bloom=0.8, vignette=0.4, dispersion=0.003, gain=(1.0, 0.98, 1.02), saturation=1.08)

if TEST:
    for fr in TEST.split(","):
        ld.render_still(f"/tmp/sf_{fr}.png", int(fr))
else:
    ld.render_chunk(os.environ.get("OUT", "frames"))
