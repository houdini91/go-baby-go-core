# Lane 12, step 5: wobble with BEARING BANDS (prediction before CAD). l10/ret_wobble.py's LP (6 dof small motion, free travel
# of the point 60 mm from the mouth toward the pad), on the carrier samples within 1.5 of the wing; band samples (carrier faces
# with |n.d'| > 0.9 on the straight sides z 218.5..291.5, t' inside a band) get their gap reduced to BAND (0.15/side).
# Only d' sides: the whole motion (push + pitch) is in the t'-z plane, so a d' face slides in its own plane at every pose.
# usage: <l10venv>/bin/python l12/bands.py <stl dir>
import sys, os, numpy as np, trimesh
from scipy.optimize import linprog
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def loadS(d, n):
    m = trimesh.load(os.path.join(d, n), force='mesh'); m.apply_scale(1000.0)
    return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
D = sys.argv[1]
car = loadS(D, 'GBG-SP-AR-L-L-LO-r5c carrier.stl'); wing = loadS(D, 'left_wing.stl')
np.random.seed(0); pts, fi = trimesh.sample.sample_surface_even(car, 60000); nrm = car.face_normals[fi]
q = trimesh.proximity.ProximityQuery(wing); gap = -q.signed_distance(pts)
sel = gap < 1.5; P, N, G0 = pts[sel], nrm[sel], np.maximum(gap[sel], 0.0)
cp, _, _ = q.on_surface(P); ok = (np.einsum('ij,ij->i', cp - P, N) > -1e-6) | (G0 < 0.02); P, N, G0 = P[ok], N[ok], G0[ok]
keep = G0 >= 0.05; P, N, G0 = P[keep], N[keep], G0[keep]
c0 = np.array([11.0, -14.27, 255.0]); pad = sframe.toS(np.array([[129, 38, 183]]))[0]; u = (pad - c0) / np.linalg.norm(pad - c0); p60 = c0 + 60 * u
A = np.hstack([N, np.cross(P - c0, N)])
def wob(G):
    out = {}
    for name, e in [("+d'", [1, 0, 0]), ("-d'", [-1, 0, 0]), ("+t'", [0, 1, 0]), ("-t'", [0, -1, 0]), ("+z", [0, 0, 1]), ("-z", [0, 0, -1])]:
        e = np.array(e, float); cobj = -np.hstack([e, np.cross(p60 - c0, e)])
        r = linprog(cobj, A_ub=A, b_ub=G, bounds=[(-5, 5)] * 3 + [(-0.2, 0.2)] * 3, method='highs'); out[name] = -r.fun if r.status == 0 else float('nan')
    return out
side = (np.abs(N[:, 0]) > 0.9) & (P[:, 2] > 218.5) & (P[:, 2] < 291.5)
def show(lab, o): print(f"{lab}: max one-sided {max(o.values()):.3f} | " + ", ".join(f"{k} {v:.3f}" for k, v in o.items()))
show('as exported (no bands)', wob(G0))
print('  side samples: gap p50 by t\':', {t: round(float(np.median(G0[side & (P[:, 1] >= t) & (P[:, 1] < t + 3)])), 3) for t in range(-12, 10, 3) if (side & (P[:, 1] >= t) & (P[:, 1] < t + 3)).any()})
BAND = 0.15
for bands in ([(-11.0, -7.0), (5.0, 9.0)], [(-11.0, -7.0), (2.0, 9.0)], [(-11.0, -5.0), (4.0, 9.5)], [(-11.0, -7.0)], [(5.0, 9.0)]):
    inb = side & np.any([(P[:, 1] >= a) & (P[:, 1] <= b) for a, b in bands], axis=0)
    G = G0.copy(); G[inb] = np.maximum(G[inb] - 0.2, 0.0)
    show(f"bands {bands} ({inb.sum()} samples -0.2)", wob(G))
