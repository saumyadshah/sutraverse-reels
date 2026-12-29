"""OTLO look-development kit for Blender 4.5 LTS (Cycles CPU, headless on GitHub Actions).

Studio 4.0 · Visual Production Bible (STUDIO4.md section 3d). Import it from any scene script:

    import sys, os; sys.path.insert(0, os.path.join(os.environ.get("GITHUB_WORKSPACE", "."), "otlo/toolkit/blender"))
    import lookdev as ld
    ld.reset(); ld.render_setup(res=(1080, 1920), samples=96)
    ld.sky_nishita(elev=7, rot=230)           # or ld.world_hdri("kloofendal_48d_partly_cloudy_puresky")
    ground = ld.ground(30, ld.pbr("dry_ground_01", scale=6))
    ...
    ld.render_still("out.png")  /  ld.render_chunk("frames")   # CHUNK/NCHUNK env for otlo-blender.yml

Everything here is free and open: Blender (GPL), Poly Haven assets (CC0, fetched through api.polyhaven.com,
"Powered by Poly Haven" credit goes in the caption credits), OpenImageDenoise (Apache-2.0).
Each helper is a technique from the bible: pick the ones the scene needs, never all of them.
"""
import bpy, math, os, json, random, urllib.request
from mathutils import Vector

CACHE = os.environ.get("OTLO_ASSET_CACHE", "/tmp/otlo_assets")
UA = {"User-Agent": "otlo-studio/4.0 (github.com/saumyadshah/sutraverse-reels)"}


# ---------------------------------------------------------------- utilities
def _get(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
        f.write(r.read())
    return path


def _ph_files(asset_id):
    p = os.path.join(CACHE, asset_id, "files.json")
    _get(f"https://api.polyhaven.com/files/{asset_id}", p)
    return json.load(open(p))


def setp(node, name, value):
    """Set a node property whether it is an attribute or an input socket (APIs moved between 4.x releases)."""
    if hasattr(node, name.lower().replace(" ", "_")):
        try:
            setattr(node, name.lower().replace(" ", "_"), value); return
        except Exception:
            pass
    if name in node.inputs:
        node.inputs[name].default_value = value


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


# ---------------------------------------------------------------- render + colour management
def render_setup(res=(1080, 1920), samples=96, noise=0.02, fps=30, bounces=(6, 3, 4, 8), motion_blur=False,
                 shutter=0.5, look="AgX - Medium High Contrast", exposure=0.0, fast_gi=False, transparent=False):
    """Cycles CPU with adaptive sampling + OpenImageDenoise (albedo/normal guided), AgX filmic view.
    bounces = (total, diffuse, glossy, transmission). Light tree on; keep samples low and let noise decide."""
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    c = s.cycles
    c.device = "CPU"
    c.samples = samples
    c.use_adaptive_sampling = True
    c.adaptive_threshold = noise
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    try:
        c.denoising_input_passes = "RGB_ALBEDO_NORMAL"; c.denoising_prefilter = "ACCURATE"
    except Exception:
        pass
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces = bounces
    c.volume_bounces = 1
    c.caustics_reflective = c.caustics_refractive = False
    c.blur_glossy = 1.0
    c.use_fast_gi = fast_gi
    try:
        c.use_light_tree = True
    except Exception:
        pass
    s.render.resolution_x, s.render.resolution_y = res
    s.render.resolution_percentage = 100
    s.render.fps = fps
    s.render.film_transparent = transparent
    s.render.use_motion_blur = motion_blur
    s.render.motion_blur_shutter = shutter
    s.render.use_persistent_data = True
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_depth = "8"
    s.view_settings.view_transform = "AgX"
    for lk in (look, "AgX - Base Contrast", "None"):
        try:
            s.view_settings.look = lk; break
        except Exception:
            continue
    s.view_settings.exposure = exposure
    return s


# ---------------------------------------------------------------- world: physical sky / HDRI
def sky_nishita(elev=12, rot=200, strength=0.22, air=1.0, dust=1.5, ozone=1.0, altitude=200, sun_disc=True, sun_lamp=False,
                sun_power=3.0):
    """Physically based sky (Nishita, Rayleigh/Mie scattering). Its sun disc already casts physically accurate shadows; the real
    sun is very bright, so strength ~0.2 with AgX is a normal exposure. sun_lamp=True adds a controllable key lamp on the same angle."""
    w = bpy.data.worlds.new("Sky"); bpy.context.scene.world = w; w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    sky = nt.nodes.new("ShaderNodeTexSky"); sky.sky_type = "NISHITA"
    sky.sun_elevation = math.radians(elev); sky.sun_rotation = math.radians(rot)
    sky.altitude = altitude; sky.air_density = air; sky.dust_density = dust; sky.ozone_density = ozone
    sky.sun_disc = sun_disc
    bg = nt.nodes.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(sky.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], out.inputs["Surface"])
    if sun_lamp:
        # Nishita already lights the scene; a lamp gives sharper, controllable key shadows. Keep it modest.
        d = bpy.data.lights.new("Sun", "SUN"); d.energy = sun_power; d.angle = math.radians(0.6)
        k = 1.0 - min(1.0, max(0.0, (12 - elev) / 12.0)) * 0.55          # warmer when the sun is low
        d.color = (1.0, 0.78 + 0.2 * k, 0.55 + 0.4 * k)
        o = bpy.data.objects.new("Sun", d); bpy.context.collection.objects.link(o)
        o.rotation_euler = (math.radians(90 - elev), 0, math.radians(rot + 90))
    return w


