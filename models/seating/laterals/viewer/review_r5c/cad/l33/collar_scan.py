# lane 33: where is carrier material above the button (z > 257.5) up to the collar top? S frame scan on an export.
# usage: <py> l33/collar_scan.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D = sys.argv[1]
def L(n):
    m = trimesh.load(os.path.join(D, n), force='mesh'); m.apply_scale(1000.); return m
c = L('GBG-SP-AR-L-L-LO-r5c carrier.stl'); w = L('left_wing.stl')
up = np.array([0, 0, 1.0])
for t in np.arange(-30, -8, 2.0):
    row = []
    for d in np.arange(0, 26, 2.0):
        o = sframe.QS(d, t, 258.0)
        loc, ri, _ = c.ray.intersects_location([o], [up], multiple_hits=True)
        zc = sorted(loc[:, 2]) if len(loc) else []
        lw, _, _ = w.ray.intersects_location([o], [up], multiple_hits=False)
        inside = c.contains([o])[0]
        row.append(f"{d:4.0f}:{'I' if inside else 'o'}{(max(zc) if zc else 0):5.0f}/{len(zc)}{'W' if len(lw) else ''}")
    print(f"t' {t:5.0f} " + ' '.join(row))
