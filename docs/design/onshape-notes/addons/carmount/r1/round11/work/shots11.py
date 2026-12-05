#!/usr/bin/env python3
"""round 11 renders (gl12 offline). usage: PYTHONDONTWRITEBYTECODE=1 <l10venv python> shots11.py [name ...]"""
import sys, time
from d11 import *
from lib12 import driver, arrow, cyl
OUT = os.environ.get('R11_OUT', os.path.join(HERE, '..', 'img'))
SH = {}
RED = 0xd8232a
TAG = 'CONCEPT SHAPES · car = ESTIMATE · round 11'


def shot(fn): SH[fn.__name__] = fn; return fn


def o(n): return os.path.abspath(os.path.join(OUT, n + '.png'))


def kit(items, skip=()):
    return [(deci(m, 0.35) if k == 'part' else m, k) for n, m, k, g in items if g not in skip and n not in skip]


def mirror(m):
    m = m.copy(); m.apply_transform(np.diag([-1.0, 1, 1, 1])); m.invert(); return m


def R(it, cam, name, title, **kw):
    kw.setdefault('tagtext', TAG)
    G.render(it, cam, o(name), title, **kw)


def vline(p0, p1, c=0x2b2a28, w=1.5, dash=4, a=0.85): return (np.array([p0, p1], float), c, w, dash, a)


@shot
def hero():
    info, items = scene11('M', 0, 0)
    M = info['Mc']; tg = lambda q: B.apply(M, q)
    it = [(P.MESHES['seat_M'], 'ghost')] + chair_items(M, skip=('left_arm_rest', 'left_wing')) + kit(items)
    cam = G.Cam((-1.0, 0.65, 0.12), tg((0, 10, -10)), 950)
    R(it, cam, 'r11_hero', 'Round 11: runners with a dovetail rail, chair dropped on and slid back, 2 × M6 per side (Jeep, 0°)',
      labels=[('runner per side, full chair depth, rail on top', tg((-45, -40, -8))), ('chair (purple = car-ready base change)', tg((-60, 0, 60))),
              ('back: key in the chair rail docks on the stack (layers + 90 mm foot)', (0, info['info0']['y_kr'] - 10, info['info0']['z_c'])),
              ('car seat (ESTIMATE, see-through); spools under the skin', tg((-45, 96, -40))), ('chin / nose stops 3.6 mm behind the chair front', tg((-45, -86, -8)))], galpha=0.22)


@shot
def side_tilts():
    from PIL import Image
    parts = []
    for th in (0, 15, 30):
        info, items = scene11('M', th, 0)
        M = info['Mc']; tg = lambda q, M=M: B.apply(M, q)
        it = car('M') + chair_items(M, skip=('left_wing', 'right_wing')) + kit(items)
        pf = info['front0']
        cam = G.Cam((-1, 0.0, 0.05), (0, 160, 230), 1700, ortho=560, W=467, H=860)
        lines = [(np.array([[0, pf, 60], [0, pf, 560]]), RED, 2, 6, 0.95)]
        rmax = max(float(m.vertices[:, 1].max()) for n, m, k, g in items if g == 'runner')
        G.render(it, cam, o(f'_t{th}'), f'{th}°', labels=[(f'chair front y {pf:.0f}; runner front {rmax:.0f} ({pf - rmax:.1f} behind)', (0, pf, 520)),
                                                         (f'{th}° runner', tg((-45, 20, -25)))], clip=(1, 0, 0, 0), lines=lines, tag=False, fs=13)
        parts.append(o(f'_t{th}'))
    W = Image.new('RGB', (1400, 860), (0xf3, 0xf2, 0xef))
    for i, p in enumerate(parts): W.paste(Image.open(p), (i * 467, 0)); os.remove(p)
    G.overlay(W, None, '', [], [], False, None, 15, TAG, None)
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(W); f = ImageFont.truetype(G.FONTSB, 18)
    d.rectangle((0, 0, 1400, 40), fill=(0xf3, 0xf2, 0xef))
    d.text((16, 10), 'Side views at 0 / 15 / 30° (Jeep, position 0). Red dashed = chair front: no runner part ahead of it', font=f, fill=(29, 29, 27))
    for x in (467, 934): d.line([(x, 44), (x, 850)], fill=(205, 202, 196), width=1)
    W.save(o('r11_side_0_15_30'), optimize=True); print('wrote side')


