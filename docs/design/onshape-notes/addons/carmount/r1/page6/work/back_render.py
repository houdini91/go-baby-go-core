#!/usr/bin/env python3
"""Side sections (x = +30 plane, through the right bolt column) of the recommended back fastening at 0 and 30 deg,
plus the install-steps sketch. Pose = round-4 place_low on one ESTIMATE car (Costway Mercedes CLA45, seat in, rim
241 above the old seat top). Plate / wedge / cleat are APPROXIMATE concept outlines, not CAD."""
import math, os, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(HERE, '../../review2/proofs'))
import fit_review2 as F
F.JAW = 0.0
CAR = 'costway_mercedes_amg_cla45_12v'
car = [m['A'] for c, e, m in F.cars(40.0) if c == CAR][0]; car.zu = 3.0
PLATE_T, LIP, PAD0 = 4.0, 3.0, 3.0
C = dict(chair='#eee8dc', plate='#e8772e', wedge='#f0a060', seat='#9ea3a8', body='#d4d6d9', screw='#8a9099', m5='#8a9099')

def pose(th):
    R, t = F.place_low(th, car)
    if th:
        rear = (R @ np.array([54.5, 0]) + t)[1] - car.zu; t = t + np.array([0, max(0, 12 - rear)])
        t = t - np.array([F.intrusion(R, t, car), 0])
    # the stack (plate + pad/lip) moves the chair forward along its back normal
    n = R @ np.array([1.0, 0.0]); t = t - n * (PLATE_T + (PAD0 if th == 0 else LIP))
    return R, t

def P(R, t, y, z): return R @ np.array([y, z]) + t

def label(ax, xy, txt, dxy, **kw):
    ax.annotate(txt, xy=xy, xytext=(xy[0] + dxy[0], xy[1] + dxy[1]), fontsize=8.2,
                arrowprops=dict(arrowstyle='-', lw=0.6, color='#444'), ha='left', va='center', **kw)

