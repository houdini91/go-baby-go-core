# lane 20: carrier volume a neck trim (t' > TF - G, outside the plug's mouth stadium) would remove, split into the collar zone
# (|d'-11| <= 13, z 205.5..304.5) and the arm outside it. usage: <py> l20/armcut.py <carriers dir> [G]
import sys, os, glob, numpy as np, trimesh, manifold3d as m3
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
G = float(sys.argv[2]) if len(sys.argv) > 2 else 5.5; TF = -14.27
def man(mesh): return m3.Manifold(m3.Mesh(mesh.vertices.astype(np.float32), mesh.faces.astype(np.uint32)))
def box(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'GBG-SP-AR-L-*carrier.stl'))):
    m = trimesh.load(f, force='mesh'); m.apply_scale(1000.); s = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=True)
    c = man(s)
    zone = box(-60, 60, TF - G, 20, 100, 400)
    plugst = box(2.0, 20.0, -60, 20, 209.0, 301.0)   # the plug's stadium (box approximation, grown 0.5)
    collar = box(-2.0, 24.0, -60, 20, 205.5, 304.5)
    cut = (c ^ zone) - plugst
    a = cut ^ collar; b = cut - collar
    print(os.path.basename(f), f"G {G}: removed collar zone {a.volume():.0f} mm3, arm (outside the collar zone) {b.volume():.0f} mm3", f"arm piece bbox {np.round(b.bounding_box(),1) if b.volume() > 0.5 else '-'}")
