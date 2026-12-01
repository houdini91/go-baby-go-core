# Lane 13: lip gap measured ONLY where the collar actually is (fixes lipgap.py / lipgap2.py's zone, which also counted the bare
# wing front face beyond the collar's outline): wing samples in the lip zone (t' -14.8..-10.5, dd -0.5..6 off the plug stadium)
# whose ray along -t' (out of the mouth) hits the CARRIER within 6 mm = covered by the collar / ring. Gap = distance to the carrier.
# usage: <l10venv>/bin/python l13/lipgap3.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def loadS(d, n):
    m = trimesh.load(os.path.join(d, n), force='mesh'); m.apply_scale(1000.0)
    return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
D = sys.argv[1]; w = loadS(D, 'left_wing.stl'); c = loadS(D, 'GBG-SP-AR-L-L-LO-r5c carrier.stl')
np.random.seed(1); p, _ = trimesh.sample.sample_surface_even(w, 400000)
zc = np.clip(p[:, 2], 218.5, 291.5); dd = np.hypot(p[:, 0] - 11, p[:, 2] - zc) - 8.5
m = (p[:, 1] > -14.8) & (p[:, 1] < -10.5) & (dd > -0.5) & (dd < 6.0); P, DD = p[m], dd[m]
o = P + np.array([0, -0.02, 0]); dv = np.tile([0.0, -1.0, 0.0], (len(P), 1))
loc, ri, _ = c.ray.intersects_location(o, dv, multiple_hits=False)
hit = np.full(len(P), np.inf); hit[ri] = np.einsum('ij,ij->i', loc - o[ri], dv[ri])
cov = hit < 6.0
_, d, _ = trimesh.proximity.ProximityQuery(c).on_surface(P)
def q(x): return f"n {len(x)} min {x.min():.2f} p50 {np.median(x):.2f} p95 {np.quantile(x, .95):.2f} max {x.max():.2f}" if len(x) else 'n 0'
print('lip zone (all, = lipgap.py zone):        ', q(d))
print('UNDER THE COLLAR (ray -t\' hits the carrier <= 6):', q(d[cov]), f"| > 0.5: {np.mean(d[cov] > 0.5) * 100:.1f} %, < 0.25: {np.mean(d[cov] < 0.25) * 100:.1f} %")
print('not under the collar (bare front face, excluded):', q(d[~cov]))
ang = np.degrees(np.arctan2(P[:, 2] - zc[m], P[:, 0] - 11))
for a0 in range(-180, 180, 45):
    k = cov & (ang >= a0) & (ang < a0 + 45)
    if k.any():
        big = k & (d > 0.5)
        loc_ = f"; > 0.5 at t' {P[big, 1].min():.1f}..{P[big, 1].max():.1f} dd {DD[big].min():.1f}..{DD[big].max():.1f} z {P[big, 2].min():.0f}..{P[big, 2].max():.0f}" if big.any() else ''
        print(f'  sector {a0:4d}..{a0 + 45:4d}: n {k.sum()} min {d[k].min():.2f} p95 {np.quantile(d[k], .95):.2f} max {d[k].max():.2f}{loc_}')
