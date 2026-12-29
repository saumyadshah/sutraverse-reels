"""Super Kaand full Blender Reel (Otlo, 31 Dec 2026). One radio studio across ten years, a phone wall, a cinema hall.
Scenes follow shots.json: [[start,end] frames] for S1..S7 (S7 covers lines 7-8). Cameras switch on timeline markers; lights,
visibility and screens change with CONSTANT keys at scene boundaries. Props: Poly Haven CC0 photoscans; mic, sign, phones,
newspaper, trophy, cassette, seats and screen are modelled here. Run: blender -b -P reel3d.py (STILL=f1,f2 LOW=1 for tests)."""
import sys, os, math, random, json
sys.path.insert(0, os.path.join(os.environ.get("GITHUB_WORKSPACE", os.path.abspath("../../..")), "otlo/toolkit/blender"))
import bpy, lookdev as ld
from mathutils import Vector
TEST = os.environ.get("STILL"); LOW = os.environ.get("LOW")
HERE = os.path.dirname(os.path.abspath(__file__))
SH = json.load(open(os.path.join(HERE, "shots.json")))
ld.reset()
ld.render_setup(res=(540, 960) if LOW else (1080, 1920), samples=28 if LOW else 48, noise=0.03 if LOW else 0.025,
                bounces=(5, 3, 3, 4), look="AgX - Medium High Contrast", exposure=0.2)
