import sys, numpy as np, trimesh
import os; sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe as S
d = sys.argv[1]
m = S.load_dir(d, 'left_wing'); p, fi = trimesh.sample.sample_surface_even(m, 2000000, seed=1); n = m.face_normals[fi]; q = S.toS(p)
# parent-face points near the mouth with normal ~ +x
for t0, t1 in [(-13.5, -12), (-12, -10), (-10, -8), (-8, -6), (-6, -3), (-3, 0)]:
    k = (q[:, 1] > t0) & (q[:, 1] < t1) & (q[:, 0] > 20) & (n[:, 0] > 0.9)
    if not k.any(): print(t0, t1, 'none'); continue
    zz = q[k, 2]; xs = p[k, 0]
    out = []
    for z0 in range(205, 310, 10):
        kk = (zz >= z0) & (zz < z0 + 10)
        out.append(f"{xs[kk].max():.2f}" if kk.any() else '  -   ')
    print(f"t' {t0}..{t1}: n {k.sum()}  x by z 205..305/10:", ' '.join(out), ' nx mean', f"{n[k,0].mean():.3f} ny {n[k,1].mean():.3f} nz {n[k,2].mean():.3f}")
# facet x along t' at z 220/244/290
for z in (215, 244, 290):
    print('z', z, 'facet x at t\'', ' '.join(f"{t}:{S.QS(19.5, t, z)[0]:.2f}" for t in range(-30, -13, 1)))
