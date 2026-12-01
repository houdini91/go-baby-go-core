# shaded orthographic render of S-frame meshes (before / after side by side), convex creases >= ELO deg drawn red.
# usage: render_s.py out.png "<view dir d,t,z>" "<box d0,d1,t0,t1,z0,z1>" title before.stl after.stl [note]
import sys, os, numpy as np, trimesh
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection, LineCollection
out, vd, box, title = sys.argv[1], np.array(eval(sys.argv[2]), float), np.array(eval(sys.argv[3]), float), sys.argv[4]
fs = sys.argv[5:7]; note = sys.argv[7] if len(sys.argv) > 7 else ''
ELO = float(os.environ.get('ELO', 25))
fw = vd / np.linalg.norm(vd); up = np.array([0, 0, 1.0]) if abs(fw[2]) < 0.9 else np.array([0, -1.0, 0])
r = np.cross(fw, up); r /= np.linalg.norm(r); u = np.cross(r, fw)
L = -fw * 0.55 + u * 0.65 + r * 0.35; L /= np.linalg.norm(L)
fig, axs = plt.subplots(1, 2, figsize=(float(os.environ.get('FW', 11)), float(os.environ.get('FH', 8))), dpi=120)
lims = []
for ax, f, lab in zip(axs, fs, ('BEFORE (l54 export)', 'AFTER l56d (approximate mesh, not CAD)')):
    m = trimesh.load(f, force='mesh')
    import manifold3d as MF
    mm_ = MF.Manifold(MF.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
    mm_ = mm_ ^ MF.Manifold.cube(list(box[1::2] - box[0::2])).translate(list(box[0::2]))
    q = mm_.to_mesh(); m = trimesh.Trimesh(np.array(q.vert_properties)[:, :3], np.array(q.tri_verts))
    T = m.triangles; c = T.mean(1); n = m.face_normals
    k = (n @ fw) < 0
    P = np.stack([T[k] @ r, T[k] @ u], -1); dep = c[k] @ fw; o = np.argsort(-dep)
    sh = np.clip(n[k] @ L, 0, 1) * 0.62 + 0.38; col = np.clip(np.array([0.70, 0.73, 0.78])[None] * sh[:, None], 0, 1)
    ax.add_collection(PolyCollection(P[o], facecolors=col[o], edgecolors=col[o], linewidths=0.15))
    th = np.degrees(m.face_adjacency_angles); cv = m.face_adjacency_convex; e = m.face_adjacency_edges; V = m.vertices
    mid = V[e].mean(1); fa = m.face_adjacency; vis = ((n[fa[:, 0]] @ fw) < 0) | ((n[fa[:, 1]] @ fw) < 0)
    s = np.all((mid >= box[0::2]) & (mid <= box[1::2]), axis=1) & cv & vis & (th >= ELO)
    ax.add_collection(LineCollection(np.stack([V[e[s]] @ r, V[e[s]] @ u], -1), colors='#d00000', linewidths=1.0))
    ax.set_title(lab, fontsize=10); ax.set_aspect('equal'); ax.axis('off'); lims.append((P[..., 0].min(), P[..., 0].max(), P[..., 1].min(), P[..., 1].max()))
x0 = min(l[0] for l in lims); x1 = max(l[1] for l in lims); y0 = min(l[2] for l in lims); y1 = max(l[3] for l in lims)
for ax in axs: ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
fig.suptitle(title + ('\n' + note if note else ''), fontsize=10)
fig.text(0.01, 0.01, "S frame (d' parent +, t' rear +, z up), view %s; red = convex crease >= %g deg on the mesh (export tessellation shows facets too)" % (sys.argv[2], ELO), fontsize=7)
plt.savefig(out, bbox_inches='tight'); print('wrote', out)
