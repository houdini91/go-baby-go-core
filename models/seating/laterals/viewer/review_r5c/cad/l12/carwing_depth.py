# Lane 12: carrier x wing pieces with their penetration DEPTH (max over the piece of the distance from a piece vertex to the
# nearer of the two parts' surfaces = how far one part sits inside the other) and mean thickness (2 V / A). Tells a real
# overlap from an STL-tessellation sliver. usage: python l12/carwing_depth.py [stl dir]
import sys, os, numpy as np, manifold3d as mf, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9'))
import sframe
if len(sys.argv) > 1: sframe.STL = sys.argv[1]
from sframe import loadS
def to_mf(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
for lab, car, wing, mir in (('L', 'GBG-SP-AR-L-L-LO-r5c carrier.stl', 'left_wing.stl', False), ('R', 'GBG-SP-AR-R-L-LO-r5c carrier.stl', 'right_wing.stl', True)):
    c = loadS(car, mir); w = loadS(wing, mir); qc = trimesh.proximity.ProximityQuery(c); qw = trimesh.proximity.ProximityQuery(w)
    I = to_mf(c) ^ to_mf(w); print(lab, 'total %.2f mm3' % I.volume())
    for p in sorted(I.decompose(), key=lambda m: -m.volume()):
        if p.volume() < 0.02: continue
        mo = p.to_mesh(); V = mo.vert_properties[:, :3]; t = trimesh.Trimesh(V, mo.tri_verts)
        s, _ = trimesh.sample.sample_surface(t, 3000); _, dc, _ = qc.on_surface(s); _, dw, _ = qw.on_surface(s)
        depth = np.max(np.maximum(dc, dw))
        bb = np.array(p.bounding_box())
        print(f"  {p.volume():6.2f} mm3  depth {depth:.3f}  thick {2 * p.volume() / t.area:.3f}  d' {bb[0]:6.2f}..{bb[3]:6.2f}  t' {bb[1]:6.2f}..{bb[4]:6.2f}  z {bb[2]:6.1f}..{bb[5]:6.1f}")
