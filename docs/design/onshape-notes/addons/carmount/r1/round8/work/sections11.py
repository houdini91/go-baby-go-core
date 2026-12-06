#!/usr/bin/env python3
"""page11 'How the back gap is bridged': side sections at the car centreline (x 0) through the back spine, by placement,
from the REAL chair (l62) posed by build11.place() in the Jeep ESTIMATE shell. Plus the foot close-up on a raked, uneven
seat back. Writes page11/img/gap_matrix.png, gap_foot.png and round8/work/gap11.json."""
import json, math, os, sys
import numpy as np, trimesh
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build11 as B
import kit8 as KT
K = KT.K; P = B.P
IMG = os.path.abspath(os.path.join(HERE, '../../page11/img'))
COL = dict(chair='#eee8dc', chair_e='#8a8478', mod='#8e3fd6', part='#e8772e', part_e='#7a3410', car='#9ea3a8', seat='#80858c', screw='#5d646d')
CASES = [('flush, 0°', 0, 0.0, False), ('30 mm forward, 0°', 0, 30.0, False), ('60 mm forward, 0°', 0, 60.0, False),
         ('flush, 10°', 10, 0.0, False), ('flush, 30°', 30, 0.0, False),
         ('30 mm forward, 10°', 10, 30.0, False), ('30 mm forward, 30°', 30, 30.0, False), ('cut-down seat base, 0°', 0, 11.0, True)]


def sec(m, x=0.0):
    s = m.section(plane_origin=(x, 0, 0), plane_normal=(1, 0, 0))
    if s is None: return []
    return [np.asarray(e)[:, 1:] for e in s.discrete]


def fill(ax, m, fc, ec, lw=0.8, x=0.0, z=2, ls='-', alpha=1.0):
    for e in sec(m, x):
        ax.add_patch(MPoly(e, closed=True, fc=fc, ec=ec, lw=lw, zorder=z, ls=ls, alpha=alpha))


