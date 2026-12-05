import sys, os, numpy as np, trimesh
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
E = sys.argv[1]
m = trimesh.load(os.path.join(E, 'GBG-SP-AR-L-L-LO-r5c carrier.stl'), force='mesh'); m.apply_scale(1000.)
if m.vertices[:,0].mean() < 0: m = trimesh.load(os.path.join(E, 'GBG-SP-AR-R-L-LO-r5c carrier.stl'), force='mesh'); m.apply_scale(1000.)
w = trimesh.load(os.path.join(E, 'left_wing.stl'), force='mesh'); w.apply_scale(1000.)
for d, t, z in ((-4.7, -35.2, 306.8), (-2.1, -37.0, 284.5), (-3.6, -35.6, 297.3), (-2.9, -35.9, 291.9), (22.7, -16.0, 284.1), (22.5, -16.3, 231.6)):
    p = sframe.QS(d, t, z); c, dist, fi = trimesh.proximity.closest_point(m, p[None])
    # local thickness: ray from just inside along -normal
    n = m.face_normals[fi[0]]; o = c[0] - n * 0.01
    loc, ri, tri = m.ray.intersects_location([o], [-n]); th = np.min(np.linalg.norm(loc - o, axis=1)) if len(loc) else -1
    wd = trimesh.proximity.signed_distance(w, c)[0]
    nS = sframe.toS(c[0] + n)[0] - sframe.toS(c[0])[0]
    print(f"S {d} {t} {z}: surf dist {dist[0]:.2f}, normal(S) {np.round(nS,2)}, wall thickness along -n {th:.2f}, wing signed dist {wd:.2f}")
