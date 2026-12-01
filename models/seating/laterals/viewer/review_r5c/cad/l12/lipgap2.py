# Lane 12: lip gap in the zone the collar can follow (wing lip samples t' -14.8..-10.5 within dd < 3.0 of the plug stadium,
# i.e. inside the collar's flat back, before its outer edge round), per 45 deg sector, plus l10/lipgap.py's zone (dd < 6).
# usage: <l10venv>/bin/python l12/lipgap2.py [stl dir] [extra carrier stl to add, e.g. l12/lipring_local.stl]
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9'))
import sframe
if len(sys.argv) > 1 and sys.argv[1] != '-': sframe.STL = sys.argv[1]
from sframe import loadS
w = loadS('left_wing.stl'); c = loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl')
if len(sys.argv) > 2: c = trimesh.util.concatenate([c, trimesh.load(sys.argv[2])])
np.random.seed(1); p, _ = trimesh.sample.sample_surface_even(w, 400000)
zc = np.clip(p[:, 2], 218.5, 291.5); dd = np.hypot(p[:, 0] - 11, p[:, 2] - zc) - 8.5
q = trimesh.proximity.ProximityQuery(c)
for lab, lim in (('collar zone dd < 3.0', 3.0), ('lipgap.py zone dd < 6.0', 6.0)):
    m = (p[:, 1] > -14.8) & (p[:, 1] < -10.5) & (dd > -0.5) & (dd < lim); P = p[m]; D = dd[m]
    _, d, _ = q.on_surface(P)
    print(f'{lab}: n {len(P)} gap min {d.min():.2f} p50 {np.median(d):.2f} p95 {np.quantile(d, .95):.2f} max {d.max():.2f}; > 0.5: {np.mean(d > 0.5) * 100:.1f} %, < 0.25: {np.mean(d < 0.25) * 100:.1f} %')
    ang = np.degrees(np.arctan2(P[:, 2] - np.clip(P[:, 2], 218.5, 291.5), P[:, 0] - 11))
    for a0 in range(-180, 180, 45):
        k = (ang >= a0) & (ang < a0 + 45)
        if k.any():
            big = k & (d > 0.5)
            loc = f"; > 0.5 at t' {P[big, 1].min():.1f}..{P[big, 1].max():.1f} dd {D[big].min():.1f}..{D[big].max():.1f} z {P[big, 2].min():.0f}..{P[big, 2].max():.0f}" if big.any() else ''
            print(f'  sector {a0:4d}..{a0 + 45:4d}: min {d[k].min():.2f} max {d[k].max():.2f}{loc}')
