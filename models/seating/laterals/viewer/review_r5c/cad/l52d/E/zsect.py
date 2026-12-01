import sys, os, glob, numpy as np, trimesh
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
D = sys.argv[1]
def load(f): m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices(); return m
cf = [f for f in glob.glob(os.path.join(D, 'GBG-SP-AR-*carrier.stl')) if load(f).vertices[:, 0].mean() > 0][0]
m = load(cf); ms = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 4, figsize=(20, 10)); ax = ax.ravel()
for i, z in enumerate([280, 284, 288, 292, 296, 300, 304, 308]):
    s = ms.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    for e in s.discrete:
        ax[i].plot(e[:, 0], e[:, 1], '-', lw=0.8); ax[i].plot(e[:, 0], e[:, 1], 'k.', ms=2)
    ax[i].set_xlim(-9, 10); ax[i].set_ylim(-38, -31); ax[i].set_aspect('equal'); ax[i].set_title(f"z {z}: d' (x) vs t' (y)"); ax[i].grid(True, lw=0.3)
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=70)
