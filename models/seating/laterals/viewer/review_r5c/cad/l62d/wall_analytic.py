# l62d item 3: D5 wall (socket -> outer bulge face) re-measured on a FINE reconstruction from the FS constants, not the coarse export.
#  outer: the bulge loft from WL_TAB (parsed from the FS), each station's fit spline resampled by arc length, stations joined by a
#         cubic spline in z (loft stand-in); validated against the export's outer vertices (exact surface samples).
#  socket: wlSecPts / wlRoof / wlRho ported (a = XA + XCLR, hz = 45 + XCLR, roof fraction f(t') = smoothstep over the ramp).
#  wall = the wl_checks D5 definition: a ray from each socket point along its outward section normal (in the (d', z) plane), length to
#         the outer face. Same sectors and excluded zones as wl_checks. Control: the same rays on the export mesh (expect ~5.1 again).
import sys, re, math, numpy as np, trimesh
from scipy.interpolate import splprep, splev, CubicSpline
import os
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
from sframe import toS, QS
FS, WING = sys.argv[1], sys.argv[2]
src = open(FS).read()
def const(n): return float(re.search(r'const %s = ([-\d.]+);' % n, src).group(1))
tab = re.search(r'const WL_TAB = \[(.*?)\n\];', src, re.S).group(1)
st = []
for line in tab.strip().splitlines():
    m = re.match(r'\s*\[([-\d.]+), \[(.*)\]\],?\s*$', line.strip())
    st.append((float(m.group(1)), np.array([[float(a), float(b)] for a, b in re.findall(r'\[([-\d.]+), ([-\d.]+)\]', m.group(2))])))
XA, XCLR, XDC, XZC = const('XA'), const('XCLR'), const('XDC'), const('XZC'); LD = const('LD'); T_FRONT = const('T_FRONT')
ROOF_T0, ROOF_RAMP, ROOF_RR, ROOF_ANG = const('ROOF_T0'), const('ROOF_RAMP'), const('ROOF_RR'), const('ROOF_ANG')
XT_END, WEDGE_L = const('XT_END'), const('WEDGE_L')
XZ = [float(a) for a in re.search(r'const XZ = \[([-\d.]+), ([-\d.]+)\]', src).groups()]
# ---- outer surface grid
M = 900
prof = []
for z, P in st:
    tck, _ = splprep([P[:, 0], P[:, 1]], s=0, k=3)
    u = np.linspace(0, 1, 4000); d, t = splev(u, tck); L = np.r_[0, np.cumsum(np.hypot(np.diff(d), np.diff(t)))]
    uu = np.interp(np.linspace(0, L[-1], M), L, u); d, t = splev(uu, tck); prof.append(np.c_[d, t])
zs = np.array([s[0] for s in st]); prof = np.array(prof)            # (nz, M, 2)
cs = CubicSpline(zs, prof, axis=0)
zg = np.arange(zs[0], zs[-1] + 1e-9, 0.2); G = cs(zg)               # (nzg, M, 2)
V = np.c_[G[:, :, 0].ravel(), G[:, :, 1].ravel(), np.repeat(zg, M)]
F = []
for i in range(len(zg) - 1):
    a = i * M + np.arange(M - 1); b = a + 1; c = a + M; d = c + 1
    F += [np.c_[a, b, c], np.c_[b, d, c]]
OUT = trimesh.Trimesh(V, np.vstack(F), process=False)
# validation: the export's outer vertices (bulge region) vs the reconstruction
W = trimesh.load(WING, force='mesh'); W.apply_scale(1000.0) if W.extents.max() < 2 else None
Wv = toS(W.vertices)
sel = (Wv[:, 0] > 21) & (Wv[:, 1] > -12) & (Wv[:, 1] < 8) & (Wv[:, 2] > 230) & (Wv[:, 2] < 318)
pq = trimesh.proximity.ProximityQuery(OUT); _, dv, _ = pq.on_surface(Wv[sel])
print(f"reconstruction vs export outer vertices (d'>21, t' -12..8, z 230..318): n {sel.sum()} median {np.median(dv):.3f} p95 {np.percentile(dv,95):.3f} max {dv.max():.3f} mm")
# ---- socket sections (port of wlRoof / wlRho / wlSecPts)
def roof(a):
    kR = math.tan(math.radians(ROOF_ANG)); mL = kR / (1 - LD * kR); mR = kR / (1 + LD * kR)
    xL = -a * mL / math.sqrt(1 + mL * mL); yL = a / math.sqrt(1 + mL * mL); xR = a * mR / math.sqrt(1 + mR * mR); yR = a / math.sqrt(1 + mR * mR)
    xA = (yR - yL + mR * xR + mL * xL) / (mL + mR); yA = yL + mL * (xA - xL); A = np.array([xA, yA])
    uL = (np.array([xL, yL]) - A); uL /= np.linalg.norm(uL); uR = (np.array([xR, yR]) - A); uR /= np.linalg.norm(uR)
    beta = math.acos(np.dot(uL, uR)) / 2; Lt = ROOF_RR / math.tan(beta); tR = A + uR * Lt; tL = A + uL * Lt
    w = uL + uR; cc = A + w / np.linalg.norm(w) * (ROOF_RR / math.sin(beta))
    return dict(a=a, thR=math.atan2(yR, xR), thL=math.atan2(yL, xL), thtR=math.atan2(tR[1], tR[0]), thtL=math.atan2(tL[1], tL[0]), cc=cc)
