# carrier x wing overlap pieces (left side), S frame
import numpy as np, manifold3d as mf, sys
from sframe import *
def to_mf(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
a = loadS(sys.argv[1] if len(sys.argv) > 1 else 'GBG-SP-AR-L-L-LO-r5c carrier.stl'); b = loadS('left_wing.stl')
I = to_mf(a) ^ to_mf(b); print('total', round(I.volume(), 2))
for p in sorted(I.decompose(), key=lambda m: -m.volume()):
    if p.volume() < 0.05: continue
    bb = np.array(p.bounding_box()); print(f"{p.volume():8.2f}  d' {bb[0]:6.2f}..{bb[3]:6.2f}  t' {bb[1]:6.2f}..{bb[4]:6.2f}  z {bb[2]:6.1f}..{bb[5]:6.1f}")
