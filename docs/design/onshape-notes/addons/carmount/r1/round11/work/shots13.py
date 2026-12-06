#!/usr/bin/env python3
"""page13/new concept pictures (slide rail joint, rail profiles, tacking, runner-to-seat, tilt 15).
usage: PYTHONDONTWRITEBYTECODE=1 <l10venv python> shots13.py [name ...]  (no args = all).
Chair frame: -y = front, z 0 = chair underside = runner top. Reuses page12 helpers (shots.py, lib12, gl12)."""
import sys, os, math, time
from shots import *          # page12 helpers (chair_items, runners, mirror, to_mf, to_tm, tack, hole_cutters, ring, pan_z, ...)
from PIL import Image
SH = {}


def shot13(fn): SH[fn.__name__] = fn; return fn


# ---------------------------------------------------------------- positions / rail layout (chair frame, right runner x 45)
XR = 45.0
POS = (0, 25, 50)                 # chair moved forward by this much (chair translates -y)
YC_LOCK = 80.0                    # lock hole / pin in the chair (seat pan, rear, under the cushion)
YR_LOCK = [YC_LOCK - p for p in POS]        # runner holes 80 / 55 / 30 (clear of the spool spot faces at 16 and 96)
SEGS = [(-80.0, 4.0), (28.0, 80.0)]   # rail is cut away over the front spool bolt (y 16) and stops before the rear one (y 96)
LEAD = (80.0, 89.0)                  # tapered lead-in at the back end of the rail
SPOOL_Y = (16.0, 96.0)


def prof(kind, grow=0.0):
    """rail cross-section in (x, z), x about the runner centre, z up from the runner top"""
    g = grow
    if kind == 'dove':
        pg = Polygon([(-6 - g, -0.5), (6 + g, -0.5), (9 + g, 6 + g), (-9 - g, 6 + g)])
    elif kind == 'T':
        pg = unary_union([sbox(-4.5 - g, -0.5, 4.5 + g, 3.4 + g), sbox(-9 - g, 3.0 - g, 9 + g, 7.0 + g)])
    else:
        pg = sbox(-8 - g, -0.5, 8 + g, 6 + g).buffer(-1.8, join_style=1).buffer(1.8, join_style=1) if g == 0 else \
            sbox(-8 - g, -0.5, 8 + g, 6 + g)
        if g == 0: pg = pg.intersection(sbox(-20, -0.5, 20, 6)).union(sbox(-8, -0.5, 8, 2))
    return pg


def along_y(pg, y0, y1, xc=XR):
    m = trimesh.creation.extrude_polygon(pg, y1 - y0)
    A = np.eye(4); A[:3, :3] = [[1, 0, 0], [0, 0, 1], [0, 1, 0]]
    m.apply_transform(A); m.invert(); m.apply_translation((xc, y0, 0)); return m


def lead_in(pg, y0, y1, xc=XR, s=0.55):
    """tapered tongue end: hull of the full profile at y0 and a smaller one at y1"""
    a = np.array(pg.exterior.coords)[:-1]
    b = a * [s, 0.55] + [0, 0]
    P0 = np.c_[a[:, 0] + xc, np.full(len(a), y0), a[:, 1]]; P1 = np.c_[b[:, 0] + xc, np.full(len(b), y1), b[:, 1]]
    return trimesh.convex.convex_hull(np.vstack([P0, P1]))


def rail(kind='dove', xc=XR, holes=(), bumps=True, leadin=True):
    pg = prof(kind)
    segs = []
    for y0, y1 in SEGS:
        segs.append(along_y(pg, y0, y1, xc))
    if leadin and kind == 'dove':
        segs.append(lead_in(pg, LEAD[0] - 0.01, LEAD[1], xc, 0.6))
    else:
        segs.append(along_y(pg, LEAD[0] - 0.01, LEAD[1], xc))
    m = to_mf(segs[0])
    for s in segs[1:]: m = m + to_mf(s)
    for y in holes:
        m = m - to_mf(cyl(3.3, 40, (xc, y, 0), sections=32))
    out = [(to_tm(m), 'part')]
    if bumps:
        hw = {'dove': 7.6, 'T': 9.0, 'flat': 8.0}[kind]; zb = {'dove': 3.6, 'T': 5.0, 'flat': 3.0}[kind]
        for y in YR_LOCK:
            for sx in (1, -1):
                out.append((trimesh.creation.icosphere(2, radius=1.5).apply_translation((xc + sx * hw, y, zb)), 'part'))
    return out


def runner_plain(theta=0, holes=()):
    """runner without the old pill keys (top sliced at z 0); optional lock holes"""
    r = runner_local(theta, 0, 1)
    r = r.slice_plane((0, 0, -0.02), (0, 0, -1), cap=True)
    if holes:
        try:
            m = to_mf(r)
            for y in holes: m = m - to_mf(cyl(3.3, 60, (XR, y, -5), sections=32))
            r2 = to_tm(m)
            if len(r2.faces) > 100: r = r2
        except Exception as e:
            print('runner holes skipped', e)
    return r


_CH = {}


def chair_channel(kind='dove', flare=True):
    """chair base with a channel cut under each runner; the channel walls (a band around it) shown purple = chair change"""
    if kind in _CH: return _CH[kind]
    B.chair_parts()
    cut = None; env = None
    for xc in (XR, -XR):
        c = to_mf(along_y(prof(kind, 0.4), -100, 125, xc))
        if flare:
            c = c + to_mf(lead_in(prof(kind, 2.2), -100, -84, xc, 0.75))
        e = to_mf(along_y(sbox(-14, -1, 14, 10.5), -95, 125, xc))
        cut = c if cut is None else cut + c; env = e if env is None else env + e
    b = B.P.from_tm(P.MESHES['chair0_base'])
    out = {'chair_base': to_tm(b - env - cut), 'chair_base_hl8': to_tm((b ^ env) - cut), 'plain': to_tm(b - cut)}
    _CH[kind] = out; return out