S = bpy.context.scene; S.frame_start, S.frame_end = 1, SH[-1][1]
DESK_Z = 0.74
def tex_mat(name, path, emit=0.0, rough=0.5):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.join(HERE, path)); L.new(t.outputs[0], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    L.new(t.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return m, b
def plane(name, w, h, loc, rot, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = (w, h, 1); ld.assign(o, mat); return o
def vis(obj, on_ranges):
    """Show obj only inside the given frame ranges (CONSTANT keys)."""
    objs = [obj] + [c for c in obj.children_recursive]
    for o in objs:
        o.hide_render = True; o.keyframe_insert("hide_render", frame=1)
        for a, b in on_ranges:
            o.hide_render = False; o.keyframe_insert("hide_render", frame=a)
            o.hide_render = True; o.keyframe_insert("hide_render", frame=b + 1)
def sc(i): return SH[i]
# ---------------------------------------------------------------- helpers
def bbox(objs):
    pts = []
    for o in objs:
        if o.type == 'MESH':
            pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return mn, mx

def place(asset, height=None, width=None, at=(0, 0, 0), rot=0.0, base=0.0):
    tops = ld.ph_model(asset, res="1k" if LOW else "2k")
    tops = tops if isinstance(tops, list) else [tops]
    root = bpy.data.objects.new(asset + "_root", None); bpy.context.collection.objects.link(root)
    for t in tops: t.parent = root
    bpy.context.view_layer.update()
    allm = [o for o in bpy.data.objects if o.type == 'MESH' and any(p is root for p in iter_parents(o))]
    mn, mx = bbox(allm)
    k = 1.0
    if height: k = height / max(1e-4, (mx.z - mn.z))
    if width: k = width / max(1e-4, max(mx.x - mn.x, mx.y - mn.y))
    root.scale = (k, k, k); bpy.context.view_layer.update()
    mn, mx = bbox(allm); c = (mn + mx) / 2
    root.location = (at[0] - c.x, at[1] - c.y, base - mn.z)
    bpy.context.view_layer.update()
    # rotate about own centre
    piv = bpy.data.objects.new(asset + "_piv", None); bpy.context.collection.objects.link(piv)
    piv.location = (at[0], at[1], base); bpy.context.view_layer.update()
    root.parent = piv; root.matrix_parent_inverse = piv.matrix_world.inverted()
    piv.rotation_euler[2] = math.radians(rot)
    return piv

def iter_parents(o):
    p = o.parent
    while p: yield p; p = p.parent

def emit_mat(name, color, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; N.remove(N["Principled BSDF"])
    e = N.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (*color, 1); e.inputs["Strength"].default_value = strength
    L.new(e.outputs[0], N["Material Output"].inputs[0]); return m, e

def key_val(sock, keys):
    for f, v in keys:
        sock.default_value = v; sock.keyframe_insert("default_value", frame=f)
    fc_owner = sock.id_data
    if fc_owner.animation_data and fc_owner.animation_data.action:
        for fc in fc_owner.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

def key_energy(light, keys):
    for f, v in keys:
        light.data.energy = v; light.data.keyframe_insert("energy", frame=f)
    for fc in light.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

def box(name, size, loc, mat, bevel=0.004):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    if bevel:
        bv = o.modifiers.new("bv", "BEVEL"); bv.width = bevel; bv.segments = 3
    ld.assign(o, mat); return o

def cyl(name, r, depth, loc, rot=(0, 0, 0), mat=None, verts=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name
    for p in o.data.polygons: p.use_smooth = True
    if mat: ld.assign(o, mat)
    return o

# ---------------------------------------------------------------- room
floor = ld.ground(12, ld.pbr("concrete_floor", res="1k", scale=4))
wall_m = ld.mat_procedural("Wall", (0.10, 0.075, 0.06), (0.16, 0.12, 0.09), scale=3, rough=(0.7, 0.9), bump=0.15)
box("BackWall", (8, 0.1, 4), (0, 2.2, 2), wall_m, 0)
box("LeftWall", (0.1, 6, 4), (-2.6, 0, 2), wall_m, 0)
box("RightWall", (0.1, 6, 4), (2.6, 0, 2), wall_m, 0)
box("Ceiling", (8, 6, 0.1), (0, 0, 3.0), wall_m, 0)
# acoustic foam panels on the back wall
foam = ld.mat_procedural("Foam", (0.03, 0.03, 0.035), (0.06, 0.06, 0.07), scale=40, rough=(0.85, 1.0), bump=0.6)
for ix in range(-2, 3):
    for iz in range(2):
        box(f"foam{ix}{iz}", (0.55, 0.05, 0.55), (ix * 0.6 - 0.6, 2.13, 2.05 + iz * 0.6), foam, 0.01)
# window with night city bokeh (right side of back wall)
glass = ld.mat_basic("Glass", (0.02, 0.03, 0.05), rough=0.05)
box("WinFrame", (1.1, 0.08, 1.3), (1.55, 2.12, 1.75), ld.mat_basic("Frame", (0.05, 0.05, 0.05), rough=0.5), 0.01)
box("WinGlass", (1.0, 0.02, 1.2), (1.55, 2.08, 1.75), glass, 0)
rnd = random.Random(7)
cityw, _ = emit_mat("CityWarm", (1.0, 0.62, 0.28), 6)
cityc, _ = emit_mat("CityCool", (0.55, 0.7, 1.0), 5)
for i in range(70):
    x = 1.55 + rnd.uniform(-0.48, 0.48); z = 1.2 + rnd.uniform(0.0, 1.05); y = 3.4 + rnd.uniform(0, 3)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=rnd.uniform(0.01, 0.03), location=(x + (x - 1.55) * (y - 2) * .4, y, z + (z - 1.75) * (y - 2) * .2), segments=8, ring_count=6)
    ld.assign(bpy.context.object, cityw if rnd.random() < .65 else cityc)
moon = ld.area_light((1.6, 3.2, 2.0), (0, 0, 0.9), size=1.0, power=60, color=(0.55, 0.68, 1.0), name="Moon")

# ---------------------------------------------------------------- furniture + photoscanned props
desk = place("metal_office_desk", width=1.7, at=(0, 0.25, 0), rot=0)
bpy.context.view_layer.update()
_dm = [o for o in bpy.data.objects if o.type == "MESH" and any(p is desk for p in iter_parents(o))]
DESK_Z = bbox(_dm)[1].z
DESK_Y0 = bbox(_dm)[0].y
print("DESK_Y0", DESK_Y0)
print("DESK_Z", DESK_Z)
place("desk_lamp_arm_01", height=0.55, at=(-0.62, 0.45, 0), base=DESK_Z, rot=35)
place("vintage_radio_transceiver", width=0.42, at=(0.42, 0.42, 0), base=DESK_Z, rot=-12)
place("portable_cassette_player", width=0.26, at=(-0.25, 0.18, 0), base=DESK_Z, rot=20)
place("alarm_clock_01", height=0.11, at=(0.72, 0.05, 0), base=DESK_Z, rot=-30)
place("standing_picture_frame_01", height=0.2, at=(-0.45, 0.62, 0), base=DESK_Z, rot=15)
place("wooden_bookshelf_worn", height=1.9, at=(-1.9, 1.75, 0), rot=0)
place("potted_plant_01", height=0.9, at=(2.15, 1.6, 0), rot=0)

# cassette tapes scattered
tape_body = ld.mat_basic("Tape", (0.02, 0.02, 0.02), rough=0.35)
tape_lbl = ld.mat_basic("TapeLabel", (0.85, 0.75, 0.55), rough=0.6)
for i, (x, y, r) in enumerate([(0.12, 0.05, 12), (0.2, 0.0, -20), (0.05, -0.02, 40)]):
    t = box(f"tape{i}", (0.1, 0.064, 0.012), (x, y, DESK_Z + 0.006 + i * 0.012), tape_body, 0.002); t.rotation_euler[2] = math.radians(r)
    l = box(f"tapel{i}", (0.08, 0.035, 0.002), (x, y, DESK_Z + 0.013 + i * 0.012), tape_lbl, 0); l.rotation_euler[2] = math.radians(r)
# chai glass (cutting chai) on the desk
glassm = ld.mat_basic("ChaiGlass", (0.9, 0.9, 0.9), rough=0.02); glassm.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 1.0
cg = ld.lathe("ChaiGlass", [(0.0, 0), (0.026, 0), (0.028, 0.004), (0.034, 0.085), (0.031, 0.085), (0.024, 0.006), (0.0, 0.006)], mat=glassm, subdiv=1)
cg.location = (0.5, -0.1, DESK_Z)
chai = ld.lathe("Chai", [(0.0, 0.006), (0.024, 0.006), (0.031, 0.05), (0.0, 0.05)], mat=ld.mat_basic("ChaiTea", (0.45, 0.25, 0.12), rough=0.2), subdiv=1)
chai.location = cg.location

# ---------------------------------------------------------------- classic chrome radio mic on a desk stand (modelled)
chrome = ld.mat_metal("Chrome", color=(0.86, 0.86, 0.88), rough=(0.06, 0.14), scratches=0.05, tarnish=0.08)
dark = ld.mat_basic("MicInside", (0.01, 0.01, 0.012), rough=0.6)
MIC = Vector((0.0, -0.12, DESK_Z + 0.30))
mic_root = bpy.data.objects.new("MicRoot", None); bpy.context.collection.objects.link(mic_root); mic_root.location = MIC
# head: a rounded capsule, dark core with stacked chrome ribs (the grille) and a solid chrome crown/base
core = ld.lathe("MicCore", [(0.0, -0.09), (0.03, -0.088), (0.046, -0.06), (0.052, -0.02), (0.052, 0.03), (0.046, 0.065), (0.03, 0.088), (0.0, 0.092)], mat=dark, subdiv=2)
core.parent = mic_root
prof = [(0.0, -0.095), (0.034, -0.093), (0.05, -0.066), (0.056, -0.025), (0.056, 0.028), (0.05, 0.068), (0.034, 0.093), (0.0, 0.098)]
def rad_at(z):
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
        if z0 <= z <= z1: return r0 + (r1 - r0) * (z - z0) / max(1e-6, z1 - z0)
    return 0.0
for i in range(15):
    z = -0.07 + i * 0.01
    bpy.ops.mesh.primitive_torus_add(major_radius=rad_at(z) - 0.002, minor_radius=0.0028, location=(0, 0, 0), major_segments=64, minor_segments=10)
    t = bpy.context.object; ld.assign(t, chrome); t.parent = mic_root; t.location = (0, 0, z)
    for p in t.data.polygons: p.use_smooth = True
for zc in (-0.088, 0.088):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.036, location=(0, 0, 0), segments=48, ring_count=24)
    cap = bpy.context.object; ld.assign(cap, chrome); cap.parent = mic_root; cap.location = (0, 0, zc); cap.scale = (1, 1, 0.45)
    for p in cap.data.polygons: p.use_smooth = True
# vertical spine bars front and back
for ang in (0, 180):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.004, depth=0.17, location=(0, 0, 0), vertices=16)
    bar = bpy.context.object; ld.assign(bar, chrome); bar.parent = mic_root
    bar.location = (0.054 * math.sin(math.radians(ang)), -0.054 * math.cos(math.radians(ang)), 0)
# yoke + swivel + stand
bpy.ops.mesh.primitive_torus_add(major_radius=0.066, minor_radius=0.006, location=(0, 0, 0), major_segments=64)
yk = bpy.context.object; ld.assign(yk, chrome); yk.parent = mic_root; yk.rotation_euler = (0, math.radians(90), 0); yk.scale = (1, 1, 1)
pole = cyl("Pole", 0.008, 0.24, (MIC.x, MIC.y, DESK_Z + 0.105), mat=chrome, verts=32)
base = ld.lathe("Base", [(0.0, 0.0), (0.085, 0.0), (0.09, 0.008), (0.075, 0.022), (0.03, 0.03), (0.012, 0.04), (0.0, 0.04)], mat=chrome, subdiv=2)
base.location = (MIC.x, MIC.y, DESK_Z)
mic_root.rotation_euler = (math.radians(-8), 0, 0)
# headphones lying on the desk
hp = ld.mat_basic("Headphones", (0.03, 0.03, 0.035), rough=0.45)
bpy.ops.mesh.primitive_torus_add(major_radius=0.09, minor_radius=0.008, location=(-0.58, 0.02, DESK_Z + 0.012))
hb = bpy.context.object; ld.assign(hb, hp); hb.scale = (1, 1, .3)
for sx in (-1, 1):
    c = cyl("cup", 0.045, 0.035, (-0.58 + sx * 0.09, 0.02, DESK_Z + 0.02), rot=(0, math.radians(90), 0), mat=hp)

# ---------------------------------------------------------------- ON AIR lightbox on the back wall
signbody = ld.mat_basic("SignBody", (0.02, 0.02, 0.02), rough=0.4)
box("SignBox", (0.78, 0.09, 0.24), (0.0, 2.08, 1.62), signbody, 0.01)
red_m, red_e = emit_mat("OnAir", (1.0, 0.08, 0.04), 0.0)
bpy.ops.object.text_add(location=(0.0, 2.025, 1.62), rotation=(math.radians(90), 0, 0))
tx = bpy.context.object; tx.data.body = "ON AIR"; tx.data.align_x = 'CENTER'; tx.data.align_y = 'CENTER'
tx.data.size = 0.15; tx.data.extrude = 0.004
try:
    tx.data.font = bpy.data.fonts.load("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
except Exception:
    pass
tx.rotation_euler = (math.radians(90), 0, 0); ld.assign(tx, red_m)
panel_m, panel_e = emit_mat("OnAirPanel", (0.6, 0.02, 0.01), 0.0)
box("SignPanel", (0.72, 0.01, 0.2), (0.0, 2.032, 1.62), panel_m, 0)
red_light = ld.area_light((0.0, 1.85, 1.6), (0, 0, 0.9), size=0.6, power=0, color=(1.0, 0.1, 0.05), name="OnAirLight")


# ================================================================ scene props (studio)
S1, S2, S3, S4, S5, S6, S7 = [tuple(x) for x in SH]
# phone on the desk (2016: playing the prank, speaker on)
def phone(name, loc, rotz, screen_png):
    body = box(name, (0.075, 0.155, 0.009), loc, ld.mat_basic(name + "B", (0.02, 0.02, 0.025), rough=0.3), 0.006)
    body.rotation_euler[2] = math.radians(rotz)
    sm, sb = tex_mat(name + "S", screen_png, emit=2.5, rough=0.2)
    scr = plane(name + "Scr", 0.068, 0.145, (0, 0, 0.0047), (0, 0, 0), sm); scr.parent = body; scr.location = (0, 0, 0.0047 / 0.009)
    scr.scale = (0.068 / 0.075, 0.145 / 0.155, 1)
    return body, sb
ph16, ph16b = phone("Phone16", (0.3, -0.04, DESK_Z + 0.005), -18, "tex/phone.png")
phX, phXb = phone("PhoneX", (0.3, -0.04, DESK_Z + 0.005), -18, "tex/call.png")
vis(ph16, [S1]); vis(phX, [S6])
key_val(phXb.inputs["Emission Strength"], [(S6[0], 0.0), (S6[0] + 12, 3.0)])
for f in range(S6[0] + 12, S6[1], 10):   # buzz
    phX.location.x = 0.3 + (0.004 if (f // 10) % 2 else -0.004); phX.keyframe_insert("location", frame=f)
# newspaper drops onto the desk (S3)
nm, _ = tex_mat("News", "tex/news.png", rough=0.8)
news = plane("News", 0.3, 0.4, (0.45, 0.06, DESK_Z + 0.006), (0, 0, math.radians(-12)), nm)

news.keyframe_insert("location", frame=S3[0]); news.keyframe_insert("rotation_euler", frame=S3[0])
news.location = (0.47, 0.03, DESK_Z + 0.5); news.rotation_euler = (math.radians(35), math.radians(-20), math.radians(10))
news.keyframe_insert("location", frame=S3[0]); news.keyframe_insert("rotation_euler", frame=S3[0])
news.location = (0.45, 0.06, DESK_Z + 0.006); news.rotation_euler = (0, 0, math.radians(-12))
news.keyframe_insert("location", frame=S3[0] + 14); news.keyframe_insert("rotation_euler", frame=S3[0] + 14)
vis(news, [S3])
# trophy on the bookshelf (S3 onwards; still there ten years later)
gold = ld.mat_metal("Gold", color=(1.0, 0.76, 0.33), rough=(0.12, 0.25), scratches=0.06, tarnish=0.2)
tro = ld.lathe("Trophy", [(0.0, 0.0), (0.07, 0.0), (0.07, 0.03), (0.04, 0.035), (0.03, 0.06), (0.012, 0.09), (0.012, 0.13), (0.05, 0.16), (0.075, 0.24), (0.08, 0.27), (0.0, 0.25)], mat=gold, subdiv=2)
tro.location = (-1.9, 1.62, 1.12)
mic2 = ld.lathe("TroMic", [(0.0, 0.27), (0.03, 0.29), (0.032, 0.33), (0.0, 0.35)], mat=gold, subdiv=2); mic2.location = tro.location
spot = bpy.data.lights.new("TroSpot", "SPOT"); spot.energy = 0; spot.spot_size = math.radians(25); spot.color = (1, 0.85, 0.6)
so = bpy.data.objects.new("TroSpot", spot); bpy.context.collection.objects.link(so); so.location = (-1.3, 0.6, 2.4); ld.look_at(so, tro.location)
key_energy(so, [(1, 0), (S3[0], 120), (S4[0], 25)])
# cassette labelled 2016 (S4 onwards)
cas = box("Cassette", (0.1, 0.064, 0.012), (-0.16, -0.06, DESK_Z + 0.006), ld.mat_basic("CasB", (0.03, 0.03, 0.035), rough=0.35), 0.002)
cas.rotation_euler[2] = math.radians(14)
lm, _ = tex_mat("CasL", "tex/label.png", rough=0.7)
lab = plane("CasLabel", 0.085, 0.036, (0, 0, 0.0065 / 0.012 * 1.0), (0, 0, 0), lm); lab.parent = cas; lab.location = (0, 0.004 / 0.064, 0.52); lab.scale = (0.85, 0.56, 1)
vis(cas, [(S4[0], S6[1])])
# four mismatched chairs + four cutting-chai glasses (S5-S6)
chairs = []
for asset, at, rot in (("painted_wooden_chair_01", (-0.55, -0.85, 0), 200), ("plastic_monobloc_chair_01", (0.05, -1.0, 0), 175),
                       ("dining_chair_02", (0.62, -0.82, 0), 150), ("painted_wooden_chair_02", (1.05, -0.2, 0), 100)):
    chairs.append(place(asset, height=0.9, at=at, rot=rot))
for c in chairs: vis(c, [(S5[0], S6[1])])
gm = bpy.data.materials["ChaiGlass"]; tm = bpy.data.materials["ChaiTea"]
glasses = []
for i, (x, y) in enumerate([(-0.36, -0.05), (-0.1, 0.06), (0.14, -0.02), (0.3, 0.12)]):
    g = ld.lathe(f"CG{i}", [(0.0, 0), (0.026, 0), (0.028, 0.004), (0.034, 0.085), (0.031, 0.085), (0.024, 0.006), (0.0, 0.006)], mat=gm, subdiv=1)
    t = ld.lathe(f"CT{i}", [(0.0, 0.006), (0.024, 0.006), (0.031, 0.05), (0.0, 0.05)], mat=tm, subdiv=1); t.parent = g
    g.location = (x, y, DESK_Z); glasses.append(g)
    a = S5[0] + 8 + i * 9
    g.scale = (0.001,) * 3; g.keyframe_insert("scale", frame=a); g.scale = (1, 1, 1); g.keyframe_insert("scale", frame=a + 6)
    vis(g, [(S5[0], S6[1])])
# one glass tips over in S6
g = glasses[2]; g.keyframe_insert("rotation_euler", frame=S6[0] + 20)
g.rotation_euler = (0, math.radians(92), 0); g.location.z = DESK_Z + 0.035; g.keyframe_insert("rotation_euler", frame=S6[0] + 28); g.keyframe_insert("location", frame=S6[0] + 28)
g.location.z = DESK_Z; g.keyframe_insert("location", frame=S6[0] + 20)
spill = ld.lathe("Spill", [(0.0, 0.0), (0.11, 0.0), (0.0, 0.002)], mat=tm, subdiv=1); spill.location = (0.22, -0.02, DESK_Z + 0.001); spill.scale = (1.2, 0.7, 1)
vis(spill, [(S6[0] + 26, S6[1])])
# the teaser's lone chai glass + headphones/tapes stay for continuity

# ================================================================ phone wall (S2), separate set at x = 30
WX = 30.0
wall_bg = box("PWall", (3, 0.1, 4), (WX, 1.2, 1.6), ld.mat_basic("PWallM", (0.01, 0.01, 0.012), rough=0.6), 0)
pdesk = box("PDesk", (3, 1.6, 0.05), (WX, 0.2, 0.42), ld.mat_basic("PDeskM", (0.02, 0.02, 0.025), rough=0.08), 0)
pm, pb = tex_mat("PW_screen", "tex/phone.png", emit=0.0, rough=0.2)
wall_phones = []
idx = 0
for r in range(5):
    for c in range(4):
        x = WX + (c - 1.5) * 0.36; z = 0.75 + r * 0.62
        b = box(f"wp{r}{c}", (0.3, 0.03, 0.56), (x, 1.12, z), ld.mat_basic("wpB", (0.02, 0.02, 0.025), rough=0.3), 0.02)
        m = pm.copy(); m.name = f"wps{idx}"; bsdf = m.node_tree.nodes["Principled BSDF"]
        s = plane(f"wps{idx}", 0.27, 0.52, (x, 1.1, z), (math.radians(90), 0, 0), m)
        on = S2[0] + 10 + int(idx * 6.5) + random.Random(idx).randint(0, 4)
        key_val(bsdf.inputs["Emission Strength"], [(1, 0.0), (on, 1.1)])
        idx += 1
pl = ld.area_light((WX, -1.2, 2.2), (WX, 1.0, 1.8), size=2.0, power=20, color=(0.6, 0.7, 1.0), name="PWfill")

# ================================================================ cinema hall (S7), separate set at x = -40
CX = -40.0
hall = ld.mat_basic("Hall", (0.05, 0.02, 0.02), rough=0.8)
box("HFloor", (12, 22, 0.1), (CX, 0, -0.05), ld.mat_basic("Carpet", (0.12, 0.02, 0.03), rough=0.95), 0)
box("HBack", (12, 0.2, 8), (CX, 10.5, 4), hall, 0); box("HL", (0.2, 22, 8), (CX - 6, 0, 4), hall, 0); box("HR", (0.2, 22, 8), (CX + 6, 0, 4), hall, 0)
box("HCeil", (12, 22, 0.2), (CX, 0, 7.5), hall, 0)
scm, scb = tex_mat("Screen", "tex/screen.png", emit=0.0, rough=0.6)
plane("Screen", 9.0, 3.75, (CX, 10.35, 3.6), (math.radians(90), 0, 0), scm)
key_val(scb.inputs["Emission Strength"], [(1, 0.0), (S7[0] + 45, 0.6), (S7[0] + 52, 0.85)])
velvet = ld.mat_procedural("Velvet", (0.35, 0.02, 0.03), (0.55, 0.05, 0.06), scale=60, rough=(0.6, 0.9), bump=0.2)
seat_parts = []
proto = []
proto.append(box("seatB", (0.5, 0.1, 0.6), (0, 0.22, 0.75), velvet, 0.03))
proto.append(box("seatC", (0.5, 0.5, 0.12), (0, 0, 0.42), velvet, 0.03))
proto.append(box("seatA", (0.06, 0.5, 0.3), (0.28, 0, 0.55), ld.mat_basic("ArmM", (0.03, 0.02, 0.02), rough=0.4), 0.01))
for o in proto: o.select_set(True)
bpy.context.view_layer.objects.active = proto[0]; bpy.ops.object.join(); seat = bpy.context.object
for r in range(8):
    for c in range(-8, 9):
        if c == 0: continue
        n = seat.copy(); n.data = seat.data; bpy.context.collection.objects.link(n)
        n.location = (CX + c * 0.58 + (0.29 if c < 0 else -0.29), -3 + r * 1.05, 0.12 * r)
bpy.data.objects.remove(seat)
for r in range(8):
    box(f"step{r}", (12, 1.05, 0.12 * r + 0.01), (CX, -3 + r * 1.05, (0.12 * r) / 2), ld.mat_basic("Step", (0.1, 0.02, 0.025), rough=0.95), 0)
beam_m = bpy.data.materials.new("Beam"); beam_m.use_nodes = True
Nb = beam_m.node_tree.nodes; Lb = beam_m.node_tree.links; Nb.remove(Nb["Principled BSDF"])
em = Nb.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1, 0.93, 0.8, 1); em.inputs["Strength"].default_value = 0.0
tr = Nb.new("ShaderNodeBsdfTransparent"); mx = Nb.new("ShaderNodeMixShader"); mx.inputs[0].default_value = 0.05
Lb.new(tr.outputs[0], mx.inputs[1]); Lb.new(em.outputs[0], mx.inputs[2]); Lb.new(mx.outputs[0], Nb["Material Output"].inputs[0])
bpy.ops.mesh.primitive_cone_add(radius1=0.05, radius2=1.6, depth=19, location=(CX, 1.0, 5.6), rotation=(math.radians(-87), 0, 0), vertices=48)
beam = bpy.context.object; ld.assign(beam, beam_m); beam.visible_shadow = False
key_val(em.inputs["Strength"], [(1, 0.0), (S7[0] + 30, 0.25)])
hl = ld.area_light((CX, -6, 6.5), (CX, 4, 1), size=6, power=0, color=(1.0, 0.75, 0.45), name="HouseLight")
key_energy(hl, [(1, 0), (S7[0], 220), (S7[0] + 40, 60)])
scr_light = ld.area_light((CX, 9.8, 3.6), (CX, -4, 1.0), size=8, power=0, color=(0.95, 0.85, 0.85), name="ScreenSpill")
key_energy(scr_light, [(1, 0), (S7[0] + 50, 380)])

# ================================================================ studio lighting by scene
lamp_bulb = ld.point_light((-0.5, 0.35, DESK_Z + 0.42), power=0, color=(1.0, 0.72, 0.42), radius=0.04, name="LampBulb")
key = ld.area_light((-1.2, -1.2, 2.2), (0, 0, 0.9), size=1.5, power=0, color=(1.0, 0.85, 0.65), name="Key")
day = ld.area_light((0.8, -1.6, 2.6), (0, 0.3, 0.9), size=2.5, power=0, color=(1.0, 0.95, 0.88), name="Day2016")
rim = ld.area_light((0.8, 0.9, DESK_Z + 0.9), (0, -0.12, DESK_Z + 0.3), size=0.6, power=40, color=(0.6, 0.75, 1.0), name="Rim")
bpy.context.scene.world = bpy.data.worlds.new("W"); bpy.context.scene.world.use_nodes = True
bpy.context.scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.0
ld.dust_motes(count=60, bounds=((-0.9, 0.9), (-0.6, 1.0), (0.85, 1.9)), size=0.0018, glow=0.7, drift=0.1, frames=(S4[0], S6[1]))
# ON AIR: on in 2016 (S1, S3), off S4, flickers on S5, stutters + dies S6
on = 1.0
keys = [(1, on), (S2[0], on), (S3[0], on), (S4[0], 0)]
keys += [(S5[0] + 50, on), (S5[0] + 53, 0), (S5[0] + 60, on), (S5[0] + 62, 0), (S5[0] + 70, on)]
f = S6[0] + 6; rr = random.Random(3)
while f < S6[0] + 60:
    keys.append((f, 0 if rr.random() < .5 else on)); f += rr.randint(2, 6)
keys += [(S6[0] + 60, 0)]
key_val(red_e.inputs["Strength"], [(k, v * 7) for k, v in keys])
key_val(panel_e.inputs["Strength"], [(k, v * 0.8) for k, v in keys])
key_energy(red_light, [(k, v * 45) for k, v in keys])
lampk = [(1, 60), (S4[0], 0), (S5[0], 30)]
f = S6[0] + 10; rr = random.Random(9)
while f < S6[0] + 58:
    lampk.append((f, 0 if rr.random() < .45 else 30)); f += rr.randint(2, 6)
lampk += [(S6[0] + 58, 0)]
key_energy(lamp_bulb, lampk)
key_energy(key, [(1, 45), (S4[0], 7), (S5[0], 18), (S6[0] + 58, 0)])
key_energy(day, [(1, 160), (S4[0], 0)])
key_energy(moon, [(1, 15), (S4[0], 280), (S5[0], 90), (S6[0] + 58, 160)])

# ================================================================ cameras (one per scene) and the edit
def cam(name, a, b, p0, p1, t0, t1, lens=35, fstop=2.2, focus=None, hand=0.002):
    c, t = ld.camera(p0, t0, lens=lens, fstop=fstop, name=name)
    ld.move(c, [(a, p0), (b, p1)]); ld.move(t, [(a, t0), (b, t1)])
    if focus is not None: c.data.dof.focus_object = focus
    else: c.data.dof.focus_object = t
    if hand: ld.handheld(c, amount=hand, speed=22)
    m = S.timeline_markers.new(name, frame=a); m.camera = c
    return c
Z = DESK_Z
cams = [
 cam("C1", *S1, (0.9, -1.9, Z + 0.62), (0.35, -0.95, Z + 0.4), (0.0, 0.2, Z + 0.35), (0.12, -0.2, Z + 0.22), lens=35, focus=mic_root),
 cam("C2", *S2, (WX + 0.3, -3.6, 1.7), (WX, -2.0, 1.9), (WX, 1.1, 2.0), (WX, 1.1, 2.0), lens=30, fstop=2.8),
 cam("C3", *S3, (0.5, -0.6, Z + 0.6), (0.42, -0.5, Z + 0.52), (0.46, 0.04, Z), (0.36, 0.1, Z + 0.1), lens=32, fstop=2.0),
 cam("C4", *S4, (0.05, -0.62, Z + 0.18), (-0.06, -0.42, Z + 0.13), (-0.16, -0.06, Z + 0.02), (-0.12, 0.0, Z + 0.12), lens=40, fstop=1.6, focus=cas),
 cam("C5", *S5, (0.15, -2.4, Z + 1.15), (0.1, -1.9, Z + 0.95), (0.0, 0.3, Z + 0.3), (0.0, 0.2, Z + 0.4), lens=28, fstop=2.8, focus=mic_root),
 cam("C6", *S6, (0.58, -0.42, Z + 0.24), (0.5, -0.34, Z + 0.2), (0.3, -0.04, Z), (0.28, -0.03, Z + 0.02), lens=38, fstop=1.6, focus=phX),
 cam("C7", *S7, (CX, -7.5, 2.4), (CX, -3.2, 2.0), (CX, 10, 3.4), (CX, 10, 3.5), lens=26, fstop=4.0, hand=0.0015),
]
ld.grade(bloom=0.55, vignette=0.4, dispersion=0.003, gain=(1.02, 0.98, 0.95), saturation=1.05)

if TEST:
    for fr in TEST.split(","):
        fr = int(fr); S.frame_set(fr)
        for i, (a, b) in enumerate(SH):
            if a <= fr <= b: S.camera = cams[i]
        ld.render_still(f"/tmp/r3_{fr}.png", fr)
else:
    ld.render_chunk(os.environ.get("OUT", "frames"))
