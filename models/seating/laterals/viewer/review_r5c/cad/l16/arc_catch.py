# lane 16 P1: what bearing height can a catch with an ARC underside (concentric with the pitch axis PIV) and VERTICAL front face
# reach, given the release (catch lifted LIFT along the world z, the plug rotated back 0 -> -9 deg, clearance >= 0.3 to the wing)?
# The catch underside at radius rho_w(d') + DELTA, rho_w(d') = the wing floor in front of the notch (min radius from PIV of the wing
# floor at t' -13..0.3, measured on the STL by rays); the notch front wall at t' 1.8 with a top round R (tangent at t' 1.8 - R).
# For each DELTA: the worst clearance of the lifted catch (sampled bottom, d' 5..17, t' 2..6) to the wing floor points over the
# rotate-back poses (floor points t' <= 1.8 - R: the round only lowers the wall, so ignoring it is conservative), and the vertical
# bearing h at t' 2 = (catch bottom) .. (wall top - R) per d'. usage: <venv>/python l16/arc_catch.py <stl dir> [lift]
import sys, os, math, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def L(n):
    m = trimesh.load(os.path.join(sys.argv[1], n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
w = L('left_wing.stl'); LIFT = float(sys.argv[2]) if len(sys.argv) > 2 else 3.28
PIV = np.array([-15.27, 304.0])
ds = np.arange(5.0, 17.01, 0.5); tf = np.arange(-13.0, 0.31, 0.25)
o = np.array([[d, t, 240.0] for d in ds for t in tf]); loc, ri, _ = w.ray.intersects_location(o, np.tile([0, 0, -1.], (len(o), 1)))   # down from inside the socket: first hit = the floor
fz = np.full(len(o), np.nan)
for i in range(len(o)):
    if (ri == i).any(): fz[i] = np.sort(loc[ri == i][:, 2])[-1]
F = np.c_[o[:, 0], o[:, 1], fz]; F = F[np.isfinite(F[:, 2]) & (F[:, 2] < 214)]
rho = lambda t, z: np.hypot(t - PIV[0], PIV[1] - z)
rw = {d: rho(F[F[:, 0] == d][:, 1], F[F[:, 0] == d][:, 2]).min() for d in ds}
print(f"lift {LIFT}: wing floor min radius rho_w per d': " + " ".join(f"{d:.1f}:{rw[d]:.2f}" for d in ds[::2]))
def T(phi):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return np.array([[1, 0, 0], [0, c_, -s_], [0, s_, c_]]), np.array([0, PIV[0] - PIV[0] * c_ + PIV[1] * s_, PIV[1] - PIV[0] * s_ - PIV[1] * c_])
from scipy.interpolate import RegularGridInterpolator
FZ = fz.reshape(len(ds), len(tf)); fl = RegularGridInterpolator((ds, tf), FZ, bounds_error=False, fill_value=np.nan)
for R in (1.5, 0.5):
    for DELTA in (2.6, 2.8, 2.9, 3.0, 3.1, 3.3, 3.6, 4.1):
        pts = []
        for d in ds:
            for t in np.arange(2.0, 6.01, 0.25):
                r = rw[d] + DELTA; z = PIV[1] - math.sqrt(r * r - (t - PIV[0]) ** 2); pts.append((d, t, z))
        P = np.array(pts) + [-sframe.LD * LIFT, -sframe.LT * LIFT, LIFT]
        worst = 9e9
        for phi in np.arange(0.0, -9.01, -0.25):
            Rm, tr = T(phi); q = P @ Rm.T + tr
            zf = fl(q[:, :2]); g = (q[:, 2] - zf); g = g[np.isfinite(g)]
            if len(g): worst = min(worst, g.min())   # vertical gap to the floor below (t' <= 0.3 only: the round zone lowers the wall)
        # bearing at t' 2: catch bottom z vs the wall's vertical part top (wing floor at t' 1.8 - R minus R)
        hs = []
        for d in ds:
            zc = PIV[1] - math.sqrt((rw[d] + DELTA) ** 2 - (2.0 - PIV[0]) ** 2)
            ztop = PIV[1] - math.sqrt(rw[d] ** 2 - (1.8 - R - PIV[0]) ** 2)
            hs.append(ztop - R - zc)
        hs = np.array(hs)
        print(f"  R {R} DELTA {DELTA:.2f}: worst vertical release gap {worst:5.2f} (>= 0.3?) | bearing h at t' 2: min {hs.min():.2f} mean {hs.mean():.2f} -> area 12 wide {12 * hs.mean():.1f} mm2, 13 wide {13 * hs.mean():.1f}")
