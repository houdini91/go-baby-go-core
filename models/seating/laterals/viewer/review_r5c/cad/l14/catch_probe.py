# lane 14 B3: the catch's front face (t' ~2, moves -t' under the rotate-back) vs the notch's front wall in the wing (S frame,
# left side, seated pose): gap along t' per z and d'; bearing height = the z band where the gap is within the first contact
# gap + 0.1 / + 0.3 (local crush). usage: <venv>/python l14/catch_probe.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def L(n):
    m = trimesh.load(os.path.join(sys.argv[1], n), force='mesh'); m.apply_scale(1000.); return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
ct = L('GBG-SP-CT-r5c catch.stl'); w = L('left_wing.stl')
def first(m, o, dv):
    loc, ri, _ = m.ray.intersects_location(o, dv); r = np.full(len(o), np.nan)
    for i in range(len(o)):
        if (ri == i).any(): r[i] = np.dot(loc[ri == i] - o[i], dv[i]).min()
    return r
zs = np.arange(206.5, 211.01, 0.1)
for d in (6.0, 8.5, 11.0, 13.5, 16.0):
    o = np.array([[d, 5.0, z] for z in zs]); wall = 5.0 - first(w, o, np.tile([0, -1, 0.], (len(zs), 1)))
    o2 = np.array([[d, -5.0, z] for z in zs]); cf = -5.0 + first(ct, o2, np.tile([0, 1, 0.], (len(zs), 1)))
    gap = cf - wall; g0 = np.nanmin(gap)
    h1 = (gap <= g0 + 0.1).sum() * 0.1; h3 = (gap <= g0 + 0.3).sum() * 0.1
    zc = zs[np.nanargmin(gap)]
    print(f"d' {d:5.1f}: first contact gap {g0:.2f} at z {zc:.1f}; bearing height within +0.1: {h1:.1f}, within +0.3: {h3:.1f}")
    if d == 11.0:
        for z, a, b in zip(zs[::5], wall[::5], cf[::5]): print(f"     z {z:6.1f} wall t' {a:6.2f} catch face t' {b:6.2f} gap {b - a:5.2f}")
print("catch: d' 5.5..16.5 (11.0 wide), drop 3.0 below the plug floor z 210 (FS CATCH)")
