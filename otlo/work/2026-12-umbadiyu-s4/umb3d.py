# Umbadiyu · Studio 4.0 · Blender reconstruction (runs headless in the "Otlo blender" workflow, Blender 4.5 LTS, Cycles CPU).
# Two shots in one timeline, 24 fps, 540x960:
#   frames   1-144  BURY  (6 s): a matla filled with vegetables, leaves at the neck, turns upside down, drops into a pit
#                    in the earth (cut-away section), soil closes over it and a dung-cake fire lights up on top.
#   frames 145-336  CUT   (8 s): the buried, upside-down pot in section, fire glowing above; the camera drifts round it.
# Steam, heat arrows and labels are added later as motion graphics, so this file draws only the physical world.
# env CHUNK / NCHUNK: render only this job's share of frames; OUT: output folder (default blender_out). TEST=1: a few stills.
import bpy, math, os, random, time
from mathutils import Vector
random.seed(7)
B_END, N = 144, 336
CH, NCH = int(os.getenv('CHUNK', 0)), int(os.getenv('NCHUNK', 1)); OUT = os.getenv('OUT', 'blender_out'); TEST = os.getenv('TEST')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = int(os.getenv('SAMPLES', 18))
sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.render.resolution_percentage = int(os.getenv('PCT', 100)); sc.render.fps = 24; sc.frame_start, sc.frame_end = 1, N
sc.view_settings.view_transform = 'Filmic' if 'Filmic' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'AgX'
sc.view_settings.exposure = -0.3
try: sc.view_settings.look = 'AgX - Medium High Contrast' if sc.view_settings.view_transform == 'AgX' else 'Medium High Contrast'
except Exception: pass
col = bpy.context.collection

def link(o): col.objects.link(o); return o

