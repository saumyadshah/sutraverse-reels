"""Super Kaand Blender teaser (Otlo, 30 Dec 2026): a small night radio studio, ten years after the prank.
Shot A (frames 1-270): slow dolly from the doorway to the broadcast mic; the ON AIR sign flickers on.
Shot B (frames 271-510): low side angle at the mic; ON AIR and the desk lamp stutter, then die; only cold window light stays.
Props: Poly Haven CC0 photoscans (desk, lamp, transceiver, cassette player, clock, frame, shelf, plant); the broadcast mic, boom arm,
headphones, ON AIR lightbox and window city bokeh are modelled here. Run: blender -b -P studio.py  (STILL=<frame> for a test still)."""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.environ.get("GITHUB_WORKSPACE", os.path.abspath("../../..")), "otlo/toolkit/blender"))
import bpy, lookdev as ld
from mathutils import Vector

TEST = os.environ.get("STILL"); LOW = os.environ.get("LOW")
ld.reset()
ld.render_setup(res=(540, 960) if LOW else (1080, 1920), samples=32 if LOW else 56, noise=0.03 if LOW else 0.02,
                bounces=(6, 3, 3, 4), look="AgX - Medium High Contrast", exposure=0.2)
S = bpy.context.scene; S.frame_start, S.frame_end = 1, 380
DESK_Z = 0.74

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
bpy.ops.mesh.primitive_torus_add(major_radius=0.09, minor_radius=0.008, location=(-0.42, -0.18, DESK_Z + 0.012))
hb = bpy.context.object; ld.assign(hb, hp); hb.scale = (1, 1, .3)
for sx in (-1, 1):
    c = cyl("cup", 0.045, 0.035, (-0.42 + sx * 0.09, -0.18, DESK_Z + 0.02), rot=(0, math.radians(90), 0), mat=hp)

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

# ---------------------------------------------------------------- lighting
lamp_bulb = ld.point_light((-0.5, 0.35, DESK_Z + 0.42), power=0, color=(1.0, 0.72, 0.42), radius=0.04, name="LampBulb")
key = ld.area_light((-1.2, -1.2, 2.2), (0, 0, 0.9), size=1.5, power=35, color=(1.0, 0.78, 0.55), name="Key")
rim = ld.area_light((0.8, 0.9, DESK_Z + 0.9), MIC, size=0.6, power=40, color=(0.6, 0.75, 1.0), name="Rim")
bpy.context.scene.world = bpy.data.worlds.new("W"); bpy.context.scene.world.use_nodes = True
bpy.context.scene.world.node_tree.nodes["Background"].inputs[1].default_value = 0.0
ld.dust_motes(count=45, bounds=((-0.9, 0.9), (-0.6, 1.0), (0.9, 1.8)), size=0.0018, glow=0.6, drift=0.1, frames=(1, 380))

# ---------------------------------------------------------------- animation: lights
# ON AIR: off, flickers on around frame 75-100, steady, then shot B stutter 330-430, dies at 440
on = 1.0
keys = [(1, 0), (48, on), (51, 0), (57, on), (59, 0), (66, on)]
f = 246; rr = random.Random(3)
while f < 330:
    keys.append((f, 0 if rr.random() < .5 else on)); f += rr.randint(2, 7)
keys += [(330, on), (338, 0)]
key_val(red_e.inputs["Strength"], [(k, v * 7) for k, v in keys])
key_val(panel_e.inputs["Strength"], [(k, v * 0.8) for k, v in keys])
key_energy(red_light, [(k, v * 45) for k, v in keys])
lampk = [(1, 70)]; f = 262; rr = random.Random(9)
while f < 334:
    lampk.append((f, 0 if rr.random() < .45 else 70)); f += rr.randint(2, 6)
lampk += [(334, 0)]
key_energy(lamp_bulb, lampk)
key_energy(key, [(1, 35), (334, 0)])
key_energy(moon, [(1, 60), (334, 130)])

# ---------------------------------------------------------------- cameras + edit
camA, tA = ld.camera((0.95, -2.7, DESK_Z + 0.75), (0.0, 0.3, DESK_Z + 0.35), lens=40, fstop=2.2, name="CamA")
ld.move(camA, [(1, (0.95, -2.7, DESK_Z + 0.75)), (200, (0.06, -0.78, DESK_Z + 0.36))])
ld.move(tA, [(1, (0.0, 0.3, DESK_Z + 0.35)), (200, (0.0, -0.08, DESK_Z + 0.42))])
camA.data.dof.focus_object = mic_root
ld.handheld(camA, amount=0.0025, speed=24)
camB, tB = ld.camera((0.1, -0.62, DESK_Z + 0.1), (-0.06, -0.05, DESK_Z + 0.44), lens=30, fstop=1.8, name="CamB")
ld.move(camB, [(201, (0.1, -0.62, DESK_Z + 0.1)), (380, (0.06, -0.5, DESK_Z + 0.12))])
camB.data.dof.focus_object = mic_root
ld.handheld(camB, amount=0.002, speed=20)
mA = S.timeline_markers.new("A", frame=1); mA.camera = camA
mB = S.timeline_markers.new("B", frame=201); mB.camera = camB

ld.grade(bloom=0.55, vignette=0.4, dispersion=0.003, gain=(1.02, 0.98, 0.95), saturation=1.05)

if TEST:
    for fr in TEST.split(","):
        S.frame_set(int(fr)); S.camera = camA if int(fr) <= 200 else camB
        ld.render_still(f"/tmp/st_{fr}.png", int(fr))
else:
    ld.render_chunk(os.environ.get("OUT", "frames"))
