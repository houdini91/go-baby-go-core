#!/usr/bin/env python3
"""Lane A: one picture per owner decision (lead 7 Dec). Real sections of the round-13 geometry (d13 at the #23 head: cap15, explicit
membrane, D-cm-054 bore fill) with the repo chair STLs (r1/meshes/stl_l62) and the ESTIMATE car shells. Numbers are read from
../proofs13_l.json, never typed in. Plain-word labels, mm, the limit in red. 1200 x 800 PNG, white background.

    <venv>/bin/python docs/design/onshape-notes/addons/carmount/r1/round13/work/pictures13.py [small_car] [tilt_fit] [mount_pinch] [seat_edge] [OUT=<dir>]

OUT defaults to <work folder of this clone>/../../pictures (outside git). Scratch goes to the session temp folder."""
import os, sys, json, math, types, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
for _a in sys.argv[1:]:
    if '=' in _a: os.environ[_a.split('=', 1)[0]] = _a.split('=', 1)[1]
ARGS = [a for a in sys.argv[1:] if '=' not in a]
try:
    import gl12
except Exception:
    sys.modules['gl12'] = types.ModuleType('gl12')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch, FancyArrowPatch
import d13
from d13 import *
from shapely.geometry.polygon import orient as _orient

TMP = os.path.join(tempfile.gettempdir(), 'gbg_r13l')
d13.C12 = os.path.join(TMP, 'cache', d13.LOCK_HOLES + '-m3'); os.makedirs(d13.C12, exist_ok=True); B.CACHE = d13.C12
ROOT = os.path.abspath(os.path.join(R1, '../../../../../..'))
OUT = os.environ.get('OUT') or os.path.normpath(os.path.join(ROOT, '..', '..', 'pictures'))
os.makedirs(OUT, exist_ok=True)
PL = json.load(open(os.path.join(HERE, '..', 'proofs13_l.json')))
P13 = PL['p13']
RED, GREY, BLUE, GREEN, DARK = '#d62728', '#9a9a9a', '#1f77b4', '#2ca02c', '#333333'
plt.rcParams.update({'font.size': 13, 'axes.titlesize': 15, 'figure.facecolor': 'white', 'axes.facecolor': 'white'})


# ---------------------------------------------------------------- drawing helpers
def sec(m, o, n, a1, a2):
    """mesh section by the plane (o, n) as shapely polygons in the 2D axes (a1, a2) (unit vectors)"""
    s = m.section(plane_origin=o, plane_normal=n)
    if s is None: return []
    p2, T = s.to_planar()
    a1, a2 = np.asarray(a1, float), np.asarray(a2, float)
    def pj(c):
        c = np.asarray(c); P3 = trimesh.transform_points(np.c_[c, np.zeros(len(c))], T); return np.c_[P3 @ a1, P3 @ a2]
    out = []
    for pg in p2.polygons_full:
        try: out.append(Polygon(pj(pg.exterior.coords), [pj(h.coords) for h in pg.interiors]).buffer(0))
        except Exception: pass
    return [g for g in out if not g.is_empty]


def fill(ax, pgs, **kw):
    for pg in (pgs if isinstance(pgs, (list, tuple)) else [pgs]):
        gs = [pg] if pg.geom_type == 'Polygon' else list(getattr(pg, 'geoms', []))
        for g in gs:
            if g.is_empty or g.geom_type != 'Polygon': continue
            g = _orient(g, 1.0)
            verts, codes = [], []
            for ring in [g.exterior] + list(g.interiors):
                c = np.asarray(ring.coords); verts += c.tolist(); codes += [MPath.MOVETO] + [MPath.LINETO] * (len(c) - 2) + [MPath.CLOSEPOLY]
            ax.add_patch(PathPatch(MPath(verts, codes), **kw))


def proj_union(m, i, j):
    """silhouette of a (small) mesh projected onto coordinates (i, j)"""
    tris = [Polygon(t[:, [i, j]]) for t in m.triangles]
    tris = [t for t in tris if t.area > 1e-4]
    return unary_union(tris).buffer(0) if tris else Polygon()


def finish(fig, name):
    p = os.path.join(OUT, name); fig.savefig(p, dpi=100, facecolor='white'); plt.close(fig); print('wrote', name, flush=True); return p