@shot
def top_front():
    info, items = scene11('M', 30, 0)
    M = info['Mc']; pf = info['front0']
    it = car('M', seat=True) + chair_items(M, ghost=True) + kit(items)
    lines = [(np.array([[-250, pf, 600], [250, pf, 600]]), RED, 2.5, 8, 1.0)]
    cam = G.Cam((0, 0.0001, 1), (0, 150, 0), 2000, ortho=520)
    rmax = max(float(m.vertices[:, 1].max()) for n, m, k, g in items if g == 'runner')
    R(it, cam, 'r11_top_front', 'Top view, 30° (worst case): the chair front line (red) and the runners under the see-through chair',
      labels=[(f'chair front (plan) y {pf:.0f}', (200, pf, 600)), (f'runner noses end at y {rmax:.0f}, cut square to the car', (45, rmax - 8, 0)),
              ('see-through chair', (-150, 150, 200))], lines=lines, galpha=0.2)


def rail_scene(pos=0.0, chair=True, cut_x=None):
    r, _ = runner11(0, 0, None, None, 1, cut=False)
    it = [(r, 'part'), (mirror(r), 'part')]
    if chair: it += chair_items(np.eye(4), skip=LOW, pos=pos)
    return it


@shot
def rail_closeup():
    r, _ = runner11(0, 0, None, None, 1, cut=False)
    it = [(r, 'part')]
    it += [(to_tm(teeth_mf(XR, -0.0)).apply_translation((0, 0, 30)), 'mod')]
    for y in L['spool_y']:
        m = B.m_iso7380(6, 30); m.apply_transform(B.T(XR, y, -B.K['spot_depth'] + 1.6)); it.append((m, 'screw'))
    cam = G.Cam((1.0, -0.9, 0.8), (XR, 10, 5), 520)
    R(it, cam, 'r11_rail_teeth', 'Rail on the runner (orange) and the chair teeth (purple, lifted 30 mm to show them)',
      labels=[('rail head A (y -47..4), lead-in at its front end', (XR, -40, 6)), ('spool break: rail cut over the front spool bolt (y 4..28)', (XR, 16, 2)),
              ('rail head B (y 28..84)', (XR, 60, 6)), ('rail stops at 84, before the rear spool bolt (96)', (XR, 96, 0)),
              ('front teeth TF (chair y -18..0)', (XR + 9, -9, 33)), ('rear teeth TR (chair y 58..76)', (XR + 9, 67, 33)),
              ('click dimples in the rail flank (one pair per position)', (XR + 7, -34, 3)), ('lock holes -58.4 / -33.4 / -8.4 (nut slot from outboard)', (XR, -58.4, 0))])


@shot
def rail_section():
    from PIL import Image
    r, _ = runner11(0, 0, None, None, 1, cut=False)
    ch = chair_items(np.eye(4), skip=LOW, plain=True)
    def caps(ms, y):
        out = []
        for m, k in ms:
            try:
                sec = m.section(plane_origin=(0, y, 0), plane_normal=(0, 1, 0))
                if sec is None: continue
                p2, to3 = sec.to_planar()
                for pg in p2.polygons_full:
                    e = trimesh.creation.extrude_polygon(pg, 0.05); e.apply_transform(to3); e.apply_translation((0, -0.08, 0)); out.append((e, 'capc' if k == 'chair' else 'capp', False))
            except Exception as ex: print('cap', ex)
        return out
    halves = []
    for i, (y, ttl) in enumerate([(-9.0, 'at a tooth (TF, y -9): the lip hooks under the rail'), (-30.0, 'between teeth (y -30): plain 18.8 slot, the rail passes')]):
        it = [(r, 'part', True)] + [(m, k, True) for m, k in ch]
        it += caps([(r, 'part')] + ch, y)
        cam = G.Cam((0.1, -1, 0.12), (XR, y, 4), 120, W=700)
        G.render(it, cam, o(f'_s{i}'), '', labels=[(ttl, (XR, y, 14)), ('rail 12 root / 18 top / 6 tall', (XR - 8, y, 3)),
                                                    ('chair base (car-ready)', (XR + 25, y, 14)), ('runner', (XR + 10, y, -10))],
                 clip=(0, 1, 0, -y), tag=False, fs=13)
        halves.append(o(f'_s{i}'))
    W = Image.new('RGB', (1400, 860), (0xf3, 0xf2, 0xef))
    for i, p in enumerate(halves): W.paste(Image.open(p), (i * 700, 0)); os.remove(p)
    G.overlay(W, None, 'Rail section: 0.4 clearance; teeth are the channel lips left only over 18 mm; elsewhere the channel is a plain slot', [], [], True, None, 15, TAG, None)
    W.save(o('r11_rail_section'), optimize=True); print('wrote section')


