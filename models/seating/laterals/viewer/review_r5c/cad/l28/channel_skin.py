# lane 28: skin between the bolt channel floor (d' 3.7) and the plug's inner (child-side) face, which tapers out with the socket
#   guide wedges (inner face d' 2.5 + XCLR + 0.11 (t' + 1)): rays -d' from d' 10 inside the channel. usage: <py> l28/channel_skin.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
from trimesh.ray.ray_triangle import RayMeshIntersector
m = trimesh.load(os.path.join(sys.argv[1], 'GBG-SP-AR-L-L-LO-r5c carrier.stl'), force='mesh'); m.apply_scale(1000.0)
c = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False); R = RayMeshIntersector(c)
print("t' | min skin (channel floor -> plug inner face) over z 231..257 | floor d' | inner face d'")
for t in np.arange(-5.0, 9.01, 1.0):
    zs = np.arange(231.0, 257.1, 1.0); O = np.c_[np.full(len(zs), 10.0), np.full(len(zs), t), zs]
    loc, ri, _ = R.intersects_location(O, np.tile([-1.0, 0, 0], (len(O), 1)), multiple_hits=True)
    sk = []
    for k in range(len(O)):
        hit = loc[ri == k]; d = np.sort(hit[:, 0])[::-1] if len(hit) else []
        if len(d) == 0: continue
        if len(d) >= 2: sk.append((d[0] - d[1], d[0], d[1]))
        elif len(d) == 1: sk.append((0.0, d[0], np.nan))
    if sk: s = min(sk); print(f"{t:5.1f} | {s[0]:.2f} | {s[1]:.2f} | {s[2]:.2f}  ({'THROUGH' if s[0] == 0 else ''})")