def section(th, fn):
    R, t = pose(th)
    fig, ax = plt.subplots(figsize=(8.6, 7.2))
    # car: seat pan top (z 0) and seat back face (2.5 mm skin), body behind (inaccessible)
    yw = lambda z: car.wall_y(z)
    zs = np.array([0, car.rim])
    ax.add_patch(Polygon([[yw(0), 0], [yw(car.rim), car.rim], [yw(car.rim) + 2.5, car.rim], [yw(0) + 2.5, 0]], color='#888'))
    ax.add_patch(Polygon([[yw(0) + 2.5, -40], [yw(car.rim) + 2.5, car.rim], [yw(car.rim) + 60, car.rim], [yw(0) + 60, -40]],
                         facecolor=C['body'], edgecolor='none', hatch='///', alpha=0.9))
    ax.add_patch(Polygon([[-260, -40], [yw(0), -40], [yw(0), 0], [-260, 0]], facecolor=C['seat'], edgecolor='#777'))
    # chair (x = 30 section, simplified: seat pan 20 thick, back 20 thick, 5 deg rake)
    back = [P(R, t, 90 + 0.0875 * 40, 40), P(R, t, 90 + 0.0875 * 391, 391), P(R, t, 110 + 0.0875 * 391, 391), P(R, t, 110, 0),
            P(R, t, -90, 0), P(R, t, -90, 20), P(R, t, 72, 20), P(R, t, 89, 40)]
    ax.add_patch(Polygon(back, facecolor=C['chair'], edgecolor='#8a8478', lw=1))
    # plate on the chair rear plane, chair z 150..325, 4 thick (+ 6 at the nut bosses)
    pz0, pz1 = 150, 325
    ax.add_patch(Polygon([P(R, t, 110 + .0875 * pz0, pz0), P(R, t, 110 + .0875 * pz1, pz1), P(R, t, 110 + .0875 * pz1 + PLATE_T, pz1),
                          P(R, t, 110 + .0875 * pz0 + PLATE_T, pz0)], facecolor=C['plate'], edgecolor='#6b2e08'))
    for zb in (231, 296):   # M5 from the child side, head in the chair's Ø10 counterbore, nut captive in the plate
        a, b = P(R, t, 90 + .0875 * zb - 0.0, zb), P(R, t, 110 + .0875 * zb + PLATE_T + 2, zb)
        ax.plot([a[0], b[0]], [a[1], b[1]], color=C['m5'], lw=3.2, solid_capstyle='butt')
        ax.add_patch(Circle(b, 3.2, color=C['m5']))
    # wedge / pad: between the plate rear face and the seat-back face, lip on the rim top, 50 mm down the face
    n = R @ np.array([1.0, 0.0])
    def plate_rear_y(z):   # y of the plate rear line at car height z
        u = R @ np.array([0.0875, 1.0]); u = u / u[1]; p0 = P(R, t, 110 + .0875 * pz0 + PLATE_T, pz0)
        return p0[0] + u[0] * (z - p0[1])
    zt, zb_ = car.rim + LIP, car.rim - 50
    wed = [[plate_rear_y(zb_), zb_], [plate_rear_y(zt), zt], [yw(car.rim) + 4, zt], [yw(car.rim) + 4, car.rim], [yw(car.rim), car.rim], [yw(zb_), zb_]]
    ax.add_patch(Polygon(wed, facecolor=C['wedge'], edgecolor='#9a3412'))
    # cleat hook: a tooth on the plate dropping into a vertical pocket in the wedge (dashed)
    zc = car.rim - 12; yc = plate_rear_y(zc)
    ax.add_patch(Polygon([[yc - 1, zc + 8], [yc + 4.5, zc + 8], [yc + 4.5, zc - 6], [yc - 1, zc - 6]], fill=False, ls='--', ec='#6b2e08', lw=1.2))
    # self-tapping screws through the wedge into the 2.5 mm skin (horizontal-ish, normal to the face), tip <= 3 behind
    for d in (18, 38):
        z = car.rim - d; y0 = plate_rear_y(z) + (1.5 if th else 0.5); y1 = yw(z) + 2.5 + 3
        ax.plot([y0, y1], [z, z], color=C['screw'], lw=2.2); ax.plot([y0, y0], [z - 3.5, z + 3.5], color=C['screw'], lw=2.5)
    ax.set_aspect('equal'); ax.set_xlim(-120, 260); ax.set_ylim(-40, 420)
    ax.set_xlabel('y, mm (front ← → rear), car frame; z 0 = old seat top'); ax.set_ylabel('z, mm')
    zl = car.rim - 25
    label(ax, P(R, t, 100, 300), 'CHAIR (light): existing chair back, 20 thick', (-170, 40))
    label(ax, (plate_rear_y(300) - 2, 300), 'PETG printed: BACK PLATE, 4 mm\nbolts at the chair z 231 + z 296 rows', (25, 60))
    label(ax, P(R, t, 105, 231), 'STEEL (stock): M5×30 + nut held in the plate,\nhead in the chair\'s Ø10 counterbore', (-200, -55))
    label(ax, (plate_rear_y(car.rim - 30) + 6, car.rim - 30), (f'PETG printed: BACK WEDGE {th}°\n(one per angle, 40 wide): lip on the seat-back top,\npocket for the tooth' if th else 'PETG printed: BACK PAD 0°\n(3 mm, 40 wide): lip on the seat-back top,\npocket for the tooth'), (110, -55))
    label(ax, (yw(car.rim - 38) + 1, car.rim - 38), 'STEEL (stock): 3 self-tapping screws 4.5,\nfrom the FRONT; tip ≤ 3 mm behind the skin', (95, -105))
    label(ax, (yw(120) + 1, 120), 'CAR (grey): seat back, PP/PE skin ~2.5 mm', (40, -60))
    label(ax, (yw(60) + 40, 30), 'CAR: behind the seat back:\nNO ACCESS, no clearance assumed', (-10, -45))
    label(ax, (-200, -20), 'CAR (grey): car seat', (20, 25))
    label(ax, (yc + 2, zc + 1), 'PETG: plate tooth drops into the\nwedge pocket when the chair goes on', (90, 85))
    ttl = {0: '0° (no tilt): wedge = 3 mm flat pad, chair 7 mm forward of flush',
           30: '30° tilt: chair touches the wedge lip at the rim, wedge fills the opening gap'}[th]
    ax.set_title(f'Back mount, side section — {ttl}\nSmall car (Costway CLA45), seat in; car ESTIMATE, parts APPROXIMATE\nKEY: light = chair · orange = printed PETG · metal grey = screws · grey = car', fontsize=9.5)
    ax.grid(alpha=0.2); fig.tight_layout(); fig.savefig(os.path.join(OUT, fn), dpi=130); plt.close(fig)

