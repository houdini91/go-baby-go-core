# lane 29 (item 5): L-LO arm route variants with lane 17's validated path model (l17/armpath_model.py: u0 = 0 reproduces the as-built
# arm within 0.3): hold length u0 (level run before the drop) x arm start d' DC; per variant: min gap to the left arm rest, arm |x| max,
# tenon end (x, y). Control: u0 8, DC 9.4 = the built L-LO (ps1b sweep 9.11).  usage: <py> l29/armroute_scan.py <stl dir>
import sys, os, numpy as np, trimesh
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l17')); import armpath_model as M
ar = trimesh.load(sys.argv[1] + '/left_arm_rest.stl'); ar.apply_scale(1000); pq = trimesh.proximity.ProximityQuery(ar)
print("DC  u0 | L | min gap | arm x max | end x, y")
for dc in (9.4, 10.5, 11.5):
    M.DC = dc
    for u0 in (8.0, 12.0, 16.0, 20.0, 24.0):
        at, L, _ = M.path(183.0, u0)
        if 44.0 > L - u0: print(f"{dc:4.1f} {u0:4.1f} | drop > remaining length"); continue
        p = M.cloud(183.0, u0); d = pq.on_surface(p)[1]; e = at(L)[0]
        print(f"{dc:4.1f} {u0:4.1f} | {L:5.1f} | {d.min():6.2f} | {p[:, 0].max():6.1f} | {e[0]:.1f}, {e[1]:.1f}")
