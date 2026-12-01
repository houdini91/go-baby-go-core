# l62: pad ring fit on an export, independent of the FS: section shell + ring by planes containing x and the local outline normal,
# every 5 deg all round (both pads). Per section (r outward, x depth):
#   cover space = 2D distance from the ring to the shell material OUTWARD of the ring's outer face (groove outer wall) -> want 2.4
#   barb overlap = lip wall r (shell, just inward of the ring, above the undercut) - barb tip r (ring min r) -> want 0.6 (retention)
#   barb tip clearance = barb tip r - undercut wall r -> want ~0.2
# CONTROL: run on stl_l61 (old bands: corners ~2.85, barb 0.4) -> must differ.
import sys, glob, json, numpy as np, trimesh
from shapely.geometry import Polygon, box, LineString
from shapely.ops import unary_union
D = sys.argv[1]; P, Y0, Y1, H = 4.0, -27.0, 55.0, 80.0; ym, hy, hz = (Y0 + Y1) / 2, (Y1 - Y0) / 2, H / 2
def load(p):
    m = trimesh.load(p, force='mesh')
    if m.extents.max() < 1: m.apply_scale(1000.0)
    if m.centroid[0] < 0: m.apply_transform(np.diag([-1.0, 1, 1, 1])); m.invert(); m.metadata['side'] = 'L'   # mirror L to +x (back face up in x)
    else: m.metadata['side'] = 'R'
    return m
shells = [load(p) for p in sorted(glob.glob(D + '/GBG-SP-PD-r5c pad shell*.stl'))]; rings = [load(p) for p in sorted(glob.glob(D + '/GBG-SP-RG-r5c clip ring*.stl'))]
def outl(a, zc):
    c, s = np.cos(a), np.sin(a); return np.array([ym + hy * np.sign(c) * abs(c) ** (2 / P), zc + hz * np.sign(s) * abs(s) ** (2 / P)])
def polys(m, o, u, n):
    s = m.section(plane_origin=o, plane_normal=n)
    if s is None: return None
    out = [Polygon(np.c_[(e - o) @ u, e[:, 0]]).buffer(0) for e in s.discrete if len(e) >= 4]
    out = [g for g in out if g.area > 0.05]
    return unary_union(out) if out else None
res = {}
for sh in shells:
    rg = [r for r in rings if r.metadata['side'] == sh.metadata['side']][0]; side = sh.metadata['side']
    zc = (sh.bounds[0, 2] + sh.bounds[1, 2]) / 2; rows = []
    for deg in np.arange(0, 360, 5.0):
        a = np.radians(deg); p = outl(a, zc); dp = outl(a + 1e-4, zc) - outl(a - 1e-4, zc); t = dp / np.linalg.norm(dp)
        nout = np.array([t[1], -t[0]])
        if np.dot(nout, p - np.array([ym, zc])) < 0: nout = -nout
        u = np.array([0.0, *nout]); n3 = np.array([0.0, *t]); o = np.array([0.0, *p])
        # only the near half-plane (r > -20 and in front of the opposite side): sections of a closed ring hit both sides
        S, R = polys(sh, o, u, n3), polys(rg, o, u, n3)
        if S is None or R is None: rows.append(dict(deg=deg, err='no section')); continue
        win = box(-20, -1e4, 5, 1e4); S, R = S.intersection(win), R.intersection(win)
        if R.is_empty: rows.append(dict(deg=deg, err='no ring')); continue
        rb = R.bounds; r_out, r_in = rb[2], rb[0]
        # cover space: the ring vs shell material outward of the ring's outer face, over the ring's straight part (x middle 60 %)
        xm0, xm1 = rb[1] + 0.2 * (rb[3] - rb[1]), rb[3] - 0.2 * (rb[3] - rb[1])
        Sout = S.intersection(box(r_out - 0.05, xm0, 5, xm1)); Rmid = R.intersection(box(-20, xm0, 5, xm1))
        cs = Rmid.distance(Sout) if not Sout.is_empty else None
        # lip wall: shell boundary just inward of the ring at x levels above the barb (ring's back-face half)
        lips = []
        for xv in np.linspace(xm0, rb[3] - 0.15, 6):
            si = LineString([(-20, xv), (r_in + 1.2, xv)]).intersection(S)
            cs_ = [c[0] for g in getattr(si, 'geoms', [si]) for c in getattr(g, 'coords', [])]
            if cs_: lips.append(max(cs_))
        lip = float(np.median(lips)) if lips else None
        # undercut wall: shell boundary inward of the barb tip at the barb's x
        bx = [c[1] for c in np.array(R.exterior.coords if R.geom_type == 'Polygon' else max(R.geoms, key=lambda g: g.area).exterior.coords) if abs(c[0] - r_in) < 0.05]
        uc = None
        if bx:
            si = LineString([(-20, float(np.mean(bx))), (r_in, float(np.mean(bx)))]).intersection(S)
            cs_ = [c[0] for g in getattr(si, 'geoms', [si]) for c in getattr(g, 'coords', [])]
            if cs_: uc = max(cs_)
        rows.append(dict(deg=float(deg), cover=None if cs is None else round(cs, 2), barb=None if lip is None else round(lip - r_in, 2),
                         tip_clear=None if uc is None else round(r_in - uc, 2)))
    res[side] = rows
    ok = [r for r in rows if 'cover' in r and r['cover'] is not None]
    cv = [r['cover'] for r in ok]; bb = [r['barb'] for r in ok if r['barb'] is not None]; tc = [r['tip_clear'] for r in ok if r['tip_clear'] is not None]
    print(f"{side}: {len(ok)}/{len(rows)} sections | cover space min {min(cv):.2f} p50 {np.median(cv):.2f} max {max(cv):.2f} | barb overlap min {min(bb):.2f} p50 {np.median(bb):.2f} max {max(bb):.2f} | barb tip clearance min {min(tc) if tc else None} p50 {np.median(tc) if tc else None}")
    worst = sorted(ok, key=lambda r: -abs(r['cover'] - 2.4))[:4]; print('   worst cover:', [(r['deg'], r['cover']) for r in worst])
json.dump(res, open(sys.argv[2] if len(sys.argv) > 2 else '/dev/null', 'w'), indent=0)