def chair_on(kind, M=I4, ghost=False, skip=(), pos=0, plain=False):
    base = chair_channel(kind)
    Mt = M @ T(0, -pos, 0)
    it = []
    for n in CHAIR:
        if n in skip: continue
        nm = 'chair_' + n
        m = base.get(nm, P.MESHES[nm])
        k = 'mod' if nm == 'chair_base_hl8' else P.KIND[nm]
        if nm == 'chair_base_hl8' and ghost: k = 'ghostm'
        elif ghost: k = 'ghost'
        if nm == 'chair_base_hl8' and plain: continue
        if nm == 'chair_base' and plain: m = base['plain']
        it.append((tf(deci(m, 0.4, 60000), Mt), k))
    return it


LOW = ('mid_back', 'top_back', 'left_wing', 'right_wing', 'left_arm_rest', 'right_arm_rest')


def both_runners(kind='dove', holes=YR_LOCK, leadin=True, rail_holes_left=True):
    r = runner_plain(0, holes)
    it = [(r, 'part'), (mirror(r), 'part')]
    it += rail(kind, XR, holes)
    it += rail(kind, -XR, holes if rail_holes_left else ())
    return it


def compose(name, halves, title, extra_tag=None):
    W = Image.new('RGB', (1400, 860), (0xf3, 0xf2, 0xef))
    for i, p in enumerate(halves):
        W.paste(Image.open(p), (i * 700, 0)); os.remove(p)
    G.overlay(W, None, title, [], [], True, None, 15, 'CONCEPT SHAPES · car = ESTIMATE', extra_tag)
    d = __import__('PIL.ImageDraw', fromlist=['x']).Draw(W); d.line([(700, 44), (700, 850)], fill=(205, 202, 196), width=1)
    W.save(o(name), optimize=True); print('wrote', o(name))


def m6(x, y, z, L=30, M=I4):
    m = B.m_iso7380(6, L); m.apply_transform(M @ T(x, y, z)); return (m, 'screw')


def vline(p0, p1, c=0x2b2a28, w=1.5, dash=4, a=0.85): return (np.array([p0, p1], float), c, w, dash, a)


# ================================================================ JOINT LOCK A: 2 M6
@shot13
def lock_A_bolts():
    pos = 25
    it = both_runners('dove') + chair_on('dove', ghost=True, skip=LOW, pos=pos)
    zt = pan_z(XR, YC_LOCK)
    for sx in (1, -1):
        it.append(m6(sx * XR, YC_LOCK - pos, zt + 45, 30))
    lines = [vline((sx * XR, YC_LOCK - pos, zt + 40), (sx * XR, YC_LOCK - pos, 4)) for sx in (1, -1)]
    cam = G.Cam((1.0, -1.05, 0.75), (0, 10, 5), 640)
    G.render(it, cam, o('lock_A_bolts'), 'Lock A: slide the chair on the rails, then 2 × M6 down from inside the seat (chair at +25 here)',
             labels=[('rail on top of each runner (printed with it)', (XR, -60, 6)),
                     ('channel under the chair (chair change, purple)', (-XR, -120, 8)),
                     ('runner holes for 0 / +25 / +50 (nut below)', (XR, 30, 6)),
                     ('click bumps beside each hole', (XR + 7.6, 80, 3.6)),
                     ('M6 from inside the seat, one per runner (hole under the cushion)', (XR, YC_LOCK - pos, zt + 50)),
                     ('rail cut away over the front spool bolt; tapered lead-in at its back end', (-XR, 16, 2)),
                     ('chair seat (see-through)', (-80, -60, 20))],
             notes=[('rough concept', (0, 150, -30))], galpha=0.14)


@shot13
def lock_A_bolts_2():
    it = both_runners('dove') + chair_on('dove', skip=('left_wing', 'right_wing'))
    for p in (25, 50):
        it += chair_on('dove', ghost=True, skip=('left_wing', 'right_wing', 'base_hl8'), pos=p)
    zt = pan_z(XR, YC_LOCK)
    lines = []
    for p, c in zip(POS, (0x2b2a28, 0x7a6a50, RED)):
        lines.append((np.array([[100, -90 - p, -40], [100, -90 - p, 330]]), c, 2, 6, 0.9))
    lines.append((np.array([[100, -86, -60], [100, -86, -20]]), 0x9a3412, 2, 0, 1.0))
    cam = G.Cam((1, -0.02, 0.08), (0, 10, 120), 900, ortho=520)
    G.render(it, cam, o('lock_A_bolts_2'), 'Side view: chair at 0, +25 and +50 mm on the same runners (ghosts), runner never past the chair front',
             labels=[('chair at 0 (solid)', (60, 40, 160)), ('+25 (ghost)', (100, -115, 330)), ('+50 (ghost)', (100, -140, 260)),
                     ('runner front stays behind every chair front', (100, -86, -40)),
                     ('lock holes in the runner: chair at 0 / +25 / +50 uses the hole at y 80 / 55 / 30 (M6 from inside the seat)', (100, 55, -30)),
                     ('runner + rail', (100, 100, -8)), ('chair at 0: front edge', (100, -90, 300))],
             lines=lines + [(np.array([[100, y, -45], [100, y, -20]]), RED, 2.5, 0, 1.0) for y in YR_LOCK])


