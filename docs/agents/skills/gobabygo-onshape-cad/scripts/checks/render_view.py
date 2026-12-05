# lane 37: quick local shaded render of STL parts (matplotlib, no GPU) for owner-eye before/after shots and silhouette overlays.
# usage: <venv>/bin/python render_view.py out.png "<eye x,y,z>" "<target x,y,z>" "<box x0,y0,z0,x1,y1,z1>" <dir>:<name substr>[:colour] ...
#   world mm (STL metres are scaled); triangles whose centre lies outside the box are dropped. Painter's algorithm by depth.
#   SIL=1: draw only the projected outline of each part set (silhouette overlay; parts of the same colour are merged).
import sys, os, glob, numpy as np, trimesh
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
out, eye, tgt, box = sys.argv[1], np.array(eval(sys.argv[2]), float), np.array(eval(sys.argv[3]), float), np.array(eval(sys.argv[4]), float)
f = tgt - eye; f /= np.linalg.norm(f); up = np.array([0, 0, 1.0]); r = np.cross(f, up); r /= np.linalg.norm(r); u = np.cross(r, f)
L = -f * 0.6 + u * 0.6 + r * 0.3; L /= np.linalg.norm(L)
polys, cols, depth = [], [], []
fig, ax = plt.subplots(figsize=(9, 9), dpi=110)
for spec in sys.argv[5:]:
    parts = spec.split(':'); d, sub = parts[0], parts[1]; col = np.array(matplotlib.colors.to_rgb(parts[2] if len(parts) > 2 else '#9db8cc'))
    for p in sorted(glob.glob(os.path.join(d, '*.stl'))):
        if sub not in os.path.basename(p): continue
        m = trimesh.load(p); m.apply_scale(1000.0)
        c = m.triangles_center; k = np.all((c >= box[:3]) & (c <= box[3:]), axis=1)
        if not k.any(): continue
        tri = m.triangles[k]; n = m.face_normals[k]
        rel = tri - eye; x = rel @ r; y = rel @ u; z = rel @ f
        P = np.stack([x / z, y / z], -1)
        sh = np.clip(n @ L, 0, 1) * 0.65 + 0.35
        front = (n @ f) < 0
        polys += list(P[front]); cols += list(np.clip(col[None] * sh[front, None], 0, 1)); depth += list(z[front].mean(1))
o = np.argsort(depth)[::-1]
ax.add_collection(PolyCollection([polys[i] for i in o], facecolors=[cols[i] for i in o], edgecolors=[cols[i] for i in o], linewidths=0.25))
allp = np.concatenate(polys); ax.set_xlim(allp[:, 0].min(), allp[:, 0].max()); ax.set_ylim(allp[:, 1].min(), allp[:, 1].max())
ax.set_aspect('equal'); ax.axis('off'); ax.set_title(os.path.basename(out), fontsize=9)
plt.savefig(out, bbox_inches='tight'); print('wrote', out, len(polys), 'tris')
