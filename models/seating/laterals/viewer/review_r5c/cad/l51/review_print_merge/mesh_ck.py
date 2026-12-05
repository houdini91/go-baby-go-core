# open edges of the printed parts (L carrier and the buttons read not watertight) + the channel skin at t' 9 with the R carrier
# (watertight, mirrored) as the control.  usage: <py> mesh_ck.py <stl dir>
import sys, os, numpy as np, trimesh
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
from trimesh.ray.ray_triangle import RayMeshIntersector
D = sys.argv[1]
for f in ['GBG-SP-AR-L-L-LO-r5c carrier.stl', 'GBG-SP-AR-R-L-LO-r5c carrier.stl', 'GBG-SP-BT-r5c button.stl', 'GBG-SP-BT-r5c button (1).stl']:
    m = trimesh.load(os.path.join(D, f), force='mesh'); m.apply_scale(1000.0)
    e = trimesh.grouping.group_rows(m.edges_sorted, require_count=1); E = m.edges_sorted[e]
    P = m.vertices[E].mean(1); mir = m.bounds[0, 0] < 0
    if mir: P = P * [-1, 1, 1]
    S = sframe.toS(P) if len(P) else P
    L = np.linalg.norm(m.vertices[E[:, 0]] - m.vertices[E[:, 1]], axis=1).sum() if len(E) else 0
    print(f"{f[:40]:40s} watertight {m.is_watertight} open edges {len(E)} total length {L:.2f} mm" + (f" S d {S[:,0].min():.1f}..{S[:,0].max():.1f} t {S[:,1].min():.1f}..{S[:,1].max():.1f} z {S[:,2].min():.1f}..{S[:,2].max():.1f}" if len(E) else ''))
for f, mir in [('GBG-SP-AR-L-L-LO-r5c carrier.stl', False), ('GBG-SP-AR-R-L-LO-r5c carrier.stl', True)]:
    m = trimesh.load(os.path.join(D, f), force='mesh'); m.apply_scale(1000.0)
    V = m.vertices * ([-1, 1, 1] if mir else 1); F = m.faces[:, ::-1] if mir else m.faces
    c = trimesh.Trimesh(sframe.toS(V), F, process=False); R = RayMeshIntersector(c)
    Sv = c.vertices; plug = Sv[(Sv[:, 0] < 12) & (Sv[:, 2] > 228) & (Sv[:, 2] < 260)]
    print(f, "plug-ish verts t' max", plug[:, 1].max().round(2))
    for t in (8.0, 8.5, 9.0, 9.5, 10.0):
        zs = np.arange(231.0, 257.1, 1.0); O = np.c_[np.full(len(zs), 10.0), np.full(len(zs), t), zs]
        loc, ri, _ = R.intersects_location(O, np.tile([-1.0, 0, 0], (len(O), 1)), multiple_hits=True)
        nh = [np.sort(loc[ri == k][:, 0])[::-1].round(2).tolist() for k in range(len(O))]
        print(f"   t' {t}: hits per ray (z 231,244,257): {nh[0]} | {nh[13]} | {nh[26]}")
