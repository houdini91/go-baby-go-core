# lane 13, decision 2: design the two d' bearing bands per side (throat + back) at BAND clearance, check them locally:
#  (1) seated gap to the wing over the band face (ray casts), (2) the band grown by BAND swept over the insertion motion
#      (FS finePoses: straight push sh 60 -> 12 at PHI0 in 1 mm steps, push+rotate 24, pure rotation 18) x wing = 0,
#  then writes the carrier + bands mesh for the wobble LP (l13/wobble_preload.py takes it via CARRIER env).
# Band = flat face at constant d' over t' [t0, t1] x z [218.5, 291.5] (the stadium's straight side), ramped 1.5 at its ends
# (no step edge). The back band skips the boss/tooth paths (the FS's K cuts remove them there anyway).
# usage: <venv>/python l13/bands13.py <stl dir> [BAND]
import sys, os, math, numpy as np, trimesh, manifold3d as mf
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def loadS(d, n):
    m = trimesh.load(os.path.join(d, n), force='mesh'); m.apply_scale(1000.0)
    return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
def to_mf(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
def to_tm(M): o = M.to_mesh(); return trimesh.Trimesh(o.vert_properties[:, :3], o.tri_verts, process=False)
D = sys.argv[1]; BAND = float(sys.argv[2]) if len(sys.argv) > 2 else 0.15
w = loadS(D, 'left_wing.stl'); c = loadS(D, 'GBG-SP-AR-L-L-LO-r5c carrier.stl'); W = to_mf(w); C = to_mf(c)
Z0, Z1, RAMP = 218.5, 291.5, 1.5
BANDS = {'throat': (-11.0, -6.5), 'back': (3.5, 7.5)}
SKIP = [(250.5, 259.5), (276.5, 289.5)]          # back band: boss groove z 255 +- 3.25, tooth recess z 278..288 + 0.25 (+ margin)
def hull_box(d0, d1, t0, t1, z0, z1, r):
    # frustum slab: inner face (d0, bigger by r) -> outer face (d1); convex hull of 8 corners
    pts = []
    for d, g in ((d0, r), (d1, 0.0)):
        for t in (t0 - g, t1 + g):
            for z in (z0 - g, z1 + g): pts.append((d, t, z))
    return mf.Manifold.hull_points(np.array(pts, float))
def band(side, name, cface, grow=0.0):
    t0, t1 = BANDS[name]; din = 4.6 if side < 0 else 17.0
    if not np.isscalar(cface): return band_plane(side, name, cface, grow)
    zsegs = [(Z0, Z1)] if (name == 'throat' or not SKIP) else [(Z0, SKIP[0][0]), (SKIP[0][1], SKIP[1][0]), (SKIP[1][1], Z1)]
    M = None
    for z0, z1 in zsegs:
        b = hull_box(din, cface - side * grow, t0 - grow, t1 + grow, z0 - grow, z1 + grow, RAMP)
        M = b if M is None else M + b
    return M
def rays(m, o, dv):
    loc, ri, _ = m.ray.intersects_location(o, dv, multiple_hits=True); out = np.full(len(o), np.nan)
    for i in range(len(o)):
        if (ri == i).any():
            d = np.einsum('ij,j->i', loc[ri == i] - o[i], dv[i]); d = d[d > 1e-6]
            if len(d): out[i] = d.min()
    return out
def seated_wall(side, name):
    t0, t1 = BANDS[name]; ts = np.arange(t0, t1 + 1e-6, 0.5); zs = np.arange(Z0 + 1, Z1 - 0.99, 1.0)
    if name == 'back': zs = np.array([z for z in zs if not any(a <= z <= b for a, b in SKIP)])
    o = np.array([[11.0, t, z] for t in ts for z in zs]); dv = np.tile([side, 0, 0], (len(o), 1)).astype(float)
    return 11.0 + side * rays(w, o, dv)
PIV = (-15.27, 304.0)
def pose(m, phi, sh):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    T = np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_]], float)
    return m.transform(T)
POSES = [(-15.0, sh) for sh in np.arange(60.0, 12.0, -1.0)] + [(-15.0 + 6.0 * k / 24, 12.0 * (1 - k / 24)) for k in range(25)] + [(-9.0 * (1 - k / 18), 0.0) for k in range(1, 19)]
def sweep(M):
    worst, at = 0.0, None
    for phi, sh in POSES:
        v = (pose(M, phi, sh) ^ W).volume()
        if v > worst: worst, at = v, (round(phi, 2), round(sh, 2))
    return worst, at
