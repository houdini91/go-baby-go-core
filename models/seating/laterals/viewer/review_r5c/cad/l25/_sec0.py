# lane 25: z sections of the 8cb5 carrier (L-L-LO) + left wing in the S frame, with world x = 164.5 / 165 lines, the neck line
# (t' = TF - 5.5) and the E8 bolt latched / at the stop. usage: <py> l25/_sec0.py -> l25/sec0_8cb5.png
import sys, os, numpy as np, trimesh, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
car = sframe.loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl'); w = sframe.loadS('left_wing.stl')
def xw(d, t, z): return sframe.QS(d, t, z)[0]
fig, axs = plt.subplots(1, 3, figsize=(24, 9))
for ax, z in zip(axs, (232, 244, 256)):
    for m, c in ((car, 'b'), (w, 'k')):
        s = m.section([0, 0, 1], [0, 0, z])
        for e in s.discrete: ax.plot(e[:, 1], e[:, 0], c, lw=0.8)
    T, D = np.meshgrid(np.linspace(-50, 15, 200), np.linspace(-5, 32, 200))
    X = np.vectorize(lambda d, t: xw(d, t, z))(D, T)
    cs = ax.contour(T, D, X, levels=[160, 162, 164.5, 165, 166], colors=['g', 'g', 'r', 'm', 'g'], linewidths=0.7); ax.clabel(cs, fontsize=7)
    ax.axvline(-14.27 - 5.5, color='orange', lw=0.7); ax.axvline(-14.27, color='orange', ls=':', lw=0.7)
    ax.add_patch(plt.Rectangle((-2.0, 19.85 + 8 - 15), 11.1, 15, fc='g', alpha=0.25))
    ax.add_patch(plt.Rectangle((-2.0, 19.85 + 8 - 15 - 8.9), 11.1, 15, fc='g', alpha=0.1))
    ax.set_title(f"z {z}: S frame x = t', y = d'"); ax.set_aspect('equal'); ax.grid(alpha=0.3); ax.set_xlim(-48, 14); ax.set_ylim(-5, 32)
plt.tight_layout(); plt.savefig(os.path.join(H, 'sec0_8cb5.png'), dpi=80)