def draw(ax, title, theta, fwd, cut):
    M, info, items = B.scene('M', theta, fwd, hardware=False)
    C = B.ctx('M')
    car = P.MESHES['car_M_out' if cut else 'car_M_body']; seat = P.MESHES['seat_M']
    fill(ax, car, COL['car'], '#6b7078', z=1); fill(ax, seat, COL['seat'], '#50555c', z=1)
    for n in B.CHAIR_SET:
        m = P.MESHES['chair_' + n].copy(); m.apply_transform(M)
        if n == 'base_hl8':
            fill(ax, m, COL['mod'], COL['mod'], lw=0.6, z=3)
        else:                                      # chair cut just beside the rail (x 22) so its wall reads whole
            fill(ax, m, COL['chair'], COL['chair_e'], lw=0.6, z=2.5, x=22.0)
    lab = {}
    for nm, m, kind, grp in items:
        if grp == 'spine':
            fill(ax, m, COL['part'], COL['part_e'], lw=0.7, z=4)
            b = m.bounds; lab[nm] = ((b[0, 1] + b[1, 1]) / 2, b[1, 2])
        elif grp in ('runner', 'spool'):
            fill(ax, m, COL['part'], COL['part_e'], lw=0.6, x=-45.0, z=2, alpha=0.35)
    # screws (lines): front lock from the child face into the key nut (w +20), tack (w -16) and stack (w 0) to the seat back
    if info.get('seq') is not None:
        SM = B.stack_to_car(info); u0 = -6.0
        def pt(u, w): q = SM @ np.array([u, 0, w, 1.0]); return q[1], q[2]
        D = info['stack']
        for w, u1, c, lw in ((0.0, D + 9, COL['screw'], 2.2), (K['tack_w'], D + K['foot_t'] + 4.5, '#2b2f36', 1.6)):
            a, b = pt(u0, w), pt(u1, w); ax.plot([a[0], b[0]], [a[1], b[1]], color=c, lw=lw, zorder=6, solid_capstyle='round')
        # front lock: from the chair's child face through the rail floor into the nut (perpendicular to the rear plane)
        s_lock = B.SPINE_S + 20.0
        pa = M @ np.array([0, B.yrp(s_lock) - 23.0, s_lock, 1.0]); pb = M @ np.array([0, B.yrp(s_lock) + 2.0, s_lock, 1.0])
        ax.plot([pa[1], pb[1]], [pa[2], pb[2]], color='#1f2328', lw=2.4, zorder=6, solid_capstyle='round')
        ax.annotate('front lock', xy=(pa[1], pa[2]), xytext=(pa[1] + 60, pa[2] + 40), fontsize=8.5, color='#333',
                    arrowprops=dict(arrowstyle='-', lw=0.6, color='#555'), zorder=9)
    # labels
    seq = info.get('seq') or []
    txt = 'key ' + ('thick' if info.get('key_add') else 'thin') + (' + ' + ' + '.join(str(t) for t in seq) if seq else '') + ' + foot'
    gap = info['G_top']
    yk, zk = info['y_kr'], info['z_c']
    ax.annotate('', xy=(0, zk + 58), xytext=(yk + K['key_t_min'] + (info.get('key_add') or 0), zk + 58),
                arrowprops=dict(arrowstyle='<->', lw=1.0, color='#9a3412'), zorder=8)
    ax.text(2, zk + 66, f'gap {gap:.0f} mm', ha='left', fontsize=10.5, color='#9a3412', fontweight='bold', zorder=9,
            bbox=dict(boxstyle='round,pad=0.2', fc='white', ec='none', alpha=0.85))
    ax.text(0.02, 0.03, txt, transform=ax.transAxes, fontsize=9.5, color='#222', zorder=9,
            bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='#ccc', lw=0.6))
    ok = info['covered'] and (info['stack'] or 0) <= 44
    note = '' if ok else ('  · 6 foot screws' if info['covered'] else '  · NOT COVERED')
    ax.set_title(title + note, loc='left', fontsize=11, fontweight='bold', color='#1d1d1b' if ok else '#9a3412')
    ax.set_xlim(-20, 250); ax.set_ylim(zk - 125, zk + 150); ax.set_aspect('equal'); ax.axis('off')
    ax.text(-17, zk + 90, 'seat back' if not cut else 'car wall', rotation=90, fontsize=8.5, color='#444', va='bottom')
    return dict(case=title, theta=theta, fwd=fwd, cut=cut, gap_top=gap, stack=info['stack'], key_add=info['key_add'],
                seq=seq, residual=info['residual'], covered=info['covered'], o=info['o'], screws=4 if (info['stack'] or 0) <= 44 else 6)


def matrix():
    fig, axs = plt.subplots(2, 4, figsize=(18, 10.6))
    out = []
    for ax, (t, th, fwd, cut) in zip(axs.ravel(), CASES):
        out.append(draw(ax, t, th, fwd, cut)); print(out[-1])
    fig.text(0.01, 0.01, 'Side sections at the car centreline. Chair: real CAD (l62). Spine and runners (faint, at x 45): concept shapes. '
             'Jeep: ESTIMATE shell (vertical seat back). Gap = chair back to seat back at the key top. Purple = chair change (rail).', fontsize=9, color='#9a3412')
    fig.tight_layout(rect=(0, 0.025, 1, 1), h_pad=2.5); fig.savefig(os.path.join(IMG, 'gap_matrix.png'), dpi=90); plt.close(fig)
    json.dump(out, open(os.path.join(HERE, 'gap11.json'), 'w'), indent=1, default=float)