def steps(fn):
    fig, axs = plt.subplots(1, 4, figsize=(13, 4.4))
    T = ['1  Bench: bolt the PLATE to the chair\n(2× M5 rows z231 + z296, nuts captive).\nHook the WEDGE for the angle onto the\ncleat; peel the foam tape on its back.',
         '2  Place the chair (strips / bottom\ntacked, D-cm-005). Push it back:\nthe wedge is pressed onto the seat\nback and the tape holds it there.',
         '3  Lift the chair up (cleat lets go) and\nout; the wedge stays on the tape. Drill\n3.2 mm through the wedge holes, drive\n3 self-tapping screws from the front.',
         '4  Lower the chair: the plate tooth\ndrops into the wedge pocket. Fit the\nbottom bolts. Back is fastened.\n(Remove: bottom bolts, lift.)']
    for i, ax in enumerate(axs):
        ax.set_xlim(0, 100); ax.set_ylim(0, 120); ax.set_aspect('equal'); ax.axis('off')
        ax.add_patch(Polygon([[70, 0], [77, 90], [80, 90], [73, 0]], color='#888'))            # seat back skin
        ax.add_patch(Polygon([[73, 0], [80, 90], [98, 90], [98, 0]], facecolor='#eee', hatch='///', edgecolor='none'))
        ax.add_patch(Polygon([[0, 0], [70, 0], [70, -6], [0, -6]], color='#bbb'))
        lift = 0; cx = 0
        if i != 2:
            dy = lift; dx = cx - (8 if i == 0 else 0)
            ax.add_patch(Polygon([[5 + dx, 6 + dy], [60 + dx, 6 + dy], [60 + dx, 12 + dy], [5 + dx, 12 + dy]], color='#eee8dc', ec='#8a8478'))
            ax.add_patch(Polygon([[60 + dx, 6 + dy], [66 + dx, 6 + dy], [74 + dx, 108 + dy], [68 + dx, 108 + dy]], color='#eee8dc', ec='#8a8478'))
            ax.add_patch(Polygon([[66.5 + dx, 52 + dy], [69.2 + dx, 52 + dy], [73.5 + dx, 104 + dy], [70.8 + dx, 104 + dy]], color='#e8772e'))
        wx = 0 if i != 0 else -9.5
        ax.add_patch(Polygon([[70 + wx, 70], [76.5 + wx, 70], [77.9 + wx, 88], [78 + wx, 91], [71.6 + wx, 91]], color='#f0a060', ec='#9a3412'))
        if i == 2:
            for z in (75, 83): ax.annotate('', xy=(79, z), xytext=(52, z), arrowprops=dict(arrowstyle='->', lw=1.4))
            ax.text(8, 40, 'chair lifted out', fontsize=8, color='#5f5a50')
            ax.text(40, 92, 'drill + screws', fontsize=8)
        if i == 3: ax.annotate('', xy=(35, 18), xytext=(35, 38), arrowprops=dict(arrowstyle='->', lw=1.6, color='#5f5a50'))
        if i == 1: ax.annotate('', xy=(66, 40), xytext=(46, 40), arrowprops=dict(arrowstyle='->', lw=1.6, color='#5f5a50'))
        ax.text(84, 100, 'no access', fontsize=7, color='#666'); ax.text(81, 60, 'seat\nback', fontsize=7, color='#666')
        if i != 2: ax.text(40 - (8 if i == 0 else 0), 100, 'plate', fontsize=7.5, color='#9a3412')
        ax.text(81 + wx, 78, 'wedge', fontsize=7.5, color='#9a3412', rotation=90)
        ax.text(0, -12, T[i], fontsize=8.3, va='top')
    fig.text(0.01, 0.97, 'Install, all from the chair side / front (nothing behind the seat back).   KEY: light = chair (existing)   orange = printed PETG (dark: back plate, light: wedge per angle)   grey = car seat back   hatched = car, no access', fontsize=9)
    fig.subplots_adjust(bottom=0.32, top=0.92, left=0.02, right=0.98, wspace=0.1)
    fig.savefig(os.path.join(OUT, fn), dpi=130); plt.close(fig)

OUT = os.path.join(HERE, '..', 'img')
section(0, 'back_section_0.png'); section(30, 'back_section_30.png'); steps('back_install_steps.png')
print('ok')
