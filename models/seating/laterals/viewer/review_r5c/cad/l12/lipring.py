# Lane 12, step 2: LIP RING. Measures, on the exported LEFT wing (S frame), the 0.375 offset of the rolled mouth lip in radial
# section planes round the plug stadium (d' 2.5..19.5, z 210..300, ends R8.5 at z 218.5 / 291.5), and writes the ring profiles
# (n = outward distance from the plug side, t') for the FS (l12/lipring.json). Builds the same ring locally as a mesh to predict
# (a) the lip gap (l10/lipgap.py zone, + the 'lip' zone inside the collar's outline) and (b) the swept insertion (FS poseT
# motion: phi -15 -> -9 with sh 12 -> 0, then phi -9 -> 0) before anything goes to Onshape.
# Run: <l10venv>/bin/python l12/lipring.py [stl dir]
import sys, os, json, math, numpy as np, trimesh, manifold3d as mf
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9'))
import sframe; from sframe import loadS
if len(sys.argv) > 1: sframe.STL = sys.argv[1]
G = 0.375; T0 = -15.3; NOUT = 6.5; NEND = 0.05
NS = [6.5, 5.5, 4.5, 3.75, 3.0, 2.5, 2.0, 1.6, 1.25, 0.95, 0.7, 0.5, 0.35, 0.22, 0.12, 0.05]
XDC, XA, ZB, ZT = 11.0, 8.5, 218.5, 291.5
def st_at(k, v):
    if k == 'L': O = (XDC - XA, v); N = (-1.0, 0.0)
    elif k == 'R': O = (XDC + XA, v); N = (1.0, 0.0)
    else:
        zc = ZB if k == 'B' else ZT; a = math.radians(v); N = (math.cos(a), math.sin(a)); O = (XDC + XA * N[0], zc + XA * N[1])
    return dict(kind=k, v=float(v), O=O, N=N)
EA = list(np.arange(180.0, 360.01, 15.0)); ET = list(np.arange(0.0, 180.01, 15.0))
SIDE_A = [255.0, 245.0, 235.0, 227.0, 222.0]; SIDE_B = [255.0, 265.0, 275.0, 283.0, 288.0]
def stations():
    A = [('L', z) for z in SIDE_A] + [('B', a) for a in EA] + [('R', z) for z in SIDE_A[::-1]]
    B = [('R', z) for z in SIDE_B] + [('T', a) for a in ET] + [('L', z) for z in SIDE_B[::-1]]
    return [[st_at(k, v) for k, v in grp] for grp in (A, B)]
# neighbourhood samples between stations (the profile = the most forward offset over its half-spacing on both sides, so the
# loft between two profiles never comes closer than G to the lip)
def neighbours(g, i):
    st = g[i]; out = [st]
    for j in (i - 1, i + 1):
        if j < 0 or j >= len(g): continue
        o = g[j]
        if o['kind'] == st['kind']:
            for f in (0.25, 0.5): out.append(st_at(st['kind'], st['v'] + f * (o['v'] - st['v'])))
        else:   # side <-> end junction (the end station at 180/360/0 deg IS the side's end point): sample the side between
            zj = ZB if 'B' in (st['kind'], o['kind']) else ZT
            for f in (0.25, 0.5):
                if st['kind'] in 'LR': out.append(st_at(st['kind'], st['v'] + f * (zj - st['v'])))
                else: out.append(st_at(o['kind'], zj + f * (o['v'] - zj)))
    return out
w = loadS('left_wing.stl'); Q = trimesh.proximity.ProximityQuery(w)
ts = np.arange(T0 - 0.2, -8.0, 0.04)
def offset_curve(st):
    O, N = st['O'], st['N']; pts = []
    for n in NS:
        P = np.c_[np.full_like(ts, O[0] + n * N[0]), ts, np.full_like(ts, O[1] + n * N[1])]
        _, d, _ = Q.on_surface(P)
        i = int(np.argmax(d < G))
        if d[i] >= G: pts.append((n, ts[-1])); continue
        t = ts[i - 1] + (ts[i] - ts[i - 1]) * (d[i - 1] - G) / (d[i - 1] - d[i])
        pts.append((n, float(t)))
    return pts
groups = stations()
for g in groups:
    offs = []
    for i in range(len(g)):
        cs = [offset_curve(x) for x in neighbours(g, i)]
        offs.append([(n, min(c[k][1] for c in cs)) for k, n in enumerate(NS)])
    for st, o in zip(g, offs): st['off'] = o
def profile(st):
    off = st['off']; t_end = off[-1][1]
    return [(-0.3, T0), (NOUT, T0)] + off + [(-0.3, t_end + 0.35)]
# ---- local ring mesh: skin consecutive station profiles (same vertex count), cap the two end profiles
def to3(st, n, t): O, N = st['O'], st['N']; return (O[0] + n * N[0], t, O[1] + n * N[1])
def loft_mesh(g):
    rings = [[to3(st, n, t) for n, t in profile(st)] for st in g]; m = len(rings[0]); V = np.array([p for r in rings for p in r]); F = []
    for i in range(len(rings) - 1):
        for j in range(m):
            a, b = i * m + j, i * m + (j + 1) % m; c, d = a + m, b + m; F += [(a, b, d), (a, d, c)]
    for cap, flip in ((0, True), (len(rings) - 1, False)):
        c0 = cap * m
        for j in range(1, m - 1): F.append((c0, c0 + j + 1, c0 + j) if flip else (c0, c0 + j, c0 + j + 1))
    t = trimesh.Trimesh(V, F, process=True)
    if t.volume < 0: t.invert()
    return t