# ================================================================ JOINT LOCK B: spring pin
def pin_parts(x, ychair, zt, up=0.0):
    """spring pin in a printed cup on the seat pan: steel pin Ø6, collar, spring, cup, pull ring"""
    it = []
    z0 = -6.0 + up
    it.append((cyl(3.0, 52, (x, ychair, z0 + 26), sections=24), 'steel'))
    it.append((cyl(4.6, 2.0, (x, ychair, zt + 3.5 + up), sections=24), 'steel'))           # collar
    for k in range(7):                                                                      # spring coils
        t = trimesh.creation.torus(major_radius=4.4, minor_radius=0.55, major_sections=28, minor_sections=8)
        t.apply_translation((x, ychair, zt + 5.5 + up + k * 1.6 * (1 - up / 40))); it.append((t, 'screw'))
    cup = trimesh.creation.annulus(r_min=5.4, r_max=8.0, height=17, sections=40); cup.apply_translation((x, ychair, zt + 8.5))
    cap = trimesh.creation.annulus(r_min=3.3, r_max=8.0, height=2, sections=40); cap.apply_translation((x, ychair, zt + 18))
    it += [(cup, 'mod'), (cap, 'mod')]
    ring_ = trimesh.creation.torus(major_radius=9, minor_radius=1.4, major_sections=40, minor_sections=10)
    ring_.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, (0, 1, 0))); ring_.apply_translation((x, ychair, z0 + 52 + 9))
    it.append((ring_, 'steel'))
    return it


@shot13
def lock_B_pin():
    pos = 25
    it = both_runners('dove', rail_holes_left=False) + chair_on('dove', ghost=True, skip=LOW, pos=pos)
    zt = pan_z(XR, YC_LOCK)
    it += pin_parts(XR, YC_LOCK - pos, zt)
    cam = G.Cam((1.0, -1.05, 0.75), (0, 10, 5), 640)
    G.render(it, cam, o('lock_B_pin'), 'Lock B: a spring pin on the chair drops into a rail hole at each position (click = locked)',
             labels=[('pull ring: lift to slide, let go to lock', (XR, YC_LOCK - pos, 64)),
                     ('printed spring cup on the seat pan (chair change)', (XR + 8, YC_LOCK - pos, zt + 12)),
                     ('pin holes for 0 / +25 / +50', (XR, 30, 6)), ('click bumps help find the hole', (XR + 7.6, 80, 3.6)),
                     ('other rail just guides (no pin)', (-XR, -40, 6)), ('chair seat (see-through)', (-80, -60, 20))],
             notes=[('rough concept', (0, 150, -30))], galpha=0.14)


@shot13
def lock_B_pin_2():
    zt = pan_z(XR, YC_LOCK)
    r = runner_plain(0, YR_LOCK)
    it = [(r, 'part', True)] + [(m, k, True) for m, k in rail('dove', XR, YR_LOCK, bumps=False)]
    it += [(m, k, True) for m, k in chair_on('dove', skip=LOW, plain=True)]
    caps = []
    for m, k, _ in it:
        caps += cap(m, 'capc' if k == 'chair' else 'capp', 0, n=(1, 0, 0), off=0.08, origin=(XR, 0, 0))
    it += caps
    pp = pin_parts(XR, YC_LOCK, zt)
    it += [(m, k, k in ('mod',)) for m, k in pp]
    cam = G.Cam((1, 0.02, 0.05), (XR, 68, 22), 330)
    G.render(it, cam, o('lock_B_pin_2'), 'Close-up, cut along the rail: the pin is pushed down by its spring into the runner hole',
             labels=[("pull ring", (XR, YC_LOCK, 64)), ('spring (steel, bought)', (XR, YC_LOCK + 4.4, zt + 9)),
                     ('printed cup + cap (chair change)', (XR, YC_LOCK - 8, zt + 14)), ('steel pin Ø6', (XR, YC_LOCK, zt + 28)),
                     ('pin tip 12 mm into rail + runner', (XR, YC_LOCK, -4)), ('next hole (+25)', (XR, 55, 3)),
                     ('seat pan', (XR, 50, 10)), ('runner', (XR, 100, -8))],
             notes=[('rough concept', (XR, 30, 60))], clip=(-1, 0, 0, XR))


# ================================================================ JOINT LOCK C: cam lever
@shot13
def lock_C_cam():
    pos = 18
    YCAM = 78.0                         # cam in the chair at y 78: over the rail for every position 0..+50
    it = both_runners('dove', holes=())
    it = [x for x in it if not (x[0].bounds[1, 0] - x[0].bounds[0, 0] < 4)]   # no click bumps (stepless)
    it += chair_on('dove', ghost=True, skip=LOW, pos=pos)
    y0 = YCAM - pos
    for sx in (1, -1):
        xc = sx * XR
        it.append((cyl(7.0, 16, (xc, y0, 12.5), (1, 0, 0), 40), 'mod'))                 # eccentric over the rail
        it.append((cyl(2.5, 58, (xc + sx * 27, y0, 13.5), (1, 0, 0), 20), 'steel'))      # shaft through the seat pan
        it.append((cyl(9, 8, (sx * 98, y0, 13.5), (1, 0, 0), 40), 'part'))               # lever hub outside the chair side
        lev = rbox((6, 80, 9), (sx * 99, y0 - 40, 13.5), 2.5)
        lev.apply_transform(T(0, y0, 13.5) @ trimesh.transformations.rotation_matrix(math.radians(sx * 0), (1, 0, 0)) @ T(0, -y0, -13.5))
        it.append((lev, 'part')); it.append((rbox((9, 16, 12), (sx * 99.5, y0 - 80, 13.5), 3), 'rubber'))
    lines = [(np.array([[XR + 9, y, 6.5], [XR + 9, y, 7.6]]), 0x2b2a28, 2, 0, 1.0) for y in np.arange(-70, 80, 5)]
    cam = G.Cam((1.0, -0.55, 0.6), (10, 20, 10), 600)
    G.render(it, cam, o('lock_C_cam'), 'Lock C: a cam lever near the chair rear clamps the rail anywhere along it (stepless)',
             labels=[('cam lever on the chair side, one per side: flat along the side = clamped', (99, y0 - 60, 18)),
                     ('eccentric inside the seat pan presses the rail down; the dovetail takes the pull', (XR, y0, 19)),
                     ('shaft through the seat pan (chair change)', (70, y0, 14)),
                     ('scale marks on the rail (stepless, any spot)', (XR + 9, 0, 7)),
                     ('no holes, no bumps in the rail', (-XR, -40, 6)), ('chair seat (see-through), here at about +18', (-80, -60, 20))],
             notes=[('rough concept', (-60, 150, -30))], lines=lines, galpha=0.14)


