# lane 15: how high can the wing's floor rise in front of the catch notch? For each (d', t') near the notch: the wing floor now
# (ray up from z 200), and the lowest point of the CARRIER over the FS insertion poses (l13/bands13.py POSES: push, push+rotate,
# pure rotation) = the swept envelope; also the catch's bottom lifted 3.36 (release) along the rotate-back (same poses reversed).
# usage: <venv>/python l15/floor_env.py <stl dir>
import sys, os, math, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def L(n):
    m = trimesh.load(os.path.join(sys.argv[1], n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
w = L('left_wing.stl'); c = L('GBG-SP-AR-L-L-LO-r5c carrier.stl'); ct = L('GBG-SP-CT-r5c catch.stl')
PIV = (-15.27, 304.0)
def T(phi, sh):
    c_, s_ = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    return np.array([[1, 0, 0, 0], [0, c_, -s_, PIV[0] - PIV[0] * c_ + PIV[1] * s_ - sh * c_], [0, s_, c_, PIV[1] - PIV[0] * s_ - PIV[1] * c_ - sh * s_], [0, 0, 0, 1]], float)
POSES = [(-15.0, sh) for sh in np.arange(60.0, 12.0, -1.0)] + [(-15.0 + 6.0 * k / 24, 12.0 * (1 - k / 24)) for k in range(25)] + [(-9.0 * (1 - k / 18), 0.0) for k in range(1, 19)] + [(0.0, 0.0)]
ds = np.arange(5.5, 16.51, 1.0); ts = np.arange(-4.0, 2.51, 0.5)
# carrier bottom vertices below z 216 only (the floor region)
cv = c.vertices; sel = cv[:, 2] < 216; pts = cv[sel]
# densify: sample the carrier bottom surface
samp, fi = trimesh.sample.sample_surface_even(c, 400000); samp = samp[samp[:, 2] < 216]
env = np.full((len(ds), len(ts)), np.inf)
for phi, sh in POSES:
    p = (T(phi, sh)[:3, :3] @ samp.T).T + T(phi, sh)[:3, 3]
    for i, d in enumerate(ds):
        m = np.abs(p[:, 0] - d) < 0.5
        if not m.any(): continue
        q = p[m]
        for j, t in enumerate(ts):
            k = np.abs(q[:, 1] - t) < 0.25
            if k.any(): env[i, j] = min(env[i, j], q[k, 2].min())
o = np.array([[d, t, 200.0] for d in ds for t in ts]); loc, ri, _ = w.ray.intersects_location(o, np.tile([0, 0, 1.], (len(o), 1)))
fl = np.full(len(o), np.nan)
for i in range(len(o)):
    if (ri == i).any(): fl[i] = loc[ri == i][:, 2].max() if False else np.sort(loc[ri == i][:, 2])[0]
fl = fl.reshape(len(ds), len(ts))
print("rows d', cols t' " + " ".join(f"{t:6.1f}" for t in ts))
print("WING FLOOR now (first wing surface above z 200 = the cavity floor)")
for i, d in enumerate(ds): print(f"{d:5.1f} " + " ".join(f"{v:6.2f}" for v in fl[i]))
print("CARRIER SWEPT ENVELOPE (lowest carrier z over the poses)")
for i, d in enumerate(ds): print(f"{d:5.1f} " + " ".join(f"{v:6.2f}" for v in env[i]))
print("ROOM = envelope - floor")
for i, d in enumerate(ds): print(f"{d:5.1f} " + " ".join(f"{v:6.2f}" for v in env[i] - fl[i]))
# catch bottom lifted 3.36 (release) at the rotate-back poses: the lowest z of the lifted catch over t' at each pose
cs = trimesh.sample.sample_surface_even(ct, 100000)[0]; cs = cs[cs[:, 2] < 211] + [0, 0, 3.36]
print("RELEASE: lifted catch (bottom +3.36) at the rotate-back poses: min z over t' bands (d' 5.5..16.5)")
for phi in (0.0, -0.5, -1.0, -2.0, -3.0, -5.0, -9.0):
    p = (T(phi, 0)[:3, :3] @ cs.T).T + T(phi, 0)[:3, 3]
    row = [p[np.abs(p[:, 1] - t) < 0.25][:, 2].min() if (np.abs(p[:, 1] - t) < 0.25).any() else np.nan for t in ts]
    print(f"phi {phi:5.1f} " + " ".join(f"{v:6.2f}" for v in row))
