# lane 14: map of the socket wall d' (first wing hit from the socket centre d' 11 along +-d') over t' x z around the side teeth.
# usage: <venv>/python l14/tooth_map.py <stl dir> [mesh name]
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
m = trimesh.load(os.path.join(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'left_wing.stl'), force='mesh'); m.apply_scale(1000.0)
w = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
zz = np.arange(272, 294.1, 1.0); tt = np.arange(-1, 12.1, 1.0)
for sg in (-1, 1):
    print(f"wall d' along {'+' if sg > 0 else '-'}d' (rows z, cols t')"); print("   z " + "".join(f"{t:6.0f}" for t in tt))
    for z in zz:
        G = np.array([[11, t, z] for t in tt], float); loc, ri, _ = w.ray.intersects_location(G, np.tile([sg, 0, 0.], (len(G), 1)))
        r = []
        for i in range(len(G)):
            d = np.dot(loc[ri == i] - G[i], [sg, 0, 0]) if (ri == i).any() else []
            r.append(f"{11 + sg * min(d):6.2f}" if len(d) else "     -")
        print(f"{z:4.0f} " + "".join(r))
