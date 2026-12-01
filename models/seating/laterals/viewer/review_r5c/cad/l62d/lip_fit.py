# l62d: precise lip profile at z (S frame, sframe.toS) from the export: boundary of the carrier section in the (d', t') plane.
import sys, numpy as np, trimesh
import os
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
import sframe as S
D = sys.argv[1]
f, m = S.left(D, 'GBG-SP-AR-L-L-LO-r5c carrier'); b = trimesh.Trimesh(S.toS(m.vertices), m.faces, process=False)
for z in [float(a) for a in sys.argv[2].split(',')]:
    sec = b.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    P = sec.vertices
    k = (P[:, 0] > 19.0) & (P[:, 0] < 24.5) & (P[:, 1] > -17.5) & (P[:, 1] < -13.0)
    Q = P[k]; Q = Q[np.argsort(Q[:, 0])]
    print(f'z {z}: {len(Q)} section vertices (d\', t\'):', ' '.join(f'({a:.2f},{c:.2f})' for a, c in Q[:, :2]))
# the 4 target edges: mesh vertices on the slot walls (|z - zw| < 0.02) in the lip zone
for zw in [235.5, 240.4, 247.6, 252.5]:
    V = b.vertices; k = (np.abs(V[:, 2] - zw) < 0.06) & (V[:, 0] > 19.0) & (V[:, 1] > -17.0) & (V[:, 1] < -13.5)
    Q = V[k]; Q = Q[np.argsort(Q[:, 0])]
    print(f'slot wall z~{zw}: ', ' '.join(f'({a:.2f},{c:.2f},{e:.2f})' for a, c, e in Q))
