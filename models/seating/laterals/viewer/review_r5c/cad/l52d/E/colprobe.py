# list flagged convex edges of the LEFT LO carrier in a box (S frame), with break, R_est, face normals in S; sum length; reachability (5.5 probe, part + scene)
import sys, os, glob, numpy as np, trimesh
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
D = sys.argv[1]; T0, T1, Z0, Z1 = [float(x) for x in sys.argv[2:6]]; RMIN = float(os.environ.get('RMIN', '1.45'))
def load(f): m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices(); return m
cf = [f for f in glob.glob(os.path.join(D, 'GBG-SP-AR-*carrier.stl')) if load(f).vertices[:, 0].mean() > 0][0]
m = load(cf); print('part', os.path.basename(cf))
fa = m.face_adjacency; e = m.face_adjacency_edges; th = np.degrees(m.face_adjacency_angles); cv = m.face_adjacency_convex
v = m.vertices; a, b = v[e[:, 0]], v[e[:, 1]]; L = np.linalg.norm(b - a, axis=1); mid = (a + b) / 2; S = sframe.toS(mid)
def hgt(fi):
    tri = m.faces[fi]; p3 = v[tri]; third = (tri != e[:, :1]) & (tri != e[:, 1:]); o = p3[np.arange(len(fi)), third.argmax(1)]
    u = (b - a) / np.maximum(L, 1e-12)[:, None]; w = o - a; return np.linalg.norm(w - (w * u).sum(1)[:, None] * u, axis=1)
R = np.minimum(hgt(fa[:, 0]), hgt(fa[:, 1])) / np.maximum(np.radians(th), 1e-9)
box = (S[:, 1] >= T0) & (S[:, 1] <= T1) & (S[:, 2] >= Z0) & (S[:, 2] <= Z1)
fl = cv & (th >= 3) & ((th >= 20) | (R < RMIN)) & (L > 0.05) & box
i = np.where(fl)[0]
# S-frame normals: map via finite difference
def nS(n, p): q = sframe.toS(p + n) - sframe.toS(p); return q / np.linalg.norm(q, axis=1)[:, None]
n0 = nS(m.face_normals[fa[i, 0]], mid[i]); n1 = nS(m.face_normals[fa[i, 1]], mid[i])
scene = trimesh.util.concatenate([load(f) for f in glob.glob(os.path.join(D, '*.stl'))]); pq = trimesh.proximity.ProximityQuery(scene)
nb = m.face_normals[fa[i, 0]] + m.face_normals[fa[i, 1]]; nb /= np.maximum(np.linalg.norm(nb, axis=1), 1e-9)[:, None]
pc = mid[i] + nb * 2.77; rch = pq.on_surface(pc)[1] >= 2.70 if len(i) else np.zeros(0, bool)
print(f'flagged {len(i)} edges, {L[i].sum():.1f} mm; sharp(>=20) {L[i][th[i] >= 20].sum():.1f} mm; reachable {L[i][rch].sum():.1f} mm')
print(f"d' {S[i,0].min():.1f}..{S[i,0].max():.1f}  t' {S[i,1].min():.1f}..{S[i,1].max():.1f}  z {S[i,2].min():.1f}..{S[i,2].max():.1f}  max break {th[i].max() if len(i) else 0:.1f}") if len(i) else None
if '--list' in sys.argv:
    o = np.argsort(S[i, 2])
    for k in o[::max(1, len(o) // 40)]:
        j = i[k]; print(f"  d' {S[j,0]:7.2f} t' {S[j,1]:7.2f} z {S[j,2]:6.1f}  L {L[j]:4.2f} th {th[j]:5.1f} R {R[j]:5.2f} n0 {np.round(n0[k],2)} n1 {np.round(n1[k],2)} reach {rch[k]}")