# ================================================================ RAIL PROFILES (cross-sections at y 30, through a click bump)
def cap(m, kind, y, n=(0, 1, 0), off=-0.08, origin=None):
    """flat section cap of mesh m on the plane through y (normal n), drawn unclipped just in front of the cut"""
    try:
        sec = m.section(plane_origin=origin if origin is not None else (0, y, 0), plane_normal=n)
        if sec is None: return []
        p2, to3 = sec.to_planar()
        out = []
        for pg in p2.polygons_full:
            e = trimesh.creation.extrude_polygon(pg, 0.05); e.apply_transform(to3)
            e.apply_translation(np.asarray(n, float) * off); out.append((e, kind, False))
        return out
    except Exception as ex:
        print('cap failed', ex); return []


def section(kind, ysec=30.0, w=1400, half_cam=None, labels=(), title='', out=None, notes=()):
    r = runner_plain(0)
    it = [(r, 'part', True)] + [(m, k, True) for m, k in rail(kind, XR, ())]
    it += [(m, k, True) for m, k in chair_on(kind, skip=LOW, plain=True)]
    caps = []
    for m, k, _ in it:
        if k in ('part', 'chair') and m.bounds[0, 1] < ysec < m.bounds[1, 1]: caps += cap(m, 'capc' if k == 'chair' else 'capp', ysec)
    it += caps
    cam = half_cam or G.Cam((0.32, -1, 0.28), (XR, ysec, 4), 175, W=w)
    ch = np.array(prof(kind, 0.4).exterior.coords)
    ch = ch[ch[:, 1] > -0.4] if False else ch
    pts = np.c_[ch[:, 0] + XR, np.full(len(ch), ysec - 0.3), np.maximum(ch[:, 1], 0.0)]
    lines = [(pts, 0x8e3fd6, 2.5, 0, 1.0)]
    G.render(it, cam, out, title, labels=labels, notes=notes, clip=(0, 1, 0, -ysec), tag=(w == 1400), lines=lines)


@shot13
def prof_A_dove():
    t1 = o('_l'); t2 = o('_r')
    section('dove', 30, 700, G.Cam((0.12, -1, 0.1), (XR, 30, 1), 120, W=700), out=t1,
            labels=[('dovetail tongue: 12 at the root, 18 at the top, 6 tall (printed with the runner)', (XR, 30, 4)),
                    ('matching channel cut in the chair base, 0.4 clearance (purple outline)', (XR + 9.4, 30, 7.5)),
                    ('click bump Ø3 (one dimple in the channel)', (XR + 7.6, 30, 3.6)),
                    ('runner', (XR, 30, -9)), ('seat pan', (XR - 20, 30, 15))])
    r = runner_plain(0)
    it = [(r, 'part')] + rail('dove', XR, YR_LOCK)
    G.render(it, G.Cam((0.9, 1.0, 0.75), (XR, 95, 0), 230, W=700), t2, '',
             labels=[('flared (tapered) lead-in at the back end: the channel finds the rail', (XR, 86, 2.5)),
                     ('rail stops before the rear spool bolt', (XR, 96, -3)), ('click bumps', (XR + 7.6, 80, 3.6))],
             tag=False, notes=[('rough concept', (XR, 40, 20))])
    compose('prof_A_dove', [t1, t2], 'Rail profile A: dovetail. Left: cut across. Right: the back end of the runner rail')


@shot13
def prof_B_T():
    NAME = 'prof_B_T'
    section('T', 30, title='Rail profile B: T-rail, cut across (stem 9 wide, head 18 wide, 7 tall)',
            labels=[('T-rail: head holds the chair down', (XR, 30, 5)), ('stem', (XR - 4.5, 30, 1.5)),
                    ('T-channel cut in the chair base (purple outline), 0.4 clearance', (XR + 9.4, 30, 6)),
                    ('runner', (XR, 30, -9)), ('seat pan', (XR - 20, 30, 15))],
            notes=[('rough concept', (XR + 20, 30, -14))], half_cam=G.Cam((0.12, -1, 0.1), (XR, 30, 1), 105), out=o(NAME))


@shot13
def prof_C_flat():
    NAME = 'prof_C_flat'
    section('flat', 30, title='Rail profile C: plain rounded rail, no undercut (the bolts or pin hold it down)',
            labels=[('plain rail 16 wide × 6 tall, rounded top', (XR, 30, 5)),
                    ('plain slot in the chair base (purple outline): chair lifts off when unlocked', (XR + 8.4, 30, 6)),
                    ('runner', (XR, 30, -9)), ('seat pan', (XR - 20, 30, 15))],
            notes=[('rough concept', (XR + 20, 30, -14))], half_cam=G.Cam((0.12, -1, 0.1), (XR, 30, 1), 105), out=o(NAME))