def drop_frame(name, title, pos_label, H, slide):
    """chair at drop (+50) lifted H, or on the rail at +50-slide"""
    r, _ = runner11(0, 0, None, None, 1, cut=False)
    it = [(r, 'part', True), (mirror(r), 'part', True)]
    p = L['drop'] - slide
    ch = chair_items(np.eye(4) if not H else B.T(0, 0, H), skip=('left_wing', 'right_wing', 'top_back', 'mid_back', 'right_arm_rest'), pos=p)
    it += [(m, k, True) for m, k in ch]
    th = to_tm(teeth_mf(XR, -p)).apply_translation((0, 0, H))
    it.append((th, 'mod', False))
    lines = []
    if H: lines.append(vline((100, -9 - p, H), (100, -9 - p, 8), RED, 2.5, 0, 1.0))
    if slide: lines.append(vline((100, -9 - L['drop'], 8), (100, -9 - p, 8), RED, 2.5, 0, 1.0))
    cam = G.Cam((1, -0.03, 0.1), (0, 10, 30), 900, ortho=300)
    G.render(it, cam, o(name), title, labels=[(pos_label, (XR, -9 - p, H + 3)), ('rail heads A and B', (XR, 60, 6)), ('runner (fixed to the seat)', (XR, 90, -10))],
             clip=(-1, 0, 0, XR + 0.5), lines=lines, tagtext=TAG)


@shot
def drop_slide():
    drop_frame('r11_drop_1', 'Drop and slide 1/3: chair held at +50 (25 mm ahead of the +25 spot), teeth over the gaps', 'teeth TF / TR above the gaps (open front, spool break)', 60, 0)
    drop_frame('r11_drop_2', 'Drop and slide 2/3: chair down, teeth through the gaps, chair base on the runner tops', 'teeth down beside the rail, not yet hooked', 0, 0)
    drop_frame('r11_drop_3', 'Drop and slide 3/3: slide back 50 to position 0 (2 clicks) or 25 to +25 (1 click); teeth under the heads', 'teeth hooked under rail heads A / B', 0, 50)


@shot
def back_tslot():
    info, items = scene11('M', 0, 25)
    M = info['Mc']
    it = car('M') + chair_items(M, skip=('left_wing', 'right_wing', 'top_back', 'left_arm_rest')) + kit(items)
    inf = info['info25']; yk, zc = inf['y_kr'], inf['z_c']
    cam = G.Cam((-1.0, 0.35, 0.45), (0, yk, zc), 520)
    R(it, cam, 'r11_back_tslot', 'Back at +25 (Jeep, 0°): key in the chair T-slot docks on the stack (22 layer) + 90 mm two-lobe foot',
      labels=[('chair T-slot (page 10, top lip cut), open at the bottom', B.apply(M, (0, 112, 120))), ('key (rides in the chair; rear lanes open top and bottom = docks when the chair slides back)', (0, yk + 4, zc + 25)),
              ('layer 22 (stack layers 11 / 22 / 44 slide down on lanes)', (0, yk - 11, zc - 30)), ('foot: 90 tall, two lobes, 4 screws into the seat back, zip slots', (60, 8, zc + 30)),
              ('back lock: M5 from the child side through the rail-floor slot', B.apply(M, (0, 100, 100)))],
      notes=[('rough: lanes-open key and the M5 path into the stack are concept only; gap at +25 = 3.0 mm', (0, yk, zc - 60))], clip=(1, 0, 0, 0))


