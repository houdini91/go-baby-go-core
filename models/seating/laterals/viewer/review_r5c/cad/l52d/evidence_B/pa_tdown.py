# l52d B: run latch_checks.py section 8 (print audit) on the BUTTON in the PRINT_GUIDE orientation (front -t' face down = up +t' in S),
# plus the old z orientations for comparison. usage: [CTL8=1] <py> pa_tdown.py <stl dir>
import os, sys, numpy as np
p = os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks/latch_checks.py'); s = open(p).read()
head = s.split("# 3 press sweep")[0]; tail = "from trimesh.ray.ray_triangle import RayMeshIntersector\n" + s[s.index("# 8 print audit"):]
i = tail.index("for k, up in ["); tail = tail[:i] + """for k, up in [('btn', np.array([0, 1.0, 0])), ('btn', np.array([0, 0, -1.0])), ('btn', np.array([1.0, 0, 0])), ('btn', np.array([-1.0, 0, 0])), ('btn', np.array([0, -1.0, 0]))]:
    m_ = W[k]
    if CTL8 and k == 'btn':
        b0 = m_.bounds; sh = trimesh.creation.box(extents=[14, 1.0, 14]); sh.apply_translation([b0[1, 0] + 7.0, b0[1, 1] - 10.5, b0[:, 2].mean()])
        m_ = trimesh.util.concatenate([m_, sh])
    audit(m_, up, k + ' up=' + str(up) + (' +CTL8 shelf' if CTL8 else ''))
"""
sys.argv = [p] + sys.argv[1:]
exec(compile(head + tail, p, 'exec'), {'__name__': '__main__', '__file__': p})
