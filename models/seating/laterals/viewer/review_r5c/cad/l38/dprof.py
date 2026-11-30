# parent-face profile in the S frame: max d' of wing / carrier / button per (t' bin, z band), L side
import sys, numpy as np, trimesh
import os; sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe as S
d = sys.argv[1]
def samp(m, n=400000):
    p, _ = trimesh.sample.sample_surface_even(m, n, seed=1); return S.toS(p)
W = samp(S.load_dir(d, 'left_wing'), 1500000); C = samp(S.left(d, 'GBG-SP-AR-L-L-LO-r5c carrier')[1]); B = samp(S.left(d, 'GBG-SP-BT-r5c button')[1], 100000)
ts = np.arange(-32, 4, 1.0)
for z0, z1 in [(205, 230), (230, 258), (258, 290), (290, 306)]:
    print(f"z {z0}-{z1}: t' : wing / carrier / button  max d'")
    for t in ts:
        r = []
        for P in (W, C, B):
            k = (P[:, 1] >= t) & (P[:, 1] < t + 1) & (P[:, 2] >= z0) & (P[:, 2] < z1) & (P[:, 0] > 5)
            r.append(f"{P[k, 0].max():6.2f}" if k.any() else "   -  ")
        print(f"  {t:+5.0f} " + ' '.join(r))
