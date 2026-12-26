# Look-dev still for beat 4 (full quality) for Saumya's approval before the animated shot is rendered.
import os, sys, runpy
os.environ["OUT_PNG"] = os.path.abspath("jali_still.png")
sys.argv = [sys.argv[0], "--", "still"]
runpy.run_path(os.path.abspath("jali3d.py"), run_name="__main__")
