# Studio 4.0 Blender lab test: a carved sandstone jharokha (window) lit at golden hour, slow push-in, 2 s at 24 fps, 540x960.
import bpy, math, time, os
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 24; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y, sc.render.fps = 540, 960, 24; sc.frame_start, sc.frame_end = 1, 48
stone = bpy.data.materials.new('sandstone'); stone.use_nodes = True
b = stone.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0.78, 0.55, 0.36, 1); b.inputs['Roughness'].default_value = 0.85
nt = stone.node_tree; noise = nt.nodes.new('ShaderNodeTexNoise'); noise.inputs['Scale'].default_value = 40
bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.35
nt.links.new(noise.outputs['Fac'], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
def box(name, loc, size):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name; o.scale = size; o.data.materials.append(stone); return o
box('wall', (0, 0.3, 2), (3, 0.3, 3))
for x in (-0.9, 0.9): box('pillar', (x, -0.15, 1.6), (0.12, 0.12, 1.1))
box('sill', (0, -0.2, 0.45), (1.2, 0.3, 0.08)); box('lintel', (0, -0.2, 2.8), (1.2, 0.3, 0.1))
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(0, -0.15, 2.8)); dome = bpy.context.object; dome.scale = (1.05, 0.35, 0.7); dome.data.materials.append(stone)
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0)); bpy.context.object.data.materials.append(stone)
bpy.ops.object.light_add(type='SUN', location=(4, -6, 6)); sun = bpy.context.object; sun.data.energy = 4; sun.data.color = (1.0, 0.72, 0.45)
sun.rotation_euler = (math.radians(55), 0, math.radians(35))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.25, 0.32, 0.5, 1); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
bpy.ops.object.camera_add(location=(0.4, -7.5, 1.7), rotation=(math.radians(86), 0, math.radians(3))); cam = bpy.context.object; sc.camera = cam
cam.keyframe_insert('location', frame=1); cam.location = (0.15, -5.6, 1.75); cam.keyframe_insert('location', frame=48)
os.makedirs('blender_out', exist_ok=True); sc.render.filepath = os.path.abspath('blender_out/f_'); sc.render.image_settings.file_format = 'PNG'
t = time.time(); bpy.ops.render.render(animation=True); print('RENDER_SECONDS', round(time.time() - t, 1), 'for', sc.frame_end, 'frames')
