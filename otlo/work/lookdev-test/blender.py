# Studio 4.0 look-dev proof: full-resolution render of otlo/toolkit/blender/examples/lookdev_demo.py
import os, runpy
os.environ["OUT_PNG"] = os.path.abspath("lookdev_demo.png")
runpy.run_path(os.path.join(os.environ.get("GITHUB_WORKSPACE", "../../.."), "otlo/toolkit/blender/examples/lookdev_demo.py"), run_name="__main__")
# rerun 03:59
