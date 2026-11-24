# lane 16: the socket floor's radius from the pitch axis PIV (t' -15.27, z 304) per d' and t' (S frame, left wing), and the carrier
# plug bottom's radius (seated) per d' -- to see whether the floor in front of the catch notch is an arc about PIV.
# usage: <venv>/python l16/floor_rho.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def L(n):
    m = trimesh.load(os.path.join(sys.argv[1], n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
w = L('left_wing.stl'); c = L('GBG-SP-AR-L-L-LO-r5c carrier.stl')
PIV = np.array([-15.27, 304.0])
ds = np.arange(3.5, 18.6, 1.0); ts = np.array([-12, -9, -6, -3, -1, 0, 0.5, 1.0, 1.5])
def floor(m, d, t, z0=195.0):
    loc, ri, _ = m.ray.intersects_location([[d, t, z0]], [[0, 0, 1.]])
    return np.sort(loc[:, 2])[0] if len(loc) else np.nan
print("WING floor z / radius from PIV (rows d', cols t' " + " ".join(f"{t:6.1f}" for t in ts) + ")")
for d in ds:
    zz = [floor(w, d, t) for t in ts]; rr = [np.hypot(t - PIV[0], PIV[1] - z) for t, z in zip(ts, zz)]
    print(f"{d:5.1f} z " + " ".join(f"{z:7.2f}" for z in zz) + " | rho " + " ".join(f"{r:7.2f}" for r in rr))
print("CARRIER plug bottom (seated): z at t' and radius; max radius over t' 1.8..10")
for d in ds:
    zz = [floor(c, d, t, 195.0) for t in np.arange(1.8, 10.01, 0.2)]
    rr = [np.hypot(t - PIV[0], PIV[1] - z) for t, z in zip(np.arange(1.8, 10.01, 0.2), zz)]
    rr = np.array(rr); k = np.nanargmax(rr) if np.isfinite(rr).any() else 0
    zf = [floor(c, d, t, 195.0) for t in (-5.0, 0.0, 1.5)]
    print(f"{d:5.1f} plug z at t' -5/0/1.5 " + " ".join(f"{z:7.2f}" for z in zf) + f" | max rho behind 1.8: {np.nanmax(rr):7.2f} at t' {1.8 + 0.2 * k:5.1f}")
