# lane 13: the 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c (carrier-set exports): |x| max (<= 165), watertight, volume, and the
# overlap with the own-side wing (manifold3d). usage: <l10venv>/bin/python l13/carrierset_check.py <stl dir> [<stl dir> ...]
import sys, os, glob, numpy as np, trimesh, manifold3d as mf
def M(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
for D in sys.argv[1:]:
    wings = {}
    for s, n in (('L', 'left_wing.stl'), ('R', 'right_wing.stl')):
        w = trimesh.load(os.path.join(D, n), force='mesh'); w.apply_scale(1000.0); wings[s] = M(w)
    for p in sorted(glob.glob(os.path.join(D, 'GBG-SP-AR-*-r5c carrier*.stl'))):
        n = os.path.basename(p)
        m = trimesh.load(p, force='mesh'); m.apply_scale(1000.0); s = n.split('-')[3]
        ov = (M(m) ^ wings[s]).volume()
        print(f"{n:40s} |x| max {np.abs(m.vertices[:, 0]).max():7.2f}  watertight {m.is_watertight}  vol {m.volume:8.0f} mm3  x own wing {ov:.3f} mm3")
