# lane 33: the collar TOP in the S frame (sheared): for each (d', t') the first carrier hit of a ray down the S z axis from z 330, and
# whether the wing lies above that point (W). usage: <py> l33/collar_top.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]
def L(n):
    m = trimesh.load(os.path.join(D, n), force='mesh'); m.apply_scale(1000.); return m
c = L('GBG-SP-AR-L-L-LO-r5c carrier.stl'); w = L('left_wing.stl')
ds = np.arange(-2, 21, 1.0); ts = np.arange(-30, -9, 1.0)
dz = sframe.QS(0, 0, 1.0) - sframe.QS(0, 0, 0.0); dz /= np.linalg.norm(dz)
O = np.array([sframe.QS(d, t, 330.0) for t in ts for d in ds])
loc, ri, _ = c.ray.intersects_location(O, np.tile(-dz, (len(O), 1)), multiple_hits=False)
Z = np.full(len(O), np.nan); Z[ri] = loc[:, 2]
P = O.copy(); P[:, :] = [sframe.QS(*(sframe.toS(o)[0][:2]), z) if not np.isnan(z) else o for o, z in zip(O, Z)]
lw, rw, _ = w.ray.intersects_location(P - dz * 0.0 + dz * 0.5, np.tile(dz, (len(P), 1)), multiple_hits=False)
Wf = np.zeros(len(O), bool); Wf[rw] = True
Z = Z.reshape(len(ts), len(ds)); Wf = Wf.reshape(len(ts), len(ds))
print("d'       " + ' '.join(f"{d:6.0f}" for d in ds))
for i, t in enumerate(ts):
    print(f"t' {t:4.0f}  " + ' '.join((f"{Z[i,j]:5.1f}" if not np.isnan(Z[i, j]) else "    -") + ('W' if Wf[i, j] else ' ') for j in range(len(ds))))
