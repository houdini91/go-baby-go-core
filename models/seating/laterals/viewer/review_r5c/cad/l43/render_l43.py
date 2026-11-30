# lane 43: owner-eye comparison for the owner decision (local, APPROXIMATE meshes from the fs37d export 9a607e8a).
# A = today's FS1 (fs37d, collar on the |x| 164.5 face: proud of the wing). B = option (c): flush skin x<=161.4 + R8 crease, facet raised
# DELTA near the rear corner (taper from t' -24 to the rear plane). C = closest flush result (lane 41 iii / l43 a''): flush skin, facet d' 19.5,
# with the edges that stay < R1.5 in the MCP stub marked. usage: python render_l43.py <stl dir> <out.png> [delta]
import sys, os, numpy as np, trimesh, manifold3d as m3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../l38'); import skin as K
import os; sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe as S
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
d, out = sys.argv[1], sys.argv[2]; DELTA = float(sys.argv[3]) if len(sys.argv) > 3 else 1.6
p0 = np.array([150.0, 80.0, 244.0]); gt = np.array([(S.toS(p0 + e)[0, 1] - S.toS(p0)[0, 1]) for e in np.eye(3)]); nt = gt / np.linalg.norm(gt)
ct = lambda T: (T - S.toS(p0)[0, 1]) / np.linalg.norm(gt) + nt @ p0
tle = lambda T: K.halfspace(nt, ct(T)); tge = lambda T: K.halfspace(-nt, -ct(T))
def cutter(delta):
    if delta <= 0: return K.Kr(161.4, 19.5, 8.0) + tge(-14.6)
    acc = K.Kr(161.4, 19.5, 8.0) ^ tle(-24.0)
    ts = np.arange(-24.0, -14.6 + 1e-6, 0.25)
    for a, b in zip(ts[:-1], ts[1:]):
        pd = 19.5 + delta * min(1.0, max(0.0, ((a + b) / 2 + 24.0) / 4.5))
        acc = acc + (K.Kr(161.4, pd, 8.0) ^ tge(a) ^ tle(b))
    return acc + tge(-14.6)
parts = {s: S.left(d, s)[1] for s in ['GBG-SP-AR-L-L-LO-r5c carrier', 'GBG-SP-BT-r5c button', 'GBG-SP-TF-r5c tell flag (orange)']}
wing = trimesh.load(os.path.join(d, 'left_wing.stl')); wing.apply_scale(1000.0)
def cut(delta):
    kk = cutter(delta); return [K.m2tm(K.tm2m(t) ^ kk) for t in parts.values()]
scen = [("A  today's FS1 (fs37d): collar on the |x| 164.5 face,\nproud of the wing at the joint", list(parts.values()), []),
        (f"B  option (c): flush skin + facet raised {DELTA} mm\nnear the rear corner only (APPROXIMATE, not built)", cut(DELTA), []),
        ("C  closest flush (lane 41 iii, 4 edges): flush skin,\nfacet = plug face; red = edges left < R1.5 (MCP stub)", cut(0.0),
         [(16.5, -24.3, 301), (18.8, -21.4, 207), (19.3, -19.6, 209.7), (19.0, -20.3, 299.4)])]
tgt = S.QS(12.0, -20.0, 255.0)[0] if np.ndim(S.QS(12.0, -20.0, 255.0)) > 1 else S.QS(12.0, -20.0, 255.0)
eye = tgt + np.array([170.0, -70.0, 45.0]); f = tgt - eye; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r); u = np.cross(r, f)
L = -f * .6 + u * .6 + r * .3; L /= np.linalg.norm(L)
def proj(P): rel = P - eye; z = rel @ f; return np.stack([(rel @ r) / z, (rel @ u) / z], -1), z
fig, AX = plt.subplots(2, 3, figsize=(18, 15), dpi=110)
views = [(tgt, eye, 70.0, '')]
zt = S.QS(18.0, -20.5, 296.0); zt = zt[0] if np.ndim(zt) > 1 else zt
views.append((zt, zt + np.array([90.0, -40.0, 40.0]), 22.0, ' | ZOOM rear-parent top corner'))
for row, (tgt, eye, RAD, tag) in enumerate(views):
  f = tgt - eye; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r); u = np.cross(r, f)
  L = -f * .6 + u * .6 + r * .3; L /= np.linalg.norm(L)
  def proj(P): rel = P - eye; z = rel @ f; return np.stack([(rel @ r) / z, (rel @ u) / z], -1), z
  for ax, (title, meshes, marks) in zip(AX[row], scen):
      polys, cols, dep = [], [], []
      for m, col in [(wing, '#9db8cc')] + [(m, '#a9a9a9') for m in meshes]:
          c = m.triangles_center; k = np.linalg.norm(c - tgt, axis=1) < RAD
          tri = m.triangles[k]; n = m.face_normals[k]; P, z = proj(tri.reshape(-1, 3)); P = P.reshape(-1, 3, 2); z = z.reshape(-1, 3)
          fr = (n @ f) < 0; sh = np.clip(n @ L, 0, 1) * .65 + .35; cc = np.array(matplotlib.colors.to_rgb(col))
          polys += list(P[fr]); cols += list(np.clip(cc[None] * sh[fr, None], 0, 1)); dep += list(z[fr].mean(1))
      o = np.argsort(dep)[::-1]
      ax.add_collection(PolyCollection([polys[i] for i in o], facecolors=[cols[i] for i in o], edgecolors=[cols[i] for i in o], linewidths=.2))
      for s in marks:
          q = S.QS(*s); q = q[0] if np.ndim(q) > 1 else q; P, _ = proj(q[None]); ax.scatter(P[:, 0], P[:, 1], s=110, facecolors='none', edgecolors='#e03131', linewidths=2, zorder=5)
      hw = 0.8 * RAD / np.linalg.norm(tgt - eye); ax.set_xlim(-hw, hw); ax.set_ylim(-hw, hw)
      ax.set_aspect('equal'); ax.axis('off'); ax.set_title(title + ('\n' + tag.strip(' |') if tag else ''), fontsize=9)
xm = {k: [] for k in range(3)}
for i, (_, meshes, _) in enumerate(scen): print(scen[i][0].split('\n')[0], 'carrier x max %.2f' % meshes[0].bounds[1, 0])
plt.suptitle('Owner eye, parent side, collar-to-wing joint (left kit; local renders of the fs37d export, B and C cut locally = approximate)', fontsize=11)
plt.tight_layout(); plt.savefig(out); print('wrote', out)
