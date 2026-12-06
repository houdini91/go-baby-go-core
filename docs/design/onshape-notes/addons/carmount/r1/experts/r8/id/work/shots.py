#!/usr/bin/env python3
"""ID r8 sketches. usage: shots.py hero|family|back|section   (one at a time, low memory)"""
import os, sys, glob
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import raster as RZ
import sdf8 as S
import parts as P

HERE = os.path.dirname(os.path.abspath(__file__)); MR = os.path.join(HERE, 'mesh_r'); OUT = os.path.dirname(HERE)
CH = os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/')
CHAIR = ['base', 'left_arm_rest', 'right_arm_rest', 'mid_back', 'top_back']
C_CH, C_PR, C_PR2, C_PR3, C_CAR = (0.88, 0.86, 0.82), (0.93, 0.52, 0.22), (0.98, 0.66, 0.36), (0.83, 0.42, 0.16), (0.62, 0.64, 0.67)
TAG = 'APPROXIMATE CONCEPT (ID sketch, SDF mesh) · chair = real CAD (l62) · car = ESTIMATE block'


def chair():
    return [RZ.load(CH + n + '.stl', 1000.0) for n in CHAIR]


def mr(n, move=(0, 0, 0)):
    return RZ.load(os.path.join(MR, n + '.stl'), 1.0, move)


def car_block(cut_x=-15.0, front=-30.0, back=180.0, top=-12.0):
    def f(p):
        seat = S.rbox(p, ((-175 + cut_x) / 2, (front + back) / 2, top - 30), ((cut_x + 175) / 2, (back - front) / 2, 30), 14)
        wall = S.rbox(p, ((-175 + cut_x) / 2, back + 10, 110), ((cut_x + 175) / 2, 10, 152), 6)
        return S.smin(seat, wall, 10)
    return P.build(f, (-176, front - 1, top - 61, cut_x + 1, back + 21, 263), 3.0)


def label(ax, to_px, p, text, dx, dy, color='#222'):
    q = to_px(np.array([p]))[0]
    ax.annotate(text, xy=(q[0], q[1]), xytext=(q[0] + dx, q[1] + dy), fontsize=10.5, color=color,
                arrowprops=dict(arrowstyle='-', lw=0.8, color='#333'), ha='left' if dx > 0 else 'right', va='center',
                bbox=dict(boxstyle='round,pad=0.25', fc='white', ec='#ccc', lw=0.6, alpha=0.93))
    ax.plot([q[0]], [q[1]], 'o', ms=3, color='#222')


def finish(fig, ax, img, title, out):
    ax.imshow(img); ax.set_axis_off()
    ax.set_title(title, loc='left', fontsize=13, fontweight='bold')
    ax.text(0.0, -0.01, TAG, transform=ax.transAxes, fontsize=9, color='#b3471d', va='top')
    fig.savefig(out, dpi=100, bbox_inches='tight'); plt.close(fig); print('wrote', out)


def hero():
    items = [(m, C_CH, i) for i, m in enumerate(chair())]
    n = 10
    for s in (1, -1):
        items += [(mr(f'runL_{s}'), C_PR, n), (mr(f'spoolR_{s}'), C_PR3, n + 1), (mr(f'spoolT_{s}'), C_PR3, n + 2)]; n += 3
    for k, c in (('key', C_PR3), ('spacer15', C_PR2), ('spacer30', C_PR), ('foot', C_PR2)):
        items.append((mr('stack_' + k), c, n)); n += 1
    items.append((car_block(), C_CAR, 99))
    img, to_px = RZ.render(items, az=62, el=-7, W=1500, Hh=1000)
    fig, ax = plt.subplots(figsize=(15, 10))
    ax.imshow(img)
    label(ax, to_px, (45 + 16, -78, -8), 'runner nose: ski-tip, R10, flows up into\nthe chair front — over air on purpose', -80, -90)
    label(ax, to_px, (45 + 16, 20, -10), 'runner (one per side): carries both chair M6,\npill keys click into the chair sockets', -60, 160)
    label(ax, to_px, (45 + 16, 150, -10), 'L tail (+60) reaches back into the gap the\nforward shift opened; spool station + zip tunnel', 30, 140)
    label(ax, to_px, (60, 172, 96), 'back spine: key + 15 + 30 spacer + two-lobe foot,\nreads as one bow; shadow-line joints', 40, -90)
    label(ax, to_px, (-100, -30, -20), 'car seat (ESTIMATE, near half cut away):\nchair 60 mm forward, front 60 mm over air', -40, 60)
    label(ax, to_px, (45, 54.5, -40), 'spools (inside the seat skin when\nassembled): rear + tail stations', 140, 40)
    finish(fig, ax, img, 'A "Runner + Spine": chair pushed 60 mm forward at 0°, seat in (one side of the car cut away)',
           os.path.join(OUT, 'id_A_hero_overhang.png'))


