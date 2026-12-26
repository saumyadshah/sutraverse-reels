"""Viksit Gujarat competition Reel · "Stepwell to skyline" · beat 1-2 · an ORIGINAL 3D stepwell inspired by the layout of
Rani ki Vav (Patan): a long stepped trench going seven levels down, a pillared pavilion on every landing whose storeys rise
back to ground level (one storey per level), tiered side walls with rows of carved niches, the well at the far end.
Not a survey-accurate replica; built from scratch (procedural geometry + Poly Haven CC0 scans), so the competition's
"original or properly licensed" rule holds.
Still: blender -b -P stepwell3d.py -- still [preview]
"""
import sys, os, math
sys.path.insert(0, os.path.join(os.environ.get("GITHUB_WORKSPACE", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../..")), "otlo/toolkit/blender"))
import bpy, bmesh
from mathutils import Vector
import lookdev as ld

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
preview = "preview" in argv
animtest = "animtest" in argv
still = "still" in argv or preview
ld.reset()
ld.render_setup(res=(270, 480) if (preview or animtest) else (1080, 1920), samples=10 if animtest else (16 if preview else 128), noise=0.04 if preview else 0.015,
                look="AgX - Medium High Contrast", exposure=0.3, motion_blur=False, bounces=(6, 3, 3, 6))
res = "1k" if preview else "2k"
stone = ld.pbr("large_sandstone_blocks_01", res=res, scale=2.6, disp=0.0)
carve = ld.pbr("large_sandstone_blocks_01", res=res, scale=5.0, name="carve")
ground_m = ld.pbr("dry_ground_01", res=res, scale=0.25)

LEVELS, STEP_L, DROP, W = 7, 10.0, 3.0, 9.2   # each level: 5 m landing + 5 m flight, 3 m down; trench 9.2 m wide
HW = W / 2

def boxes(name, specs, mat):
    """specs: list of (size(x,y,z), center(x,y,z)); one mesh, cube-projected UVs."""
    bm = bmesh.new()
    for (sx, sy, sz), (cx, cy, cz) in specs:
        r = bmesh.ops.create_cube(bm, size=1.0)
        for v in r["verts"]:
            v.co.x = v.co.x * sx + cx; v.co.y = v.co.y * sy + cy; v.co.z = v.co.z * sz + cz
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cube_project(cube_size=2.0)
    bpy.ops.object.mode_set(mode="OBJECT"); o.select_set(False)
    ld.assign(o, mat); return o

# ---- floor: landings + flights of steps (0.3 rise, 0.5 run)
fl = []
for k in range(LEVELS + 1):
    z = -DROP * k; y0 = STEP_L * k
    fl.append(((W, 5.0, 1.0), (0, y0 + 2.5, z - 0.5)))            # landing
    if k < LEVELS:
        for i in range(10):
            zt = z - 0.3 * (i + 1)
            fl.append(((W, 0.5, 1.0), (0, y0 + 5.0 + 0.5 * i + 0.25, zt - 0.5)))
boxes("Floor", fl, stone)
END_Y = STEP_L * (LEVELS + 1)

# ---- side walls with tiered cornices and rows of carved niches
wl, nc = [], []
ZB = -DROP * LEVELS - 1.0
for s in (-1, 1):
    wl.append(((1.2, END_Y + 8, -ZB + 0.6), (s * (HW + 0.6), END_Y / 2 - 2, (ZB + 0.6) / 2)))
    for t in range(LEVELS + 1):                                   # cornice bands every storey
        zc = -DROP * t
        wl.append(((0.5, END_Y + 8, 0.28), (s * (HW - 0.2), END_Y / 2 - 2, zc - 0.14)))
        wl.append(((0.32, END_Y + 8, 0.16), (s * (HW - 0.3), END_Y / 2 - 2, zc - 0.4)))
    for t in range(LEVELS):                                        # niche row between bands
        zc = -DROP * t - 1.75
        y = 0.8
        while y < END_Y + 1:
            # a niche is visible only above the floor at that y
            floor_here = -DROP * min(LEVELS, max(0, (y - 5) / STEP_L + (1 if (y % STEP_L) > 5 else 0)))
            if zc - 1.0 > floor_here - 0.2 or True:
                nc.append(((0.16, 0.95, 1.9), (s * (HW - 0.08), y, zc)))            # frame
                nc.append(((0.10, 0.55, 0.22), (s * (HW - 0.17), y, zc + 1.05)))     # little roof
                nc.append(((0.10, 0.70, 0.12), (s * (HW - 0.14), y, zc - 0.95)))     # sill
            y += 1.3
boxes("Walls", wl, carve)
boxes("Niches", nc, carve)

# ---- pavilions: on landing k, k storeys of 4 pillars + beams, top reaching ground level
pv = []
for k in range(1, LEVELS + 1):
    z0 = -DROP * k; yc = STEP_L * k + 2.5
    for st in range(k):
        zs = z0 + DROP * st
        for x in (-HW + 0.45, -1.5, 1.5, HW - 0.45):
            pv.append(((0.62, 0.62, 0.35), (x, yc, zs + 0.175)))           # base
            pv.append(((0.42, 0.42, 1.9), (x, yc, zs + 0.35 + 0.95)))       # shaft
            for zz in (0.75, 1.0, 1.25, 1.75, 2.05):
                pv.append(((0.5, 0.5, 0.07), (x, yc, zs + zz)))           # carved rings
            pv.append(((0.48, 0.48, 0.3), (x, yc, zs + 1.5)))               # medallion block
            pv.append(((0.56, 0.56, 0.22), (x, yc, zs + 2.36)))             # capital
            pv.append(((0.9, 0.36, 0.14), (x, yc, zs + 2.54)))              # bracket
        pv.append(((W, 0.7, 0.32), (0, yc, zs + 2.77)))                     # beam
        pv.append(((W, 0.5, 0.1), (0, yc, zs + 2.97)))
boxes("Pavilions", pv, carve)

# ---- far end: the well (a deep round shaft behind the last landing)
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=5.0, depth=26, location=(0, END_Y + 4.5, -DROP * LEVELS + 2))
cyl = bpy.context.object; cyl.name = "Well"
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.flip_normals(); bpy.ops.uv.cylinder_project(); bpy.ops.object.mode_set(mode="OBJECT")
ld.assign(cyl, stone)
wat = ld.mat_water(tint=(0.32, 0.5, 0.42), depth=2.0)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, END_Y + 2, -DROP * LEVELS - 0.05)); wp = bpy.context.object; wp.scale = (W, 14, 1)
ld.assign(wp, wat)