def coverage():
    """every 5 mm of forward placement, every angle, 3 cars: the stack choice, and where 2x needs 6 screws / is not covered"""
    rows = []
    for key in ('S', 'M', 'L'):
        for th in (0, 10, 20, 30):
            for fwd in range(0, 101, 10):
                M, info = B.place(key, th, float(fwd))
                st = info['stack']
                ok = info['covered']
                sp_ok = all(8 <= Y <= info['D_seat'] - 40 for (X, Y, Z) in info['spools'])
                rows.append(dict(car=key, theta=th, fwd=fwd, o=info['o'], room=info['room'], stack=st, key_add=info['key_add'], spools_on_seat=sp_ok,
                                 screws=(4 if (st or 0) <= 44 else 6) if ok else None, covered=ok,
                                 o_ok=info['o'] <= {0: 66, 10: 64, 20: 66, 30: 66}[th] and sp_ok))
    json.dump(rows, open(os.path.join(HERE, 'coverage11.json'), 'w'), indent=1, default=float)
    for key in ('S', 'M', 'L'):
        for th in (0, 10, 20, 30):
            r = [x for x in rows if x['car'] == key and x['theta'] == th]
            print(key, th, 'fwd ok (stack + o):', [x['fwd'] for x in r if x['covered'] and x['o_ok']], ' 6-screw:', [x['fwd'] for x in r if x['screws'] == 6])


