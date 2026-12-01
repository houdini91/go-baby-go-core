# lane 26: the two-part layout on the 8cb5 z 244 section (S frame) + a z-t' view of the bar webs / ribs at the plug face. Sketch only.
# usage: <py> l26/_sketch.py -> l26/sketch_twopart_8cb5.png
import sys, os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
car = sframe.loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl'); w = sframe.loadS('left_wing.stl'); z = 244.0
fig, (ax, bx) = plt.subplots(1, 2, figsize=(19, 8), gridspec_kw=dict(width_ratios=[2.2, 1]))
for m, c, lb in ((car, '0.65', 'carrier today (old turn mechanism)'), (w, 'k', 'wing')):
    for i, e in enumerate(m.section([0, 0, 1], [0, 0, z]).discrete): ax.plot(e[:, 1], e[:, 0], color=c, lw=0.8, label=lb if i == 0 else None)
T, D = np.meshgrid(np.linspace(-50, 15, 200), np.linspace(-5, 32, 200)); X = np.vectorize(lambda d, t: sframe.QS(d, t, z)[0])(D, T)
cs = ax.contour(T, D, X, levels=[164.5, 165.0], colors=['r', 'm'], linewidths=0.8); ax.clabel(cs, fmt='x %.1f', fontsize=8)
FL = [(-29, 4.16), (-28, 4.07), (-27, 3.66), (-26, 2.40), (-25, 0.94), (-24, -0.25), (-23, -0.85), (-22, -1.13), (-21, -1.24)]
fl = np.array(FL); ax.plot(fl[:, 0], fl[:, 1], 'k--', lw=1.0, label='well floor = child face + 1.2 (l26/floor.log)')
btn = [(-29, 17.5), (-25.7, 19.5), (-15, 19.5), (-15, 19.2), (-2.2, 19.2), (-2.2, 15.2), (-5.3, 15.2), (-5.3, 12.9), (-21, 12.9)] + \
      [(t, f + 8.9) for t, f in FL[::-1]] + [(-29, 13.06)]
p = np.array(btn + [btn[0]]); ax.fill(p[:, 0], p[:, 1], color='tab:blue', alpha=0.40, label='BUTTON latched (cap + skirt + bar/webs), chair colour')
ax.fill(p[:, 0], p[:, 1] - 8.9, color='tab:blue', alpha=0.10, label='button at the stop (-8.9, skirt on the floor)')
bolt = [(-2.0, 27.85), (7.0, 27.85), (8.8, 24.7), (8.8, 12.9), (-5.0, 12.9), (-5.0, 15.0), (-2.0, 15.0)]
q = np.array(bolt + [bolt[0]]); ax.fill(q[:, 0], q[:, 1], color='tab:orange', alpha=0.55, label='BOLT latched (foot under the bar tips, 30 deg lead-in)')
ax.add_patch(plt.Rectangle((-26.5, 3.41), 6.0, 14.6, fc='none', ec='g', lw=1.2, hatch='///', label="button spring t' -23.5, L 14.5 latched"))
ax.add_patch(plt.Rectangle((0.4, 3.7), 6.0, 22.0, fc='none', ec='darkgreen', lw=1.2, hatch='\\\\', label="bolt spring t' 3.4, L 22.0 latched (bore to d' 25.7)"))
ax.annotate('snap arm (flexes in t\', in-layer)\nhook under a 0.6 ledge = button up-stop', xy=(-21.3, 9.0), xytext=(-46, 8), arrowprops=dict(arrowstyle='->'), fontsize=8)
ax.annotate('ledge: bar tips on the bolt foot (G 0)\n= bolt up-stop + 50 N stop when jammed', xy=(-3.5, 15.1), xytext=(-12, 3.5), arrowprops=dict(arrowstyle='->'), fontsize=8)
ax.annotate('thumb (centre t\' -22, +-5)', xy=(-22, 19.6), xytext=(-31, 26), arrowprops=dict(arrowstyle='->'), fontsize=9)
ax.annotate('lip: insertion pushes the BOLT only', xy=(7.9, 26.3), xytext=(-6, 30.5), arrowprops=dict(arrowstyle='->'), fontsize=9)
ax.set_aspect('equal'); ax.grid(alpha=0.3); ax.set_xlim(-48, 14); ax.set_ylim(-5, 32); ax.legend(loc='lower left', fontsize=7.5)
ax.set_title("lane 26, z 244 (S: x = t', y = d'): two-part direct press, 2 springs of ONE type (OD 6 x 0.35 x 45 MW)", fontsize=10)
# plug face view (t' x z) over the bar slot: 3 webs 4.0 wide, 2 fixed ribs, slots 4.6 (< 5)
zs = 230.5; RIB = (27.0 - 3 * 4.0 - 6 * 0.3) / 2; webs = [(zs + 0.3 + i * (4.0 + 0.6 + RIB), 4.0) for i in range(3)]
for i, (z0, wd) in enumerate(webs): bx.add_patch(plt.Rectangle((-14.3, z0), 12.1, wd, fc='tab:blue', alpha=0.4, label='bar web (button), 4.0' if i == 0 else None))
ribs = [(webs[0][0] + 4.0 + 0.3, webs[1][0] - 0.3), (webs[1][0] + 4.0 + 0.3, webs[2][0] - 0.3)]
for i, (a, b) in enumerate(ribs): bx.add_patch(plt.Rectangle((-14.3, a), 9.3, b - a, fc='0.5', alpha=0.6, label=f'fixed rib (plug) {RIB:.1f} wide, ends at t\' -5.3' if i == 0 else None))
bx.add_patch(plt.Rectangle((-5.0, 230.5), 2.8, 27.0, fc='tab:blue', alpha=0.25, label="bar tip bar t' -5..-2.2 (joins the webs: 10 mm bridges z-up)"))
bx.add_patch(plt.Rectangle((-2.0, 230.5), 10.8, 27.0, fc='tab:orange', alpha=0.5, label='bolt (protrudes 8.35 kit-off)'))
for a, b in ribs: pass
bx.text(-14, 228.2, "pressed: each slot 4.0 + 2 x 0.3 = 4.6 wide (< 5); tip zone 2.8 long (t')", fontsize=8)
bx.set_xlim(-16, 10); bx.set_ylim(227, 260); bx.set_aspect('equal'); bx.grid(alpha=0.3); bx.legend(loc='upper left', fontsize=7)
bx.set_xlabel("t'"); bx.set_ylabel('z'); bx.set_title("plug face (d' 19.5) over the bar slot, seen from the parent side", fontsize=10)
plt.tight_layout(); plt.savefig(os.path.join(H, 'sketch_twopart_8cb5.png'), dpi=85)
