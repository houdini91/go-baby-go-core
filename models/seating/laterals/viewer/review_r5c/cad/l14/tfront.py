# lane 14: front (min t') of a carrier along rays +t' at (d', z) grid. usage: stl
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
m = trimesh.load(sys.argv[1], force='mesh'); m.apply_scale(1000.0); m = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
ds = [-10,-6,-3,0,2,3,4,5,6,8,10]; zs = np.arange(220, 262, 3)
print("z\\d' " + " ".join(f"{d:6}" for d in ds))
for z in zs:
    o = np.array([[d, -80, z] for d in ds], float); loc, ri, _ = m.ray.intersects_location(o, np.tile([0,1,0.0],(len(ds),1)))
    row = []
    for i in range(len(ds)):
        t = loc[ri==i][:,1]; row.append(f"{t.min():6.1f}" if len(t) else "     -")
    print(f"{z:4.0f} " + " ".join(row))