def foot_detail():
    fig, axs = plt.subplots(1, 2, figsize=(14, 6.2))
    # left: plan section through the foot at the key height on an uneven seat back (bumps +-3)
    ax = axs[0]
    xs = np.linspace(-110, 110, 300); sb = 2.2 * np.sin(xs / 23.0) + 1.5 * np.cos(xs / 9.0) - 0.0004 * xs ** 2 * 3
    ax.fill_between(xs, sb - 30, sb, color=COL['seat'], zorder=1); ax.plot(xs, sb, color='#50555c', lw=1)
    ff = KT.foot_outline()
    lob = [(-75, -45), (-45, -15), (15, 45), (45, 75)]
    y_contact = max(np.interp(-60, xs, sb), np.interp(60, xs, sb))
    yb = max(sb[(np.abs(xs) > 45) & (np.abs(xs) < 75)])
    from shapely.geometry import box as sbox
    foot = [(-75, yb), (75, yb), (75, yb + 14), (-75, yb + 14)]
    ax.add_patch(MPoly(foot, closed=True, fc=COL['part'], ec=COL['part_e'], lw=1, zorder=3))
    ax.add_patch(MPoly([(-20, yb + 14), (20, yb + 14), (20, yb + 14 + 22), (-20, yb + 14 + 22)], closed=True, fc=COL['part'], ec=COL['part_e'], lw=1, zorder=3))
    ax.add_patch(MPoly([(-20, yb + 36), (20, yb + 36), (20, yb + 46), (-20, yb + 46)], closed=True, fc='#f2a36a', ec=COL['part_e'], lw=1, zorder=3))
    for x in (-60, 60):
        ax.plot([x, x], [yb + 14, np.interp(x, xs, sb) - 14], color=COL['screw'], lw=3, zorder=4)
    ax.fill_between(xs, sb, np.minimum(yb, sb + 3.0), where=(np.abs(xs) > 42) & (np.abs(xs) < 78), color='#2b2c2e', alpha=0.85, zorder=2)
    ax.annotate('2 lobes 120 apart = 2 contacts:\nno rocking on a bumpy seat back', xy=(60, yb), xytext=(5, yb - 32), fontsize=10, arrowprops=dict(arrowstyle='-', lw=0.7))
    ax.annotate('optional 3 mm rubber\nfills the bumps under the lobes', xy=(-60, yb - 1.5), xytext=(-108, yb + 30), fontsize=10, arrowprops=dict(arrowstyle='-', lw=0.7))
    ax.annotate('self-tappers pull each lobe\nonto the seat back (2–3 per lobe)', xy=(-60, yb + 8), xytext=(-108, yb + 62), fontsize=10, arrowprops=dict(arrowstyle='-', lw=0.7))
    ax.text(-15, yb + 50, 'layer + key\n(to the chair)', fontsize=9.5)
    ax.set_title('Plan view (from above), at the foot: uneven seat back', loc='left', fontsize=12, fontweight='bold')
    ax.set_xlim(-115, 115); ax.set_ylim(yb - 40, yb + 85); ax.set_aspect('equal'); ax.axis('off')
    # right: side section, raked seat back (6 deg) at 30 deg tilt: the key is printed with the measured rake
    ax = axs[1]
    rake, th = 6.0, 30.0
    r = math.radians(rake); Lr = math.radians(5 + th)
    t = np.array([-math.sin(r), math.cos(r)]); n = np.array([math.cos(r), math.sin(r)])          # seat-back face up / normal to the chair
    zz = np.array([-10.0, 170.0])
    face = np.array([[0 + z * t[0] / t[1], z] for z in zz])
    ax.add_patch(MPoly([face[0], face[1], face[1] - [30, 0], face[0] - [30, 0]], closed=True, fc=COL['seat'], ec='#50555c', zorder=1))
    o = np.array([85 * t[0] / t[1], 85.0])
    def quad(u0, u1, h, fc):
        pts = [o + n * u0 - t * h / 2, o + n * u1 - t * h / 2, o + n * u1 + t * h / 2, o + n * u0 + t * h / 2]
        ax.add_patch(MPoly(pts, closed=True, fc=fc, ec=COL['part_e'], zorder=3))
    quad(0, 14, 90, COL['part']); quad(14, 36, 66, COL['part'])
    tc = np.array([-math.sin(Lr), math.cos(Lr)])
    p_top = o + n * 40 + t * 33
    A = np.c_[n, -tc]; lam = np.linalg.solve(A, p_top - (o + n * 36 - t * 33))
    q_bot = o + n * 36 - t * 33 + n * lam[0]
    ax.add_patch(MPoly([o + n * 36 + t * 33, o + n * 36 - t * 33, q_bot, p_top], closed=True, fc='#f2a36a', ec=COL['part_e'], zorder=3))
    ax.plot([p_top[0] + tc[0] * 80, q_bot[0] - tc[0] * 70], [p_top[1] + tc[1] * 80, q_bot[1] - tc[1] * 70], color=COL['chair_e'], lw=3, zorder=2)
    ax.text(q_bot[0] + 30, q_bot[1] - 20, f'chair back\n(5° + {th:.0f}° tilt)', fontsize=10)
    ax.annotate(f'key wedge printed for\n{5 + th:.0f}° − {rake:.0f}° rake = {5 + th - rake:.0f}°\n(measure the rake once)', xy=((p_top + q_bot) / 2 - n * 8), xytext=(q_bot[0] + 25, q_bot[1] + 75),
                fontsize=10, arrowprops=dict(arrowstyle='-', lw=0.7))
    ax.annotate('foot square to the seat back\n(layers and foot never change)', xy=(o + n * 7 - t * 40), xytext=(o[0] + 10, o[1] - 85), fontsize=10, arrowprops=dict(arrowstyle='-', lw=0.7))
    ax.text(face[1][0] - 28, 150, f'seat back,\nraked {rake:.0f}°', fontsize=9.5, color='#fff')
    ax.set_title('Side section: raked seat back at 30° tilt', loc='left', fontsize=12, fontweight='bold')
    ax.set_xlim(-50, 190); ax.set_ylim(-10, 175); ax.set_aspect('equal'); ax.axis('off')
    fig.text(0.01, 0.01, 'Sketch (concept shapes). The ESTIMATE car shells have a vertical seat back; real seat backs are raked and bumpy.', fontsize=9, color='#9a3412')
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(os.path.join(IMG, 'gap_foot.png'), dpi=90); plt.close(fig)


if __name__ == '__main__':
    job = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if job in ('all', 'matrix'): matrix()
    if job in ('all', 'coverage'): coverage()
    if job in ('all', 'foot'): foot_detail()
