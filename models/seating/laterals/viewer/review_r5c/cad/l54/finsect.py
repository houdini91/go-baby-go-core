# l54: sections through the residual E fin (left LO carrier), z cuts and t' cuts, S frame
import sys, os, glob, numpy as np, trimesh
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
D = sys.argv[1]; out = sys.argv[2]
def load(f): m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices(); return m
cf = [f for f in glob.glob(os.path.join(D, 'GBG-SP-AR-*carrier.stl')) if load(f).vertices[:, 0].mean() > 0][0]
m = load(cf); ms = trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 4, figsize=(20, 10)); ax = ax.ravel()
for i, z in enumerate([282.5, 283.5, 284.0, 284.5, 285.0, 286.0]):
    s = ms.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    if s is not None:
        for e in s.discrete: ax[i].plot(e[:, 0], e[:, 1], '-', lw=0.8); ax[i].plot(e[:, 0], e[:, 1], 'k.', ms=2)
    ax[i].set_xlim(-6, 4); ax[i].set_ylim(-38.5, -33.5); ax[i].set_aspect('equal'); ax[i].set_title(f"z {z}: d' vs t'"); ax[i].grid(True, lw=0.3)
for j, d in enumerate([-1.5, -1.0]):
    s = ms.section(plane_origin=[d, 0, 0], plane_normal=[1, 0, 0]); a = ax[6 + j]
    if s is not None:
        for e in s.discrete: a.plot(e[:, 1], e[:, 2], '-', lw=0.8); a.plot(e[:, 1], e[:, 2], 'k.', ms=2)
    a.set_xlim(-39, -33); a.set_ylim(278, 292); a.set_aspect('equal'); a.set_title(f"d' {d}: t' vs z"); a.grid(True, lw=0.3)
plt.tight_layout(); plt.savefig(out, dpi=70)
