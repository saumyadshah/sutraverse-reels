# Kite pilot · Blender shot "the kite assembles itself" (Studio 4.0). Runs headless in the Otlo lab (Blender 4.5 LTS).
# A Gujarati patang on a kite-maker's work table under a warm lamp: the spine (dhaddho), the bow (kamaan), the two-tone
# paper, the string border (dori), the reinforcement patches and the tail arrive in order while the camera pushes in.
# Duration and frame rate come from shot.json {"seconds": 10, "fps": 24}; frames -> blender_out/f_####.png (540x960).
import bpy, math, json, os, time
from mathutils import Vector
cfg = json.load(open('shot.json')) if os.path.exists('shot.json') else {}
SEC, FPS = cfg.get('seconds', 10), cfg.get('fps', 24); N = int(SEC * FPS)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = cfg.get('samples', 14)
sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = 540, 960; sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, N; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = -0.35
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception:
    try: sc.view_settings.look = 'Medium High Contrast'
    except Exception: pass
F = lambda t: 1 + round(t * (N - 1))          # fraction of the shot -> frame

def mat(name, rgb, rough=0.6, sss=0.0, noise=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (0.2, 0.2, 0.2)
    if noise:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = noise[0]; bp = nt.nodes.new('ShaderNodeBump')
        bp.inputs['Strength'].default_value = noise[1]; nt.links.new(n.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def paper(name, rgb):
    m = mat(name, rgb, 0.62, sss=0.35, noise=(220, 0.12)); nt = m.node_tree; b = nt.nodes['Principled BSDF']
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 90; n.inputs['Detail'].default_value = 8
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    mix.inputs['A'].default_value = (*rgb, 1); mix.inputs['B'].default_value = (rgb[0] * .7, rgb[1] * .7, rgb[2] * .7, 1)
    nt.links.new(n.outputs['Fac'], mix.inputs['Factor']); nt.links.new(mix.outputs['Result'], b.inputs['Base Color']); return m

def wood():
    """quiet, streaky table grain: stretched noise along one axis, low contrast, so it reads as wood and never as pattern"""
    m = bpy.data.materials.new('wood'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .5
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 14.0, 1.0)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.0; nz.inputs['Detail'].default_value = 10; nz.inputs['Roughness'].default_value = .62
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (.16, .085, .045, 1); cr.color_ramp.elements[1].color = (.26, .14, .07, 1)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
    nt.links.new(nz.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .08; nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

TOP, RIGHT, BOT, LEFT, MID = Vector((0, .78, 0)), Vector((.64, .06, 0)), Vector((0, -.64, 0)), Vector((-.64, .06, 0)), Vector((0, .06, 0))
Z = .012
def face(name, pts, m):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in pts], [], [list(range(len(pts)))]); o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o); o.data.materials.append(m); o.location.z = Z; return o
def curve(name, pts, depth, m, closed=False, bez=False):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = depth; cu.bevel_resolution = 3
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts): sp.points[i].co = (p.x, p.y, p.z, 1)
    sp.use_cyclic_u = closed; o = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(o); o.data.materials.append(m); return o

def arrive(o, t0, t1, frm=(0, 0, 1.2), rot=(0, 0, 0.6)):
    """fly in from an offset with a small turn, ease out, settle"""
    end_loc, end_rot = o.location.copy(), o.rotation_euler.copy()
    o.location = end_loc + Vector(frm); o.rotation_euler = (end_rot[0] + rot[0], end_rot[1] + rot[1], end_rot[2] + rot[2]); o.scale = (1, 1, 1)
    for a in ('location', 'rotation_euler'): o.keyframe_insert(a, frame=F(t0))
    o.location = end_loc; o.rotation_euler = end_rot
    for a in ('location', 'rotation_euler'): o.keyframe_insert(a, frame=F(t1))
    o.hide_render = True; o.keyframe_insert('hide_render', frame=max(1, F(t0) - 1)); o.hide_render = False; o.keyframe_insert('hide_render', frame=F(t0))
def grow(o, t0, t1):
    o.scale = (0.001, 0.001, 0.001); o.keyframe_insert('scale', frame=F(t0)); o.scale = (1, 1, 1); o.keyframe_insert('scale', frame=F(t1))

bamboo = mat('bamboo', (0.62, 0.44, 0.2), 0.4, noise=(60, 0.25)); pink = paper('paper_pink', (0.80, 0.03, 0.22))
yellow = paper('paper_yellow', (0.95, 0.55, 0.02)); thread = mat('thread', (0.95, 0.93, 0.88), 0.7)
green = paper('patch_green', (0.02, 0.32, 0.18)); table = wood()

# work table + scattered offcuts (context: a home workshop)
bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0, 0)); bpy.context.object.data.materials.append(table)
for i, (x, y, r) in enumerate([(-1.05, .9, .4), (1.1, -.7, -.6), (.95, 1.05, 1.2), (-1.2, -.95, .2)]):
    bpy.ops.mesh.primitive_cylinder_add(radius=.007, depth=1.1, location=(x, y, .007), rotation=(0, math.pi / 2, r)); bpy.context.object.data.materials.append(bamboo)
for i, (x, y, r, m) in enumerate([(1.15, .35, .3, pink), (-1.1, -.3, -.5, yellow)]):
    bpy.ops.mesh.primitive_plane_add(size=.35, location=(x, y, .002), rotation=(0, 0, r)); bpy.context.object.data.materials.append(m)