# ================================================================ 1. small car (DEV-2)
def small_car():
    rows = {r['pos']: r for r in P13['chin13']['rows']}
    f0, M0, info = fwd0_for('S', 0); o0 = info['o']; ye = -90.0 + o0
    run = runner12_side(0, int(math.ceil(o0)), 1)
    ch = chair12()['plain']
    B.ctx('S'); seat = tf(P.MESHES['seat_S'], np.linalg.inv(M0))
    fig, axs = plt.subplots(1, 2, figsize=(12, 8), sharey=True)
    for ax, p in zip(axs, (0, 25)):
        chp = ch.copy(); chp.apply_translation((0, -p, 0))
        o, n, a1, a2 = (XR, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
        fill(ax, sec(seat, o, n, a1, a2), facecolor='#e8e2d4', edgecolor='#b8ad94', lw=1)
        fill(ax, sec(run, o, n, a1, a2), facecolor='#9ecae1', edgecolor=BLUE, lw=1)
        fill(ax, sec(chp, o, n, a1, a2), facecolor='#d9d9d9', edgecolor=DARK, lw=1)
        front = -90.0 - p; over = ye - front
        ax.axvline(ye, color=DARK, ls=':', lw=1.2); ax.text(ye + 2, -55, 'car seat\nfront edge', fontsize=12)
        ax.annotate('', xy=(front, 30), xytext=(ye, 30), arrowprops=dict(arrowstyle='<->', lw=1.6))
        ax.text((front + ye) / 2, 33, f'seat hangs out {over:.0f} mm\npast the car seat', ha='center', fontsize=12)
        ax.add_patch(FancyArrowPatch((front + 2, 75), (front + 2, 22), arrowstyle='-|>', mutation_scale=22, color=RED, lw=2.5))
        ax.text(front + 5, 66, 'hard-stop load\nat the front edge', color=RED, fontsize=12)
        r = rows[p]; ok = r['margin'] >= 2
        ax.text(0.03, 0.05, f"strength {r['margin']:.2f}x  (needs 2x)\nkinder model (load at the pivot): {r['pivot_model']:.1f}x",
                transform=ax.transAxes, fontsize=14, color=(DARK if ok else RED), fontweight='bold',
                bbox=dict(facecolor='white', edgecolor=(GREEN if ok else RED), lw=2))
        ax.set_title(f"Small car, chair at position {'0 (pushed back)' if p == 0 else '+25 (25 mm forward)'}")
        ax.set_xlim(-130, 40); ax.set_ylim(-90, 95); ax.set_aspect('equal'); ax.set_xlabel('front  <-   mm   ->  back')
    axs[0].set_ylabel('mm (up)')
    fig.suptitle('DEV-2: small car, chair front edge over the car seat (side cut through the runner)', fontsize=16)
    fig.text(0.5, 0.01, 'grey = chair seat pan (car-ready base), blue = runner, beige = car seat (estimate). Red text = below the 2x rule.',
             ha='center', fontsize=12)
    fig.tight_layout(rect=(0, 0.04, 1, 0.95))
    return finish(fig, 'small_car.png')


# ================================================================ 2. fit table (tilt in each car)
def tilt_fit():
    rows = {(r['car'], r['theta'], r['pos']): r for r in P13['carbody']['rows']}
    allowed = P13['fit_table']['allowed_tilts']
    names = {'S': 'small car', 'M': 'medium car (Jeep)', 'L': 'large car (Dune)'}
    fig, axs = plt.subplots(3, 3, figsize=(12, 8))
    for i, key in enumerate(('S', 'M', 'L')):
        B.ctx(key); body = P.MESHES[f'car_{key}_body']; seat = P.MESHES[f'seat_{key}']
        for j, th in enumerate((0, 15, 30)):
            ax = axs[i, j]
            info, items = scene12(key, th, 0, hardware=False, spools=False)
            Mc = info['Mc']
            o, n, a1, a2 = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
            fill(ax, sec(body, o, n, a1, a2), facecolor='#f0f0f0', edgecolor=GREY, lw=0.8)
            fill(ax, sec(seat, o, n, a1, a2), facecolor='#e8e2d4', edgecolor='#b8ad94', lw=0.8)
            for n_, m, k, g in items:
                if g in ('spine', 'key'): fill(ax, sec(m, o, n, a1, a2), facecolor='#9ecae1', edgecolor=BLUE, lw=0.6)
            ov = []
            for part in ('base', 'mid_back', 'top_back', 'left_wing', 'right_wing', 'left_arm_rest', 'right_arm_rest'):
                cm = tf(P.MESHES['chair_' + part], Mc)
                fill(ax, sec(cm, o, n, a1, a2), facecolor='#d9d9d9', edgecolor=DARK, lw=0.6)
                try:
                    im = to_tm(to_mf(cm) ^ to_mf(body))
                    if im.volume > 1.0: ov.append(proj_union(im, 1, 2))
                except Exception:
                    pass
            if ov: fill(ax, unary_union(ov), facecolor=RED, edgecolor=RED, alpha=0.85)
            r = rows.get((key, th, 0)); ok = th in allowed.get(key, [])
            txt = 'fits' if ok else f"chair hits the body ({r['overlap_body_mm3'] / 1000:.0f} cm³)" if r and r['overlap_body_mm3'] > 1 else 'does not fit (at +25)'
            ax.set_title(f"{names[key]}, {th}°\n{txt}", fontsize=12, color=(GREEN if ok else RED), fontweight='bold')
            ax.set_aspect('equal'); ax.axis('off')
            ax.set_xlim(-60, 420); ax.set_ylim(-10, 600)
    fig.suptitle('Fit table: which tilt fits in which car\n(side cut through the middle; red = chair inside the car body)', fontsize=15)
    fig.text(0.5, 0.035, f"Allowed: small car {allowed.get('S')}°, Jeep {allowed.get('M')}°, Dune {allowed.get('L')}° (a tilt must fit at position 0 and +25).",
             ha='center', fontsize=12)
    fig.text(0.5, 0.008, 'Grey = chair, blue = back stack and key, light = car shell and seat (estimates: measure the real cars).', ha='center', fontsize=12)
    fig.tight_layout(rect=(0, 0.06, 1, 0.92))
    return finish(fig, 'tilt_fit.png')


# ================================================================ 3. pinch while mounting (DEV-5)
def _near(moving, fixed, d=5.0, n=20000, keep=None):
    pts, _ = trimesh.sample.sample_surface_even(moving, n, seed=3)
    if keep is not None: pts = pts[keep(pts)]
    pq = trimesh.proximity.ProximityQuery(fixed)
    dist = np.concatenate([pq.on_surface(pts[i:i + 5000])[1] for i in range(0, len(pts), 5000)]) if len(pts) else np.zeros(0)
    return pts[dist < d]


def mount_pinch():
    import proofs13 as Pr
    pin = PL['pinch_l']
    def keep_chair(P_):                    # the lead's rule (KEEP_RULE): drop the enclosed channel interior and the bolt-filled holes
        x, y, z = P_[:, 0], P_[:, 1], P_[:, 2]
        return eval(Pr.KEEP_RULE)
    fig = plt.figure(figsize=(12, 8))
    # (a) drop: plan from below, chair frame
    ax = fig.add_axes([0.07, 0.10, 0.42, 0.74])
    ch = chair12()['plain']; rr = runner12_side(0, 0, 1); rl = runner12_side(0, 0, -1)
    o, n, a1, a2 = (0, 0, 0.5), (0, 0, 1), (1, 0, 0), (0, 1, 0)
    fill(ax, sec(ch, o, n, a1, a2), facecolor='#e6e6e6', edgecolor=DARK, lw=0.8)
    for arm in ('left_arm_rest', 'right_arm_rest'):
        fill(ax, sec(P.MESHES['chair_' + arm], (0, 0, 0.5), n, a1, a2), facecolor='#e6e6e6', edgecolor=DARK, lw=0.8)
    for r_ in (rr, rl): fill(ax, sec(r_, (0, 0, -2.0), n, a1, a2), facecolor='#9ecae1', edgecolor=BLUE, lw=0.8, alpha=0.8)
    pts = _near(ch, trimesh.util.concatenate([rr, rl]), keep=keep_chair)
    pts = pts[pts[:, 2] < 2.0]
    ax.scatter(pts[:, 0], pts[:, 1], s=3, color=RED)
    for arm in ('left_arm_rest', 'right_arm_rest'):
        c = P.MESHES['chair_' + arm].bounds.mean(0)
        ax.plot(c[0], c[1] - 40, marker='*', ms=26, color=GREEN, mec='k')
    ax.text(0, 175, 'green stars = "hold here" marks on the arm rests\n(position to be set in CAD)', ha='center', fontsize=12, color=GREEN)
    d0 = pin.get('0 drop: chair base onto the runners', {}).get('rows', [{}])[0].get('value')
    ax.set_title(f'1. Lowering the chair onto the runners (seen from below)\nred = faces closing under 5 mm: {d0:.0f} mm²', fontsize=13)
    ax.set_aspect('equal'); ax.set_xlim(-185, 185); ax.set_ylim(-110, 200); ax.set_xlabel('mm (left-right)'); ax.set_ylabel('front  <-  mm  ->  back')
    # (b) slide to the stop and (c) stack: side cut in the car (Jeep, 0 deg)
    info, items = scene12('M', 0, 25, hardware=False, spools=False)
    spine = [m for n_, m, k, g in items if g == 'spine']; key = [m for n_, m, k, g in items if g == 'key'][0]
    o, n, a1, a2 = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
    bx = fig.add_axes([0.53, 0.52, 0.45, 0.36])
    for m in spine: fill(bx, sec(m, o, n, a1, a2), facecolor='#9ecae1', edgecolor=BLUE, lw=0.6)
    fill(bx, sec(key, o, n, a1, a2), facecolor='#d9d9d9', edgecolor=DARK, lw=0.6)
    kp = _near(key, trimesh.util.concatenate(spine), n=15000)
    kp = kp[np.abs(kp[:, 0]) < 20]
    bx.scatter(kp[:, 1], kp[:, 2], s=4, color=RED)
    ks = [pin.get(f'{t} slide 50 to the stop: key', {}).get('rows', [{}])[0].get('value') for t in (0, 30)]
    cs = pin.get('0 slide 50 to the stop: chair', {}).get('rows', [{}])[0].get('value')
    bx.set_title(f'2. Sliding back to the stop: key onto the stack\nred = closing under 5 mm: key {ks[0]:.0f} / {ks[1]:.0f}, chair {cs:.0f} mm²', fontsize=13)
    bx.set_aspect('equal'); bx.axis('off')
    sb = unary_union([g for m in spine for g in sec(m, o, n, a1, a2)]).bounds; kb = unary_union(sec(key, o, n, a1, a2)).bounds
    bx.text(sb[0], sb[1] - 4, 'back stack (on the car seat back)', fontsize=11, color=BLUE, va='top')
    bx.text(kb[2] + 3, (kb[1] + kb[3]) / 2, 'key\n(moves with\nthe chair)', fontsize=11, color=DARK, va='center', ha='left')
    cx = fig.add_axes([0.53, 0.08, 0.45, 0.36])
    lay = [m for n_, m, k, g in items if n_ == 'layer25'][0]; foot = [m for n_, m, k, g in items if n_ == 'foot'][0]
    up = lay.copy(); up.apply_translation((0, 0, 35))
    fill(cx, sec(foot, o, n, a1, a2), facecolor='#9ecae1', edgecolor=BLUE, lw=0.6)
    fill(cx, sec(up, o, n, a1, a2), facecolor='none', edgecolor=DARK, lw=1.2, ls='--')
    fill(cx, sec(lay, o, n, a1, a2), facecolor='#d9d9d9', edgecolor=DARK, lw=0.6, alpha=0.6)
    lp = _near(lay, foot, n=15000); lp = lp[np.abs(lp[:, 0]) < 25]
    cx.scatter(lp[:, 1], lp[:, 2], s=4, color=RED)
    st = pin.get('stack: layer 25 slides down 60 onto the foot', {}).get('rows', [{}])[0].get('value')
    cx.annotate('', xy=(float(up.bounds.mean(0)[1]), float(lay.bounds[1][2]) + 2), xytext=(float(up.bounds.mean(0)[1]), float(up.bounds[1][2]) + 2),
                arrowprops=dict(arrowstyle='-|>', lw=1.8))
    cx.set_title(f'3. A layer slid down onto the foot (dashed = before)\nred = closing under 5 mm: {st:.0f} mm²', fontsize=13)
    cx.set_aspect('equal'); cx.axis('off')
    fb = unary_union(sec(foot, o, n, a1, a2)).bounds; lb = unary_union(sec(lay, o, n, a1, a2)).bounds
    cx.text(fb[0] - 3, (fb[1] + fb[3]) / 2, 'foot', fontsize=11, color=BLUE, ha='right')
    cx.text(lb[2] + 3, (lb[1] + lb[3]) / 2, '25 mm layer', fontsize=11, color=DARK)
    fig.suptitle('DEV-5: where fingers can be pinched while mounting (the rule: nothing may close under 5 mm)', fontsize=16)
    fig.text(0.5, 0.015, 'Proposed rule of use: child out of the chair, the adult holds the arm rests at the marks, the stack is built before the chair goes on.',
             ha='center', fontsize=12)
    return finish(fig, 'mount_pinch.png')


# ================================================================ 4. seat-pan front edge (DEV-3)
def seat_edge():
    pan = P13['pan_overhang']; rows = pan['rows']
    lab = [k for k in rows[0] if k.startswith('round13')][0]
    r = min(rows, key=lambda q: q[lab]['half']['margin'])
    y = r['section_y']; ch = chair12()['plain']; raw = P.MESHES['chair0_base']
    fig, axs = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    for ax, (m, title) in zip(axs, ((ch, 'car-ready chair (with the mount)'), (raw, "today's chair"))):
        pg = sec(m, (0, y, 0), (0, 1, 0), (1, 0, 0), (0, 0, 1))
        fill(ax, pg, facecolor='#d9d9d9', edgecolor=DARK, lw=1)
        for s in (1, -1):
            ax.add_patch(FancyArrowPatch((s * XR, 70), (s * XR, 23), arrowstyle='-|>', mutation_scale=24, color=RED, lw=2.5))
        ax.text(XR + 4, 42, 'new load:\nhard stop over\nthe runner nose', color=RED, fontsize=12)
        ax.axvline(0, color=GREY, ls=':', lw=1)
        ax.set_title(title); ax.set_aspect('equal'); ax.set_xlim(-170, 170); ax.set_ylim(-8, 80); ax.set_ylabel('mm (up)')
    axs[1].set_xlabel('mm (left-right)')
    hm, pv = r[lab]['half']['margin'], r[lab]['pivot_model_margin']
    car = {'S': 'small car', 'M': 'Jeep', 'L': 'Dune'}[r['car']]
    fig.text(0.5, 0.10, f"Same cross-section in both: the mount adds no cut here.\n"
             f"(Cut {abs(y):.0f} mm behind the front edge; worst case {car}, {r['theta']}°.)\n"
             f"Strength under the new load: {hm:.2f}x on the strict model (needs 2x), {pv:.1f}x if the load sits at the pivot.",
             ha='center', fontsize=13, color=RED, fontweight='bold')
    fig.suptitle('DEV-3: seat-pan front edge at position +25 (cross-section through the pan)', fontsize=16)
    fig.text(0.5, 0.03, 'The section is unchanged, but this load case is new: today nothing pushes here. Owner decision.', ha='center', fontsize=13)
    fig.tight_layout(rect=(0, 0.21, 1, 0.95), h_pad=2.5)
    return finish(fig, 'seat_edge.png')


# ================================================================ 5. small-car chin round (DEV-6, #27 review 8 Dec)
def s0_chin():
    """side cut through the S0 runner (chair at 0, small car) with the leg band, and a cross-cut through the chin tip: d13's
    round vs what the CAD (FeatureScript) builds (one R4 for the whole outer loop) vs the rule R8."""
    f0, M0, info = fwd0_for('S', 0); o0 = info['o']; ye = -90.0 + o0
    run = runner12_side(0, int(math.ceil(o0)), 1)
    ch = chair12()['plain']
    B.ctx('S'); seat = tf(P.MESHES['seat_S'], np.linalg.inv(M0))
    lo, hi = run.bounds
    xo, xb, zb = float(hi[0]), float(lo[0]), float(lo[2])                 # outboard face, inboard (bed) face, chin bottom
    fig = plt.figure(figsize=(12, 8))
    fig.suptitle('Small car: how round are the edges a child\'s legs can touch? (rule: 8 mm)', fontsize=16, y=0.985)
    lab = dict(fontsize=10.5, bbox=dict(facecolor='white', edgecolor=DARK, lw=0.8, pad=2))
    # ---- side view
    ax = fig.add_axes((0.07, 0.34, 0.53, 0.56))
    o, n, a1, a2 = ((xo + xb) / 2, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
    ax.add_patch(plt.Rectangle((-150, -95), ye + 150, 95, facecolor='#fde0dd', edgecolor='none', zorder=0))
    ax.text(-147, -92, "legs hang here\n(in front of the car seat)", color=RED, fontsize=11, va='bottom')
    fill(ax, sec(seat, o, n, a1, a2), facecolor='#e8e2d4', edgecolor='#b8ad94', lw=1)
    fill(ax, sec(run, o, n, a1, a2), facecolor='#9ecae1', edgecolor=BLUE, lw=1)
    fill(ax, sec(ch, o, n, a1, a2), facecolor='#d9d9d9', edgecolor=DARK, lw=1)
    ax.axvline(ye, color=DARK, ls=':', lw=1.2); ax.text(ye + 2, -90, 'car seat\nfront edge', fontsize=11)
    for txt, xy, xyt in (('nose: 4 / 6.4 / 6.6', (-87, -5), (-148, 12)),
                         ('chin front: 4 / 6.0 / 8', (-79, -30), (-148, -30)),
                         ('chin tip: 4 / 5.7 / 8', (-64, zb), (-140, -70))):
        ax.annotate(txt, xy=xy, xytext=xyt, arrowprops=dict(arrowstyle='->', lw=1.2), **lab)
    ax.set_xlim(-150, 40); ax.set_ylim(-95, 45); ax.set_aspect('equal'); ax.set_xlabel('front  <-   mm   ->  back'); ax.set_ylabel('mm (up)')
    ax.set_title('Side view (cut through the runner), chair at position 0', fontsize=13)
    # ---- top view (cut at the chin's mid height)
    ax = fig.add_axes((0.64, 0.34, 0.34, 0.52))
    zc = -25.0
    ax.add_patch(plt.Rectangle((-110, xb - 15), ye + 110, (xo - xb) + 30, facecolor='#fde0dd', edgecolor='none', zorder=0))
    fill(ax, sec(run, (0, 0, zc), (0, 0, 1), (0, 1, 0), (1, 0, 0)), facecolor='#9ecae1', edgecolor=BLUE, lw=1)
    t = (zc + 52.0) / 46.0; yf = -70.0 - 18.0 * t                    # where today's CAD chin front crosses this height
    r4 = 4.0; th = np.linspace(math.pi / 2, math.pi, 20)
    fsp = [(ye, xo), (yf + r4, xo)] + [(yf + r4 + r4 * math.cos(a), xo - r4 + r4 * math.sin(a)) for a in th] + [(yf, xb + 1), (yf + 1, xb), (ye, xb)]
    ax.plot(*np.array(fsp).T, color=DARK, lw=2)
    ax.annotate('outer front corner:\n4 / 15 / 15', xy=(yf + 1.5, xo - 1.5), xytext=(-108, xo + 6), arrowprops=dict(arrowstyle='->', lw=1.2), **lab)
    ax.annotate('inner edge (print bed):\n1 / 1 / 1 (chamfer)', xy=(yf + 4, xb), xytext=(-108, xb - 13), arrowprops=dict(arrowstyle='->', lw=1.2), **lab)
    ax.text(ye - 1, xo + 12, 'outer side', ha='right', fontsize=10); ax.text(ye - 1, xb - 12, 'inner side', ha='right', fontsize=10)
    ax.set_xlim(-110, ye + 2); ax.set_ylim(xb - 17, xo + 17); ax.set_aspect('equal')
    ax.set_xlabel('front  <-   mm'); ax.set_title('Top view of the front end\n(blue = 3D model, black line = CAD today)', fontsize=12)
    # ---- key and options
    fig.text(0.04, 0.2, 'Labels: edge round in mm = CAD today / 3D model / best possible. Rule: 8 mm where legs touch.\n'
             'Why not 8 everywhere: the nose is only 10 mm deep, and the inner face prints flat on the bed.', fontsize=11, color=RED)
    opts = [('A. Accept as built.', 'CAD 4 mm, bed edge 1 mm. Cost: nothing (small car is position 0 only).'),
            ('B. Reshape the chin.', '8 mm on chin tip + front; nose stays 6.5, bed edge 1 mm. Cost: new CAD method, fit check, 1-2 tests.'),
            ('C. Cover it.', 'Soft sleeve or pad over the chin for the small car. Cost: no CAD, one shopping-list item.')]
    for i, (h, d) in enumerate(opts):
        fig.text(0.04, 0.155 - i * 0.04, h, fontsize=12, fontweight='bold'); fig.text(0.255, 0.155 - i * 0.04, d, fontsize=11)
    fig.text(0.04, 0.008,'Recommended: C, with the CAD as built. Only C covers every edge a leg can touch,\n'
             'including the bed edge that no reshape can round.', fontsize=12, fontweight='bold', color=GREEN)
    return finish(fig, 's0_chin.png')


if __name__ == '__main__':
    for nm in (ARGS or ['small_car', 'tilt_fit', 'mount_pinch', 'seat_edge']):
        {'small_car': small_car, 'tilt_fit': tilt_fit, 'mount_pinch': mount_pinch, 'seat_edge': seat_edge, 's0_chin': s0_chin}[nm]()