# ================================================================ TACK (positioning without extra pieces)
def pan_head(origin, L=30, M=I4):
    hd = trimesh.creation.icosphere(2, radius=1.0); hd.apply_scale((4.0, 4.0, 2.8)); hd = hd.slice_plane((0, 0, 0), (0, 0, 1), cap=True)
    sh = cyl(1.9, L, (0, 0, -L / 2), sections=20)
    tip = trimesh.creation.cone(radius=1.9, height=4, sections=20); tip.apply_transform(trimesh.transformations.rotation_matrix(math.pi, (1, 0, 0))); tip.apply_translation((0, 0, -L))
    m = trimesh.util.concatenate([hd, sh, tip]); m.apply_translation(origin); m.apply_transform(M); return (m, 'screw')


@shot13
def tack_A_boltholes():
    M, info, items = scene('M', 0, 0.0)
    it = car('M') + chair_items(M) + kit(items, skip=('m6',))
    for x, y in B.CM.HOLES: it.append(pan_head((x, y, 0.0), 30, M))
    for m, k in driver((45, -33.4, 1.5), (0, 0, 1), 330): it.append((tf(m, M), k))
    p = B.apply(M, (0, 10, 60)); tgt = lambda q: B.apply(M, q)
    cam = G.Cam((-0.75, 0.9, 1.25), p + np.array([0, 0, 60]), 1150)
    G.render(it, cam, o('tack_A_boltholes'), 'Tack A: the driver goes down the chair\'s own M6 holes; 4 × 30 screw through the runner bolt hole',
             labels=[('driver, straight down the M6 hole', tgt((45, -33.4, 200))), ('chair M6 holes: no new holes in the chair', tgt((-45, -33.4, 20))),
                     ('rear: same, through the rear M6 hole', tgt((-45, 54.5, 20))),
                     ('runners under the chair', tgt((-45, -80, -8))), ('car seat (ESTIMATE)', tgt((0, -160, -25)))],
             clip=(1, 0, 0, 75))


@shot13
def tack_A_boltholes_2():
    M, info, items = scene('M', 0, 0.0)
    it = [(m, k, True) for m, k in car('M') + chair_items(M) + kit(items, skip=('m6',))]
    it.append(pan_head((45, -33.4, 0.0), 30, M) + (False,))
    for m, k in driver((45, -33.4, 1.8), (0, 0, 1), 260): it.append((tf(m, M), k, False))
    pc = B.apply(M, (45, -33.4, 0)); nx = M[:3, :3] @ np.array([1.0, 0, 0]); n = -nx; c = -float(n @ pc[:3])
    cam = G.Cam(tuple(-n + np.array([0, 0, 0.08])), B.apply(M, (45, -25, 15)), 320)
    tg = lambda q: B.apply(M, q)
    G.render(it, cam, o('tack_A_boltholes_2'), 'Section through the front M6 hole: driver, chair hole, 4 × 30 pan head on the runner, car seat',
             labels=[('driver shaft Ø5 fits the Ø6.6 chair hole', tg((45, -33.4, 60))), ('chair seat pan (M6 hole, counterbore on top)', tg((45, -10, 12))),
                     ('pan head sits on the runner\'s Ø6.4 bolt hole', tg((45, -33.4, 1))), ('runner', tg((45, 0, -8))),
                     ('screw tip into the car seat', tg((45, -33.4, -30))), ('car seat (ESTIMATE)', tg((45, 10, -45)))],
             notes=[('check: a pan head Ø8 will not pass the Ø6.6 chair hole; drop it in the runner first', tg((45, -90, 40)))],
             clip=(*n, c))


@shot13
def tack_B_front():
    base = chair_holed(hole_cutters(FRONT))
    M, info, items = scene('M', 0, 0.0)
    it = car('M') + chair_items(M, base) + kit(items, skip=('m6',))
    for x, y in FRONT:
        it.append(pan_head((x, y, 0.0), 30, M)); it.append((tf(ring(x, y, pan_z(x, y) + 0.4)[0], M), 'mod'))
    for x, y in [(45, 54.5), (-45, 54.5)]: it.append(pan_head((x, y, 0.0), 30, M))
    for m, k in driver((45, 54.5, 1.5), (0, 0, 1), 330): it.append((tf(m, M), k))
    p = B.apply(M, (0, 10, 60)); tgt = lambda q: B.apply(M, q)
    cam = G.Cam((-0.75, 0.9, 1.25), p + np.array([0, 0, 60]), 1150)
    G.render(it, cam, o('tack_B_front'), 'Tack B: Ø13 access holes at the front only; the rear tack goes through the rear M6 hole',
             labels=[('front: Ø13 access hole (chair change), one per runner', tgt((-45, -12, 20.5))),
                     ('rear: driver down the rear M6 hole', tgt((45, 54.5, 200))), ('rear tack in the runner bolt hole', tgt((-45, 54.5, 20))),
                     ('runners under the chair', tgt((-45, -80, -8))), ('car seat (ESTIMATE)', tgt((0, -160, -25)))],
             clip=(1, 0, 0, 75))


