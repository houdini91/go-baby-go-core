# l62d: what does the wl_checks D5 roof/parent min (5.11 at d' 19.2 t' -5.5 z 294.6) hit? Re-trace that ray on the export mesh and
# section the wing at t' -5.5 (S frame) to measure the wall in-plane (2D distance from the socket outline to the outer outline).
import sys, numpy as np, trimesh
import os
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
from sframe import toS, QS
W = trimesh.load(sys.argv[1], force='mesh')
if W.extents.max() < 2: W.apply_scale(1000.0)
print('wing faces', len(W.faces), 'watertight', W.is_watertight)
c = W.triangles_center; S = toS(c); n = W.face_normals; dS = toS(c + n) - S
P0 = np.array([19.2, -5.5, 294.6])
k = np.argsort(np.linalg.norm(S - P0, axis=1))[:6]
R = trimesh.ray.ray_triangle.RayMeshIntersector(W)
for i in k:
    o = c[i] - n[i] * 0.01
    loc, ri, ti = R.intersects_location([o], [-n[i]], multiple_hits=True)
    d = sorted([(np.linalg.norm(L - o), toS(L)[0], tt) for L, tt in zip(loc, ti)], key=lambda a: a[0])
    tri = W.triangles[i]; edge = max(np.linalg.norm(tri[0]-tri[1]), np.linalg.norm(tri[1]-tri[2]), np.linalg.norm(tri[0]-tri[2]))
    print(f"face {i} S {np.round(S[i],2)} nS {np.round(dS[i],2)} tri edge {edge:.1f}:", [(round(a,2), np.round(b,2).tolist(), np.round(dS[t],2).tolist()) for a, b, t in d[:3]])
# the triangle the 5.11 ray hits: its vertices (S) and edge lengths
i = k[0]; o = c[i] - n[i] * 0.01
loc, ri, ti = R.intersects_location([o], [-n[i]], multiple_hits=True)
j = ti[np.argmin([np.linalg.norm(L - o) for L in loc])]
V = toS(W.triangles[j]); print('hit triangle', j, 'vertices S:\n', np.round(V, 2))
print('edges', [round(float(np.linalg.norm(V[a]-V[b])),1) for a, b in [(0,1),(1,2),(0,2)]])
# vertices of the export near the outer parent face at t' -7..-4, z 288..306 (d' > 21)
Sv = toS(W.vertices); sel = (Sv[:,1] > -8) & (Sv[:,1] < -3) & (Sv[:,2] > 285) & (Sv[:,2] < 312) & (Sv[:,0] > 21)
print('outer vertices near (t -8..-3, z 285..312):'); print(np.round(Sv[sel][np.argsort(Sv[sel][:,2])], 2))