from scipy.optimize import linprog
def fit_plane(side, name):
    # supporting plane d' = a + b t' + c z of the wall samples, offset by BAND toward the plug: minimise the mean gap
    t0, t1 = BANDS[name]; ts = np.arange(t0 - 0.5, t1 + 0.51, 0.25); zs = np.arange(Z0 - 1.0, Z1 + 1.01, 1.0)
    zs = np.array([z for z in zs if not any(a <= z <= b for a, b in SKIP)]) if name == 'back' else zs
    o = np.array([[11.0, t, z] for t in ts for z in zs]); dv = np.tile([side, 0, 0], (len(o), 1)).astype(float)
    wd = 11.0 + side * rays(w, o, dv); ok = ~np.isnan(wd); o, wd = o[ok], wd[ok]
    X = np.c_[np.ones(len(o)), o[:, 1], o[:, 2] - 255.0]
    # -d': plane >= wall + BAND (side -1: wall below, plane above);  +d': plane <= wall - BAND
    r = linprog(-side * X.sum(0), A_ub=side * X, b_ub=side * (wd - side * BAND), bounds=[(None, None)] * 3, method='highs')
    return r.x
def band_plane(side, name, pl, grow):
    t0, t1 = BANDS[name]; din = 4.6 if side < 0 else 17.0
    zsegs = [(Z0, Z1)] if (name == 'throat' or not SKIP) else [(Z0, SKIP[0][0]), (SKIP[0][1], SKIP[1][0]), (SKIP[1][1], Z1)]
    M = None
    for z0, z1 in zsegs:
        pts = []
        for t in (t0 - RAMP, t1 + RAMP):
            for z in (z0 - RAMP, z1 + RAMP): pts.append((din, t, z))
        for t in (t0 - grow, t1 + grow):
            for z in (z0 - grow, z1 + grow): pts.append((pl[0] + pl[1] * t + pl[2] * (z - 255.0) - side * grow, t, z))
        b = mf.Manifold.hull_points(np.array(pts, float)); M = b if M is None else M + b
    return M
# sanity: the carrier itself over the same sweep (expected ~0 apart from the known < 0.05 pieces)
print(f"BAND {BAND}; poses {len(POSES)}")
print("carrier as exported, swept x wing (reference): max %.3f mm3 at %s" % sweep(C))
res = {}
for name in BANDS:
    for side in (-1, 1):
        wd = seated_wall(side, name)
        wall = np.nanmax(wd) if side < 0 else np.nanmin(wd)            # the closest wall point over the band face
        cface = wall - side * BAND if name == 'throat' else fit_plane(side, name)
        b = band(side, name, cface); v0 = (b ^ W).volume(); sw = sweep(band(side, name, cface, BAND))
        if not np.isscalar(cface):
            cfm = cface
            cface = np.array([cfm[0] + cfm[1] * t + cfm[2] * (240.0 - 255.0) for t in BANDS[name]])
        plugside = 11.0 + side * (12.0 - rays(c, np.array([[11.0 + side * 12.0, t, 240.0] for t in BANDS[name]]), np.tile([-side, 0, 0], (2, 1)).astype(float)))
        print(f"{name:6s} {'+' if side > 0 else '-'}d': wall d' {np.nanmin(wd):.3f}..{np.nanmax(wd):.3f} -> band face d' {np.round(cface, 4)} (plug side at the band ends {np.round(plugside, 3)}, "
              f"band proud {abs(cface - plugside).round(3)}); seated band x wing {v0:.4f} mm3; band grown {BAND} swept x wing max {sw[0]:.4f} mm3 at {sw[1]}")
        res[(name, side)] = (cface if name == 'throat' else cfm, b)
U = C
for k, (cf, b) in res.items(): U = U + b
out = os.path.join(H, f'carrier_bands_{BAND:.2f}.stl'); to_tm(U).export(out)
print('band faces (d\'):', {f"{k[0]} {'+' if k[1] > 0 else '-'}": np.round(v[0], 4).tolist() for k, v in res.items()}, '-> mesh', out)
