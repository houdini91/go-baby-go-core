# plan sections (world xy) of wing + carrier + button at given z; L side; prints and plots
import sys, numpy as np, trimesh, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import os; sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe as S
d = sys.argv[1]; tag = sys.argv[2]; zs = [float(z) for z in sys.argv[3].split(',')]
parts = {'wing': S.load_dir(d, 'left_wing'), 'carrier': S.left(d, 'GBG-SP-AR-L-L-LO-r5c carrier')[1],
         'button': S.left(d, 'GBG-SP-BT-r5c button')[1]}
fig, axs = plt.subplots(1, len(zs), figsize=(6*len(zs), 7))
for ax, z in zip(np.atleast_1d(axs), zs):
    for n, m in parts.items():
        s = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
        if s is None: continue
        for e in s.discrete:
            ax.plot(e[:, 0], e[:, 1], lw=0.8, label=n, color={'wing':'tab:blue','carrier':'k','button':'tab:orange'}[n])
    for t in range(-30, 1, 3):
        p0 = S.QS(10, t, z); p1 = S.QS(24, t, z); ax.plot([p0[0], p1[0]], [p0[1], p1[1]], ':', c='gray', lw=0.5); ax.text(p1[0], p1[1], f"t'{t}", fontsize=6)
    ax.axvline(161.5, c='r', lw=0.5); ax.set_xlim(140, 170); ax.set_ylim(60, 120); ax.set_aspect('equal'); ax.set_title(f'{tag} z {z}')
plt.savefig(f'sec_plan_{tag}.png', dpi=110)
