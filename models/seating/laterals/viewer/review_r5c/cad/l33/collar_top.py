# lane 33: the collar TOP in the S frame (sheared): for each (d', t') the highest z inside the LEFT carrier (z 258..320, 0.25 steps),
# and the wing above it (W). usage: <py> l33/collar_top.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]
c = trimesh.load(os.path.join(D, 'GBG-SP-AR-L-L-LO-r5c carrier.stl'), force='mesh'); c.apply_scale(1000.)
ds = np.arange(-2, 21, 1.0); ts = np.arange(-30, -9, 1.0); zs = np.arange(258, 320, 0.25)
P = np.array([sframe.QS(d, t, z) for t in ts for d in ds for z in zs]); ins = c.contains(P).reshape(len(ts), len(ds), len(zs))
print("d'       " + ' '.join(f"{d:5.0f}" for d in ds))
for i, t in enumerate(ts):
    row = []
    for j, d in enumerate(ds):
        k = np.where(ins[i, j])[0]; row.append(f"{zs[k.max()]:5.1f}" if len(k) else "    -")
    print(f"t' {t:4.0f}  " + ' '.join(row))
