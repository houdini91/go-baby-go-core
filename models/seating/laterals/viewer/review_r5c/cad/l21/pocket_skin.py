# lane 21: D-mode pocket skin for the D1T bolt (w 11 along t', pocket t' T_F .. T_F + 11.5) at engagement e and z band: skin from the
# pocket's tip face (d' 19.85 + e + 0.35) to the wing's outer (parent) face, ray-cast on left_wing.stl (S frame, l9/sframe), per t' and z.
# Target: skin + bulge growth >= 2.5 with total bulge <= 15 (lane 20 spec: BULGE_ADD 1.5, so the raw skin must be >= 1.0).
# usage: <py> l21/pocket_skin.py
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
w = sframe.loadS('left_wing.stl')
def outer(t, z):
    loc, _, _ = w.ray.intersects_location([[11.0, t, z]], [[1, 0, 0]])
    h = sorted(x for x in loc[:, 0] if x > 11); return h[1] if len(h) > 1 else 99
for e in (7.0, 7.5, 8.0):
    for z0, z1 in ((230.5, 257.5), (229.0, 259.0), (229.0, 256.0)):
        tip = 19.85 + e + 0.35
        sk = [(outer(t, z) - tip, t, z) for t in np.linspace(-2.2, 9.3, 12) for z in np.linspace(z0 - 0.25, z1 + 0.25, 7)]
        m = min(sk)
        print(f"e {e} z {z0}-{z1}: raw skin min {m[0]:.2f} at t' {m[1]:.1f} z {m[2]:.1f} -> with +1.5 bulge {m[0] + 1.5:.2f} (>= 2.5)")
