# lane 26 copy of l22/wobble_a.py + the two-part bar slot (contacts on the plug face over t' -14.3..-2, z 230.5..257.5 dropped).
# lane 22: wobble at 60 mm for Concept A (prismatic plug, E8 bolt in the pocket, no turn / catch / return springs), ESTIMATE.
# Method = l13/wobble_preload.py (lane 13: S frame, rigid carrier, unilateral contacts (v + w x r).n <= gap at carrier samples
# within 1.5 of the wing, LP; 'free play from nominal' and the travel under a 20 N rock at the 60 mm point toward the pad),
# with: the 8cb5 export (carrier WITH the built 0.15 bands, wing); NO catch obstacle; NO preload (the bolt spring is 1.18 N along d'
# and internal: ~0); contacts on the deleted turn features left out (side teeth z 273-292 / t' 0..11.5 within 4 of the d' walls;
# cam bosses r 4.5 about t' 3.35 z 255 within 4 of the walls; the catch notch region t' 1.5..8.5 z < 213); PLUS the bolt in its
# pocket, tied to the carrier with its channel clearance 0.15 added: front face (t' -2.0, normal -t') gap 0.2 + 0.15, top/bottom
# (z 257.5 / 230.5, normal +-z) gap 0.25 + 0.15, rear face (t' 8.65, +t') gap 0.65 + 0.15, over the pocket part d' 20.2..27.5.
# usage: <py> l22/wobble_a.py [seed]
import sys, os, numpy as np, trimesh
from scipy.optimize import linprog
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
car = sframe.loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl'); wing = sframe.loadS('left_wing.stl')
np.random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
pts, fi = trimesh.sample.sample_surface_even(car, 60000); nrm = car.face_normals[fi]
q = trimesh.proximity.ProximityQuery(wing); gap = -q.signed_distance(pts)
sel = gap < 1.5; P, N, G = pts[sel], nrm[sel], np.maximum(gap[sel], 0.0)
cp, _, _ = q.on_surface(P); ok = (np.einsum('ij,ij->i', cp - P, N) > -1e-6) | (G < 0.02); P, N, G = P[ok], N[ok], G[ok]
keep = G >= 0.05
nearwall = (P[:, 0] < 6.5) | (P[:, 0] > 15.5)
teeth = (P[:, 2] > 273) & (P[:, 2] < 292) & (P[:, 1] > 0) & (P[:, 1] < 11.5) & nearwall
boss = (np.hypot(P[:, 1] - 3.35, P[:, 2] - 255.0) < 4.5) & nearwall
notch = (P[:, 1] > 1.5) & (P[:, 1] < 8.5) & (P[:, 2] < 213.0)
slot = (P[:, 0] > 17.0) & (P[:, 1] > -14.3) & (P[:, 1] < -2.0) & (P[:, 2] > 230.5) & (P[:, 2] < 257.5)   # lane 26: open bar slot in the plug face
drop = teeth | boss | notch | slot
print(f"lane 26: slot samples dropped {int((keep & slot).sum())}")
print(f"wing contact samples {int(keep.sum())}, gap min {G[keep].min():.3f}; left out as deleted turn features: teeth {int((keep & teeth).sum())}, bosses {int((keep & boss).sum())}, notch {int((keep & notch).sum())}")
keep &= ~drop; P, N, G = P[keep], N[keep], G[keep]
bd, bz = np.linspace(20.2, 27.5, 8), np.linspace(231.5, 256.5, 11); bt = np.linspace(-1.5, 8.2, 8)
B = [([d, -2.0, z], [0, -1, 0], 0.35) for d in bd for z in bz] + [([d, 8.65, z], [0, 1, 0], 0.80) for d in bd for z in bz] + \
    [([d, t, 257.5], [0, 0, 1], 0.40) for d in bd for t in bt] + [([d, t, 230.5], [0, 0, -1], 0.40) for d in bd for t in bt]
P = np.vstack([P, [b[0] for b in B]]); N = np.vstack([N, [b[1] for b in B]]); G = np.concatenate([G, [b[2] for b in B]])
c0 = np.array([11.0, -14.27, 255.0]); pad = sframe.toS(np.array([[129, 38, 183]]))[0]; u = (pad - c0) / np.linalg.norm(pad - c0); p60 = c0 + 60 * u
A = np.hstack([N, np.cross(P - c0, N)]); BND = [(-5, 5)] * 3 + [(-0.2, 0.2)] * 3
def u60(x): return x[:3] + np.cross(x[3:], p60 - c0)
DIRS = [("+d'", [1, 0, 0]), ("-d'", [-1, 0, 0]), ("+t'", [0, 1, 0]), ("-t'", [0, -1, 0]), ("+z", [0, 0, 1]), ("-z", [0, 0, -1])]
free = {}
for nm, e in DIRS:
    e = np.array(e, float); r = linprog(-np.hstack([e, np.cross(p60 - c0, e)]), A_ub=A, b_ub=G, bounds=BND, method='highs')
    free[nm] = -r.fun if r.status == 0 else float('nan')
pp = {k: free[a] + free[b] for k, a, b in (("d'", "+d'", "-d'"), ("t'", "+t'", "-t'"), ("z", "+z", "-z"))}
print(f"bolt samples {len(B)}; free play at 60 mm (no preload: a 20 N rock reaches the same contact-limited travel): max one-sided {max(free.values()):.3f} | "
      + ", ".join(f"{k} {v:.3f}" for k, v in free.items()) + " | peak-to-peak " + ", ".join(f"{k} {v:.3f}" for k, v in pp.items()))
