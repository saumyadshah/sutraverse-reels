"""Vijaya Vilas · beat 4 · 3D reconstruction: sunlight through a red-sandstone jali and coloured glass into a dim palace hall.
Studio 4.0 bible 3d: procedural modelling (arch + lattice jali), photoscan PBR sandstone and marble, sun + physical sky,
volumetric light shafts, coloured transparent shadows, dust motes, 24 mm f/4, AgX + grade. Labelled "3D reconstruction".
Still: blender -b -P jali3d.py -- still [preview]   Animation (chunked): CHUNK/NCHUNK/OUT env, frames 1..FRAMES.
"""
import sys, os, math
sys.path.insert(0, os.path.join(os.environ.get("GITHUB_WORKSPACE", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../..")), "otlo/toolkit/blender"))
import bpy, bmesh
from mathutils import Vector
import lookdev as ld

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
preview = "preview" in argv
still = "still" in argv or preview
FR = int(os.environ.get("FRAMES", 180))
ld.reset()
ld.render_setup(res=(270, 480) if preview else ((1080, 1920) if still else (540, 960)),
                samples=12 if preview else (96 if still else 40), noise=0.04 if preview else 0.02,
                look="AgX - Medium High Contrast", exposure=0.8, motion_blur=not still, bounces=(6, 3, 3, 6))
S = bpy.context.scene; S.frame_start, S.frame_end = 1, FR
res = "1k" if preview else "2k"
sand = ld.pbr("red_sandstone_wall", res=res, scale=1.2, disp=0.01)
sand_fine = ld.pbr("red_sandstone_wall", res=res, scale=4.0, name="sand_fine")
marble = ld.pbr("marble_01", res=res, scale=1.5)
try:
    b = marble.node_tree.nodes["Principled BSDF"]
    # polished floor: keep the scan's colour, lower roughness for soft reflections of the shafts
    for l in list(marble.node_tree.links):
        if l.to_socket == b.inputs["Roughness"]: marble.node_tree.links.remove(l)
    b.inputs["Roughness"].default_value = 0.16
except Exception:
    pass

# ---- room (6 x 7 x 5 m, back wall at y=3.5 with the window)
W, D, H, T = 6.0, 7.0, 5.0, 0.45
def box(name, size, loc, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode="OBJECT")
    ld.assign(o, mat); return o
floor = box("Floor", (W, D, 0.2), (0, 0, -0.1), marble)
ceil = box("Ceiling", (W, D, 0.2), (0, 0, H + 0.1), sand)
left = box("WallL", (T, D, H), (-W / 2 - T / 2, 0, H / 2), sand)
right = box("WallR", (T, D, H), (W / 2 + T / 2, 0, H / 2), sand)
front = box("WallF", (W + 2 * T, T, H), (0, -D / 2 - T / 2, H / 2), sand)
back = box("WallB", (W + 2 * T, T, H), (0, D / 2 + T / 2, H / 2), sand)

# ---- pointed (Mughal) arch opening, procedural outline
ow, z0, zs, za = 1.5, 0.55, 2.55, 3.45
def outline(n=24):
    pts = [(-ow / 2, z0), (ow / 2, z0), (ow / 2, zs)]
    for i in range(1, n + 1):           # right half of the pointed arch (quadratic curve to apex)
        t = i / n; c = (ow / 2, zs + (za - zs) * 0.62)
        x = (1 - t) ** 2 * (ow / 2) + 2 * (1 - t) * t * c[0] + t * t * 0
        z = (1 - t) ** 2 * zs + 2 * (1 - t) * t * c[1] + t * t * za
        pts.append((x, z))
    for i in range(n - 1, 0, -1):
        x, z = pts[3 + i - 1]; pts.append((-x, z))
    pts.append((-ow / 2, zs))
    return pts
me = bpy.data.meshes.new("ArchCut"); bm = bmesh.new()
vs = [bm.verts.new((x, D / 2 - 0.3, z)) for x, z in outline()]
f = bm.faces.new(vs); r = bmesh.ops.extrude_face_region(bm, geom=[f])
for v in [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]: v.co.y += T + 0.6
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
cut = bpy.data.objects.new("ArchCut", me); bpy.context.collection.objects.link(cut)
bo = back.modifiers.new("arch", "BOOLEAN"); bo.object = cut; bo.operation = "DIFFERENCE"; bo.solver = "EXACT"
bpy.context.view_layer.objects.active = back; bpy.ops.object.modifier_apply(modifier="arch")
bpy.data.objects.remove(cut)
# carved frame moulding around the opening (thin offset outline)
me2 = bpy.data.meshes.new("Frame"); bm = bmesh.new()
out = outline(); vs = [bm.verts.new((x * 1.09, D / 2 - 0.02, z0 + (z - z0) * 1.04)) for x, z in out]
f = bm.faces.new(vs); r = bmesh.ops.extrude_face_region(bm, geom=[f])
for v in [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]: v.co.y -= 0.07
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me2); bm.free()
frame = bpy.data.objects.new("Frame", me2); bpy.context.collection.objects.link(frame)
cut2 = bpy.data.objects.new("Cut2", bpy.data.meshes.new("c2")); bm = bmesh.new()
vs = [bm.verts.new((x, D / 2 - 0.5, z)) for x, z in out]; f = bm.faces.new(vs); r = bmesh.ops.extrude_face_region(bm, geom=[f])
for v in [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]: v.co.y += 1.0
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(cut2.data); bm.free(); bpy.context.collection.objects.link(cut2)
m = frame.modifiers.new("b", "BOOLEAN"); m.object = cut2; m.operation = "DIFFERENCE"; m.solver = "EXACT"
bpy.context.view_layer.objects.active = frame; bpy.ops.object.modifier_apply(modifier="b"); bpy.data.objects.remove(cut2)
bpy.context.view_layer.objects.active = frame; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.cube_project(cube_size=0.5); bpy.ops.object.mode_set(mode="OBJECT")
ld.assign(frame, sand_fine)

# ---- jali: lattice of horizontal, vertical and diagonal stone bars (8-point star voids); bars run into the wall and hide there
yj = D / 2 + T / 2; bw, bd, step = 0.034, 0.10, 0.19
bars = []
def bar(cx, cz, length, ang):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, yj, cz)); o = bpy.context.object
    o.scale = (length, bd, bw); o.rotation_euler = (0, -ang, 0); bars.append(o)
