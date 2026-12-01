# lane 23: section z 244 (S frame, x = t', y = d'): carrier, wing, today's button, the flat face's insertion U-shadow (whole face),
# the E8 bolt latched / at the stop, the usable band, and the only overlap (needs a hidden window in the plug's parent-side wall).
import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from shapely.geometry import Polygon, box
sys.path.insert(0, 'l9'); import sframe
U = np.array([0.6083, -0.7958]); z = 244.0
fig, ax = plt.subplots(figsize=(13, 8))
for n, col in (('GBG-SP-AR-L-L-LO-r5c carrier.stl', 'b'), ('left_wing.stl', 'k'), ('GBG-SP-BT-r5c button.stl', 'r')):
    s = sframe.loadS(n).section([0, 0, 1], [0, 0, z])
    for e in s.discrete: ax.plot(e[:, 1], e[:, 0], col, lw=0.8)
a, b = np.array([-42.0, 6.9]), np.array([-19.5, 24.1])
sh = Polygon([a, b, b + 80 * U, a + 80 * U]).intersection(box(-50, 9.63, 15, 18.0))
x, y = sh.exterior.xy; ax.fill(x, y, color='orange', alpha=0.35, label="face U-shadow at usable d' (button can reach)")
for (d0, d1), al, lab in (((12.9, 27.85), 0.35, 'bolt latched (enters via its slot, t\' >= -2.15)'), ((4.0, 18.95), 0.12, 'bolt at the stop')):
    ax.add_patch(plt.Rectangle((-2.0, d0), 10.65, d1 - d0, color='g', alpha=al, label=lab))
ov = sh.intersection(box(-14, 12.9, 8.8, 18.0)); x, y = ov.exterior.xy; ax.fill(x, y, color='m', alpha=0.8, label='only overlap: needs a hidden window to t\' -14 (3 x 4 mm)')
ax.annotate('', xy=(-2.15, 11.0), xytext=(-8.4, 11.0), arrowprops=dict(arrowstyle='<->', color='m')); ax.text(-8.2, 10.0, 'gap 6.3', color='m')
ax.set_xlim(-46, 14); ax.set_ylim(-4, 32); ax.set_aspect('equal'); ax.grid(True, lw=0.3); ax.legend(loc='lower right', fontsize=8)
ax.set_title("lane 23, z 244: a one-piece button+bar inserted through the flat face cannot reach the bolt (S frame: x = t', y = d')")
plt.tight_layout(); plt.savefig('l23/sec_shadow_8cb5.png', dpi=90)