def world_hdri(asset_id, res="2k", strength=1.0, rot=0.0):
    """Image-based lighting from a Poly Haven HDRI (CC0, unclipped)."""
    url = _ph_files(asset_id)["hdri"][res]["hdr"]["url"]
    path = _get(url, os.path.join(CACHE, asset_id, os.path.basename(url)))
    w = bpy.data.worlds.new("HDRI"); bpy.context.scene.world = w; w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value[2] = math.radians(rot)
    env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(path)
    bg = nt.nodes.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(tc.outputs["Generated"], mp.inputs[0]); nt.links.new(mp.outputs[0], env.inputs[0])
    nt.links.new(env.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], out.inputs["Surface"])
    return w


# ---------------------------------------------------------------- PBR materials
def pbr(asset_id, res="2k", scale=1.0, disp=0.0, name=None):
    """Photoscanned PBR texture set from Poly Haven: albedo (sRGB), normal (GL), roughness, AO, optional displacement.
    disp > 0 adds microdisplacement as bump (CPU-friendly); geometry stays light."""
    files = _ph_files(asset_id)
    def fetch(key):
        if key not in files: return None
        url = files[key][res]["jpg" if "jpg" in files[key][res] else "png"]["url"]
        return _get(url, os.path.join(CACHE, asset_id, os.path.basename(url)))
    m = bpy.data.materials.new(name or asset_id); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    bsdf = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale); L.new(tc.outputs["UV"], mp.inputs[0])
    def tex(path, colour):
        t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path)
        t.image.colorspace_settings.name = "sRGB" if colour else "Non-Color"
        L.new(mp.outputs[0], t.inputs[0]); return t
    d = fetch("Diffuse"); ao = fetch("AO")
    if d:
        td = tex(d, True)
        if ao:
            ta = tex(ao, False); mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
            mix.inputs[0].default_value = 0.6
            L.new(td.outputs[0], mix.inputs[6]); L.new(ta.outputs[0], mix.inputs[7]); L.new(mix.outputs[2], bsdf.inputs["Base Color"])
        else:
            L.new(td.outputs[0], bsdf.inputs["Base Color"])
    r = fetch("Rough")
    if r: L.new(tex(r, False).outputs[0], bsdf.inputs["Roughness"])
    n = fetch("nor_gl")
    nm = None
    if n:
        nm = N.new("ShaderNodeNormalMap"); L.new(tex(n, False).outputs[0], nm.inputs["Color"])
        L.new(nm.outputs[0], bsdf.inputs["Normal"])
    dp = fetch("Displacement") if disp > 0 else None
    if dp:
        bump = N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = min(1.0, disp * 4)
        bump.inputs["Distance"].default_value = disp
        L.new(tex(dp, False).outputs[0], bump.inputs["Height"])
        if nm: L.new(nm.outputs[0], bump.inputs["Normal"])
        L.new(bump.outputs[0], bsdf.inputs["Normal"])
    return m