top = zs - 0.05; zc = (z0 + za) / 2; Lh = ow + 0.5; Lv = za - z0 + 0.6
k = -int(ow / step)
for i in range(int(-ow / 2 / step) - 1, int(ow / 2 / step) + 2): bar(i * step, zc, Lv, math.pi / 2)
for j in range(int((za - z0) / step) + 2): bar(0, z0 + j * step, Lh, 0)
diag = math.hypot(ow, za - z0) + 0.6
for i in range(-14, 15):
    off = i * step * math.sqrt(2) / 1.0
    for a in (math.pi / 4, -math.pi / 4):
        bar(off * math.cos(a + math.pi / 2), zc + off * math.sin(a + math.pi / 2), diag, a)
# join the bars; whatever runs past the opening is buried inside the wall, so no boolean is needed
bpy.ops.object.select_all(action="DESELECT")
for o in bars: o.select_set(True)
bpy.context.view_layer.objects.active = bars[0]; bpy.ops.object.join()
jali = bpy.context.object; jali.name = "Jali"
bv = jali.modifiers.new("bevel", "BEVEL"); bv.width = 0.006; bv.segments = 2
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.cube_project(cube_size=0.4); bpy.ops.object.mode_set(mode="OBJECT")
ld.assign(jali, sand_fine)
# stone transom where the glass begins
box("Transom", (ow + 0.05, bd + 0.16, 0.07), (0, yj - 0.04, top + 0.03), sand_fine)

