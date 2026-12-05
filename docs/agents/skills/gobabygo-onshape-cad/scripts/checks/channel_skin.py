# lane 28: skin between the bolt channel floor (d' 3.7) and the plug's inner (child-side) face, which tapers out with the socket
#   guide wedges (inner face d' 2.5 + XCLR + 0.11 (t' + 1)): rays -d' from d' 10 inside the channel. usage: <py> l28/channel_skin.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import sframe
from trimesh.ray.ray_triangle import RayMeshIntersector
m = trimesh.load(os.path.join(sys.argv[1], 'GBG-SP-AR-L-L-LO-r5c carrier.stl'), force='mesh'); m.apply_scale(1000.0)
c = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
if os.environ.get('CH_CTL') == '1':
    import manifold3d as m3
    mc = m3.Manifold(m3.Mesh(np.asarray(c.vertices, np.float32), np.asarray(c.faces, np.uint32))) - m3.Manifold.cylinder(20.0, 1.0, 1.0, 24).rotate([0, -90, 0]).translate([12.0, 3.0, 244.0])
    o = mc.to_mesh(); v0 = c.volume; c = trimesh.Trimesh(o.vert_properties[:, :3], o.tri_verts, process=False); print(f"CH_CTL: 2 mm hole drilled along d' at t' 3, z 244 (volume {v0:.1f} -> {c.volume:.1f} mm3)")
R = RayMeshIntersector(c)
print("t' | min skin (channel floor -> plug inner face) over z 231..257 | floor d' | inner face d'")
for t in np.arange(-5.0, 9.01, 1.0):
    zs = np.arange(231.0, 257.1, 1.0); O = np.c_[np.full(len(zs), 10.0), np.full(len(zs), t), zs]
    loc, ri, _ = R.intersects_location(O, np.tile([-1.0, 0, 0], (len(O), 1)), multiple_hits=True)
    # 2026-11-30 (l52d E): a ray that STARTS inside solid (no channel at this t' / z) is not a hole: parity of the +d' hits from the
    # origin (odd = inside) -> skipped and counted, never 'THROUGH'. Control: CH_CTL=1 drills a 2 mm hole through the floor at t' 3.
    lu, ru, _ = R.intersects_location(O, np.tile([1.0, 0, 0], (len(O), 1)), multiple_hits=True)
    inside = np.array([np.sum(ru == k) % 2 == 1 for k in range(len(O))])
    sk = []
    for k in range(len(O)):
        if inside[k]: continue
        hit = loc[ri == k]; d = np.sort(hit[:, 0])[::-1] if len(hit) else []
        if len(d) == 0: sk.append((0.0, np.nan, np.nan)); continue   # starts in the channel and hits nothing: open straight through
        if len(d) >= 2: sk.append((d[0] - d[1], d[0], d[1]))
        elif len(d) == 1: sk.append((0.0, d[0], np.nan))
    nin = f"  [{inside.sum()} of {len(O)} rays start in solid: skipped]" if inside.any() else ''
    if sk: s = min(sk); print(f"{t:5.1f} | {s[0]:.2f} | {s[1]:.2f} | {s[2]:.2f}  ({'THROUGH' if s[0] == 0 else ''}){nin}")
    else: print(f"{t:5.1f} | no channel (every ray starts in solid or misses){nin}")