# ---- ground at the top, with the trench cut out (two slabs either side + slab behind the camera)
gl = [((40, END_Y + 60, 0.4), (s * (HW + 1.2 + 20), END_Y / 2, -0.2)) for s in (-1, 1)]
gl.append(((W + 2.4, 30, 0.4), (0, -15, -0.2)))
gl.append(((W + 2.4, 30, 0.4), (0, END_Y + 25, -0.2)))
boxes("Ground", gl, stone)

# ---- light: low morning sun raking across the trench, haze inside it
ld.sky_nishita(elev=20, rot=160, strength=0.42, dust=2.0, sun_lamp=True, sun_power=3.0)
ld.fog_volume(size=(W + 2, END_Y + 10, 26), center=(0, END_Y / 2, -12 - 1.5), density=0.014, anisotropy=0.65, color=(1.0, 0.92, 0.82))

cam = ld.camera((0.8, 18.5, -4.4), (0, 60, -3.5), lens=16, fstop=8.0, name="Cam")
ld.grade(bloom=0.45, vignette=0.38, gain=(1.1, 0.98, 0.8), gamma=(1.0, 1.0, 1.05))
if still:
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stepwell_preview.png" if preview else "stepwell_still.png")
    ld.render_still(out)

if animtest:
    S = bpy.context.scene; S.frame_start, S.frame_end = 1, 72
    ld.move(cam[0] if isinstance(cam, tuple) else cam, [(1, (0.8, 18.5, -4.4)), (72, (0.2, 25.5, -4.0))])
    ld.render_chunk(os.path.join(os.path.dirname(os.path.abspath(__file__)), "animtest"))
