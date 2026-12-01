import sys, os, glob, numpy as np, trimesh
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
D = sys.argv[1]
def load(f): m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices(); return m
cf = [f for f in glob.glob(os.path.join(D, 'GBG-SP-AR-*carrier.stl')) if load(f).vertices[:, 0].mean() > 0][0]
m = load(cf); ms = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
for t in [float(x) for x in sys.argv[2].split(',')]:
    s = ms.section(plane_origin=[0, t, 0], plane_normal=[0, 1, 0])
    if s is None: print(t, 'none'); continue
    P = np.vstack([e for e in s.discrete])
    sel = P[P[:, 1] > 270] if False else P
    hi = P[P[:, 2] > 270]
    print(f"t' {t:6.2f}: z {P[:,2].min():.1f}..{P[:,2].max():.1f}  d' {P[:,0].min():.1f}..{P[:,0].max():.1f} | z>270: d' {hi[:,0].min() if len(hi) else 0:.2f}..{hi[:,0].max() if len(hi) else 0:.2f}  zmax {P[:,2].max():.1f}")
    if '--z' in sys.argv:
        for z in (280, 290, 300, 305):
            row = P[np.abs(P[:, 2] - z) < 0.6]
            if len(row): print(f"      z {z}: d' {row[:,0].min():.2f}..{row[:,0].max():.2f}")
