# Dayro · Studio 4.0 · Blender reconstruction ("Otlo blender" workflow, Blender 4.5 LTS, Cycles CPU, 24 fps, 540x960)
# A night dayro stage: white gadi (floor mattress) with bolsters, a harmonium, a tabla pair and a mic, warm spotlights,
# a deep red backdrop. Notes rain down from above, fluttering, and pile up around the harmonium until it is nearly buried.
# Notes are stylised plain paper slips (no currency design). 336 frames (14 s): light rain -> storm -> a mound.
# env CHUNK / NCHUNK / OUT as umb3d.py; TEST=f1,f2 renders stills.
import bpy, math, os, random, time
from mathutils import Vector
random.seed(11)
N = 336
CH, NCH = int(os.getenv('CHUNK', 0)), int(os.getenv('NCHUNK', 1)); OUT = os.getenv('OUT', 'bl_out'); TEST = os.getenv('TEST')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = int(os.getenv('SAMPLES', 18))
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.render.resolution_percentage = int(os.getenv('PCT', 100)); sc.render.fps = 24; sc.frame_start, sc.frame_end = 1, N
vt = [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items]
sc.view_settings.view_transform = 'Filmic' if 'Filmic' in vt else 'AgX'; sc.view_settings.exposure = -0.2
col = bpy.context.collection
def link(o): col.objects.link(o); return o
def principled(name, rgb, rough=.7, emis=None, sss=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    if emis: b.inputs['Emission Color'].default_value = (*emis[0], 1); b.inputs['Emission Strength'].default_value = emis[1]
    if sss: b.inputs['Subsurface Weight'].default_value = sss
    return m
def noisy(name, c1, c2, scale=6, bump=.2, rough=.8):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 10
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); cr = nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].color = (*c1, 1); cr.color_ramp.elements[1].color = (*c2, 1)
    nt.links.new(nz.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m
def cube(name, loc, size, m=None, bevel=0):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name; o.scale = [s / 2 for s in size]
    bpy.ops.object.transform_apply(scale=True)
    if bevel: md = o.modifiers.new('bv', 'BEVEL'); md.width = bevel; md.segments = 3
    if m: o.data.materials.append(m)
    return o
def cyl(name, loc, r, d, m=None, rot=(0, 0, 0), v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v); o = bpy.context.object; o.name = name
    if m: o.data.materials.append(m)
    bpy.ops.object.shade_smooth(); return o

# ---------- stage ----------
floor = cube('stage', (0, 0, -.05), (12, 10, .1), noisy('boards', (.12, .07, .04), (.22, .13, .07), scale=3))
gadi = cube('gadi', (0, .3, .07), (4.2, 2.4, .14), noisy('cloth', (.82, .8, .74), (.92, .9, .85), scale=40, bump=.05, rough=.95), bevel=.05)
for x in (-1.9, 1.9):
    b = cyl('bolster', (x, 1.2, .3), .18, 1.0, noisy('bol', (.55, .08, .06), (.7, .14, .08), scale=30, bump=.05), rot=(math.pi / 2, 0, 0))
back = cube('back', (0, 3.2, 2.5), (12, .1, 5), noisy('curtain', (.32, .02, .03), (.5, .05, .05), scale=4, bump=.3))
# harmonium: wooden box, white keys, bellows
wood = noisy('harmwood', (.2, .08, .03), (.34, .15, .06), scale=12, bump=.05, rough=.45)
harm = bpy.data.objects.new('harm', None); link(harm); harm.location = (-.2, .1, .14)
hb = cube('hbody', (0, 0, .17), (.9, .42, .34), wood, bevel=.01); hb.parent = harm
keys = cube('keys', (0, -.14, .35), (.78, .14, .03), principled('ivory', (.92, .9, .84), .4)); keys.parent = harm
for i in range(14):
    k = cube('bk', (-.36 + i * .056, -.12, .375), (.025, .09, .025), principled('black', (.02, .02, .02), .3)); k.parent = harm
bel = cube('bellows', (0, .24, .17), (.86, .08, .3), principled('bel', (.08, .05, .04), .8)); bel.parent = harm
# tabla pair
cyl('tabla', (.9, -.1, .32), .14, .36, noisy('tw', (.25, .1, .04), (.38, .18, .08), scale=10))
cyl('tabla_top', (.9, -.1, .505), .135, .01, principled('skin', (.78, .72, .6), .6))
bpy.ops.mesh.primitive_uv_sphere_add(radius=.2, location=(1.35, -.05, .3)); d = bpy.context.object; d.scale = (1, 1, .9)
d.data.materials.append(principled('brass', (.75, .52, .2), .3)); bpy.ops.object.shade_smooth()
cyl('bayan_top', (1.35, -.05, .48), .16, .01, principled('skin2', (.7, .64, .52), .6))
# mic on a short stand
cyl('micstand', (.45, -.5, .45), .012, .7, principled('steel', (.6, .6, .62), .25))
bpy.ops.mesh.primitive_uv_sphere_add(radius=.045, location=(.45, -.5, .82)); bpy.context.object.data.materials.append(principled('mic', (.1, .1, .1), .4))

# ---------- notes: stylised slips (pink, green, violet tints, no design), each falls with a flutter and lands ----------
tints = [(.82, .36, .48), (.45, .7, .42), (.6, .46, .78), (.88, .62, .32), (.5, .72, .66)]
nm = [principled(f'note{i}', c, .55, sss=.15) for i, c in enumerate(tints)]
bpy.ops.mesh.primitive_plane_add(size=1); base = bpy.context.object; base.scale = (.15, .065, 1); bpy.ops.object.transform_apply(scale=True)
base_me = base.data; bpy.data.objects.remove(base, do_unlink=True)
heap = {}   # grid cell -> current pile height, so later notes land higher (a mound grows round the harmonium)
def land_height(x, y):
    k = (round(x / .12), round(y / .12)); h = heap.get(k, .14 if abs(x) < 2.1 and -.9 < y < 1.5 else 0)
    if abs(x + .2) < .45 and abs(y - .1) < .21: h = max(h, .48)   # on top of the harmonium
    heap[k] = h + .022; return h + .006
NOTES = 800
for i in range(NOTES):
    f0 = int(1 + (i / NOTES) ** .62 * (N - 40))                   # sparse at first, then a storm
    # land near the harmonium more and more (mound), spread wide early
    spread = 1.9 - 1.35 * (i / NOTES)
    x = random.gauss(-.2, spread * .55); y = random.gauss(.05, spread * .35)
    x = max(-2.8, min(2.8, x)); y = max(-1.4, min(1.6, y))
    z_end = land_height(x, y)
    o = link(bpy.data.objects.new(f'n{i}', base_me.copy())); o.data.materials.append(random.choice(nm))
    dur = random.randint(40, 64); sx = random.uniform(-.6, .6)
    pts = [(f0, Vector((x + sx, y + random.uniform(-.3, .3), 4.6)), (random.uniform(0, 6), random.uniform(0, 6), random.uniform(0, 6))),
           (f0 + dur // 3, Vector((x - sx * .6, y, 3.0)), (random.uniform(0, 6), random.uniform(0, 6), random.uniform(0, 6))),
           (f0 + 2 * dur // 3, Vector((x + sx * .3, y, 1.4)), (random.uniform(0, 6), random.uniform(0, 6), random.uniform(0, 6))),
           (f0 + dur, Vector((x, y, z_end)), (random.uniform(-.15, .15), random.uniform(-.15, .15), random.uniform(0, 6.28)))]
    o.location = pts[0][1]; o.scale = (0, 0, 0); o.keyframe_insert('scale', frame=1)
    if f0 > 1: o.keyframe_insert('scale', frame=f0 - 1)
    o.scale = (1, 1, 1); o.keyframe_insert('scale', frame=f0)
    for f, p, r in pts:
        o.location = p; o.rotation_euler = r; o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)

# ---------- light: warm spots from the front, a backlight, faint haze ----------
def spot(loc, target, energy, color, size=40, blend=.5):
    bpy.ops.object.light_add(type='SPOT', location=loc); L = bpy.context.object; L.data.energy = energy; L.data.color = color
    L.data.spot_size = math.radians(size); L.data.spot_blend = blend; L.data.shadow_soft_size = .4
    L.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return L
spot((-3, -4, 5), (0, .2, .3), 2600, (1, .78, .5), 34)
spot((3.5, -3.5, 4.5), (0, .2, .3), 1500, (1, .62, .4), 38)
spot((0, 2.8, 4.8), (0, .2, .5), 900, (.95, .5, .3), 50)
bpy.ops.object.light_add(type='AREA', location=(0, -5, 1.2), rotation=(math.radians(88), 0, 0)); fl = bpy.context.object; fl.data.size = 5; fl.data.energy = 120; fl.data.color = (.6, .65, 1)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (.006, .004, .006, 1)

# ---------- camera: slow push towards the harmonium, slight rise ----------
cd = bpy.data.cameras.new('cam'); cd.lens = 35; cam = link(bpy.data.objects.new('cam', cd)); sc.camera = cam
cd.dof.use_dof = True; cd.dof.aperture_fstop = 3.5
tgt = link(bpy.data.objects.new('tgt', None)); tgt.location = (-.1, .35, .55); cd.dof.focus_object = tgt
tr = cam.constraints.new('TRACK_TO'); tr.target = tgt; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
cam.location = (.5, -3.4, 2.3); cam.keyframe_insert('location', frame=1)
cam.location = (.15, -2.4, 1.75); cam.keyframe_insert('location', frame=N)

os.makedirs(OUT, exist_ok=True); sc.render.image_settings.file_format = 'PNG'
if TEST:
    for f in [int(x) for x in TEST.split(',')]:
        sc.frame_set(f); sc.render.filepath = os.path.abspath(f'{OUT}/t_{f:04d}.png'); bpy.ops.render.render(write_still=True)
else:
    per = math.ceil(N / NCH); a, b = 1 + CH * per, min(N, (CH + 1) * per); t0 = time.time()
    for f in range(a, b + 1):
        p = os.path.abspath(f'{OUT}/f_{f:04d}.png')
        if os.path.exists(p): continue
        sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
    print('RENDER_SECONDS', round(time.time() - t0, 1), 'frames', a, b)