def family():
    parts = [('runS_1', C_PR, (-45, 0, 0), 'runner 0° (12 tall): stadium plan, R6 rounds,\narched belly = 2 lands on a bumpy seat', (-170, -60)),
             ('run20_1', C_PR, (-45 + 95, 0, 0), 'runner 20°: same plan + rounds; only the wedge\ngrows; pill-cornered window; nose R10', (-60, 170)),
             ('spoolR_1', C_PR3, (-45 + 185, -54.5 - 40, 10), 'spool: Ø40 boss, 45° cone shoulder (self-centres,\nprints boss-down), the SAME pill key on top', (60, 120)),
             ('stackx_key', C_PR3, (200, -120, -30), 'key: rides in the chair rail,\ncarries the wedge angle + front-lock nut', (-120, -110)),
             ('stackx_spacer15', C_PR2, (200, -120, -30), 'spacer 15', (-40, -150)),
             ('stackx_spacer30', C_PR, (200, -120, -30), 'spacer 30: pill keys + sockets,\nclick detent, shadow-line chamfer', (60, -150)),
             ('stackx_foot', C_PR2, (200, -120, -30), 'foot: two lobes, spot-faced\nself-tappers + pill zip slots', (130, -40))]
    items, cents = [], []
    for i, (n, c, mv, t, d) in enumerate(parts):
        m = mr(n, mv); items.append((m, c, i)); cents.append(m.bounding_box.centroid)
    img, to_px = RZ.render(items, az=50, el=24, W=1600, Hh=950, margin=120)
    fig, ax = plt.subplots(figsize=(16, 9.5)); ax.imshow(img)
    for (n, c, mv, t, d), p in zip(parts, cents): label(ax, to_px, p, t, *d)
    finish(fig, ax, img, 'The family: one plan shape (stadium), one key (pill 26×10, 20° draft), one boss style (spot-faced flush heads)',
           os.path.join(OUT, 'id_family.png'))


def back():
    fig, axs = plt.subplots(1, 2, figsize=(16, 8.2))
    for ax, which in zip(axs, ('A', 'B')):
        items = [(m, C_CH, i) for i, m in enumerate(chair())]
        if which == 'A':
            for j, (k, c) in enumerate((('key', C_PR3), ('spacer15', C_PR2), ('spacer30', C_PR), ('foot', C_PR2))):
                items.append((mr('stack_' + k), c, 20 + j))
        else:
            items += [(mr('twin_-34'), C_PR, 30), (mr('twin_34'), C_PR, 31)]
        img, to_px = RZ.render(items, az=212, el=16, W=900, Hh=900,
                               bounds=np.array([[-170, -95, -5], [170, 190, 300]]))
        ax.imshow(img); ax.set_axis_off()
        if which == 'A':
            ax.set_title('A (pick): ONE spine in the existing centre rail, a two-lobe foot\n1 front lock, 1 placement, self-squares; 2 contact lobes stop rocking',
                         loc='left', fontsize=11.5, fontweight='bold')
            label(ax, to_px, (60, 175, 96), 'foot lobes at x ±60:\n2 feet on an uneven seat back', 30, -110)
            label(ax, to_px, (0, 140, 40), 'spine: key + 15 + 30\n(lego layers, one M5 tie)', -60, 120)
        else:
            ax.set_title('B (runner-up): TWO slotted wedges (owner idea)\nneeds 2 rails in the base, 2 locks, 2 placements that can disagree',
                         loc='left', fontsize=11.5, fontweight='bold')
            label(ax, to_px, (34, 160, 40), 'two narrow wedges at x ±34:\nnear the rod channels (x ±59)', 40, 120)
    fig.text(0.01, 0.01, TAG, fontsize=9, color='#b3471d')
    out = os.path.join(OUT, 'id_back_1vs2.png'); fig.savefig(out, dpi=100, bbox_inches='tight'); print('wrote', out)


