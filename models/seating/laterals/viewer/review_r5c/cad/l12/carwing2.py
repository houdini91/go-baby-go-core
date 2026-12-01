# Lane 12: carrier x wing overlap pieces, LEFT and RIGHT (right mirrored into the left frame), S frame. usage: python l12/carwing2.py [stl dir]
import sys, os, numpy as np, manifold3d as mf
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9'))
import sframe
if len(sys.argv) > 1: sframe.STL = sys.argv[1]
from sframe import loadS
def to_mf(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
for lab, car, wing, mir in (('L', 'GBG-SP-AR-L-L-LO-r5c carrier.stl', 'left_wing.stl', False), ('R', 'GBG-SP-AR-R-L-LO-r5c carrier.stl', 'right_wing.stl', True)):
    A, B = loadS(car, mir), loadS(wing, mir)
    for m in (A, B):
        if m.volume < 0: m.invert()
    I = to_mf(A) ^ to_mf(B); print(lab, 'total %.2f mm3' % I.volume())
    for p in sorted(I.decompose(), key=lambda m: -m.volume()):
        if p.volume() < 0.02: continue
        bb = np.array(p.bounding_box()); print(f"  {p.volume():7.2f}  d' {bb[0]:6.2f}..{bb[3]:6.2f}  t' {bb[1]:6.2f}..{bb[4]:6.2f}  z {bb[2]:6.1f}..{bb[5]:6.1f}")
