# lane 17: arm path variants for the arm-rest clearance (L-LO 7.5, S-LO 11.7 as built): start heading turned inboard by alpha
# (h0 = -dirT rotated toward -x) and / or the drop held until u0. Reports min distance to the left arm rest, xe (the arm end x:
# D0 needs xe - JGAP > xs + FLARE_L = 126) and L. Model = l17/armpath_model.py (validated: 0.1-0.3 conservative).
import sys, math, numpy as np, trimesh
sys.path.insert(0, 'l17'); import armpath_model as A
ar = trimesh.load(sys.argv[1] + '/left_arm_rest.stl'); ar.apply_scale(1000); pq = trimesh.proximity.ProximityQuery(ar)
TH0 = A.TH.copy()
for alpha in (0.0, 10.0, 20.0):
    a = math.radians(alpha); h = -TH0; h = np.array([h[0] * math.cos(a) - h[1] * math.sin(a), h[0] * math.sin(a) + h[1] * math.cos(a)])
    A.TH = -h   # path() uses h0 = -TH
    for nm, zp in (('L-LO', 183.0), ('S-LO', 205.0), ('L-HI', 271.0)):
        for u0 in (0.0, 8.0, 12.0):
            at, L, _ = A.path(zp, u0)
            if abs(zp - A.C) > L - u0 - 1: print(f"alpha {alpha:4.1f} {nm} u0 {u0}: drop > remaining length"); continue
            xe = at(L)[0][0]
            p = A.cloud(zp, u0); d = pq.on_surface(p)[1]
            print(f"alpha {alpha:4.1f} {nm} u0 {u0:4.1f}: L {L:5.1f} xe {xe:6.1f} min to arm rest {d.min():6.2f}")
