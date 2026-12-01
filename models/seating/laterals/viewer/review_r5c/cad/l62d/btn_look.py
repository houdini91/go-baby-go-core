import sys, numpy as np, trimesh
import os
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
import sframe as S
D = sys.argv[1]
f, m = S.left(D, 'GBG-SP-BT-r5c button')
v = S.toS(m.vertices); b = trimesh.Trimesh(v, m.faces, process=False)
print('bbox S (d,t,z)', np.round(b.bounds, 2))
for z in [236.0, 240.0, 244.0, 248.0, 252.0]:
    sec = b.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    if sec is None: print(z, 'none'); continue
    P = sec.vertices
    print(f'z {z}: d {P[:,0].min():.2f}..{P[:,0].max():.2f}  t {P[:,1].min():.2f}..{P[:,1].max():.2f}')
    # t-min per d band
    for d0 in np.arange(np.floor(P[:,0].min()), P[:,0].max(), 1.0):
        s = P[(P[:,0] >= d0) & (P[:,0] < d0 + 1)]
        if len(s): print(f'   d {d0:5.1f}: t {s[:,1].min():7.2f} .. {s[:,1].max():7.2f}')