@shot13
def tack_C_tape():
    M, info, items = scene('M', 0, 0.0)
    it = car('M') + chair_items(M @ T(0, 0, 170), ghost=True) + kit(items, groups=('runner',))
    for sx in (1, -1):
        for y0, y1 in ((-80, -20), (40, 110)):
            tp = rbox((34, y1 - y0, 1.4), (sx * 45, (y0 + y1) / 2, -16.4), 0.5); it.append((tf(tp, M), 'tape'))
    a0 = B.apply(M, (95, 20, 30)); a1 = B.apply(M, (95, 20, 150)); it.append((arrow(a0, a1, 3.5), 'mark'))
    tgt = lambda q: B.apply(M, q)
    cam = G.Cam((-0.8, -0.75, 0.75), B.apply(M, (0, 10, 70)), 820)
    G.render(it, cam, o('tack_C_tape'), 'Tack C: no tacks, tape pads only. Lift the chair off; the runners stay where they are',
             labels=[('chair lifted off (see-through)', tgt((-60, 0, 250))), ('tape pads under each runner (2 per runner)', tgt((-62, -50, -16.4))),
                     ('runners stay taped to the seat', tgt((-45, 60, -8))), ('car seat (ESTIMATE)', tgt((0, -150, -25)))],
             notes=[('rough concept', tgt((120, 120, 200)))])


# ================================================================ RUNNER TO CAR SEAT (local, flat seat skin drawn under the right runner)
SKIN_T = 2.5
Z_SKIN = -16.0          # skin top = runner bottom (flat; the real seat curves)


def skin(holes=(), r=20.5, half=False):
    pg = sbox(0, -110, 92, 140)
    for y, rr in holes: pg = pg.difference(Point(XR, y).buffer(rr, 64))
    m = extrude(pg, SKIN_T, Z_SKIN - SKIN_T)
    return (m, 'seat')


def spool_local():
    M, info, items = scene('M', 0, 0.0)
    Mi = np.linalg.inv(M)
    out = []
    for nm, m, k, g in items:
        if g != 'spool': continue
        mm = tf(m, Mi)
        c = mm.bounds.mean(0)
        if c[0] > 0: out.append(deci(mm, 0.35))
    return out


@shot13
def seat_A_spools():
    r = runner_plain(0)
    sp = spool_local()
    zb = min(s.bounds[0, 2] for s in sp)
    UP, DN = 55.0, 60.0
    it = [(tf(r, T(0, 0, UP)), 'part'), skin([(y, 20.5) for y in SPOOL_Y])]
    for s in sp:
        sh_ = T(0, 0, -DN - (s.bounds[1, 2] - Z_SKIN) + 6); it.append((tf(s, T(0, 0, -DN)), 'part'))
    for y in SPOOL_Y: it.append(m6(XR, y, -5.2 + 1.6 + UP + 45, 30))
    lines = [vline((XR, y, UP + 60), (XR, y, zb - DN - 5)) for y in SPOOL_Y]
    lines += [(circle((XR, y, Z_SKIN + 0.2), 20.5), RED, 2.5, 0, 1.0, True) for y in SPOOL_Y]
    cam = G.Cam((1.0, -0.85, 0.32), (XR, 30, -20), 560)
    G.render(it, cam, o('seat_A_spools'), 'Runner to seat A (today): Ø41 hole-saw, a printed spool with its plate under the seat skin, M6 (exploded)',
             labels=[('M6 × 30 (2 per runner)', (XR, 96, UP + 45)), ('runner', (XR, -40, UP - 8)),
                     ('Ø41 hole-saw hole in the seat skin (red)', (XR + 20, 16, Z_SKIN)), ('seat skin (ESTIMATE, drawn flat)', (80, -90, Z_SKIN)),
                     ('spool: boss fills the hole, plate under the skin, nut inside', (XR, 96, zb - DN + 4))],
             lines=lines)


@shot13
def seat_B_screws():
    r = runner_plain(0)
    UP = 40.0
    ys = (-60.0,) + SPOOL_Y
    it = [(r, 'part'), skin()]
    for y in ys:
        z = 0.0 if y < 0 else -5.2
        w = cyl(14, 3, (XR, y, z + 1.5 + UP), sections=48); it.append((w, 'part'))
        it.append(pan_head((XR, y, z + 3 + UP + 6), 40))
    lines = [vline((XR, y, UP + 20), (XR, y, -40)) for y in ys]
    pts = [(XR, y, Z_SKIN - SKIN_T) for y in ys]
    cam = G.Cam((1.0, -0.85, 0.45), (XR, 20, -5), 520)
    G.render(it, cam, o('seat_B_screws'), 'Runner to seat B: self-tapping screws with big printed washers straight into the seat plastic, no spools',
             labels=[('5 × 40 self-tapping screw, 3 per runner', (XR, 96, UP + 12)), ('printed washer Ø28 × 3', (XR + 14, -60, UP + 1.5)),
                     ('no hole-saw: a Ø4 pilot hole per screw', (XR, -60, Z_SKIN)), ('runner (spot faces take the washer)', (XR, 40, -8)),
                     ('seat skin (ESTIMATE, drawn flat, 2.5 thick)', (80, -90, Z_SKIN))],
             notes=[('rough concept; screws grip only 2.5 mm of plastic', (XR, 130, -30))], lines=lines)