def principled(name, rgb, rough=.8, emis=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    if emis: b.inputs['Emission Color'].default_value = (*emis[0], 1); b.inputs['Emission Strength'].default_value = emis[1]
    return m

def noisy(name, c1, c2, scale=6, bump=.25, rough=.9, strata=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 12
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); cr = nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].color = (*c1, 1); cr.color_ramp.elements[1].color = (*c2, 1); fac = nz.outputs['Fac']
    if strata:   # horizontal soil layers: a wave along z mixed with the noise
        wv = nt.nodes.new('ShaderNodeTexWave'); wv.bands_direction = 'Z'; wv.inputs['Scale'].default_value = 1.6; wv.inputs['Distortion'].default_value = 3
        nt.links.new(tc.outputs['Object'], wv.inputs['Vector']); mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MULTIPLY_ADD'
        mx.inputs[1].default_value = .18; nt.links.new(wv.outputs['Fac'], mx.inputs[0]); nt.links.new(nz.outputs['Fac'], mx.inputs[2]); fac = mx.outputs[0]
        mp = nt.nodes.new('ShaderNodeMapRange'); mp.inputs['From Max'].default_value = 1.18; nt.links.new(fac, mp.inputs['Value']); fac = mp.outputs['Result']
    nt.links.new(fac, cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def ember_mat():
    """dung cakes: dark crust with glowing orange cracks (emission driven by noise)"""
    m = bpy.data.materials.new('ember'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .95
    b.inputs['Base Color'].default_value = (.05, .035, .025, 1)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9; nz.inputs['Detail'].default_value = 8
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .6; cr.color_ramp.elements[0].color = (0, 0, 0, 1)
    cr.color_ramp.elements[1].position = .72; cr.color_ramp.elements[1].color = (1, 1, 1, 1)
    nt.links.new(nz.outputs['Fac'], cr.inputs['Fac']); b.inputs['Emission Color'].default_value = (1.0, .32, .05, 1)
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = 8
    nt.links.new(cr.outputs['Color'], mul.inputs[0]); nt.links.new(mul.outputs[0], b.inputs['Emission Strength'])
    return m, mul

def boolean(o, cutter, op='DIFFERENCE'):
    md = o.modifiers.new('b', 'BOOLEAN'); md.operation = op; md.object = cutter; md.solver = 'EXACT'
    bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier=md.name)

def cube(name, loc, size):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name; o.scale = [s / 2 for s in size]
    bpy.ops.object.transform_apply(scale=True); return o

def remove(o): bpy.data.objects.remove(o, do_unlink=True)

def setmat(o, m):
    # booleans copy empty material slots from the cutters; reset so every face uses this material
    o.data.materials.clear(); o.data.materials.append(m)
    for pg in o.data.polygons: pg.material_index = 0

# ---------- earth in section: front face at y=0, a pit cut into it ----------
soil = cube('soil', (0, 2, -2.5), (9, 4, 5)); setmat(soil, noisy('soil', (.11, .065, .035), (.26, .16, .09), scale=5, bump=.4, strata=True))
pit = None
bpy.ops.mesh.primitive_cylinder_add(radius=.86, depth=2.2, location=(0, 0, -.95), vertices=96); pit = bpy.context.object
boolean(soil, pit); remove(pit)
ash = cube('ash', (0, 2, .015), (9, 4, .03)); bpy.ops.mesh.primitive_cylinder_add(radius=.86, depth=.2, location=(0, 0, .02), vertices=96); hole = bpy.context.object; boolean(ash, hole); remove(hole); setmat(ash, noisy('ash', (.33, .31, .29), (.55, .53, .5), scale=14, bump=.6))
# pit lining: a slightly darker baked earth shell so the cavity reads
bpy.ops.mesh.primitive_cylinder_add(radius=.88, depth=2.18, location=(0, 0, -.96), vertices=96); lin = bpy.context.object
c2 = cube('c2', (0, -2, -1), (4, 4, 4)); boolean(lin, c2); remove(c2)
import bmesh as _bm
_b = _bm.new(); _b.from_mesh(lin.data)        # drop the flat cut face at y=0, or it covers the pit like a wall
_bm.ops.delete(_b, geom=[f for f in _b.faces if f.calc_center_median().y < .001 and abs(f.normal.y) > .9], context='FACES')
_b.to_mesh(lin.data); _b.free()
bpy.ops.object.modifier_add(type='SOLIDIFY'); lin.modifiers[-1].thickness = .03; setmat(lin, noisy('baked', (.025, .016, .01), (.07, .045, .028), scale=8))

# ---------- the matla (clay pot), cut in half to show inside; built upright, pivot at its centre ----------
pot = bpy.data.objects.new('potrig', None); link(pot)
import bmesh
def profile():
    pts = []
    for i in range(0, 25):                       # outer belly: bottom pole -> shoulder
        a = -math.pi / 2 + i * (math.pi / 2 + .72) / 24; pts.append((max(.0001, .68 * math.cos(a)), .63 * math.sin(a)))
    pts += [(.27, .66), (.27, .8), (.33, .84), (.32, .9), (.22, .9), (.2, .8), (.2, .62)]
    for i in range(24, -1, -1):                  # inner belly back down to the bottom
        a = -math.pi / 2 + i * (math.pi / 2 + .62) / 24; pts.append((max(.0001, .61 * math.cos(a)), .56 * math.sin(a)))
    return pts
P = profile(); bm = bmesh.new(); S = 64; rings = []
for s in range(S + 1):
    th = s * math.pi / S                          # half revolution: theta 0..pi covers y >= 0 (the back half)
    rings.append([bm.verts.new((r * math.cos(th), r * math.sin(th), z)) for r, z in P])
n = len(P)
for s in range(S):
    for i in range(n - 1): bm.faces.new((rings[s][i], rings[s + 1][i], rings[s + 1][i + 1], rings[s][i + 1]))
caps = [bm.faces.new(rings[0]), bm.faces.new(list(reversed(rings[S])))]   # the two cut faces (solid clay section)
bmesh.ops.triangulate(bm, faces=caps, quad_method='BEAUTY', ngon_method='EAR_CLIP'); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0002); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
for f in bm.faces:
    f.normal_update()
    if abs(f.normal.y) > .98 and f.normal.y > 0: f.normal_flip()
me = bpy.data.meshes.new('pot'); bm.to_mesh(me); bm.free(); body = link(bpy.data.objects.new('pot', me))
for pg in me.polygons: pg.use_smooth = True
setmat(body, noisy('clay', (.55, .22, .08), (.72, .33, .14), scale=10, bump=.15, rough=.85)); body.parent = pot

VEG = {'potato': ((.42, .3, .15), (.11, .09, .085)), 'sweet': ((.42, .1, .04), (.17, .075, .075)), 'yam': ((.22, .07, .2), (.12, .1, .095)),
       'papdi': ((.14, .27, .06), (.16, .06, .025)), 'kand': ((.36, .26, .18), (.13, .11, .1))}
