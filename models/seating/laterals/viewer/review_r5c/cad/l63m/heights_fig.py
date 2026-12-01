# l63m (release lane): build-pack figure review/heights.png from l63m/d7_heights_l62.log numbers (final lane 62 carriers).
# usage: python3 l63m/heights_fig.py <out.png>
import sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
rows = [('H1', 'L-LO, lower screw', 172, 212), ('H2', 'S-LO lower / L-LO upper', 194, 234), ('H3', 'S-LO, upper screw', 216, 256),
        ('H4', 'S-HI, lower screw', 238, 278), ('H5', 'S-HI upper / L-HI lower', 260, 300), ('H6', 'L-HI, upper screw', 282, 322)]
TILT = (-10.3, 7.6); INK = '#1f2328'; MUTED = '#6b7280'; BAR = '#2a6fb0'; GHOST = '#c9d3dd'
fig, ax = plt.subplots(figsize=(10, 5.6), dpi=160)
for i, (h, car, cz, top) in enumerate(rows):
    y = len(rows) - 1 - i; lo, hi = top + 25, top + 50
    ax.barh(y, (hi + TILT[1]) - (lo + TILT[0]), left=lo + TILT[0], height=0.5, color=GHOST, edgecolor='white', linewidth=2)
    ax.barh(y, hi - lo, left=lo, height=0.5, color=BAR, edgecolor='white', linewidth=2)
    ax.text(212, y, f'{h}', va='center', ha='left', color=INK, fontsize=11, fontweight='bold')
    ax.text(hi + TILT[1] + 2, y, f'{car}; pad centre z {cz}, top {top}; armpit z {lo}-{hi}', va='center', fontsize=9, color=INK)
ax.set_xlim(208, 480); ax.set_yticks([]); ax.set_xlabel('chair z of the child\'s armpit (mm; seat surface at z 20)', color=MUTED)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color(MUTED); ax.tick_params(colors=MUTED); ax.grid(axis='x', color='#e5e7eb', linewidth=0.8); ax.set_axisbelow(True)
ax.set_title('Pad heights H1-H6: the armpit range each setting serves (pad top 25-50 mm below the armpit)', loc='left', fontsize=12, color=INK)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=BAR, label='tilt 0'), Patch(color=GHOST, label='extra range with the 8 / 15 deg tilt feet')], loc='lower left', bbox_to_anchor=(0.04, 0.0), frameon=False, fontsize=9)
fig.text(0.01, 0.01, 'Depth pieces (all heights): pad back at x 104 / 92 / 80 / 68 for D0 / D1 / D2 / D3; with 20 mm foam the gap between the pads is 153 / 129 / 105 / 81 mm.\n'
         'Measured on the final carriers (lane 62 export), cad/l63m/d7_heights_l62.log. No gaps from z 237 to 372.', fontsize=8.5, color=MUTED)
fig.tight_layout(rect=(0, 0.07, 1, 1)); fig.savefig(sys.argv[1]); print(sys.argv[1])