@shot13
def seat_C_bolt():
    r = runner_plain(0)
    UP, DN = 45.0, 50.0
    ys = (-60.0,) + SPOOL_Y
    it = [(tf(r, T(0, 0, UP)), 'part'), skin([(y, 3.5) for y in ys])]
    zs = Z_SKIN - SKIN_T - 0.3
    strip = rbox((40, 210, 6), (XR, 15, zs - 3 - DN), 2.0)
    try:
        m = to_mf(strip)
        for y in ys:
            m = m - to_mf(cyl(3.3, 20, (XR, y, zs - DN), sections=24))
            hx = trimesh.creation.cylinder(radius=10.3 / math.sqrt(3), height=4.5, sections=6); hx.apply_translation((XR, y, zs - 6 - DN + 2.2))
            m = m - to_mf(hx)
        strip = to_tm(m)
    except Exception as e: print('strip', e)
    it.append((strip, 'part'))
    for y in ys:
        z = 0.0 if y < 0 else -5.2
        it.append(m6(XR, y, z + 1.6 + UP + 40, 35))
        n = B.nut(); n.apply_translation((XR, y, zs - 6 - DN - 8)); it.append((n, 'screw'))
    lines = [vline((XR, y, UP + 50), (XR, y, zs - DN - 20)) for y in ys]
    cam = G.Cam((1.0, -0.85, 0.3), (XR, 20, -25), 600)
    G.render(it, cam, o('seat_C_bolt'), 'Runner to seat C: M6 through-bolts into ONE long printed backing strip under the seat skin (exploded)',
             labels=[('M6 × 35, 3 per runner', (XR, 96, UP + 40)), ('runner', (XR, -40, UP - 8)),
                     ('Ø7 holes in the seat skin only (no hole-saw)', (XR, -60, Z_SKIN)), ('seat skin (ESTIMATE, drawn flat)', (80, -95, Z_SKIN)),
                     ('one printed backing strip per runner, 40 × 210 × 6', (XR + 20, 60, zs - DN - 3)),
                     ('M6 nuts sit in hex pockets in the strip', (XR, -60, zs - DN - 14))],
             notes=[('rough concept; the strip goes in from under the seat', (XR, 140, -90))], lines=lines)


# ================================================================ TILT 15
@shot13
def tilt15():
    M, info, items = scene('M', 15, 0.0)
    it = car('M') + chair_items(M) + kit(items)
    pf = B.apply(M, (0, -90, 0)); D = info['D_seat']
    cam = G.Cam((-1, 0.03, 0.12), B.apply(M, (0, 0, 60)) + np.array([0, 40, 80]), 1250)
    zs = (40, 560)
    lines = [(np.array([[0, pf[1], zs[0]], [0, pf[1], zs[1]]]), RED, 2, 6, 0.9)]
    tgt = lambda q: B.apply(M, q)
    G.render(it, cam, o('tilt15'), 'Tilt 15°: the 15° runner in the medium car (Jeep), chair on it, side view',
             labels=[('red dashed line = chair front: nothing ahead of it', (0, pf[1], 520)), ('15° runner (wedge), one per side', tgt((-45, 0, -30))),
                     ('chair tilted back 15°', tgt((-60, 20, 150))), ('car seat (ESTIMATE)', (0, D - 60, 150))],
             notes=[('joint shown as today (keys); rail not drawn here', tgt((0, 140, -60)))], clip=(1, 0, 0, 0), lines=lines)


# ================================================================ HOW THE CHAIR GETS ONTO THE RAILS
GAPS = [(-55.0, -30.0), (4.0, 28.0)]                        # gaps in the rail (front one is also the spool-bolt gap)
HEADS = [(-80.0, -55.0), (-30.0, 4.0), (28.0, 80.0)]
SLIDE = 25.0


def rail_gapped(xc):
    pg = prof('dove'); m = None
    for y0, y1 in HEADS:
        a = to_mf(along_y(pg, y0, y1, xc)); m = a if m is None else m + a
    m = m + to_mf(lead_in(pg, 79.99, 89.0, xc, 0.6))
    return (to_tm(m), 'part')


def teeth(dy=0.0, dz=0.0, kind='mod'):
    """chair-side teeth: the channel lips that are left, 20 long, one pair per gap per runner (chair frame at drop position)"""
    out = []
    for xc in (XR, -XR):
        for g0, g1 in GAPS:
            yc = (g0 + g1) / 2 + dy
            for sx in (1, -1):
                pg = Polygon([(sx * 6.4, 0.0), (sx * 13.0, 0.0), (sx * 13.0, 4.0), (sx * 7.6, 4.0)])
                pg = pg if pg.exterior.is_ccw else Polygon(list(pg.exterior.coords)[::-1])
                out.append((tf(along_y(pg, yc - 10, yc + 10, xc), T(0, 0, dz)), kind))
    return out


def on_rails():
    r = runner_plain(0)
    return [(r, 'part'), (mirror(r), 'part'), rail_gapped(XR), rail_gapped(-XR)]


@shot13
def on_A_drop():
    H = 70.0
    it = on_rails() + chair_on('dove', ghost=True, skip=LOW, pos=SLIDE, M=T(0, 0, H)) + teeth(-0.0, H)
    it = [x for x in it if not (x[1] == 'ghostm')]
    for sx in (1, -1):
        it.append((arrow((sx * 78, -10, H + 10), (sx * 78, -10, 12), 3.0), 'mark'))
    it.append((arrow((78, -60, 6), (78, -60 + SLIDE + 8, 6), 2.5), 'mark'))
    cam = G.Cam((1.0, -1.0, 0.75), (0, 0, 25), 650)
    G.render(it, cam, o('on_A_drop'), 'On A: drop straight down (teeth through the rail gaps), then slide back 25 mm to engage',
             labels=[('1. drop: chair straight down', (78, -10, H)), ('2. slide back 25 mm', (78, -45, 6)),
                     ('teeth under the chair (what is left of the channel lips), 20 long', (XR + 10, 16, H + 2)),
                     ('gaps in the rail, 25 long: the teeth pass through here', (-XR, -42.5, 3)),
                     ('rail heads: the teeth end up under these', (-XR, 50, 6)), ('chair at drop height (see-through)', (-80, -60, H + 20))],
             notes=[('rough concept', (0, 150, -30))], galpha=0.14)


