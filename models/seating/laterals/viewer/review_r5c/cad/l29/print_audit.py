# lane 29 copy (runs l29/latch_checks.py). lane 28: run ONLY the header + section 8 (bridge-aware print audit) of l28/latch_checks.py. usage: [CTL8=1] [BTN_ZUP=1] <py> l29/print_audit.py <stl dir>
import os, sys
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'latch_checks.py'); s = open(p).read()
head = s.split("# 3 press sweep")[0]; tail = "from trimesh.ray.ray_triangle import RayMeshIntersector\n" + s[s.index("# 8 print audit"):]
exec(compile(head + tail, p, 'exec'), {'__name__': '__main__', '__file__': p})
