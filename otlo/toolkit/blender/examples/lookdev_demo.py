"""Look-dev proof scene for the Visual Production Bible: a brass lota on dry Gujarat earth at golden hour.
Techniques used (and why): PBR photoscan ground + hyperreal brass model (convincing materials), Nishita physical sky + sun
(golden-hour light, accurate long shadows), procedural pebbles + geometry-node instancing (detail at no memory cost),
ground haze volume (atmospheric perspective + light shaft), dust motes, 50 mm f/2 depth of field, AgX + compositor grade.
Run: blender -b --factory-startup -P lookdev_demo.py -- [preview]
"""
import sys, os, random
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(here))
import lookdev as ld

preview = "preview" in sys.argv
ld.reset()
ld.render_setup(res=(270, 480) if preview else (1080, 1920), samples=16 if preview else 128, noise=0.03 if preview else 0.015,
                look="AgX - Medium High Contrast", exposure=0.4)
ld.sky_nishita(elev=8, rot=235, strength=0.32, dust=3.0, sun_lamp=True, sun_power=2.5)

ground = ld.ground(24, ld.pbr("dry_ground_01", res="1k" if preview else "2k", scale=5, disp=0.02))

lota = ld.lathe("Lota", ld.LOTA, segments=128, mat=ld.mat_metal("Brass", color=(0.9, 0.6, 0.26), rough=(0.12, 0.3), tarnish=0.35))          # procedural hero
bg_pot = ld.ph_model("brass_pot_02", res="1k" if preview else "2k", loc=(-0.45, 0.7, 0), scale=1.0, rot_z=40)  # photoscan, out of focus

rocks_mat = ld.mat_procedural("Pebble", (0.10, 0.08, 0.065), (0.24, 0.19, 0.15), scale=6, bump=0.4)
rocks = [ld.rock(f"Pebble{i}", seed=i, size=0.004 + 0.006 * random.Random(i).random(), mat=rocks_mat) for i in range(6)]
col = ld.collection_of(rocks, "Pebbles")
ld.scatter(ground, col, density=40.0 if preview else 120.0, scale=(0.5, 1.8), seed=4, mask_center=(0, 0, 0), mask_radius=0.12)

if not os.environ.get("NOFOG"): ld.fog_volume(size=(24, 24, 6), center=(0, 0, 2.5), density=0.01, anisotropy=0.45, color=(1.0, 0.9, 0.78),
              step_rate=4.0 if preview else 2.0)
if not preview:
    ld.dust_motes(count=250, bounds=((-0.6, 0.6), (-0.5, 0.9), (0.03, 0.5)), size=0.0015, glow=3.0)

cam, tgt = ld.camera(loc=(0.42, -0.95, 0.2), target=(0, 0, 0.13), lens=40, fstop=2.8, focus=(0.02, -0.05, 0.11))
ld.grade(bloom=0.5, vignette=0.4, dispersion=0.003, lift=(1.0, 0.99, 1.02), gamma=(1.0, 1.0, 1.0), gain=(1.04, 1.0, 0.95),
         saturation=1.05)
out = os.environ.get("OUT_PNG", os.path.join(os.getcwd(), "lookdev_demo_preview.png" if preview else "lookdev_demo.png"))
ld.render_still(out)
print("WROTE", out)