vm = {k: principled(k, v[0], .82) for k, v in VEG.items()}
masala = principled('masala', (.18, .3, .08), .9)
placed = []
for i in range(160):
    for _ in range(60):
        p = Vector((random.uniform(-.5, .5), random.uniform(.0, .52), random.uniform(-.5, .5)))
        if (p.x ** 2 + p.y ** 2 + (p.z / .9) ** 2) ** .5 > .53: continue
        if all((p - q).length > .125 for q in placed): break
    else: continue
    placed.append(p); k = random.choice(['potato'] * 3 + ['sweet'] * 2 + ['papdi'] * 3 + ['yam', 'kand']); sx, sy, sz = VEG[k][1]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=24, ring_count=12, location=p); o = bpy.context.object
    o.scale = (sx, sy, sz); o.rotation_euler = (random.random() * 3, random.random() * 3, random.random() * 3)
    o.data.materials.append(vm[k]); o.parent = pot; bpy.ops.object.shade_smooth()
# green masala specks and the leaf plug in the neck
for i in range(26):
    p = Vector((random.uniform(-.45, .45), random.uniform(.03, .45), random.uniform(-.45, .45)))
    if p.length > .5: continue
    bpy.ops.mesh.primitive_ico_sphere_add(radius=.035, location=p); o = bpy.context.object; o.data.materials.append(masala); o.parent = pot
leaf = principled('leaf', (.08, .22, .05), .6)
for i in range(18):
    a = random.random() * 6.283; r = random.uniform(0, .17); z = random.uniform(.6, .86)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=16, ring_count=8, location=(r * math.cos(a), abs(r * math.sin(a)) + .02, z)); o = bpy.context.object
    o.scale = (.11, .045, .012); o.rotation_euler = (random.uniform(-1, 1), random.uniform(-1, 1), a); o.data.materials.append(leaf); o.parent = pot

# ---------- soil that closes over the pot, the fire on top ----------
cap = cube('cap', (0, .43, -.18), (1.72, .86, .42)); setmat(cap, noisy('fill', (.09, .055, .03), (.22, .14, .08), scale=9, bump=.5))
cap_rig = bpy.data.objects.new('caprig', None); link(cap_rig); cap_rig.location = (0, 0, 0.02); cap.parent = cap_rig; cap.location = (0, .43, -.2)
em, em_strength = ember_mat(); fire = bpy.data.objects.new('fire', None); link(fire)
for i in range(30):
    a = random.random() * 6.283; r = random.uniform(.05, 1.3)
    bpy.ops.mesh.primitive_cylinder_add(radius=random.uniform(.15, .24), depth=.06, location=(r * math.cos(a), abs(r * math.sin(a)) * .9 + .05, .07 + random.random() * .06))
    o = bpy.context.object; o.rotation_euler = (random.uniform(-.25, .25), random.uniform(-.25, .25), 0); o.data.materials.append(em); o.parent = fire
cane = principled('cane', (.42, .33, .18), .8)
for i in range(30):
    a = random.random() * 6.283; r = random.uniform(.1, 1.3)
    bpy.ops.mesh.primitive_cylinder_add(radius=.012, depth=random.uniform(.25, .5), location=(r * math.cos(a), abs(r * math.sin(a)) + .08, .1))
    o = bpy.context.object; o.rotation_euler = (math.pi / 2 + random.uniform(-.3, .3), 0, random.random() * 6.283); o.data.materials.append(cane); o.parent = fire
lights = []
for x, y in ((-.5, .5), (.45, .7), (0, .3)):
    bpy.ops.object.light_add(type='POINT', location=(x, y, .35)); L = bpy.context.object; L.data.color = (1, .45, .14); L.data.shadow_soft_size = .3; lights.append(L)
# moonlight / fill so the section reads, cool and low
bpy.ops.object.light_add(type='AREA', location=(1.8, -4.5, -.6), rotation=(math.radians(88), 0, math.radians(20))); fill = bpy.context.object
fill.data.size = 4; fill.data.energy = 520; fill.data.color = (.7, .78, 1.0)
bpy.ops.object.light_add(type='AREA', location=(-2.5, -2.5, 2.5), rotation=(math.radians(50), 0, math.radians(-40))); key = bpy.context.object
key.data.size = 2; key.data.energy = 120; key.data.color = (1, .8, .6)
bpy.ops.object.light_add(type='SPOT', location=(-.6, -2.6, -.2)); sp = bpy.context.object
sp.data.energy = 1100; sp.data.color = (1, .62, .35); sp.data.spot_size = math.radians(55); sp.data.spot_blend = .6
dirv = Vector((0, 0, -1.0)) - sp.location; sp.rotation_euler = dirv.to_track_quat('-Z', 'Y').to_euler()
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (.004, .006, .014, 1)

# ---------- animation ----------
def key_at(o, f, **kw):
    for k, v in kw.items(): setattr(o, k, v); o.keyframe_insert(k, frame=f)
