# l61: are the Wing PS's 9 unrounded CONCAVE bulge-crossing edges (l60 gbgSkipped: t' -13.9, d' 7.5-17, z 216-270) still on the wing
# after the socket cut? (1) mesh edges with break >= 10 deg in that box, convex / concave; (2) material at the edge sites (contains).
# Control: the same box moved to the bulge above the socket (z +60) must find the outer skin material (contains > 0).
import sys, numpy as np, trimesh
import os; sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
m = trimesh.load(sys.argv[1]); m.apply_scale(1000.0); m.merge_vertices()
def box(dz):
    e = m.face_adjacency_edges; th = np.degrees(m.face_adjacency_angles); cv = m.face_adjacency_convex
    mid = (m.vertices[e[:, 0]] + m.vertices[e[:, 1]]) / 2; S = sframe.toS(mid)
    b = (S[:, 1] > -15.5) & (S[:, 1] < -12.3) & (S[:, 0] > 7.0) & (S[:, 0] < 17.5) & (S[:, 2] > 214 + dz) & (S[:, 2] < 272 + dz) & (th >= 10)
    pts = np.array([sframe.QS(d, t, z + dz) for d in (7.5, 10, 12.5, 15, 17) for t in (-14.2, -13.9, -13.6) for z in (216, 230, 245, 260, 270)])
    return int((b & ~cv).sum()), int((b & cv).sum()), int(m.contains(pts).sum()), len(pts)
for lbl, dz in (('crossing box', 0), ('CTL box z+60', 60)):
    cc, cx, inn, n = box(dz); print(f"{lbl}: concave edges >=10 deg {cc}, convex {cx}; material at {inn}/{n} sample sites")