@shot13
def on_A_drop_2():
    H = 70.0
    it = on_rails()
    it += chair_on('dove', ghost=True, skip=('left_wing', 'right_wing', 'base_hl8'), pos=SLIDE, M=T(0, 0, H))
    it += chair_on('dove', skip=('left_wing', 'right_wing', 'base_hl8'))
    it = [(m, k, k not in ('ghost',)) for m, k in it]
    it += [(m, 'ghostm', False) for m, k in teeth(0, H)] + [(m, 'mod', False) for m, k in teeth(SLIDE, 0)]
    cam = G.Cam((1, -0.02, 0.08), (0, 10, 60), 900, ortho=330)
    lines = [vline((100, -42.5, H - 5), (100, -42.5, 8), RED, 2.5, 0, 1.0), vline((100, -42.5, 8), (100, -42.5 + SLIDE, 8), RED, 2.5, 0, 1.0)]
    G.render(it, cam, o('on_A_drop_2'), 'Side view, cut at the right rail: chair at drop height (see-through), then down and 25 mm back',
             labels=[('chair at drop height, 25 mm forward (see-through)', (60, -80, 140)), ('chair engaged (solid)', (60, 40, 60)),
                     ('teeth at drop (pale purple) pass the gaps', (XR, -42.5, H + 2)), ('teeth engaged, under the rail heads', (XR, -17.5, 2)),
                     ('red: down, then back', (100, -30, 30)), ('runner + gapped rail', (XR, 60, -8))],
             notes=[('rough concept', (0, 140, -30))], lines=lines, clip=(-1, 0, 0, XR))


@shot13
def on_B_front():
    M, info, items = scene('M', 0, 0.0)
    START = 210.0
    it = car('M') + kit(items, skip=('m6',))
    for m, k in rail('dove', XR, ()) + rail('dove', -XR, ()):
        if m.bounds[1, 0] - m.bounds[0, 0] > 4: it.append((tf(m, M), k))
    it += [(m, k) for m, k in chair_on('dove', M=M, skip=('left_wing', 'right_wing'))]
    it += [(m, 'ghost') for m, k in chair_on('dove', M=M @ T(0, -START, 0), skip=('left_wing', 'right_wing', 'base_hl8'))]
    a0 = B.apply(M, (110, -START - 40, 30)); a1 = B.apply(M, (110, -60, 30)); it.append((arrow(a0, a1, 4.0), 'mark'))
    pf = B.apply(M, (0, -90, 0)); D = info['D_seat']
    tgt = lambda q: B.apply(M, q)
    cam = G.Cam((-1, 0.03, 0.15), B.apply(M, (0, -110, 130)), 1350)
    lines = [(np.array([[0, D, 40], [0, D, 520]]), RED, 2, 6, 1.0)]
    G.render(it, cam, o('on_B_front'), f'On B: start over the footwell, {START:.0f} mm ahead, and slide the chair back onto the rails',
             labels=[('start: chair held over the footwell (see-through)', tgt((-60, -START, 200))), (f'slide back {START:.0f} mm', tgt((110, -150, 30))),
                     ('chair on the rails (solid)', tgt((-60, 20, 200))), ('red dashed line = car seat front edge', (0, D, 480)),
                     ('runners + rails, fixed to the seat', tgt((-45, 60, -8))), ('car seat (ESTIMATE)', tgt((0, 200, -30)))],
             notes=[('rough concept; the chair is held level at rail height the whole way', tgt((0, -START, 380)))], lines=lines, clip=(1, 0, 0, 0))


@shot13
def on_C_loose():
    M, info, items = scene('M', 0, 0.0)
    UP = 170.0
    Mu = T(0, 0, UP) @ M
    it = car('M') + [(tf(m, T(0, 0, UP)), k) for n, m, k, g in items if g == 'runner']
    for m, k in rail('dove', XR, ()) + rail('dove', -XR, ()):
        if m.bounds[1, 0] - m.bounds[0, 0] > 4: it.append((tf(m, Mu), k))
    it += chair_on('dove', M=Mu, skip=('left_wing', 'right_wing'))
    it += [(m, k) for n, m, k, g in items if g == 'spool']
    a0 = B.apply(Mu, (0, -140, -20)); a1 = B.apply(M, (0, -140, 10)); it.append((arrow(a0, a1, 4.5), 'mark'))
    tgt = lambda q: B.apply(Mu, q)
    cam = G.Cam((-1, 0.03, 0.15), B.apply(M, (0, 0, 190)), 1500)
    G.render(it, cam, o('on_C_loose'), 'On C (first install only): chair slid onto the loose runners on the bench, then all set into the seat',
             labels=[('chair + runners put together on the bench (slid on from the back there)', tgt((-60, 20, 200))),
                     ('runners hang under the chair, not fixed yet', tgt((-45, -60, -8))), ('lower it all into the seat', tgt((0, -140, -120))),
                     ('spools already in the seat', B.apply(M, (-45, 96, -10))), ('car seat (ESTIMATE)', B.apply(M, (0, -150, -25)))],
             notes=[('later removals still need the drop (A) or the front route (B)', tgt((0, -120, 380)))], clip=(1, 0, 0, 0))


if __name__ == '__main__':
    names = sys.argv[1:] or list(SH)
    for n in names:
        t = time.time()
        try:
            SH[n]()
        except Exception:
            import traceback; traceback.print_exc(); print('FAILED', n)
        print(n, f'{time.time() - t:.1f}s', flush=True)