UP, DOWN = Vector((0, 0, 2.0)), Vector((0, 0, -1.02))
key_at(pot, 1, location=UP + Vector((0, 0, .05)), rotation_euler=(0, 0, 0))
key_at(pot, 18, location=UP, rotation_euler=(0, 0, 0))
key_at(pot, 52, location=UP + Vector((0, 0, .25)), rotation_euler=(0, math.pi, 0))     # turned over, mouth down
key_at(pot, 64, location=UP + Vector((0, 0, .25)), rotation_euler=(0, math.pi, 0))
key_at(pot, 92, location=DOWN, rotation_euler=(0, math.pi, 0))                        # drops into the pit (thud ~ f92)
key_at(pot, 336, location=DOWN, rotation_euler=(0, math.pi, 0))
key_at(cap_rig, 1, scale=(1, 1, .001)); key_at(cap_rig, 96, scale=(1, 1, .001)); key_at(cap_rig, 116, scale=(1, 1, 1))
key_at(fire, 1, scale=(.001, .001, .001), location=(0, 0, -.3)); key_at(fire, 112, scale=(.001, .001, .001), location=(0, 0, -.3))
key_at(fire, 124, scale=(1, 1, 1), location=(0, 0, 0))
em_strength.inputs[1].default_value = 0; em_strength.inputs[1].keyframe_insert('default_value', frame=112)
em_strength.inputs[1].default_value = 8; em_strength.inputs[1].keyframe_insert('default_value', frame=136)
for i, L in enumerate(lights):
    L.data.energy = 0; L.data.keyframe_insert('energy', frame=112)
    for f in range(124, N + 1, 6):
        L.data.energy = 70 + 45 * math.sin(f * .7 + i * 2.1) + random.uniform(-18, 18); L.data.keyframe_insert('energy', frame=f)
for o in list(bpy.data.objects):
    ad = o.animation_data
    if ad and ad.action:
        fcs = getattr(ad.action, 'fcurves', None)
        if fcs is None:
            fcs = [fc for l in ad.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
        for fc in fcs:
            for kp in fc.keyframe_points: kp.interpolation = 'BEZIER'; kp.easing = 'AUTO'

# camera: BURY frames the sky above and the pit; CUT drifts round the section (pivot rig)
rig = bpy.data.objects.new('camrig', None); link(rig); rig.location = (0, 0, -.55)
cd = bpy.data.cameras.new('cam'); cd.lens = 30; cam = bpy.data.objects.new('cam', cd); link(cam); cam.parent = rig; sc.camera = cam
cd.dof.use_dof = True; cd.dof.aperture_fstop = 5.6; cd.dof.focus_object = rig
cam.location = (0, -6.4, .9); cam.rotation_euler = (math.radians(86), 0, 0)
key_at(cam, 1, location=(0, -6.9, 1.15)); key_at(cam, 92, location=(0, -6.5, .55)); key_at(cam, 144, location=(0, -6.3, .45))
key_at(rig, 1, rotation_euler=(0, 0, 0)); key_at(rig, 144, rotation_euler=(0, 0, 0))
key_at(cam, 145, location=(0, -4.6, .2)); key_at(cam, 336, location=(0, -3.9, .05))
key_at(rig, 145, rotation_euler=(0, 0, math.radians(-16))); key_at(rig, 336, rotation_euler=(0, 0, math.radians(14)))
# hard cut between the shots: constant interpolation at the 144/145 boundary for the camera
for o in (cam, rig):
    ad = o.animation_data; fcs = getattr(ad.action, 'fcurves', None)
    if fcs is None: fcs = [fc for l in ad.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
    for fc in fcs:
        for kp in fc.keyframe_points:
            if int(kp.co.x) == 144: kp.interpolation = 'CONSTANT'
            if int(kp.co.x) in (145,): kp.interpolation = 'LINEAR'

# ---------- render ----------
os.makedirs(OUT, exist_ok=True); sc.render.image_settings.file_format = 'PNG'
if TEST:
    for f in [int(x) for x in TEST.split(',')]:
        sc.frame_set(f); sc.render.filepath = os.path.abspath(f'{OUT}/t_{f:04d}.png'); bpy.ops.render.render(write_still=True)
else:
    per = math.ceil(N / NCH); a, b = 1 + CH * per, min(N, (CH + 1) * per)
    t0 = time.time()
    for f in range(a, b + 1):
        p = os.path.abspath(f'{OUT}/f_{f:04d}.png')
        if os.path.exists(p): continue
        sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
    print('RENDER_SECONDS', round(time.time() - t0, 1), 'frames', a, b)