def section():
    from shapely.geometry import Polygon
    fig, axs = plt.subplots(1, 2, figsize=(17, 7.4))
    ch = chair()
    for ax, case in zip(axs, ('0', '20')):
        for x0, col, lw in ((45, '#7d7565', 1.2), (0, '#b0a898', 0.8)):
            for m in ch:
                s = m.section(plane_origin=(x0, 0, 0), plane_normal=(1, 0, 0))
                if s is None: continue
                for e in s.discrete:
                    ax.fill(e[:, 1], e[:, 2], fc='#e6e1d6' if x0 == 45 else 'none', ec=col, lw=lw, zorder=2 if x0 == 45 else 1)
        parts = ([('runL_1', C_PR), ('spoolR_1', C_PR3), ('spoolT_1', C_PR3)] if case == '0' else [('run20_1', C_PR)])
        for n, c in parts:
            s = mr(n).section(plane_origin=(45, 0, 0), plane_normal=(1, 0, 0))
            for e in s.discrete: ax.fill(e[:, 1], e[:, 2], fc=c, alpha=0.75, ec='#8a3b10', lw=1.3, ls='--', zorder=3)
        if case == '0':
            for k in ('key', 'spacer15', 'spacer30', 'foot'):
                s = mr('stack_' + k).section(plane_origin=(0.5, 0, 0), plane_normal=(1, 0, 0))
                if s is None: continue
                for e in s.discrete: ax.fill(e[:, 1], e[:, 2], fc=C_PR2, alpha=0.55, ec='#8a3b10', lw=1.0, ls='--', zorder=3)
            seat = Polygon([(-30, -12), (180, -12), (180, -70), (-30, -70)]).buffer(-14).buffer(14)
            ax.fill(*seat.exterior.xy, fc='#c9ccd0', ec='#555', lw=1, zorder=0); ax.fill([180, 200, 200, 180], [-70, -70, 260, 260], fc='#c9ccd0', ec='#555', zorder=0)
            ax.annotate('over air: 60 mm', xy=(-62, -30), fontsize=10, ha='center', color='#b3471d')
            ax.annotate('', xy=(-90, -22), xytext=(-30, -22), arrowprops=dict(arrowstyle='<->', color='#b3471d'))
            ax.annotate('the key carries the wedge angle\n(5° chair lean + tilt), not modelled', xy=(150, 30), xytext=(40, 120), fontsize=9.5, arrowprops=dict(arrowstyle='-', lw=0.7))
            ax.text(-80, 205, 'section x = 45 (bolt row), solid;\nback spine traced at x = 0, light', fontsize=10)
            ax.set_title('0°, chair 60 mm forward (60 over air)\nL runner tail + back spine both reach the seat back', loc='left', fontsize=11.5, fontweight='bold')
        else:
            import math
            t = math.tan(math.radians(20)); yy = np.array([-140, 100, 180])
            ax.plot(yy, -12 - (100 - yy) * t, color='#555', lw=2, zorder=0)
            ax.text(-120, -95, 'car seat line at 20° (ESTIMATE, chair frame)', fontsize=10, color='#555', rotation=20)
            ax.set_title('20°: same runner plan, only the wedge grows\n(81 mm at the nose); a pill-cornered window keeps it light', loc='left', fontsize=11.5, fontweight='bold')
        ax.set_aspect('equal'); ax.set_xlim(-140, 215); ax.set_ylim(-100, 260); ax.grid(alpha=0.15)
        ax.set_xlabel('y (mm, front ←)'); ax.set_ylabel('z (mm)')
    fig.text(0.01, 0.005, 'Chair: real CAD section (l62). Dashed orange: APPROXIMATE concept. Car: ESTIMATE.', fontsize=9, color='#b3471d')
    out = os.path.join(OUT, 'id_section_side.png'); fig.savefig(out, dpi=100, bbox_inches='tight'); print('wrote', out)


if __name__ == '__main__':
    globals()[sys.argv[1]]()
