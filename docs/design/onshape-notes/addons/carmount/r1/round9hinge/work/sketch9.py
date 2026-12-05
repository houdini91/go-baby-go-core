"""round9 sketches: (1) side view through the hinge (schematic, APPROXIMATE), (2) swing arc in the PW Jeep (ESTIMATE shell)."""
import json, math, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import importlib.util, sys, io, contextlib
spec = importlib.util.spec_from_file_location('h', 'hinge9.py'); h = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(h)
fig, ax = plt.subplots(1, 2, figsize=(13, 5.2))
# 1 hinge side view (chair frame, x = 45 plane)
a = ax[0]; a.set_aspect('equal'); a.set_title('1  Side view through the hinge (x 45), 0 deg, APPROXIMATE')
a.fill([-90, 110, 110, -90], [0, 0, 16, 16], color='#ddd'); a.text(10, 6, 'chair base (car-ready)', fontsize=8)
a.fill([-88, 118, 118, -80], [-16, -16, 0, 0], color='#9cf', alpha=.6); a.text(60, -11, 'runner (tilt wedge)', fontsize=8)
t = np.linspace(0, 2 * np.pi, 60); a.plot(-76 + 11 * np.cos(t), -8 + 11 * np.sin(t), 'k--', lw=.8)
a.plot(-76 + 3 * np.cos(t), -8 + 3 * np.sin(t), 'r'); a.annotate('M6 pin in runner tongue\nchair cheek = hook, mouth DOWN\n(cradle R11 carries the nose load)', (-76, -8), (-150, -75), fontsize=8, arrowprops=dict(arrowstyle='->'))
a.plot([54.5, 54.5], [20, -12], 'g', lw=3); a.annotate('rear lock: spring latch + M6 (captive nut)', (54.5, -12), (5, -60), fontsize=8, arrowprops=dict(arrowstyle='->'))
a.plot([96, 96], [0, -16], 'm', lw=2); a.text(90, -30, 'rear spool', fontsize=8, color='m'); a.plot([16, 16], [0, -16], 'm', lw=2); a.text(5, -30, 'front spool', fontsize=8, color='m')
a.annotate('', (110 + 60, 110), (110, 0), arrowprops=dict(arrowstyle='-', ls=':')); a.text(115, 40, 'swing: rear lifts\nabout the pin', fontsize=8)
a.set_xlim(-170, 190); a.set_ylim(-90, 130); a.set_xlabel('chair y (mm, front left)')
# 2 Jeep swing arc
a = ax[1]; a.set_aspect('equal'); a.set_title('2  Swing in the PW Jeep, 0 deg, o 0 (ESTIMATE shell, r2 wheel guess)')
car = h.cars['pw_jeep_wrangler_12v']; L = car['length_rear_wall_to_dash']['v'] * 25.4
A = h.YZ[::25]; Yw = (h.YZ[:, 0] - 0.0875 * (h.YZ[:, 1] + 16)).max() + 26; yf = Yw - L; zd = 214
wb = np.array([yf + 150, zd + 40]); wt = wb + 280 * np.array([-math.cos(math.radians(55)), math.sin(math.radians(55))])
a.plot([Yw - 0.0875 * 16, Yw + 0.0875 * 400], [-16, 400], 'k'); a.plot([yf - 60, Yw], [-16, -16], 'k'); a.plot([yf, yf, yf - 60], [-16, zd, zd], 'k')
a.plot(*np.array([wb, wt]).T, 'k', lw=4); a.text(wt[0] - 40, wt[1] + 10, 'wheel (guess)', fontsize=8)
r = h.swing(car, 0, 0)
for ang, c in ((0, '#999'), (r['a_tool'], 'g'), (r['a_hit'], 'r')):
    P = h.rot(A, h.H, ang); a.scatter(P[:, 0], P[:, 1], s=.3, c=c, label=f'{ang:.0f} deg' + (' (rear spool open to a 120 mm key)' if c == 'g' else ' (first touch: wheel)' if c == 'r' else ''))
a.plot([96, 96], [0, 120], 'm'); a.plot(*h.H, 'ko'); a.legend(fontsize=7, markerscale=15, loc='lower right'); a.set_xlabel('y (mm, front left); key + foot gap 26 behind the chair')
a.invert_xaxis(); ax[0].invert_xaxis()
plt.tight_layout(); plt.savefig('../sketch9.png', dpi=110); print('ok', r)