# ---- coloured glass in the arch head: panes as vertical strips; transparent coloured shadows paint the floor
def glass(col):
    mt = bpy.data.materials.new("Glass"); mt.use_nodes = True; N = mt.node_tree.nodes; L = mt.node_tree.links
    p = N["Principled BSDF"]; p.inputs["Base Color"].default_value = (*col, 1); p.inputs["Transmission Weight"].default_value = 1
    p.inputs["Roughness"].default_value = 0.08
    tr = N.new("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value = (*[c * 1.0 for c in col], 1)
    lp = N.new("ShaderNodeLightPath"); mx = N.new("ShaderNodeMixShader")
    L.new(lp.outputs["Is Shadow Ray"], mx.inputs[0]); L.new(p.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], N["Material Output"].inputs["Surface"]); return mt
cols = [(0.85, 0.12, 0.08), (0.95, 0.62, 0.08), (0.1, 0.35, 0.85), (0.95, 0.62, 0.08), (0.85, 0.12, 0.08), (0.15, 0.6, 0.3), (0.1, 0.35, 0.85)]
n = len(cols); pw = ow / n
for i, c in enumerate(cols):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(-ow / 2 + pw * (i + 0.5), yj - 0.075, (top + za) / 2 + 0.05))
    p = bpy.context.object; p.rotation_euler = (math.pi / 2, 0, 0); p.scale = (pw * 0.98, za - top + 0.1, 1)
    ld.assign(p, glass(c))
# lead/stone mullions between panes
for i in range(1, n):
    box(f"Mull{i}", (0.025, 0.05, za - top), (-ow / 2 + pw * i, yj - 0.075, (top + za) / 2), sand_fine)

# ---- outside: bright sea-sky (physical sky) and a hard sun aimed through the window into the hall
ld.sky_nishita(elev=30, rot=160, strength=0.35, dust=1.0)
sun = bpy.data.lights.new("Sun", "SUN"); sun.energy = 13.0; sun.angle = math.radians(0.5); sun.color = (1.0, 0.86, 0.68)
so = bpy.data.objects.new("Sun", sun); bpy.context.collection.objects.link(so)
d = Vector((0.32, -1.0, -0.62)).normalized()
so.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
# faint bounce fill so the hall is dim, not black
fill = ld.area_light((0, -2.5, 3.2), (0, 2, 1.8), size=4, power=150, color=(1.0, 0.72, 0.5), name="Bounce")
fill.visible_volume_scatter = False; fill.visible_camera = False; fill.visible_glossy = False   # lifts the walls, never fogs the air
side = ld.area_light((-2.6, 1.5, 2.6), (0, 3.4, 2.0), size=2.5, power=70, color=(1.0, 0.62, 0.42), name="WallKiss")
side.visible_volume_scatter = False; side.visible_camera = False; side.visible_glossy = False   # warm grazing light reveals the red sandstone

# ---- atmosphere: hall-only fog (domain inside the room, starting below the floor) + dust in the beams
if not os.environ.get("NOFOG"): ld.fog_volume(size=(W - 0.05, D - 0.05, H + 0.3), center=(0, 0, H / 2 - 0.15), density=float(os.environ.get("FOG", 0.25)),
              anisotropy=0.7, color=(1.0, 0.93, 0.86), height_falloff=False, step_rate=6.0 if preview else 3.0)
if not preview:
    ld.dust_motes(count=220, bounds=((-0.4, 1.5), (0.6, 3.3), (0.15, 3.0)), size=0.0025, glow=0.0, drift=0.12, frames=(1, FR))   # not emissive: specks only show where the sun hits them

# ---- camera: low 24 mm view across the floor pattern to the window; slow push-in for the animation
cam, tgt = ld.camera(loc=(1.15, -2.4, 1.15), target=(0.0, 3.4, 1.95), lens=24, fstop=4.0, focus=(0.0, 3.5, 1.6))
if not still:
    ld.move(cam, [(1, (1.15, -2.4, 1.15)), (FR, (0.65, -0.9, 1.3))])
    ld.handheld(cam, amount=0.0025, speed=30)
ld.grade(bloom=0.7, vignette=0.45, dispersion=0.003, gain=(1.05, 1.0, 0.94), lift=(1.0, 0.99, 1.02), saturation=1.05)

if still:
    ld.render_still(os.environ.get("OUT_PNG", "jali_still_preview.png" if preview else "jali_still.png"), frame=1)
else:
    ld.render_chunk(os.environ.get("OUT", "frames3d"))