rings = [loft_mesh(g) for g in groups]
def to_mf(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
R = to_mf(rings[0]) + to_mf(rings[1])
# collar outline (rounded rect d' -2..24, z 205.5..304.5, R10) prism and the parent-face trim are applied in the FS; here clip to
# the outline only (the parent face is |x| 164.5 in world: checked on the Onshape export)
def rrect(d0, d1, z0, z1, r, t0, t1, n=16):
    pts = []
    for cx, cz, a0 in ((d1 - r, z1 - r, 0), (d0 + r, z1 - r, 90), (d0 + r, z0 + r, 180), (d1 - r, z0 + r, 270)):
        for k in range(n + 1): a = math.radians(a0 + 90 * k / n); pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    cs = mf.CrossSection([pts]); return mf.Manifold.extrude(cs, t1 - t0).translate((0, 0, t0))
# CrossSection is in (x, y) and extrudes along z: build in (d', z, t') then swap to (d', t', z)
outl = rrect(-2.0, 24.0, 205.5, 304.5, 10.0, T0 - 1, -8.0)
M = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], float)   # (d', z, t') -> (d', t', z)
outl = outl.transform(M)
Rc = R ^ outl
mo = Rc.to_mesh(); ring = trimesh.Trimesh(mo.vert_properties[:, :3], mo.tri_verts)
print('ring volume %.1f mm3 (A %.1f, B %.1f)' % (ring.volume, rings[0].volume, rings[1].volume))
# the two FS lofts OVERLAP 4 mm on both straight sides (end profiles = the z 255 profile placed at z 257 / 253): two lofts that
# only touch face to face gave BOOLEAN_NON_MANIFOLD_RESULT in Onshape (mv after 814e59f)
for g, dz in ((groups[0], 2.0), (groups[1], -2.0)):
    for k in (0, -1): g[k]['O'] = (g[k]['O'][0], g[k]['O'][1] + dz)
json.dump(dict(G=G, T0=T0, NOUT=NOUT, NS=NS, groups=[[dict(kind=s['kind'], v=s['v'], O=s['O'], N=s['N'], prof=profile(s)) for s in g] for g in groups]),
          open(os.path.join(H, 'lipring.json'), 'w'), indent=0)
ring.export(os.path.join(H, 'lipring_local.stl'))
# ---- predicted lip gap: wing lip-zone samples (lipgap.py zone) to (carrier U ring)
c = loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl')
# carrier with the collar's back trimmed to t' <= -15.0 inside the outline (as the FS will do), plus the ring
cut = (mf.Manifold.cube((60, 1.6, 140)).translate((-20, -15.0, 190)) ^ outl)
C2 = (to_mf(c) - cut) + Rc
mo = C2.to_mesh(); c2 = trimesh.Trimesh(mo.vert_properties[:, :3], mo.tri_verts)
np.random.seed(1)
p, _ = trimesh.sample.sample_surface_even(w, 400000)
zc = np.clip(p[:, 2], ZB, ZT); dd = np.hypot(p[:, 0] - XDC, p[:, 2] - zc) - XA
for lab, zone in (("lipgap.py zone (t' -14.8..-10.5, dd < 6)", (p[:, 1] > -14.8) & (p[:, 1] < -10.5) & (dd > -0.5) & (dd < 6.0)),
                  ("lip inside the collar's flat back (dd < 3.0)", (p[:, 1] > -14.8) & (p[:, 1] < -10.5) & (dd > -0.5) & (dd < 3.0))):
    P = p[zone]
    for lab2, mesh in (('now', c), ('with ring', c2)):
        _, d, _ = trimesh.proximity.ProximityQuery(mesh).on_surface(P)
        print(f"{lab} {lab2}: n {len(P)} min {d.min():.2f} p50 {np.median(d):.2f} p95 {np.quantile(d, .95):.2f} max {d.max():.2f}")
# ---- swept insertion of the ring (FS motion), and the ring vs the wing seated
W = to_mf(w)
PIV = (-15.27, 304.0)
def pose(m, phi, sh):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    T = np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_]], float)
    return m.transform(T)
worst = 0.0; rows = []
for k in np.linspace(0, 1, 25):
    phi, sh = -15 + 6 * k, 12 * (1 - k); v = (pose(Rc, phi, sh) ^ W).volume(); rows.append((round(phi, 2), round(sh, 2), round(v, 3))); worst = max(worst, v)
for k in np.linspace(0, 1, 37):
    phi = -9 * (1 - k); v = (pose(Rc, phi, 0.0) ^ W).volume(); rows.append((round(phi, 2), 0.0, round(v, 3))); worst = max(worst, v)
print('swept ring x wing: max %.3f mm3 over %d poses' % (worst, len(rows)), [r for r in rows if r[2] > 0.001][:12])
