# lane 25: the direct-press layout (A4: one-piece slider, spring under the cap) drawn on the 8cb5 z 244 section, S frame.
# usage: <py> l25/_sec_layout.py -> l25/sec_layout_8cb5.png
import sys, os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
car = sframe.loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl'); w = sframe.loadS('left_wing.stl'); z = 244.0
fig, ax = plt.subplots(figsize=(15, 8))
for m, c, lb in ((car, '0.6', 'carrier today (turn mechanism, before the neck trim)'), (w, 'k', 'wing')):
    for i, e in enumerate(m.section([0, 0, 1], [0, 0, z]).discrete): ax.plot(e[:, 1], e[:, 0], color=c, lw=0.8, label=lb if i == 0 else None)
T, D = np.meshgrid(np.linspace(-50, 15, 200), np.linspace(-5, 32, 200))
X = np.vectorize(lambda d, t: sframe.QS(d, t, z)[0])(D, T)
cs = ax.contour(T, D, X, levels=[164.5, 165.0], colors=['r', 'm'], linewidths=0.8); ax.clabel(cs, fmt='x %.1f', fontsize=8)
ax.axvline(-19.77, color='orange', lw=0.8, ls='--'); ax.text(-19.6, -4, 'neck t\' -19.77', color='orange', fontsize=8)
sl = [(-29, 17.5), (-25.7, 19.5), (-15, 19.5), (-15, 19.2), (-2.0, 19.2), (-2.0, 27.85), (8.8, 27.85), (8.8, 12.9), (-21, 12.9), (-21, 10.4), (-29, 10.4)]
p = np.array(sl + [sl[0]]); ax.fill(p[:, 0], p[:, 1], color='tab:blue', alpha=0.35, label='slider latched (cap + skirt + bar + bolt, ONE part)')
ax.fill(p[:, 0], p[:, 1] - 8.9, color='tab:blue', alpha=0.10, label='slider at the stop (-8.9)')
ax.add_patch(plt.Rectangle((-28.25, 1.5), 6.5, 16.5, fc='none', ec='g', lw=1.2, hatch='///', label='spring under the cap (axis t\' -25)'))
ax.annotate('', xy=(3.4, 6), xytext=(-22, 6), arrowprops=dict(arrowstyle='<->', color='crimson'))
ax.text(-16, 6.6, 'thumb line -> bolt line ~25 mm: the slider RACKS\n(guide length along the travel only 7-9 mm)', color='crimson', fontsize=9)
ax.annotate('thumb', xy=(-22, 19.6), xytext=(-24, 26), arrowprops=dict(arrowstyle='->'))
ax.annotate('lip pushes the bolt on insertion', xy=(7.5, 26.5), xytext=(-8, 30), arrowprops=dict(arrowstyle='->'))
ax.set_aspect('equal'); ax.grid(alpha=0.3); ax.set_xlim(-48, 14); ax.set_ylim(-5, 32); ax.legend(loc='lower left', fontsize=8)
ax.set_title("lane 25, z 244 (S frame: x = t', y = d'): direct press along -d', button on a d'-normal patch at d' 19.5 (37 deg to the |x| 164.5 face)")
plt.tight_layout(); plt.savefig(os.path.join(H, 'sec_layout_8cb5.png'), dpi=90)