@shot
def lineup():
    it = []; labs = []
    x = 0.0
    def put(m, kind, lab, dx, rot=None):
        nonlocal x
        m = m.copy()
        if rot is not None: m.apply_transform(rot)
        b = m.bounds; m.apply_translation((x - b[0, 0], -b[:, 1].mean(), -b[0, 2]))
        it.append((m, kind)); labs.append((lab, (x + (b[1, 0] - b[0, 0]) / 2, 0, b[1, 2] - b[0, 2])))
        x += (b[1, 0] - b[0, 0]) + dx
    Rz = trimesh.transformations.rotation_matrix(math.pi / 2, (0, 0, 1))
    for th in (0, 15, 30):
        r, _ = runner11(th, 0, None, None, 1, cut=False)
        put(deci(r, 0.35), 'part', f'runner {th}° (x2)', 45, Rz)
    _, _, it0 = B.scene('M', 0, 0.0, hardware=False)
    sp = [m for n, m, k, g in it0 if g == 'spool'][0]
    put(sp, 'part', 'spool (x4)', 30)
    put(key11(0), 'part', 'back key (per angle)', 45, Rz)
    for t in (11, 22, 44):
        put(trimesh.load(os.path.join(HERE, 'cache11', f'layer_{t}.stl')), 'part', f'layer {t}', 45, Rz)
    put(trimesh.load(os.path.join(HERE, 'cache11', 'foot.stl')), 'part', 'foot 90', 0, Rz)
    cam = G.Cam((0.0, -1.0, 0.45), (x / 2, 0, 30), 2000, ortho=x * 0.78)
    R(it, cam, 'r11_lineup', 'Printed parts (car kit). Chair change = car-ready base: rail channel + teeth, 2 lock holes, 2 access holes per side',
      labels=labs)


@shot
def drop_one():
    drop_frame('r11_drop_slide', 'Drop and slide: teeth drop through the gaps at +50, then slide back to +25 (1 click) or 0 (2 clicks)', 'chair teeth TF / TR over the gaps (rough layout)', 45, 0)


def scene_parts(th=0, pos=0):
    info, items = scene11('M', th, pos)
    return info, items


def tack_screw(x, y, z, L=30):
    m = trimesh.util.concatenate([cyl(4.0, 2.6, (0, 0, 1.3), sections=24), cyl(2.0, L, (0, 0, -L / 2), sections=16)])
    m.apply_translation((x, y, z)); return m


def asm(n, title, it, cam, labels=(), lines=(), notes=()):
    R(it, cam, f'r11_asm_{n:02d}', f'Step {n}: {title}', labels=labels, lines=lines, notes=notes, galpha=0.2)


@shot
def lock_closeup():
    info, items = scene11('M', 0, 0)
    M = info['Mc']; tg = lambda q: B.apply(M, q)
    it = [(m, k, True) for m, k in chair_items(M, skip=LOW)] + [(m, k, k not in ('screw',)) for m, k in kit(items, skip=('spine', 'spool', 'key'))]
    for y in L['lock_chair']:
        it.append((tf(B.m_iso7380(6, 30), M @ B.T(XR, y, L['pan_top'] - L['cb_depth'] + 1.6 + 40)), 'screw', False))
    n = M[:3, :3] @ np.array([1.0, 0, 0]); p0 = tg((XR, 0, 0)); c = -float(n @ p0)
    cam = G.Cam(tuple(-n + np.array([0, 0, 0.25])), tg((XR, -20, 5)), 420)
    R(it, cam, 'r11_lock_bolts', 'Lock: 2 × M6 per side down from inside the seat (cut at the right runner, position 0; top bolt lifted 40 to show it)',
      labels=[('M6 × 30 ISO 7380 + Ø20 washer, head flush in a Ø21 counterbore', tg((XR, -8.4, 60))), ('chair holes y -33.4 (today\'s) and -8.4 (new), flat pan', tg((XR, -33.4, 20))),
              ('runner holes -58.4 / -33.4 / -8.4, nut + washer in side slots', tg((XR, -58.4, -8))), ('rail head A + front tooth TF', tg((XR, -12, 3)))],
      clip=(*(-n), -c))


@shot
def access_top():
    it = chair_items(np.eye(4), skip=('mid_back', 'top_back', 'left_wing', 'right_wing'))
    r, _ = runner11(0, 0, None, None, 1, cut=False)
    it += [(r, 'ghostp'), (mirror(r), 'ghostp')]
    cam = G.Cam((0.15, -0.35, 1.0), (0, 10, 20), 650)
    R(it, cam, 'r11_access_top', 'From above (cushion off): Ø13 access holes at y 16 and 44, lock counterbores at -33.4 and -8.4, per side',
      labels=[('Ø13 front access = over the front spool bore (tack, then hole-saw pilot)', (XR, 16, 20)), ('Ø13 rear access, tack hole in rail head B', (-XR, 44, 20)),
              ('lock counterbores Ø21 (M6 heads flush)', (-XR, -8.4, 20)), ("today's rear hole (y 54.5) filled on the car-ready base", (XR, 54.5, 20))])


