# l62d: the carrier's material map around the 4 rib-front edges (S frame), from the export: rasterise sections at several d'.
import sys, numpy as np, trimesh
import os
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
import sframe as S
D = sys.argv[1]; stem = sys.argv[2] if len(sys.argv) > 2 else 'GBG-SP-AR-L-L-LO-r5c carrier'
f, m = S.left(D, stem)
b = trimesh.Trimesh(S.toS(m.vertices), m.faces, process=False)
ts = np.arange(-17.5, -11.99, 0.25); zs = np.arange(231.0, 257.01, 0.5)
for d in [float(a) for a in (sys.argv[3].split(',') if len(sys.argv) > 3 else ['20.5', '21.5', '22.5', '23.3', '24.0'])]:
    T, Z = np.meshgrid(ts, zs, indexing='ij'); P = np.c_[np.full(T.size, d), T.ravel(), Z.ravel()]
    inside = b.contains(P).reshape(T.shape)
    print(f"d' {d}: rows t' {ts[0]}..{ts[-1]} step .25 (# = material), cols z {zs[0]}..{zs[-1]} step .5")
    for i, t in enumerate(ts): print(f"  t {t:6.2f} " + ''.join('#' if x else '.' for x in inside[i]))