# 1 spine (dhaddho) 0.00-0.14
bpy.ops.mesh.primitive_cylinder_add(radius=.011, depth=(TOP - BOT).length + .06, location=((TOP + BOT) / 2) + Vector((0, 0, Z + .012)), rotation=(math.pi / 2, 0, 0))
spine = bpy.context.object; spine.data.materials.append(bamboo); arrive(spine, .02, .14, (-.4, .3, 1.0), (0, 0, .8))
# 2 bow (kamaan) 0.16-0.30: an arc from LEFT to RIGHT bulging up through the upper half
arc = [Vector((LEFT.x * math.cos(a) * 1.02, .06 + .34 * math.sin(a), Z + .02)) for a in [math.pi * k / 24 for k in range(25)]]
arc = [Vector((-p.x, p.y, p.z)) for p in arc]
bow = curve('kamaan', arc, .008, bamboo); arrive(bow, .16, .30, (.5, .4, 1.0), (0, 0, -.7))
# 3 paper halves 0.32-0.48
left = face('paper_left', [TOP, MID, BOT, LEFT], pink); right = face('paper_right', [TOP, RIGHT, BOT, MID], yellow)
for o in (left, right): o.location = (0, 0, Z)
left.scale = right.scale = (1, 1, 1)
grow(left, .32, .42); grow(right, .36, .46)
for o in (left, right):
    o.hide_render = True; o.keyframe_insert('hide_render', frame=max(1, F(.31))); o.hide_render = False; o.keyframe_insert('hide_render', frame=F(.32))
# 4 string border (dori) drawn on 0.50-0.64
dori = curve('dori', [TOP + Vector((0, 0, Z + .004)), RIGHT + Vector((0, 0, Z + .004)), BOT + Vector((0, 0, Z + .004)), LEFT + Vector((0, 0, Z + .004)), TOP + Vector((0, 0, Z + .004))], .0035, thread)
dori.data.bevel_factor_end = 0.0; dori.data.keyframe_insert('bevel_factor_end', frame=F(.50)); dori.data.bevel_factor_end = 1.0; dori.data.keyframe_insert('bevel_factor_end', frame=F(.64))
# 5 reinforcement patches (matha jodi at the top, neechi jodi at the bottom, chipa at the joints) 0.66-0.78
patches = [face('matha', [TOP, TOP + Vector((.11, -.12, 0)), TOP + Vector((-.11, -.12, 0))], green),
           face('neechi', [BOT, BOT + Vector((.09, .1, 0)), BOT + Vector((-.09, .1, 0))], green),
           face('chipa_l', [LEFT, LEFT + Vector((.1, .06, 0)), LEFT + Vector((.1, -.06, 0))], green),
           face('chipa_r', [RIGHT, RIGHT + Vector((-.1, .06, 0)), RIGHT + Vector((-.1, -.06, 0))], green)]
for i, p in enumerate(patches):
    p.location.z = Z + .002; grow(p, .66 + i * .025, .70 + i * .025)
# 6 tail (phudadi) 0.80-0.90, then flutters
tail = face('phudadi', [BOT + Vector((-.07, .02, 0)), BOT + Vector((.07, .02, 0)), BOT + Vector((.12, -.2, 0)), BOT + Vector((0, -.14, 0)), BOT + Vector((-.12, -.2, 0))], pink)
tail.location.z = Z + .001; arrive(tail, .80, .90, (0, -.3, .6), (0, 0, .4))
for k in range(5):
    tail.rotation_euler = (0, 0, .06 * (1 if k % 2 else -1)); tail.keyframe_insert('rotation_euler', frame=F(.9 + k * .02))

# light: warm lamp key, soft cool fill, rim
bpy.ops.object.light_add(type='AREA', location=(-1.6, -1.0, 2.4)); k = bpy.context.object; k.data.energy = 150; k.data.size = 0.7; k.data.color = (1, .78, .55)
k.rotation_euler = (math.radians(40), math.radians(-28), 0)
bpy.ops.object.light_add(type='AREA', location=(2.2, 1.6, 2.0)); f = bpy.context.object; f.data.energy = 14; f.data.size = 2.5; f.data.color = (.65, .75, 1)
f.rotation_euler = (math.radians(-40), math.radians(40), 0)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (.03, .025, .03, 1)

# camera: slow push-in from a high three-quarter view to closer and lower; shallow depth of field on the kite
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 42
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.8
bpy.ops.object.empty_add(location=(0, .02, 0)); tgt = bpy.context.object; cam.data.dof.focus_object = tgt
tc = cam.constraints.new('TRACK_TO'); tc.target = tgt; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
for t, loc in ((0, (-.3, -2.1, 2.8)), (.55, (-.12, -1.75, 2.3)), (1, (0.0, -1.5, 2.0))):
    cam.location = loc; cam.keyframe_insert('location', frame=F(t))
def _fcurves(act):
    if hasattr(act, 'fcurves'): return list(act.fcurves)           # Blender 4.x
    out = []                                                       # Blender 5.x layered actions
    for ly in act.layers:
        for st in ly.strips:
            for cb in st.channelbags: out += list(cb.fcurves)
    return out
for fc in _fcurves(cam.animation_data.action):
    for kp in fc.keyframe_points: kp.interpolation = 'BEZIER'; kp.easing = 'EASE_IN_OUT'

os.makedirs('blender_out', exist_ok=True); sc.render.filepath = os.path.abspath('blender_out/f_'); sc.render.image_settings.file_format = 'PNG'
if cfg.get('preview'):            # a few stills only, for a quick look
    for t in cfg['preview']:
        sc.frame_set(F(t)); sc.render.filepath = os.path.abspath(f'blender_out/p_{int(t * 100):03d}.png'); bpy.ops.render.render(write_still=True)
else:
    t0 = time.time(); bpy.ops.render.render(animation=True); print('RENDER_SECONDS', round(time.time() - t0, 1), 'for', N, 'frames')
