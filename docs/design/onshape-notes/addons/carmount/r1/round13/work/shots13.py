#!/usr/bin/env python3
"""round 13 renders (gl12 offline, same style as round 11). usage: <l10venv python> shots12.py [name ...]"""
import sys, time, json
from d13 import *
from lib12 import driver, arrow, cyl
from PIL import Image, ImageDraw, ImageFont
OUT = os.path.abspath(os.path.join(HERE, '..', 'img'))
SH = {}
RED = 0xd8232a
TAG = 'CONCEPT SHAPES · car = ESTIMATE · round 13'
BGc = (0xf3, 0xf2, 0xef)
PJ = json.load(open(os.path.join(HERE, '..', 'proofs13.json'))) if os.path.exists(os.path.join(HERE, '..', 'proofs13.json')) else {}


def shot(fn): SH[fn.__name__] = fn; return fn
def o(n): return os.path.join(OUT, n + '.png')
def kit(items, skip=()): return [(deci(m, 0.35) if k == 'part' else m, k) for n, m, k, g in items if g not in skip and n not in skip]
def R(it, cam, name, title, **kw):
    kw.setdefault('tagtext', TAG); G.render(it, cam, o(name), title, **kw)


def grid(paths, cols, W, H, title, out, sub=()):
    rows = (len(paths) + cols - 1) // cols
    cw, chh = W // cols, (H - 44) // rows
    im = Image.new('RGB', (W, H), BGc)
    for i, p in enumerate(paths):
        t = Image.open(p).resize((cw, chh), Image.LANCZOS); im.paste(t, ((i % cols) * cw, 44 + (i // cols) * chh)); os.remove(p)
    G.overlay(im, None, '', [], [], True, None, 15, TAG, None)
    d = ImageDraw.Draw(im); f = ImageFont.truetype(G.FONTSB, 18); fs = ImageFont.truetype(G.FONT, 14)
    d.rectangle((0, 0, W - 330, 40), fill=BGc); d.text((16, 10), title, font=f, fill=(29, 29, 27))
    for i, s in enumerate(sub):
        d.text(((i % cols) * cw + 12, 48 + (i // cols) * chh), s, font=fs, fill=(60, 60, 60))
    im.save(o(out), optimize=True); print('wrote', out)


def caps(ms, plane_o, plane_n, off):
    out = []
    for m, k in ms:
        try:
            sec = m.section(plane_origin=plane_o, plane_normal=plane_n)
            if sec is None: continue
            p2, to3 = sec.to_planar()
            for pg in p2.polygons_full:
                e = trimesh.creation.extrude_polygon(pg, 0.05); e.apply_transform(to3); e.apply_translation(np.asarray(off, float)); out.append((e, {'chair': 'capc', 'mod': 'capc', 'part': 'capp', 'screw': 'steel'}.get(k, 'capp'), False))
        except Exception as ex: print('cap', ex)
    return out


# ------------------------------------------------------------------------------------------------ hero
@shot
def hero():
    info, items = scene12('M', 15, 0)
    M = info['Mc']; tg = lambda q: B.apply(M, q)
    it = [(P.MESHES['seat_M'], 'ghost')] + chair_items(M, skip=('left_arm_rest', 'left_wing')) + kit(items)
    cam = G.Cam((-1.0, 0.65, 0.12), tg((0, 10, -10)), 980)
    R(it, cam, 'r13_hero', 'Round 13: rail 12/24/6 at 45° all the way, runners moved inboard to x ±41.5, chair pushed back to the stop (Jeep, 15°)',
      labels=[('runner per side: long window under the bolt band, marks 0 / 25 / DROP on the outside', tg((-60, -40, -30))),
              ('chair (purple = car-ready base change)', tg((-60, 0, 60))),
              ('back: T key rides in the chair, its tapered tongue docks in the foot groove', (0, info['info0']['y_kr'] - 10, info['info0']['z_c'])),
              ('car seat (ESTIMATE, see-through); spools under the skin', tg((-45, 96, -50)))], galpha=0.22)


# ------------------------------------------------------------------------------------------------ side 0/15/30 x 0/+25
@shot
def side_tilts():
    paths, sub = [], []
    for pos in (0, 25):
        for th in (0, 15, 30):
            info, items = scene12('M', th, pos)
            M = info['Mc']
            it = car('M') + chair_items(M, skip=('left_wing', 'right_wing', 'right_arm_rest', 'left_arm_rest')) + kit(items, skip=('runnerL',))
            pf = chair_front(M)
            cam = G.Cam((1, 0.0, 0.0), (0, 140, 200), 1700, ortho=560, W=700, H=560)
            p = o(f'_s{th}_{pos}')
            G.render(it, cam, p, '', lines=[(np.array([[60, pf, 40], [60, pf, 520]]), RED, 2, 6, 0.95)], tag=False, fs=13, clip=(-1, 0, 0, 62))
            paths.append(p); sub.append(f'{th}°, position {"0" if pos == 0 else "+25"}  ({"foot only" if pos == 0 else "+ the 25 layer"})')
    grid(paths, 3, 1500, 1000, 'Side views 0 / 15 / 30° (Jeep), position 0 (top) and +25 (bottom). Red dashed = chair front; windows in the tilt runners', 'r13_side_0_15_30', sub)


def chair_front(M):
    return max(float(tf(P.MESHES['chair_' + n], M).vertices[:, 1].max()) for n in ('base', 'left_arm_rest', 'right_arm_rest'))


# ------------------------------------------------------------------------------------------------ rail cut
@shot
def rail_section():
    paths = []
    r = runner12_side(0, 0, 1)
    ch = chair_items(np.eye(4), skip=LOW, plain=True)
    for i, (y, ttl) in enumerate([(-9.0, 'at a tooth (front tooth, y -9): the 45° lip hooks under the rail'), (-30.0, 'between teeth (y -30): plain 24.8 slot')]):
        it = [(r, 'part', True)] + [(m, k, True) for m, k in ch] + caps([(r, 'part')] + ch, (0, y, 0), (0, 1, 0), (0, -0.08, 0))
        cam = G.Cam((0.1, -1, 0.12), (XR, y, 3), 75, W=700)
        p = o(f'_r{i}')
        G.render(it, cam, p, '', labels=[(ttl, (XR, y, 13)), ('rail 12 root / 24 top / 6 tall, 45° all the way (prints on its side, no ledge)', (XR - 11, y, 4.5)),
                                         ('chair lip: 5.8 mm root, 2.20× uplift (teeth only)', (XR + 10, y, 1.0)), ('runner (prints on its side)', (XR + 8, y, -8))],
                 clip=(0, 1, 0, -y), tag=False, fs=13)
        paths.append(p)
    grid(paths, 2, 1400, 800, 'Round 13 rail section: 45° all the way to a 24 top (0.4 clearance); channel 24.8, runner centre x 41.5', 'r13_rail_section')


# ------------------------------------------------------------------------------------------------ lock pocket cut + plan at nut height
@shot
def lock_pocket():
    r = runner12_side(0, 0, 1)
    ch = chair_items(np.eye(4), skip=LOW, plain=True)
    hw = []
    for y in L['lock_chair']:
        hw.append((tf(bolt_stack(30, True), B.T(XR, y, UNDER_HEAD)), 'screw'))
        hw.append((tf(nut_m6(), B.T(XR, y, L['zt_n'] - 1.6 - 2.6)), 'steel'))
        hw.append((tf(washer(), B.T(XR, y, L['zt_n'] - 0.8)), 'screw'))
    its = [(m, k) for m, k in ch] + [(r, 'part')] + hw
    it = [(m, k, True) for m, k in its] + caps(its, (XR, 0, 0), (1, 0, 0), (-0.08, 0, 0))
    cam = G.Cam((-1, 0.0, 0.12), (XR, -21, 3), 120, W=780, H=860)
    p1 = o('_l1')
    G.render(it, cam, p1, '', labels=[('2 Ø18 washers in a snug Ø18.4 × 6.6 pocket, head flush', (XR, -33.4, 21)), ('M6 × 30 ISO 7380 (4 mm key)', (XR, -8.4, 24)),
                                      ('nut + washer in a pocket from the INNER face', (XR, -8.4, -10)), ('detent lip at the hole bottom (park)', (XR, -33.4, 7))],
             clip=(1, 0, 0, -XR), tag=False, fs=13)
    # plan section at nut height
    z = L['zt_n'] - 1.6 - 2.6
    it2 = [(r, 'part', True)] + [(m, k, True) for m, k in hw] + caps([(r, 'part')] + hw, (0, 0, z), (0, 0, 1), (0, 0, 0.08))
    cam2 = G.Cam((0, 0.0001, 1), (XR, -30, z), 300, ortho=95, W=620, H=860)
    p2 = o('_l2')
    G.render(it2, cam2, p2, '', labels=[('nut flats bear on the 10.2 slot walls (no spin, carries the forward load)', (XR, -58.4, z)), ('pocket opens on the inner face (hidden)', (XR - 14, -33.4, z)),
                                        ('runner, cut at nut height', (XR + 10, 0, z))], clip=(0, 0, -1, z), tag=False, fs=13)
    lm = PJ.get('strength', {}).get('lock', {}).get('margins', {})
    grid([p1, p2], 2, 1400, 860, f"Lock pocket: chair {lm.get('chair')}×, runner under a rail head {lm.get('runner_head')}×, +25 front bolt over the open rail {lm.get('runner_open')}× (paper, 350 N per bolt)", 'r13_lock_pocket',
         ('side cut through the bolts (x 45)', 'plan cut at nut height'))


# ------------------------------------------------------------------------------------------------ bolt states
@shot
def bolt_states():
    r = runner12_side(0, 0, 1)
    ch = chair_items(np.eye(4), skip=LOW, plain=True)
    paths = []
    bs = PJ.get('strength', {}).get('bolt_states', {})
    lm = PJ.get('strength', {}).get('lock', {}).get('margins', {}); lo = bs.get('loose_unclamped_bearing', {})
    for i, (nm, lift, note) in enumerate([('LOCKED: screwed in, head flush', 0.0, f"holds {lm.get('chair')} / {lm.get('runner_head')} / {lm.get('runner_open')}×"),
                                          ('LOOSE: unscrewed, left down', 5.8, f"still blocks: {lo.get('chair')} / {lo.get('runner_head')} / {lo.get('runner_open')}× (open rail)"),
                                          ('PARKED: pulled up 20 into the detent', 20.0, 'tip 0.6 above the rail: slide free')]):
        hw = [(tf(bolt_stack(30, False), B.T(XR, -33.4, UNDER_HEAD + lift)), 'screw'),
              (tf(washer(), B.T(XR, -33.4, CB_FLOOR + 0.8)), 'screw'), (tf(washer(), B.T(XR, -33.4, CB_FLOOR + 2.4)), 'screw'),
              (tf(nut_m6(), B.T(XR, -33.4, L['zt_n'] - 1.6 - 2.6)), 'steel')]
        its = [(m, k) for m, k in ch] + [(r, 'part')] + hw
        it = [(m, k, True) for m, k in its] + caps(its, (XR, 0, 0), (1, 0, 0), (-0.08, 0, 0))
        cam = G.Cam((-1, 0.0, 0.05), (XR, -33.4, 10), 120, ortho=70, W=500, H=760)
        p = o(f'_b{i}')
        G.render(it, cam, p, '', labels=[(note, (XR, -33.4, 45 if i < 2 else 48))], lines=[(np.array([[XR, -60, 6.0], [XR, -8, 6.0]]), RED, 1.5, 4, 0.9)],
                 clip=(1, 0, 0, -XR), tag=False, fs=13)
        paths.append(p)
    grid(paths, 3, 1500, 800, 'Captive lock bolt, three states (cut at the -33.4 bolt, position 0). Red dashed = rail top', 'r13_bolt_states',
         ('LOCKED', 'LOOSE (forgot to tighten)', f'PARKED (head {bs.get("parked_head_top_above_pan_mm", 19.9)} mm proud = lump under the cushion)'))


# ------------------------------------------------------------------------------------------------ tack well per tilt
@shot
def tack_wells():
    paths, sub = [], []
    tk = PJ.get('tacks', {}).get('rows', [])
    for key, th in (('M', 0), ('M', 30), ('S', 0)):
        info, items = scene12(key, th, 0, hardware=False, back=False)
        M0 = info['M0']; Mt = B.T(0, 0, -K['boss_proud']) @ M0
        r = [m for n, m, k, g in items if n == 'runnerL'][0]
        r = tf(r, B.T(0, 0, -K['boss_proud']))
        scs = [tf(tack_screw(L['tack']['L']), Mt @ B.T(XR, yy, -max(K['spot_depth'], -ztb(th, yy) - 9.8))) for yy in K['spool_y']]
        seat = P.MESHES[f'seat_{key}']
        its = [(r, 'part'), (seat, 'seat')] + [(s_, 'screw') for s_ in scs]
        n = M0[:3, :3] @ np.array([1.0, 0, 0]); p0 = B.apply(M0, (XR, 0, 0)); c = -float(n @ p0)
        it = [(m, k, True) for m, k in its] + caps(its, p0, n, -0.08 * n)
        cam = G.Cam(tuple(-n + np.array([0, 0, 0.05])), B.apply(Mt, (XR, 30, -40)), 300, ortho=260, W=600, H=700)
        p = o(f'_t{key}{th}')
        G.render(it, cam, p, '', labels=[('front tack: spool bore 16 (chair on, through its Ø13)', B.apply(Mt, (XR, 16, 8))), ('rear tack: spool bore 96 (chair off, lifted at DROP)', B.apply(Mt, (XR, 96, 8)))],
                 clip=(*n, c), tag=False, fs=12)
        paths.append(p)
        e = [rr for rr in tk if rr['car'] == key and rr['theta'] == th]
        sub.append(f'{key} {th}°: into the seat ' + ', '.join(f"{rr['engagement_below_seat_top']} mm" for rr in e) + ' (front, rear)')
    grid(paths, 3, 1500, 760, 'Tacks, round 13: one 4.5 × 45 pan head down each spool bore. Front with the chair on, rear after lifting the chair at DROP', 'r13_tack_wells', sub)


@shot
def back_key():
    info, items = scene12('M', 15, 0, hardware=False, spools=False)
    f0, M0, i0 = fwd0_for('M', 15)
    key = [m for n, m, k, g in items if n == 'key'][0]
    SM = stack_to_car(i0)
    it = [(key, 'part')]; labs = [('T key (one per tilt): T rides in the chair T-slot, tapered tongue at the back', tuple(key.bounds.mean(0) + [0, 0, 45]))]
    u = 0.0; dx = -60.0
    for t in (11, 25, 44):
        m = tf(stack_part(f'layer{t}', 15), SM @ B.T(u, 0, 0)); m.apply_translation((0, dx, 0)); it.append((m, 'part'))
        labs.append((f'layer {t}: groove in front, domino lanes', tuple(m.bounds.mean(0) + [0, 0, 40]))); u += t; dx -= 30
    f = tf(stack_part('foot', 15), SM @ B.T(u, 0, 0)); f.apply_translation((0, dx, 0)); it.append((f, 'part'))
    labs.append(('foot: groove, M6 nut, 4 pan-head screws', tuple(f.bounds.mean(0) + [70, 0, 50])))
    cam = G.Cam((-0.55, 0.75, 0.45), tuple(np.mean([m.bounds.mean(0) for m, k in it], 0)), 640)
    R(it, cam, 'r13_back_key', 'Back (15° set, exploded): T key + 20° tapered tongue; every layer and the foot has the matching groove; layers 11 / 25 / 44', labels=labs)
    # tilt code panel (2D)
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    tc = PJ.get('back', {}).get('tilt_code', {}).get('matrix', {})
    fig, axs = plt.subplots(3, 3, figsize=(10, 8))
    for i, a in enumerate((0, 15, 30)):
        for j, b in enumerate((0, 15, 30)):
            ax = axs[i, j]
            face = sbox(-12, 0, 12, 8).difference(tongue_poly(b, 0.4))
            ax.fill(*face.exterior.xy, color='#e8a060')
            for h in face.interiors: ax.fill(*h.xy, color='white')
            x = tc.get(f'key {a} -> stack {b}', 0.0)
            t = affinity.translate(tongue_poly(a), 0, -x); kb = sbox(-12, -6, 12, 0).union(t)
            kb = affinity.translate(kb, 0, 0)
            ax.fill(*affinity.translate(t, 0, 0).exterior.xy, color='#c4561a', alpha=0.85)
            ax.fill(*affinity.translate(sbox(-12, -6, 12, 0), 0, -x).exterior.xy, color='#c4561a', alpha=0.85)
            ax.set_xlim(-12, 12); ax.set_ylim(-8 - x, 8); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
            ok = a == b
            ax.set_title(f'key {a}° in stack {b}°: ' + ('goes home' if ok else f'stops {x:.1f} mm short'), fontsize=9, color='green' if ok else 'firebrick')
    fig.suptitle('Tilt code: each key\'s tongue fits only its own stack (wide + shallow at 0°, narrow + deep at 30°).\nA wrong pair stops short, so the bolts will not drop in', fontsize=10)
    fig.tight_layout(); fig.savefig(o('r13_tilt_code'), dpi=110); plt.close(fig); print('wrote tilt code')


# ------------------------------------------------------------------------------------------------ marks + labels
@shot
def marks():
    paths = []
    for i, th in enumerate((0, 30)):
        r = runner12_side(th, 0, 1)
        cam = G.Cam((1, 0.0, 0.0), (60, 50 if i == 0 else 30, -20 if th else -8), 900, ortho=170 if th == 0 else 260, W=700, H=480)
        p = o(f'_m{i}')
        G.render([(r, 'part')], cam, p, '', labels=[('0 / 25 / DROP: the chair\'s rear-bottom edge lines up here', (60, 85, -2)), (f'"{th}° R"', (60, 30, -8 if th == 0 else -13)),
                                                    ('FRONT arrow', (60, -20, -8 if th == 0 else -13))], tag=False, fs=13)
        paths.append(p)
    f0, M0, i0 = fwd0_for('M', 30)
    key = key12_car(30, i0, M0)
    p = o('_m2'); G.render([(key, 'part')], G.Cam((-1, 0.3, 0.2), tuple(key.bounds.mean(0)), 300), p, '', labels=[('angle on the key side', (-20, i0['y_kr'] + 7, i0['z_c']))], tag=False, fs=13)
    paths.append(p)
    it = []
    for j, n in enumerate(('layer11', 'layer25', 'layer44')):
        m = stack_part(n, 30).copy(); m.apply_translation((0, 0, -j * 80)); it.append((m, 'part'))
    p = o('_m3'); G.render(it, G.Cam((0.2, 1, 0.15), (20, 20, -80), 400, ortho=260, W=700, H=480), p, '', labels=[('size / tilt on each layer side', (20, 20, 0))], tag=False, fs=13)
    paths.append(p)
    grid(paths, 2, 1400, 1000, 'Marks and labels (embossed 0.5–2 mm): runner position lines, angle + side, FRONT arrow; key and layers carry their tilt', 'r13_marks_labels')


# ------------------------------------------------------------------------------------------------ print orientation
@shot
def print_orient():
    pr = PJ.get('print', {})
    paths, sub = [], []
    f0, M0, i0 = fwd0_for('M', 15)
    ax = M0[:3, :3] @ (B.CM.SHEAR[:3, :3] @ np.array([0, 0, 1.0]))
    parts = [('runner 15° (on its side)', runner12_side(15, 0, 1), (1, 0, 0), 'runner_15_0'), ('spool (plate down)', None, (0, 0, 1), 'spool'),
             ('T key 15° (on its bottom end)', key12_car(15, i0, M0), ax, 'key_15'), ('layer 44 (rear face down)', stack_part('layer44', 15), (-1, 0, 0), 'layer44'),
             ('layer 25 (rear face down)', stack_part('layer25', 15), (-1, 0, 0), 'layer25'), ('foot (rear face down)', stack_part('foot', 15), (-1, 0, 0), 'foot')]
    for i, (nm, m, up, key) in enumerate(parts):
        if m is None:
            m = trimesh.load(sorted(glob.glob(os.path.join(C12, 'spool_M_0_*')))[0])
        up = np.asarray(up, float); up /= np.linalg.norm(up)
        Rm = trimesh.geometry.align_vectors(up, [0, 0, 1.0]) if not np.allclose(up, [0, 0, 1]) else np.eye(4)
        mm = m.copy(); mm.apply_transform(Rm); mm.apply_translation(-mm.bounds.mean(0) + [0, 0, (mm.bounds[1, 2] - mm.bounds[0, 2]) / 2])
        ext = mm.extents; bed = trimesh.creation.box(extents=(ext[0] + 30, ext[1] + 30, 1)); bed.apply_translation((0, 0, -0.6))
        cam = G.Cam((0.8, -1, 0.7), (0, 0, ext[2] / 2), 2.4 * max(ext), W=600, H=480)
        p = o(f'_p{i}'); G.render([(bed, 'alu'), (mm, 'part')], cam, p, '', tag=False, fs=12); paths.append(p)
        v = pr.get(key, {}); rows = v.get('rows') or []
        ov = next((r_['value'] for r_ in rows if isinstance(r_, dict) and r_.get('rule') == 'PRINT-OVH'), None)
        un = next((r_['value'] for r_ in rows if isinstance(r_, dict) and r_.get('rule') == 'PRINT-UNSUP'), None)
        sub.append(f'{nm}: {v.get("verdict", "?")} (overhang {ov} mm², unsupported {un})')
    grid(paths, 3, 1500, 1040, 'Print orientation of each printed part (grey = bed). printcheck.py result under each', 'r13_print_orientation', sub)


# ------------------------------------------------------------------------------------------------ lineup
@shot
def lineup():
    it = []; labs = []; x = 0.0
    def put(m, lab, dx, rot=None):
        nonlocal x
        m = m.copy()
        if rot is not None: m.apply_transform(rot)
        b = m.bounds; m.apply_translation((x - b[0, 0], -b[:, 1].mean(), -b[0, 2]))
        it.append((m, 'part')); labs.append((lab, (x + (b[1, 0] - b[0, 0]) / 2, 0, b[1, 2] - b[0, 2])))
        x += (b[1, 0] - b[0, 0]) + dx
    Rz = trimesh.transformations.rotation_matrix(math.pi / 2, (0, 0, 1))
    for th in (0, 15, 30):
        put(runner12_side(th, 0, 1), f'runner {th}° (L + R)', 45, Rz)
    put(trimesh.load(sorted(glob.glob(os.path.join(C12, 'spool_M_0_*')))[0]), 'spool (x4)', 30)
    f0, M0, i0 = fwd0_for('M', 15)
    put(key12_car(15, i0, M0), 'T key (per tilt)', 45, Rz)
    for t in (11, 25, 44): put(stack_part(f'layer{t}', 15), f'layer {t}', 45, Rz)
    put(stack_part('foot', 15), 'foot 90', 0, Rz)
    cam = G.Cam((0.0, -1.0, 0.45), (x / 2, 0, 30), 2000, ortho=x * 0.78)
    R(it, cam, 'r13_lineup', 'Printed parts (one car = one tilt set). Chair change = car-ready base (channel + 45° lips, 2 snug lock pockets, 2 Ø13 holes per side)', labels=labs)


# ------------------------------------------------------------------------------------------------ daily on / off
def scene_base(th=15, pos=0, **kw):
    return scene12('M', th, pos, **kw)


@shot
def daily():
    info, items = scene_base(15, 0)
    M = info['Mc']; M0 = info['M0']; tg = lambda q: B.apply(M, q)
    seat = [(P.MESHES['seat_M'], 'ghost')]
    fixed = [(deci(m, 0.35), 'part') for n, m, k, g in items if g in ('runner', 'spool', 'spine')]
    key = [(m, 'part') for n, m, k, g in items if g == 'key']
    cam = G.Cam((-1.0, 0.75, 0.6), tg((0, 10, 0)), 1050)
    frames = []
    def fr(n, title, it, labels=(), lines=()):
        p = o(f'_d{n}'); G.render(it, cam, p, title, labels=labels, lines=lines, tag=False, fs=15, galpha=0.2); frames.append(p)
    pinfo, pitems = scene_base(15, 0, park=True)
    bolts = [(m, 'screw') for n, m, k, g in items if n == 'm6lock']
    pb = [(m, 'screw') for n, m, k, g in pitems if n == 'm6lock']
    fr(1, 'OFF 1: fold the cushion back (fixed at the back only)', seat + chair_items(M) + fixed + key + bolts, [('cushion folds back: the 4 bolt heads show', tg((0, -20, 30)))])
    fr(2, 'OFF 2: 4 mm key, unscrew the 4 bolts, pull each up until it clicks into park', seat + chair_items(M) + fixed + key + pb,
       [('parked heads stand 20 mm up (they stay in the chair)', tg((XR, -20, 45)))])
    up = M0 @ B.T(0, -L['drop'], 0)
    fr(3, 'OFF 3: hold the arm rests ("hold here"), slide forward until the chair edge is on DROP', seat + chair_items(up) + fixed + [(tf(m, up @ np.linalg.inv(M)), 'part') for m, k in key],
       [('runner mark DROP lines up with the chair\'s rear edge', B.apply(M0, (60, 60, -4)))], [(np.array([tg((-130, -60, 40)), B.apply(up, (-130, -60, 40))]), RED, 4, 0, 1)])
    lift = B.T(0, 0, 180) @ up
    fr(4, 'OFF 4: lift straight up. ON = the same backwards', seat + [(m, 'ghost') for m, k in chair_items(lift)] + fixed,
       [('runners, spools and stack stay in the car', B.apply(M0, (-45, -20, -20)))])
    fr(5, 'ON: lower at DROP, push back until it stops (0 or +25, set by the stack), push the 4 heads down, tighten flush, fold the cushion, tug',
       seat + chair_items(M) + fixed + key + bolts, [('a head that will not go down = not at a position: push back again', tg((XR, -8.4, 25)))])
    grid(frames, 3, 1500, 860, 'Daily off / on (child out). One 4 mm key, 4 bolts, nothing loose', 'r13_daily')


# ------------------------------------------------------------------------------------------------ first install
@shot
def install():
    info, items = scene_base(15, 0)
    M = info['Mc']; M0 = info['M0']; tg = lambda q: B.apply(M, q)
    seat = [(P.MESHES['seat_M'], 'seat')]
    Rn = [(deci(m, 0.35), 'part') for n, m, k, g in items if g == 'runner']
    SP = [(m, 'part') for n, m, k, g in items if g == 'spool']
    ST = [(m, 'part') for n, m, k, g in items if g == 'spine']
    KEY = [(m, 'part') for n, m, k, g in items if g == 'key']
    M6S = [(m, 'screw') for n, m, k, g in items if n == 'm6s']
    M6L = [(m, 'screw') for n, m, k, g in items if n == 'm6lock']
    cam = G.Cam((-1.0, 0.8, 0.55), tg((0, 20, 0)), 1150)
    frames = []
    def fr(n, title, it, labels=()):
        p = o(f'_i{n}'); G.render(it, cam, p, title, labels=labels, tag=False, fs=14, galpha=0.2); frames.append(p)
    lift = B.T(0, 0, 160)
    fr(1, '1 bench: nuts + washers into the inner-face pockets (2 per runner now), T key up into the chair',
       [(tf(m, lift), k) for m, k in Rn + KEY] + chair_items(lift @ M, ghost=True), [('runners (pair, one tilt)', B.apply(lift, tg((-45, 0, -10))))])
    fr(2, '2 stack + foot on the seat back (foot screwed, 4 × 4.5 × 30 pan heads)', seat + ST, [('foot (+ layers for this car)', tuple(ST[-1][0].bounds.mean(0)))])
    fr(3, '3 drop the chair with its runners at DROP, push back until the key stops in the foot groove', seat + chair_items(M) + Rn + KEY + ST)
    tk = []
    Mt = B.T(0, 0, -K['boss_proud']) @ M0
    for s in (1, -1):
        tk.append((tf(tack_screw(30), Mt @ B.T(s * XR, 16.0, -max(K['spot_depth'], -ztb(15, 16) - 9.8))), 'screw'))
        tk.append((tf(tack_screw(30), Mt @ B.T(s * XR, L['access'][0], ztb(15, L['access'][0]) + L['tack_floor'])), 'screw'))
    dr = driver(tg((-XR, L['access'][0], 4)), M[:3, :3] @ np.array([0, 0, 1.0]), 260)
    fr(4, '4 tack: one 4.5 × 30 through each Ø13 hole (y -58.4 in the window recess, y 16 in the spool bore)', seat + chair_items(M, skip=('left_arm_rest', 'left_wing')) + Rn + KEY + ST + tk + list(dr),
       [('driver through the Ø13 hole', tg((-XR, L['access'][0], 150)))])
    fr(5, '5 slide to DROP, lift the chair off; drill, hole-saw Ø41, spools in from below, M6 into each spool; tacks out',
       seat + Rn + [(tf(m, B.T(0, 0, -40)), k) for m, k in SP] + [(tf(m, B.T(0, 0, 40)), k) for m, k in M6S],
       [('spools (exploded down)', tuple(SP[0][0].bounds.mean(0) - [0, 0, 40]))])
    fr(6, '6 chair back on at DROP, push to the stop, 4 × M6 down (heads flush), cushion', seat + chair_items(M) + Rn + SP + ST + KEY + [(tf(m, B.T(0, 0, 40)), k) for m, k in M6L])
    grid(frames, 3, 1500, 860, 'First install (Jeep, 15°). Tools: 4 mm key, long PH2 driver, drill + Ø41 hole saw', 'r13_install')


if False:
    names = sys.argv[1:] or list(SH)
    for n in names:
        t = time.time()
        try: SH[n]()
        except Exception:
            import traceback; traceback.print_exc(); print('FAILED', n)
        print(n, f'{time.time() - t:.1f}s', flush=True)


@shot
def fit_table():
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    ft = PJ.get('fit_table', {}).get('table', {})
    cars = [('S', 'small car (Mercedes CLA45)'), ('M', 'Jeep Wrangler'), ('L', 'Dune Racer')]
    fig, ax = plt.subplots(figsize=(11, 4.2)); ax.axis('off')
    cols = ['0°, pos 0', '0°, +25', '15°, pos 0', '15°, +25', '30°, pos 0', '30°, +25']
    cell = []; colr = []
    for k, nm in cars:
        row = []; cr = []
        for th in (0, 15, 30):
            for p in (0, 25):
                v = ft.get(k, {}).get(str(th), {}).get(str(p)) or ft.get(k, {}).get(th, {}).get(p)
                if v is None: row.append('?'); cr.append('#eeeeee'); continue
                if v['ok']: row.append('OK'); cr.append('#cdeccd')
                else:
                    row.append(f"NO: wall {v['body']/1000:.0f} cm³" if v['body'] >= 1 else f"NO: seat {v['seat']:.0f} mm³"); cr.append('#f5c6c6')
        cell.append(row); colr.append(cr)
    t = ax.table(cellText=cell, rowLabels=[n for k, n in cars], colLabels=cols, cellColours=colr, loc='center', cellLoc='center')
    t.auto_set_font_size(False); t.set_fontsize(9); t.scale(1, 2.2)
    al = PJ.get('fit_table', {}).get('allowed_tilts', {})
    ax.set_title('Per-car fit table (ESTIMATE car shells): a tilt is allowed only if both positions fit.  Allowed: ' + '; '.join(f"{k} {v}" for k, v in al.items()), fontsize=10)
    fig.text(0.01, 0.02, 'Red = the reclined chair back (mid back, wings, arm rests) enters the car\'s rear wall at position 0. Rule, not a geometry change (lead decision 6). Measure the real cars before printing.', fontsize=8)
    fig.tight_layout(); fig.savefig(o('r13_fit_table'), dpi=120); plt.close(fig); print('wrote fit table')


if __name__ == '__main__':
    names = sys.argv[1:] or list(SH)
    for n in names:
        t = time.time()
        try: SH[n]()
        except Exception:
            import traceback; traceback.print_exc(); print('FAILED', n)
        print(n, f'{time.time() - t:.1f}s', flush=True)