def rho(r, th):
    a = r['a']
    if th <= r['thR'] or th >= r['thL']: return a
    if th <= r['thtR']: return a / math.cos(th - r['thR'])
    if th >= r['thtL']: return a / math.cos(r['thL'] - th)
    u = np.array([math.cos(th), math.sin(th)]); b = np.dot(u, r['cc'])
    return b + math.sqrt(b * b - np.dot(r['cc'], r['cc']) + ROOF_RR ** 2)
a = XA + XCLR; hz = (XZ[1] - XZ[0]) / 2 + XCLR; yT = hz - a; yB = -yT; rf = roof(a)
def section(f, n=720):
    """dense closed section (x = d' - XDC, y = z - XZC) and outward normals"""
    pts = []
    for th in np.linspace(-math.pi / 2, 0, 60, endpoint=False): pts.append((a * math.cos(th), yB + a * math.sin(th)))
    for y in np.linspace(yB, yT, 200, endpoint=False): pts.append((a, y))
    for th in np.linspace(0, math.pi, n, endpoint=False):
        rr = a + f * (rho(rf, th) - a); pts.append((rr * math.cos(th), yT + rr * math.sin(th)))
    for y in np.linspace(yT, yB, 200, endpoint=False): pts.append((-a, y))
    for th in np.linspace(math.pi, 1.5 * math.pi, 60, endpoint=False): pts.append((a * math.cos(th), yB + a * math.sin(th)))
    P = np.array(pts); T = np.roll(P, -1, 0) - np.roll(P, 1, 0); N = np.c_[T[:, 1], -T[:, 0]]; N /= np.linalg.norm(N, axis=1)[:, None]
    return P, N   # counter-clockwise: (ty, -tx) points outward
r0 = T_FRONT + ROOF_T0; r1 = r0 + ROOF_RAMP; tA = XT_END - WEDGE_L
O, D, T_ = [], [], []
for t in np.arange(T_FRONT + 3.05, tA + 1e-9, 0.25):                  # from the end of the wl_checks 'mouth 3 mm' zone to the wedge start
    u = min(1, max(0, (t - r0) / ROOF_RAMP)); f = 3 * u * u - 2 * u ** 3
    P, N = section(f)
    O.append(np.c_[P[:, 0] + XDC, np.full(len(P), t), P[:, 1] + XZC]); D.append(np.c_[N[:, 0], np.zeros(len(P)), N[:, 1]])
O = np.vstack(O); D = np.vstack(D)
dd, tt, zz = O[:, 0], O[:, 1], O[:, 2]
pin = np.zeros(len(O), bool)
for zp in (222.0, 266.0): pin |= (np.abs(zz - zp) < 6.5) & (np.abs(tt - 5.0) < 6.5) & (dd > 15)
pock = (dd > 15) & (tt > -4.5) & (tt < 11) & (zz > 228) & (zz < 260)
keep = ((dd > 16) | (zz > 290)) & ~pin & ~pock
O, D = O[keep], D[keep]
def walls(mesh, O, D):
    R = trimesh.ray.ray_triangle.RayMeshIntersector(mesh)
    loc, ri, _ = R.intersects_location(O, D, multiple_hits=True)
    th = np.full(len(O), np.inf)
    for L, r_ in zip(loc, ri):
        x = np.linalg.norm(L - O[r_])
        if x > 0.05: th[r_] = min(th[r_], x)
    return th
th = walls(OUT, O, D)
for nm, m_ in [("parent wall (d' >16)", O[:, 0] > 16), ('roof (z >290)', O[:, 2] > 290)]:
    v = np.where(m_ & np.isfinite(th), th, np.inf); i = int(np.argmin(v))
    print(f"FINE  {nm:22s} min {v[i]:6.2f} at d' {O[i,0]:.1f} t' {O[i,1]:.1f} z {O[i,2]:.1f} (rays {int((m_ & np.isfinite(th)).sum())}, no hit {int((m_ & ~np.isfinite(th)).sum())})")
# CONTROL: the same socket rays on the export mesh (it should reproduce the coarse ~5.1 near t' -5.5 z 294.6)
Wl = trimesh.Trimesh(Wv, W.faces, process=False)
sub = (O[:, 1] > -7) & (O[:, 1] < -4) & (O[:, 2] > 292) & (O[:, 2] < 297) & (O[:, 0] > 17)
thc = walls(Wl, O[sub], D[sub]); thf = th[sub]
print(f"CONTROL (same rays, t' -7..-4, z 292..297, d'>17): export mesh min {np.nanmin(np.where(np.isfinite(thc), thc, np.nan)):.2f} vs fine {np.nanmin(thf):.2f}")
# per-t' slice minima (outside the mouth 3 mm zone), both sectors
for t0 in np.arange(-11.2, 4.0, 1.0):
    k = (O[:, 1] >= t0) & (O[:, 1] < t0 + 1.0) & np.isfinite(th)
    kp = k & (O[:, 0] > 16); kr = k & (O[:, 2] > 290)
    print(f"slice t' {t0:5.1f}..{t0+1:5.1f}: parent {th[kp].min() if kp.any() else float('nan'):5.2f}  roof {th[kr].min() if kr.any() else float('nan'):5.2f}")