def mat_basic(name, color, rough=0.5, metal=0.0, spec=0.5, sss=0.0, coat=0.0, emission=None, strength=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    setp(b, "Specular IOR Level", spec)
    if sss: b.inputs["Subsurface Weight"].default_value = sss
    if coat: b.inputs["Coat Weight"].default_value = coat
    if emission:
        b.inputs["Emission Color"].default_value = (*emission, 1); b.inputs["Emission Strength"].default_value = strength
    return m


def mat_procedural(name, c1, c2, scale=8.0, rough=(0.55, 0.8), bump=0.25, detail=8.0):
    """Procedural material (no textures): noise-driven colour + roughness variation and bump. Good for clay, stone, plaster."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord")
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = detail
    nz.inputs["Roughness"].default_value = 0.6; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    ramp = N.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].color = (*c1, 1); ramp.color_ramp.elements[1].color = (*c2, 1)
    L.new(nz.outputs["Fac"], ramp.inputs[0]); L.new(ramp.outputs[0], b.inputs["Base Color"])
    mr = N.new("ShaderNodeMapRange"); mr.inputs[3].default_value, mr.inputs[4].default_value = rough
    L.new(nz.outputs["Fac"], mr.inputs[0]); L.new(mr.outputs[0], b.inputs["Roughness"])
    fine = N.new("ShaderNodeTexNoise"); fine.inputs["Scale"].default_value = scale * 12; L.new(tc.outputs["Object"], fine.inputs["Vector"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
    L.new(fine.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs[0], b.inputs["Normal"])
    return m


def mat_water(tint=(0.55, 0.75, 0.72), depth=1.5, rough=0.03):
    """Physically based water: refraction (IOR 1.333), volume absorption for depth colour, slight roughness."""
    m = bpy.data.materials.new("Water"); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links; b = N["Principled BSDF"]
    b.inputs["Base Color"].default_value = (1, 1, 1, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["IOR"].default_value = 1.333; b.inputs["Transmission Weight"].default_value = 1.0
    va = N.new("ShaderNodeVolumeAbsorption"); va.inputs["Color"].default_value = (*tint, 1)
    va.inputs["Density"].default_value = 1.0 / depth
    L.new(va.outputs[0], N["Material Output"].inputs["Volume"])
    return m


def mat_metal(name, color=(0.95, 0.68, 0.32), rough=(0.16, 0.34), scratches=0.15, tarnish=0.25):
    """Physically based metal (brass/copper/silver): metallic 1, noise-varied roughness, anisotropic-looking fine scratches
    (stretched noise as bump) and a darker tarnish layer in crevices. Default colour is polished brass."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links; b = N["Principled BSDF"]
    b.inputs["Metallic"].default_value = 1.0
    tc = N.new("ShaderNodeTexCoord")
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 18; nz.inputs["Detail"].default_value = 6
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mr = N.new("ShaderNodeMapRange"); mr.inputs[3].default_value, mr.inputs[4].default_value = rough
    L.new(nz.outputs["Fac"], mr.inputs[0]); L.new(mr.outputs[0], b.inputs["Roughness"])
    ao = N.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = 0.02
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"
    mix.inputs[6].default_value = (color[0] * 0.35, color[1] * 0.28, color[2] * 0.2, 1); mix.inputs[7].default_value = (*color, 1)
    pw = N.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = max(0.05, 1 - tarnish) * 3
    L.new(ao.outputs["AO"], pw.inputs[0]); L.new(pw.outputs[0], mix.inputs[0]); L.new(mix.outputs[2], b.inputs["Base Color"])
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1, 120)
    L.new(tc.outputs["Object"], mp.inputs[0])
    sc = N.new("ShaderNodeTexNoise"); sc.inputs["Scale"].default_value = 60; L.new(mp.outputs[0], sc.inputs["Vector"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = scratches; bp.inputs["Distance"].default_value = 0.0005
    L.new(sc.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs[0], b.inputs["Normal"])
    return m

LOTA = [(0.0, 0.0), (0.05, 0.0), (0.058, 0.006), (0.062, 0.02), (0.08, 0.05), (0.088, 0.085), (0.082, 0.12), (0.06, 0.15),
        (0.04, 0.17), (0.034, 0.185), (0.04, 0.2), (0.055, 0.212), (0.058, 0.218), (0.052, 0.222), (0.036, 0.205),
        (0.03, 0.185), (0.0, 0.17)]   # a Gujarati brass lota, metres (radius, height)


def assign(obj, mat):
    obj.data.materials.clear(); obj.data.materials.append(mat); return obj


# ---------------------------------------------------------------- geometry
def ground(size=40, mat=None, subdiv=0):
    bpy.ops.mesh.primitive_plane_add(size=size)
    g = bpy.context.object; g.name = "Ground"
    if subdiv:
        m = g.modifiers.new("sub", "SUBSURF"); m.subdivision_type = "SIMPLE"; m.levels = m.render_levels = subdiv
    if mat: assign(g, mat)
    return g


def lathe(name, profile, segments=96, mat=None, smooth=True, subdiv=2):
    """Procedural modelling: revolve a (radius, height) profile, e.g. a matka, lota or pillar."""
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    rings = []
    for (r, z) in profile:
        ring = [bm.verts.new((r * math.cos(2 * math.pi * i / segments), r * math.sin(2 * math.pi * i / segments), z))
                for i in range(segments)]
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for i in range(segments):
            j = (i + 1) % segments
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if subdiv:   # smooth silhouette: no visible kinks between profile points
        m = o.modifiers.new("sub", "SUBSURF"); m.levels = 1; m.render_levels = subdiv
    if mat: assign(o, mat)
    return o


def rock(name="Rock", seed=0, size=0.1, mat=None):
    """Procedural pebble: displaced icosphere."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=size)
    o = bpy.context.object; o.name = name
    tx = bpy.data.textures.new(f"{name}_n", "VORONOI"); tx.noise_scale = size * 1.2
    d = o.modifiers.new("disp", "DISPLACE"); d.texture = tx; d.strength = size * 1.1; d.texture_coords = "LOCAL"
    d.mid_level = 0.6; o.location = (seed * 3.1, 0, 0)
    o.scale = (1, 0.8 + random.Random(seed).random() * 0.3, 0.55)
    bpy.ops.object.shade_smooth()
    if mat: assign(o, mat)
    return o


def ph_model(asset_id, res="2k", loc=(0, 0, 0), scale=1.0, rot_z=0.0):
    """Import a Poly Haven glTF model (hyperreal photoscan, CC0) with its PBR textures."""
    files = _ph_files(asset_id)["gltf"][res]["gltf"]
    root = os.path.join(CACHE, asset_id, res)
    main = _get(files["url"], os.path.join(root, os.path.basename(files["url"])))
    for rel, info in files.get("include", {}).items():
        _get(info["url"], os.path.join(root, rel))
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=main)
    new = [o for o in bpy.data.objects if o not in before]
    tops = [o for o in new if o.parent is None]
    for o in tops:
        o.location = loc; o.scale = (scale, scale, scale); o.rotation_euler[2] = math.radians(rot_z)
    return tops[0] if len(tops) == 1 else tops


def collection_of(objs, name):
    col = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(col)
    for o in objs:
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o); o.location = (0, 0, 0)
    col.hide_render = False
    return col


def scatter(target, collection, density=20.0, scale=(0.6, 1.4), seed=1, mask_center=None, mask_radius=0.0):
    """Geometry-node instancing: distribute points on `target`, instance a collection with random rotation/scale.
    Millions of instances cost almost nothing in memory. mask_center/radius keeps a clearing (e.g. for a hero object)."""
    ng = bpy.data.node_groups.new("Scatter", "GeometryNodeTree")
    ng.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N = ng.nodes; L = ng.links
    gi = N.new("NodeGroupInput"); go = N.new("NodeGroupOutput")
    dist = N.new("GeometryNodeDistributePointsOnFaces"); dist.inputs["Density"].default_value = density
    dist.inputs["Seed"].default_value = seed
    ci = N.new("GeometryNodeCollectionInfo"); ci.inputs["Collection"].default_value = collection
    ci.inputs["Separate Children"].default_value = True; ci.inputs["Reset Children"].default_value = True
    inst = N.new("GeometryNodeInstanceOnPoints"); inst.inputs["Pick Instance"].default_value = True
    rv = N.new("FunctionNodeRandomValue"); rv.data_type = "FLOAT_VECTOR"
    rv.inputs[0].default_value = (0, 0, 0); rv.inputs[1].default_value = (6.283, 6.283, 6.283)
    rs = N.new("FunctionNodeRandomValue"); rs.data_type = "FLOAT"; rs.inputs[2].default_value, rs.inputs[3].default_value = scale
    rs.inputs["Seed"].default_value = seed + 7
    join = N.new("GeometryNodeJoinGeometry")
    L.new(gi.outputs[0], dist.inputs["Mesh"])
    if mask_center is not None:
        pos = N.new("GeometryNodeInputPosition"); dd = N.new("ShaderNodeVectorMath"); dd.operation = "DISTANCE"
        dd.inputs[1].default_value = mask_center
        cmp = N.new("FunctionNodeCompare"); cmp.data_type = "FLOAT"; cmp.operation = "LESS_THAN"
        cmp.inputs[1].default_value = mask_radius
        dele = N.new("GeometryNodeDeleteGeometry"); dele.domain = "POINT"
        L.new(pos.outputs[0], dd.inputs[0]); L.new(dd.outputs["Value"], cmp.inputs[0])
        L.new(dist.outputs["Points"], dele.inputs["Geometry"]); L.new(cmp.outputs[0], dele.inputs["Selection"])
        pts = dele.outputs[0]
    else:
        pts = dist.outputs["Points"]
    L.new(pts, inst.inputs["Points"]); L.new(ci.outputs[0], inst.inputs["Instance"])
    L.new(rv.outputs[0], inst.inputs["Rotation"]); L.new(rs.outputs[1], inst.inputs["Scale"])
    L.new(gi.outputs[0], join.inputs[0]); L.new(inst.outputs[0], join.inputs[0]); L.new(join.outputs[0], go.inputs[0])
    md = target.modifiers.new("Scatter", "NODES"); md.node_group = ng
    collection.hide_render = True        # the source stays hidden; only instances render
    for o in collection.objects: o.hide_render = True
    return md


# ---------------------------------------------------------------- atmosphere + particles
def fog_volume(size=(60, 60, 20), center=(0, 0, 6), density=0.012, anisotropy=0.35, color=(1.0, 0.93, 0.85),
               height_falloff=True, step_rate=2.0):
    """Volumetric fog / atmospheric perspective: a domain cube with Principled Volume. height_falloff thins it with altitude
    (ground haze). God rays appear wherever the sun is occluded. step_rate > 1 is faster and coarser."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=center)
    o = bpy.context.object; o.name = "FogDomain"; o.scale = size
    m = bpy.data.materials.new("Fog"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; N.remove(N["Principled BSDF"])
    pv = N.new("ShaderNodeVolumePrincipled"); pv.inputs["Color"].default_value = (*color, 1)
    pv.inputs["Anisotropy"].default_value = anisotropy
    if height_falloff:
        tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ")
        mr = N.new("ShaderNodeMapRange"); mr.inputs[1].default_value = 0.0; mr.inputs[2].default_value = 1.0
        mr.inputs[3].default_value = density * 2.2; mr.inputs[4].default_value = density * 0.15
        L.new(tc.outputs["Generated"], sep.inputs[0]); L.new(sep.outputs["Z"], mr.inputs[0]); L.new(mr.outputs[0], pv.inputs["Density"])
    else:
        pv.inputs["Density"].default_value = density
    L.new(pv.outputs[0], N["Material Output"].inputs["Volume"])
    assign(o, m)
    o.visible_shadow = False
    bpy.context.scene.cycles.volume_step_rate = step_rate
    bpy.context.scene.cycles.volume_preview_step_rate = step_rate
    return o


def dust_motes(count=400, bounds=((-3, 3), (-3, 3), (0.1, 2.5)), size=0.004, glow=2.0, drift=0.25, seed=3, frames=(1, 120)):
    """Particle system substitute that renders deterministically per frame (safe for chunked renders): tiny emissive specks
    drifting on noise. Picks up DOF + motion blur, sells the light shaft."""
    rnd = random.Random(seed)
    m = mat_basic("Mote", (1, 0.9, 0.7), rough=0.4, emission=(1, 0.85, 0.6), strength=glow)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=size)
    proto = bpy.context.object; assign(proto, m); proto.hide_render = True
    motes = []
    for i in range(count):
        o = proto.copy(); bpy.context.collection.objects.link(o); o.hide_render = False
        o.location = tuple(rnd.uniform(*b) for b in bounds)
        for f, k in ((frames[0], 0), (frames[1], 1)):
            if k: o.location += Vector((rnd.uniform(-drift, drift), rnd.uniform(-drift, drift), rnd.uniform(-drift, drift * 0.4)))
            o.keyframe_insert("location", frame=f)
        motes.append(o)
    return motes


# ---------------------------------------------------------------- camera language
def camera(loc, target, lens=50, fstop=2.8, sensor=36, focus=None, shift=(0, 0), name="Cam", clip=(0.05, 500)):
    """Physical camera: focal length in mm, real f-stop depth of field, full-frame sensor."""
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_width = sensor
    cd.clip_start, cd.clip_end = clip; cd.shift_x, cd.shift_y = shift
    cd.dof.use_dof = fstop is not None
    if fstop: cd.dof.aperture_fstop = fstop; cd.dof.aperture_blades = 7; cd.dof.aperture_rotation = math.radians(12)
    o = bpy.data.objects.new(name, cd); bpy.context.collection.objects.link(o)
    o.location = loc
    tgt = bpy.data.objects.new(name + "_target", None); bpy.context.collection.objects.link(tgt); tgt.location = target
    c = o.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    if fstop:
        if focus is not None and not isinstance(focus, (tuple, list)):
            cd.dof.focus_object = focus
        else:
            cd.dof.focus_distance = (Vector(focus or target) - Vector(loc)).length
    bpy.context.scene.camera = o
    return o, tgt


def move(obj, keys, ease="BEZIER"):
    """Cinematic camera path: keys = [(frame, (x,y,z)), ...] with eased (slow-in/slow-out) interpolation."""
    for f, p in keys:
        obj.location = p; obj.keyframe_insert("location", frame=f)
    if obj.animation_data and obj.animation_data.action:
        for fc in obj.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = ease; kp.easing = "EASE_IN_OUT"


def handheld(cam, amount=0.004, speed=18.0):
    """Subtle handheld / breathing camera: noise on rotation (on top of Track-To)."""
    if not cam.animation_data or not cam.animation_data.action:
        cam.keyframe_insert("rotation_euler", frame=1)
    for i in range(3):
        fc = cam.animation_data.action.fcurves.find("rotation_euler", index=i)
        if fc is None:
            cam.keyframe_insert("rotation_euler", index=i, frame=1); fc = cam.animation_data.action.fcurves.find("rotation_euler", index=i)
        n = fc.modifiers.new("NOISE"); n.scale = speed; n.strength = amount * (1.0 if i < 2 else 0.4); n.phase = 10 * i


# ---------------------------------------------------------------- lights
def area_light(loc, target, size=2.0, power=300, color=(1, 0.95, 0.9), name="Area"):
    d = bpy.data.lights.new(name, "AREA"); d.size = size; d.energy = power; d.color = color
    o = bpy.data.objects.new(name, d); bpy.context.collection.objects.link(o); o.location = loc; look_at(o, target)
    return o


def point_light(loc, power=50, color=(1, 0.6, 0.3), radius=0.05, name="Point"):
    d = bpy.data.lights.new(name, "POINT"); d.energy = power; d.color = color; d.shadow_soft_size = radius
    o = bpy.data.objects.new(name, d); bpy.context.collection.objects.link(o); o.location = loc
    return o


# ---------------------------------------------------------------- compositing + grade
def grade(bloom=0.6, vignette=0.35, dispersion=0.004, lift=(1.0, 1.0, 1.0), gamma=(1.0, 1.0, 1.0), gain=(1.0, 1.0, 1.0),
          saturation=1.0, contrast=0.0):
    """Lens + grade in the compositor: bloom/fog-glow, subtle chromatic dispersion, vignette, lift/gamma/gain, saturation."""
    s = bpy.context.scene; s.use_nodes = True
    nt = s.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    rl = N.new("CompositorNodeRLayers"); comp = N.new("CompositorNodeComposite")
    cur = rl.outputs["Image"]
    if bloom:
        g = N.new("CompositorNodeGlare")
        for k, v in (("glare_type", "FOG_GLOW"), ("quality", "HIGH")):
            try: setattr(g, k, v)
            except Exception: pass
        setp(g, "Threshold", 0.9); setp(g, "Mix", -1 + bloom); setp(g, "Strength", bloom); setp(g, "Size", 7)
        L.new(cur, g.inputs[0]); cur = g.outputs[0]
    if dispersion:
        ld = N.new("CompositorNodeLensdist"); setp(ld, "Dispersion", dispersion)
        try: ld.use_fit = True
        except Exception: pass
        L.new(cur, ld.inputs[0]); cur = ld.outputs[0]
    cb = N.new("CompositorNodeColorBalance"); cb.correction_method = "LIFT_GAMMA_GAIN"
    cb.lift, cb.gamma, cb.gain = lift, gamma, gain
    L.new(cur, cb.inputs[1]); cur = cb.outputs[0]
    if saturation != 1.0 or contrast:
        hs = N.new("CompositorNodeHueSat"); setp(hs, "Saturation", saturation)
        L.new(cur, hs.inputs[0] if hs.inputs[0].type == "RGBA" else hs.inputs["Image"]); cur = hs.outputs[0]
        if contrast:
            bc = N.new("CompositorNodeBrightContrast"); setp(bc, "Contrast", contrast); L.new(cur, bc.inputs[0]); cur = bc.outputs[0]
    if vignette:
        em = N.new("CompositorNodeEllipseMask"); setp(em, "Width", 0.92); setp(em, "Height", 0.92)
        try: em.width, em.height = 0.92, 0.92
        except Exception: pass
        bl = N.new("CompositorNodeBlur"); bl.filter_type = "GAUSS"
        try: bl.size_x = bl.size_y = 400; bl.use_relative = False
        except Exception: setp(bl, "Size", (400, 400))
        mx = N.new("CompositorNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = vignette
        L.new(em.outputs[0], bl.inputs[0]); L.new(cur, mx.inputs[1]); L.new(bl.outputs[0], mx.inputs[2]); cur = mx.outputs[0]
    L.new(cur, comp.inputs[0])


# ---------------------------------------------------------------- rendering
def render_still(path, frame=1):
    s = bpy.context.scene; s.frame_set(frame)
    s.render.filepath = os.path.abspath(path); bpy.ops.render.render(write_still=True)


def render_chunk(out_dir, start=None, end=None):
    """Render this job's share of frames (env CHUNK, NCHUNK from otlo-blender.yml) as out_dir/f_####.png. Contiguous ranges
    keep motion blur + persistent data efficient."""
    s = bpy.context.scene
    a = start or s.frame_start; b = end or s.frame_end
    k = int(os.environ.get("CHUNK", 0)); n = int(os.environ.get("NCHUNK", 1))
    frames = list(range(a, b + 1))
    fl = os.environ.get("FRAME_LIST", "").strip()   # e.g. "1-25,76-100": re-render only these (missing-chunk recovery)
    if fl:
        frames = []
        for part in fl.split(","):
            x, _, y = part.partition("-"); frames += list(range(int(x), int(y or x) + 1))
    per = math.ceil(len(frames) / n)
    os.makedirs(out_dir, exist_ok=True)
    for f in frames[k * per:(k + 1) * per]:
        s.frame_set(f); s.render.filepath = os.path.abspath(os.path.join(out_dir, f"f_{f:04d}.png"))
        bpy.ops.render.render(write_still=True)


def save_blend(path):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(path))
