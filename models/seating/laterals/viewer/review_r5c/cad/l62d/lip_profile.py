# l62d: (d', t') material map of the carrier around the ring's rear edge, at given z (S frame), from an export
import sys, numpy as np, trimesh
import os
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
import sframe as S
D = sys.argv[1]; stem = sys.argv[2]
f, m = S.left(D, stem); b = trimesh.Trimesh(S.toS(m.vertices), m.faces, process=False)
extra = []
for st in sys.argv[4:]:
    try: f2, m2 = S.left(D, st); extra.append(trimesh.Trimesh(S.toS(m2.vertices), m2.faces, process=False))
    except SystemExit as e: print(e)
ds = np.arange(24.5, 17.99, -0.25); ts = np.arange(-18.0, -12.49, 0.125)
for z in [float(a) for a in sys.argv[3].split(',')]:
    print(f"z {z}: rows d' (top = high), cols t' {ts[0]}..{ts[-1]} step .125 ('#' carrier, 'o' other parts)")
    for d in ds:
        P = np.c_[np.full(len(ts), d), ts, np.full(len(ts), z)]
        a = b.contains(P); o = np.zeros(len(ts), bool)
        for e in extra: o |= e.contains(P)
        print(f"  d {d:5.2f} " + ''.join('#' if x else ('o' if y else '.') for x, y in zip(a, o)))