@shot
def assembly():
    info, items = scene11('M', 0, 0)
    M0, M = info['M0'], info['Mc']; tg = lambda q: B.apply(M, q)
    seat = [(P.MESHES['seat_M'], 'seat', True)]
    runners = [(m, k) for m, k in kit(items) if True][:0]
    R_ = [(deci(m, 0.35), 'part') for n, m, k, g in items if g == 'runner']
    SP = [(m, 'part') for n, m, k, g in items if g == 'spool']
    ST = [(m, 'part') for n, m, k, g in items if g == 'spine']
    KEY = [(m, 'part') for n, m, k, g in items if g == 'key']
    M6S = [(m, 'screw') for n, m, k, g in items if n == 'm6s']
    M6L = [(m, 'screw') for n, m, k, g in items if n == 'm6lock']
    cam = G.Cam((-1.0, 0.8, 0.55), tg((0, 20, 0)), 1150)
    clip = (1, 0, 0, 0)
    lift = B.T(0, 0, 160)
    # 1 bench
    bench = [(tf(m, lift), k) for m, k in R_] + [(tf(m, lift), k) for m, k in SP] + [(tf(m, lift), k) for m, k in ST + KEY]
    camL = G.Cam((-1.0, 0.8, 0.55), tg((0, 20, 0)) + np.array([0, -40, 200]), 1250)
    asm(1, 'bench: print the parts, put the M6 nuts + washers in the runner side slots', bench, camL,
        labels=[('runners (pair, one angle)', B.apply(lift, tg((-45, 0, -10)))), ('spools x4', B.apply(lift, info['info0']['spools'][0]) if False else tuple(np.array(SP[0][0].bounds.mean(0)) + [0, 0, 160])),
                ('back key, layers, foot', tuple(np.array(ST[0][0].bounds.mean(0)) + [0, 0, 160]))])
    # 2 chair with the runners on it (bench)
    it = chair_items(lift @ M) + [(tf(m, lift), k) for m, k in R_] + [(tf(m, lift), k) for m, k in KEY]
    asm(2, 'on the bench: drop the chair onto the runners at +50, slide back to 0 (2 clicks); key into the T-slot', it, camL,
        labels=[('runners hang under the chair on the rails', B.apply(lift, tg((-45, -40, -8)))), ('back key slid up into the chair T-slot', tuple(np.array(KEY[0][0].bounds.mean(0)) + [0, 0, 160]))])
    # 3 place
    it = seat + chair_items(M) + R_ + KEY
    asm(3, 'place the chair (with the runners on it) on the car seat, key against the seat back', it, cam,
        labels=[('chair + runners as one', tg((-60, 0, 60))), ('car seat (ESTIMATE)', tg((0, -150, -40)))])
    # 4 tack
    it = seat + chair_items(M, skip=('left_arm_rest', 'left_wing')) + R_ + KEY
    lines = []
    for x in (XR, -XR):
        for y in L['access']:
            it.append((tf(tack_screw(x, y, 0.5 if y == 44 else -B.K['spot_depth'] + 0.5, 30 if y == 16 else 35), M), 'screw'))
    for m, k in driver(tg((-XR, 44, 4)), M[:3, :3] @ np.array([0, 0, 1.0]), 260): it.append((m, k))
    asm(4, 'tack: driver down through each Ø13 hole, 4 × 30 / 4 × 35 pan heads into the seat skin (4 tacks)', it, cam,
        labels=[('driver through the Ø13 hole', tg((-XR, 44, 150))), ('front tack in the spool bore (y 16)', tg((XR, 16, 0))), ('rear tack (y 44)', tg((XR, 44, 0)))])
    # 5 lift
    up = B.T(0, 0, 220) @ M @ B.T(0, -50, 0)
    it = seat + [(m, 'ghost' if k != 'ghostm' else k) for m, k in chair_items(up, ghost=True)] + R_
    for x in (XR, -XR):
        for y in L['access']: it.append((tf(tack_screw(x, y, 0.5 if y == 44 else -B.K['spot_depth'] + 0.5), M), 'screw'))
    it.append((arrow(tg((-120, -60, 60)), tg((-120, -60, 60)) + np.array([0, 40, 200]), 4), 'mark'))
    asm(5, 'lift: slide the chair 50 forward and lift it off; the runners stay tacked in place', it, cam,
        labels=[('runners tacked exactly where the chair put them', tg((-45, -40, -8))), ('chair (see-through) lifted off', tuple(np.array(B.apply(up, (-60, 0, 100)))))])
    # 6 spools + all screws
    ex = B.T(0, 0, 0)
    it = seat + R_ + [(tf(m, B.T(0, 0, -40)), k) for m, k in SP] + [(tf(m, B.T(0, 0, 40)), k) for m, k in M6S]
    for x in (XR, -XR): it.append((tf(tack_screw(x, 44, 0.5, 35), M0), 'screw'))
    asm(6, 'chair off: drill the pilots, hole-saw Ø41, spools in from below, M6 into each spool, rear screw back in (exploded)', it, cam,
        labels=[('M6 × 30 + Ø20 washer into each spool (heads flush)', tuple(np.array(M6S[0][0].bounds.mean(0)) + [0, 0, 40])),
                ('spools: boss in the Ø41 hole, plate under the skin', tuple(np.array(SP[0][0].bounds.mean(0)) - [0, 0, 40])), ('runner', tg((-45, -30, -8)))])
    # 7 back foot
    it = seat + R_ + SP + M6S + ST
    cam7 = G.Cam((-1.0, 0.9, 0.6), (0, 60, info['info0']['z_c']), 700)
    asm(7, 'back: layers slide down their lanes onto the foot, stack M5, foot screwed to the seat back (4 × 4.5)', it, cam7,
        labels=[('foot 90, two lobes, 4 countersunk self-tappers', tuple(np.array(ST[-1][0].bounds.mean(0)))), ('layer(s) for this car / position', tuple(np.array(ST[0][0].bounds.mean(0))))])
    # 8 drop + slide + click
    di, ditems = scene11('M', 0, 0, drop_h=60, hardware=False, spools=False)
    it = seat + R_ + SP + ST + chair_items(di['Mc'], ghost=True) + [(m, 'part') for n, m, k, g in ditems if g == 'key']
    a = B.apply(di['Mc'], (-120, -40, 40)); b_ = B.apply(M0 @ B.T(0, -50, 0), (-120, -40, 40)); c_ = B.apply(M, (-120, -40, 40))
    it += [(arrow(a, b_, 4), 'mark'), (arrow(b_, c_, 4), 'mark')]
    asm(8, 'drop at +50 (teeth through the gaps), slide back: 1 click = +25, 2 clicks = 0; the key docks on the stack', it, cam,
        labels=[('chair at drop height, 50 ahead (see-through)', B.apply(di['Mc'], (-60, 0, 100))), ('down, then back', b_)])
    # 9 two M6 per side
    it = seat + chair_items(M, skip=('left_arm_rest', 'left_wing')) + R_ + SP + ST + KEY + [(tf(m, B.T(0, 0, 50)), k) for m, k in M6L]
    asm(9, '2 × M6 per side from inside the seat (cushion off) into the runner nuts; heads flush', it, cam,
        labels=[('M6 × 30 + Ø20 washer, 2 per side (shown lifted 50)', tuple(np.array(M6L[0][0].bounds.mean(0)) + [0, 0, 50]))])
    # 10 back lock
    it = seat + chair_items(M, skip=('left_arm_rest', 'left_wing')) + R_ + SP + ST + KEY + M6L
    pk = np.array(KEY[0][0].bounds.mean(0))
    bolt = B.m_iso7380(5, 30, washer=False); bolt = B.place_axis(bolt, pk + np.array([0, 60, 20]), (0, 1, 0)); it.append((bolt, 'screw'))
    asm(10, 'back lock: one M5 from the child side through the rail-floor slot into the stack; cushion back on (concept)', it, cam7,
        labels=[('M5 + captive slider washer (shown pulled out 60)', tuple(pk + np.array([0, 60, 20])))], notes=[('rough: M5 path into the stack is concept only', tuple(pk + np.array([0, 0, -60])))])


if __name__ == '__main__':
    names = sys.argv[1:] or list(SH)
    for n in names:
        t = time.time()
        try: SH[n]()
        except Exception:
            import traceback; traceback.print_exc(); print('FAILED', n)
        print(n, f'{time.time() - t:.1f}s', flush=True)
