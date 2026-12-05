#!/usr/bin/env python3
"""page12/new concept pictures. usage: shots.py [name ...]  (no args = all). Chair frame: -y front, z 0 chair underside.
Reuses round8 mesh_cache (runners, key, layers, foot) and kit8 SDF (copied to kit12.py) for cheap runner/foot variants."""
import sys, os, math, time
from lib12 import *
import kit12 as K12
import manifold3d as mf
from shapely.geometry import Point, Polygon, box as sbox
from shapely.ops import unary_union
SS = K12.S
OUT = IMG
I4 = np.eye(4)
CACHE = os.path.join(HERE, 'cache'); os.makedirs(CACHE, exist_ok=True)
SHOTS = {}
RED = 0xd8232a


def shot(fn): SHOTS[fn.__name__] = fn; return fn


def o(n): return os.path.join(OUT, n + '.png')


def build_cached(name, fn, h=0.8):
    p = os.path.join(CACHE, name + '.stl')
    if os.path.exists(p): return trimesh.load(p)
    f, b = fn()[:2]; m = K12.build(f, b, h); m.export(p); return m


def mirror(m):
    m = m.copy(); m.apply_transform(np.diag([-1.0, 1, 1, 1])); m.invert(); return m


def to_mf(t):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))


def to_tm(m):
    mm = m.to_mesh(); return trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=False)


def chair_holed(cutters):
    """chair base + mod part with tool meshes subtracted (manifold)"""
    B.chair_parts()
    cut = None
    for c in cutters: cut = to_mf(c) if cut is None else cut + to_mf(c)
    out = {}
    for n in ('chair_base', 'chair_base_hl8'):
        out[n] = to_tm(B.P.from_tm(B.P.MESHES[n]) - cut) if hasattr(B.P, 'from_tm') else B.P.MESHES[n]
    return out


def chair_items(M=I4, base=None, ghost=False, skip=()):
    B.chair_parts()
    items = []
    for n in CHAIR:
        if n in skip: continue
        nm = 'chair_' + n
        m = base[nm] if (base and nm in base) else P.MESHES[nm]
        k = P.KIND[nm]
        items.append((tf(deci(m, 0.4, 60000), M), 'ghost' if ghost else k))
    return items


def runners(theta=0, o=0, Mx=I4):
    r = runner_local(theta, o, 1)
    return [(tf(r, Mx), 'part'), (tf(mirror(r), Mx), 'part')]


def m6_chair(M=I4, which=None):
    out = []
    for x, y in B.CM.HOLES:
        if which and (x, y) not in which: continue
        m = B.m_iso7380(6, 25); m.apply_transform(M @ T(x, y, 15.0 + 1.6)); out.append((m, 'screw'))
    return out


def circle(c, r, n=64, axis='z'):
    a = np.linspace(0, 2 * np.pi, n + 1)
    c = np.asarray(c, float)
    return np.c_[c[0] + r * np.cos(a), c[1] + r * np.sin(a), np.full(n + 1, c[2])]


def tack(origin, L=30, M=I4):
    """countersunk 4 x L tack, head top at origin, pointing down (-z of chair frame)"""
    m = countersunk(4.0, L, (0, 0, 0), (0, 0, 1)); m.apply_translation(origin); m.apply_transform(M); return (m, 'screw')


# ====================================================================== top views (ahead)
def top_cam(tgt=(0, 0, 0), h=430):
    return G.Cam((0, -1e-4, 1), tgt, 1500, ortho=h, up=(0, 1, 0))


def ahead(name, dy, title, labs):
    it = chair_items(ghost=True) + runners(0, 60)
    if dy:
        for i in (-2, -1): it[i] = (tf(it[i][0], T(0, -dy, 0)), 'part')
    cam = top_cam((0, 10, 0), 470)
    line = [(np.array([[-170, -90, 300], [170, -90, 300]]), RED, 3, 7, 1.0)]
    G.render(it, cam, o(name), title, labels=labs, lines=line, galpha=0.12)


@shot
def ahead_A_top():
    ahead('ahead_A_top', 0, 'Nothing ahead: every mount part stays behind the chair front (top view)',
          [('red dashed line = chair front edge', (150, -90, 300)), ('runner + chin (under the chair)', (45, -60, -10)),
           ('chair (see-through)', (-60, 60, 20)), ('chin: under the runner front, behind the line', (-45, -50, -30))])


@shot
def ahead_B_top():
    ahead('ahead_B_top', 8, 'Up to 10 mm: the rounded runner tip peeks 8 mm past the chair front (top view)',
          [('red dashed line = chair front edge', (150, -90, 300)), ('runner tip 8 mm past the line (rough concept)', (45, -96, -10)),
           ('chair (see-through)', (-60, 60, 20)), ('tip peeks out, up to 10 mm', (-45, -96, -10))])


# ====================================================================== overhang B: fully on the seat
@shot
def over_B_full():
    M, info, items = scene('M', 0, 0.0)
    it = car('M') + chair_items(M) + kit(items)
    pf = B.apply(M, (0, -90, 0)); D = info['D_seat']
    cam = G.Cam((-1, 0.03, 0.12), B.apply(M, (0, 0, 60)) + np.array([0, 60, 90]), 1550)
    zs = (40, 520)
    lines = [(np.array([[0, pf[1], zs[0]], [0, pf[1], zs[1]]]), 0x2b2a28, 2, 6, 0.9),
             (np.array([[0, D, zs[0]], [0, D, zs[1]]]), RED, 2.5, 6, 1.0)]
    G.render(it, cam, o('over_B_full'), 'No overhang: the chair sits fully on the car seat, 0° (Jeep seat)',
             labels=[('chair front edge', (0, pf[1], 400)), (f'car seat front edge: chair ends {D - pf[1]:.0f} mm behind it', (0, D, 300)),
                     ('runners: no chin needed', B.apply(M, (-45, -40, -8))), ('back spine', (0, info['y_kr'] - 6, info['z_c']))],
             clip=(1, 0, 0, 0), lines=lines)


# ====================================================================== joint B: keys + snap clip + 2 M6
def snap_parts():
    lip = []; clip = []
    for s in (1, -1):
        for y0 in (-55.0,):
            # runner lip on the outboard face (kit, printed with the runner)
            l = rbox((4.0, 34, 3.5), (s * 61.8, y0, -9.0), 1.0); lip.append((l, 'part'))
            # clip: printed arm hanging from the chair underside, hook under the lip (chair change)
            arm = rbox((3.2, 26, 16.5), (s * 65.2, y0, -6.2), 1.0)
            hook = rbox((5.0, 26, 2.6), (s * 62.6, y0, -13.2), 0.8)
            root = rbox((12, 26, 4), (s * 60, y0, 1.5), 1.2)
            clip += [(arm, 'mod'), (hook, 'mod')]
    return lip, clip


@shot
def joint_B_snap():
    lip, clip = snap_parts()
    it = chair_items(ghost=True, skip=('mid_back', 'top_back', 'left_wing', 'right_wing', 'left_arm_rest', 'right_arm_rest')) + runners(0, 0) + lip + clip + m6_chair(which=[(45, 54.5), (-45, 54.5)])
    cam = G.Cam((1.0, -1.1, 0.55), (15, -10, -5), 560)
    G.render(it, cam, o('joint_B_snap'), 'Keys + snap clip + 2 M6: a printed clip clicks over a lip on each runner',
             labels=[('printed snap clip (on the chair)', (65, -55, -6)), ('lip on the runner side', (61.8, -42, -9)),
                     ('2 × M6 (rear holes only)', (45, 54.5, 17)), ('pill keys up into the chair', (-45, -33.4, 1)),
                     ('runner (one per side)', (-45, 80, -8)), ('chair seat (see-through)', (-80, 20, 20))],
             notes=[('rough concept', (100, -120, 60))], galpha=0.16)


@shot
def joint_B_snap_2():
    lip, clip = snap_parts()
    it = [(m, k, True) for m, k in chair_items(skip=('mid_back', 'top_back', 'left_wing', 'right_wing', 'base_hl8')) + runners(0, 0) + lip + clip]
    cam = G.Cam((0.15, -1, 0.12), (50, -55, -2), 300)
    G.render(it, cam, o('joint_B_snap_2'), 'Close-up, cut through the clip: the hook clicks under the runner lip',
             labels=[('clip arm flexes out, then clicks under the lip', (65.5, -55, -8)), ('hook', (62, -55, -13.2)),
                     ('lip (part of the runner)', (61.5, -55, -8.5)), ('runner', (45, -55, -8)), ('chair seat pan', (40, -55, 12))],
             notes=[('rough concept', (20, -55, -25))], clip=(0, 1, 0, 55))


# ====================================================================== joint C: slide-on rail + 1 lock screw
LIFT = 12.0


def slide_parts(dy=0.0):
    rails, chans = [], []
    for s in (1, -1):
        xc = s * 45
        st = rbox((8, 196, 4.5), (xc, 14, 2.2), 0.6); hd = rbox((16, 196, 4.2), (xc, 14, 6.2), 1.0)
        rails += [(st, 'part'), (hd, 'part')]
        out = Polygon([(-13, 0), (13, 0), (13, 12.2), (-13, 12.2)])
        cav = unary_union([sbox(-8.6, 3.9, 8.6, 8.6), sbox(-4.6, -1, 4.6, 4.5)])
        sec = out.difference(cav)
        ch = trimesh.creation.extrude_polygon(sec, 190.0)               # along z -> rotate to y
        ch.apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, (1, 0, 0)))   # z -> y
        ch.apply_translation((xc, -86 + dy, 0)); chans.append((ch, 'mod'))
        tab = rbox((26, 6, 12.2), (xc, -89 + dy, 6.1), 1.0); chans.append((tab, 'mod'))
    return rails, chans


@shot
def joint_C_slide():
    rails, chans = slide_parts(-70)
    rails0, chans0 = slide_parts(0)
    Mg = T(0, -70, LIFT)
    it = runners(0, 0) + rails + chans + chair_items(Mg, ghost=True, skip=('mid_back', 'top_back', 'left_wing', 'right_wing', 'left_arm_rest', 'right_arm_rest'))
    for s in (1, -1):
        it.append((screw(5, 16, (s * 45, -92 - 70 + 0.0, 6.2), (0, -1, 0)), 'screw'))
        it.append((arrow((s * 45 + s * 30, -70, 30), (s * 45 + s * 30, -5, 30), 3.0), 'mark'))
    cam = G.Cam((1.0, -1.15, 0.6), (0, -40, 10), 640)
    G.render(it, cam, o('joint_C_slide'), 'Slide-on rail: the chair base slides back onto a rail on each runner, 1 lock screw at the front',
             labels=[('T-rail on top of each runner', (45, 60, 7)), ('chair channel (chair change), slides back', (-45, -100, 6)),
                     ('lock screw at the front', (45, -162, 6.2)), ('chair seat (see-through), shown 70 mm forward', (-60, -100, 20)),
                     ('slide back', (75, -30, 30))],
             notes=[('rough concept', (0, 120, -30))], galpha=0.16)


@shot
def joint_C_slide_2():
    rails, chans = slide_parts(0)
    it = [(m, k, True) for m, k in runners(0, 0) + rails + chans + chair_items(T(0, 0, LIFT), skip=('mid_back', 'top_back', 'left_wing', 'right_wing', 'base_hl8'))]
    cam = G.Cam((0.12, -1, 0.15), (45, 0, 4), 230)
    G.render(it, cam, o('joint_C_slide_2'), 'Close-up, cut across: the rail head sits in the chair channel (chair lifted 12 mm)',
             labels=[('rail head (on the runner)', (45, 0, 6.2)), ('chair channel (chair change)', (56, 0, 9)),
                     ('runner', (45, 0, -8)), ('chair seat pan', (30, 0, 25))], notes=[('rough concept', (80, 0, -20))],
             clip=(0, 1, 0, 0))


# ====================================================================== placement A: access holes + driver
FRONT = [(45, -12), (-45, -12)]
REAR = [(45, 96), (-45, 96)]


def hole_cutters(pts=FRONT + REAR, r=6.5, slot=0):
    out = []
    for x, y in pts:
        if slot:
            pg = Point(0, 0).buffer(r, 48)
            pg = unary_union([Point(0, -slot / 2 + r).buffer(r, 48), Point(0, slot / 2 - r).buffer(r, 48), sbox(-r, -slot / 2 + r, r, slot / 2 - r)])
            c = extrude(pg, 260, -10); c.apply_translation((x, y, 0))
        else:
            c = cyl(r, 260, (x, y, 120), sections=48)
        out.append(c)
    return out


def ring(x, y, z, r0=6.5, r1=8.5, kind='mod'):
    a = trimesh.creation.annulus(r_min=r0, r_max=r1, height=0.8, sections=48); a.apply_translation((x, y, z)); return (a, kind)


def pan_z(x, y):
    B.chair_parts()
    loc, _, _ = P.MESHES['chair0_base'].ray.intersects_location([[x, y, 400]], [[0, 0, -1]])
    return float(loc[:, 2].max()) if len(loc) else 20.0


@shot
def place_A_holes():
    base = chair_holed(hole_cutters())
    M, info, items = scene('M', 0, 0.0)
    it = car('M') + chair_items(M, base) + kit(items)
    for x, y in FRONT + REAR:
        it.append(tack((x, y, -4.0), 30, M)); it.append((tf(ring(x, y, pan_z(x, y) + 0.4)[0], M), 'mod'))
    for m, k in driver((45, -12, -3.5), (0, 0, 1), 330): it.append((tf(m, M), k))
    p = B.apply(M, (0, 10, 60))
    cam = G.Cam((-0.75, 0.9, 1.25), p + np.array([0, 0, 60]), 1150)
    tgt = lambda q: B.apply(M, q)
    G.render(it, cam, o('place_A_holes'), 'Access holes: the driver goes DOWN through a Ø13 hole in the seat pan, tack screw into the car seat',
             labels=[('driver, straight down', tgt((45, -12, 200))), ('Ø13 access hole (chair change), 2 per runner', tgt((-45, -12, 20.5))),
                     ('rear hole over the rear spool station', tgt((-45, 96, pan_z(-45, 96)))),
                     ('runners ride under the chair', tgt((-45, -80, -8))), ('car seat (ESTIMATE)', tgt((0, -160, -25)))],
             clip=(1, 0, 0, 75))


@shot
def place_A_holes_2():
    base = chair_holed(hole_cutters())
    M, info, items = scene('M', 0, 0.0)
    it = [(m, k, True) for m, k in car('M') + chair_items(M, base) + kit(items, skip=('m6',))]
    for x, y in FRONT + REAR:
        it.append(tack((x, y, -4.0), 30, M) + (False,))
    for m, k in driver((45, -12, -3.5), (0, 0, 1), 200): it.append((tf(m, M), k, False))
    pc = B.apply(M, (45, -12, 0)); nx = (M[:3, :3] @ np.array([1.0, 0, 0]))
    # keep the far side of the chair x 45 plane (chair frame) -> car plane through pc
    n = -nx; c = -float(n @ pc[:3])
    cam = G.Cam(tuple(-n * 1.0 + np.array([0, 0, 0.08])), B.apply(M, (45, 30, 60)), 820)
    tgt = lambda q: B.apply(M, q)
    G.render(it, cam, o('place_A_holes_2'), 'Side section through the runner: driver, Ø13 hole, tack screw, runner, car seat',
             labels=[('driver', tgt((45, -12, 120))), ('Ø13 hole through the seat pan', tgt((45, -12, 19))),
                     ('tack screw 4 × 30 through the runner floor', tgt((45, -12, -20))), ('runner', tgt((45, 40, -8))),
                     ('car seat (ESTIMATE)', tgt((45, 30, -40))), ('rear tack (over the rear spool station)', tgt((45, 96, -20)))],
             clip=(*n, c))


# ====================================================================== placement C: drilling template
@shot
def place_C_template():
    M, info, items = scene('M', 0, 0.0)
    C = B.ctx('M'); f = C['f']
    # template outline in the chair frame, mapped to car xy
    pg = unary_union([sbox(-72, -60, 72, 118)]).buffer(-4).buffer(4)
    xs = np.linspace(-72, 72, 73); ys = np.linspace(-60, 118, 90)
    V = []; idx = {}
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            p = B.apply(M, (x, y, 0)); z = float(f(np.array([p[0]]), np.array([p[1]]))[0]) + 1.6
            V.append((p[0], p[1], z)); idx[i, j] = len(V) - 1
    F = []
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            a, b, c, d = idx[i, j], idx[i + 1, j], idx[i + 1, j + 1], idx[i, j + 1]; F += [(a, b, c), (a, c, d)]
    tpl = trimesh.Trimesh(np.array(V), np.array(F))
    if tpl.face_normals[:, 2].mean() < 0: tpl.invert()
    tpl.fix_normals() if False else None
    sz = lambda x, y: float(f(np.array([B.apply(M, (x, y, 0))[0]]), np.array([B.apply(M, (x, y, 0))[1]]))[0]) + 2.2
    it = car('M') + [(tpl, 'part')]
    lines = []
    for x, y in [(45, -12), (-45, -12)]:
        p = B.apply(M, (x, y, 0)); it.append((cyl(2.2, 1.2, (p[0], p[1], sz(x, y)), sections=24), 'mark'))
        lines.append((circle((p[0], p[1], sz(x, y)), 6.5), RED, 2, 0, 1.0, True))
    for x in (45, -45):
        for y in K['spool_y']:
            p = B.apply(M, (x, y, 0)); z = sz(x, y)
            it.append((cyl(1.6, 1.2, (p[0], p[1], z), sections=24), 'mark'))
            lines.append((circle((p[0], p[1], z), K['hole_saw'] / 2), RED, 2, 0, 1.0, True))
    # runners lying beside the template on the seat (outboard)
    for s in (1, -1):
        r = runner_local(0, 0, 1)
        r = tf(r, trimesh.transformations.rotation_matrix(math.pi / 2, (0, 1, 0)))  # on its side
        bb = r.bounds; x0 = 115 if s > 0 else 150
        p = B.apply(M, (0, 10, 0)); zz = float(f(np.array([s * x0 + p[0] * 0]), np.array([p[1]]))[0])
        r.apply_translation((-bb[:, 0].mean() + s * x0 * -1, p[1] - bb[:, 1].mean(), zz + 1 - bb[0, 2]))
        it.append((r, 'part')); rpos = r.bounds.mean(0)
    p = B.apply(M, (0, 20, 0))
    cam = G.Cam((-0.55, 0.9, 1.1), (p[0], p[1], p[2] - 0.0 + 0), 1000)
    tg = lambda q: B.apply(M, q) + np.array([0, 0, 0])
    G.render(it, cam, o('place_C_template'), 'Printed drilling template: lay it on the car seat, mark the holes, then fit the runners',
             labels=[('flat printed template (bends to the seat)', (B.apply(M, (-60, 100, 0))[0], B.apply(M, (-60, 100, 0))[1], sz(-60, 100))),
                     ('tack hole marks', (B.apply(M, (45, -12, 0))[0], B.apply(M, (45, -12, 0))[1], sz(45, -12))),
                     ('Ø41 hole-saw circles at the spool stations', (B.apply(M, (-45, 96, 0))[0] + 20, B.apply(M, (-45, 96, 0))[1], sz(-45, 96))),
                     ('runners, beside the template', rpos)],
             lines=lines, notes=[('rough concept', (-150, 330, 250))])


# ====================================================================== access hole close-ups
def cushion(cut=None):
    c = rbox((150, 140, 22), (0, -18, 31.5), 6)
    if cut is not None: pass
    return (c, 'cushion')


HL = []


def holes_scene(cutters, extra=(), title='', name='', labels=(), notes=()):
    base = chair_holed(cutters)
    it = chair_items(base=base, skip=('mid_back', 'top_back', 'left_wing', 'right_wing')) + runners(0, 0)
    for x, y in FRONT: it.append(tack((x, y, -4.0), 30))
    it += list(extra) + [cushion()]
    cam = G.Cam((-0.35, -1.0, 1.25), (0, -12, 15), 420)
    G.render(it, cam, o(name), title, labels=labels, notes=notes, lines=list(HL)); HL[:] = []


@shot
def holes_A_round():
    holes_scene(hole_cutters(FRONT), [ring(x, y, 20.4) for x, y in FRONT], 'Round Ø13 through-holes in the seat pan, under the cushion',
                'holes_A_round', [('Ø13 through-hole (chair change)', (45, -12, 20)), ('cushion over it (see-through)', (-60, -60, 42)),
                                  ('tack screw head in the runner, 24 mm below', (-45, -12, -4)), ('seat pan', (-20, 40, 20))])


@shot
def holes_B_caps():
    ex = [ring(x, y, 20.4) for x, y in FRONT]
    for (x, y), lift in zip(FRONT, (0, 55)):
        plug = trimesh.util.concatenate([cyl(6.25, 16, (x, y, 12.0 + lift)), cyl(8.5, 1.4, (x, y, 20.7 + lift)), cyl(3.0, 6, (x, y, 23 + lift), sections=24)])
        ex.append((plug, 'part'))
    HL[:] = [(np.array([[-45, -12, 21], [-45, -12, 74]]), 0x2b2a28, 1.5, 3, 0.8)]
    holes_scene(hole_cutters(FRONT), ex, 'Same holes, closed with printed plug caps (one lifted out)', 'holes_B_caps',
                [('printed plug cap, lifted out', (-45, -12, 76)), ('cap seated flush', (45, -12, 21)), ('cushion (see-through)', (-60, -60, 42))])


@shot
def holes_C_slots():
    holes_scene(hole_cutters(FRONT, slot=30), [], 'Slots 13 wide × 30 long instead of round holes', 'holes_C_slots',
                [('slot 13 × 30 (chair change)', (45, -12, 20)), ('more room to adjust; less seat material', (-45, 3, 20)),
                 ('cushion (see-through)', (-60, -60, 42))])


# ====================================================================== rear tack options
def seat_slab(y0=-100, y1=150):
    return (rbox((110, y1 - y0, 30), (45, (y0 + y1) / 2, -16.6 - 15), 2), 'seat')


def bush(x, y):
    """printed centring bush in the rear spool-station spot face: flange Ø20.6 x 5, spigot Ø6.3 x 9, bore Ø4.5"""
    sec = Polygon([(2.25, -14.2), (3.15, -14.2), (3.15, -5.2), (10.3, -5.2), (10.3, -0.3), (2.25, -0.3)])
    m = trimesh.creation.revolve(np.array(sec.exterior.coords)[:-1], sections=64)
    m.apply_translation((x, y, 0)); return (m, 'bush')


@shot
def rear_A_bush():
    r = runner_local(0, 0, 1)
    it = [(r, 'part'), bush(45, 96), tack((45, 96, -0.3), 40), seat_slab(), (tf(cyl(2.6, 1, (0, 0, 0)), T(45, -12, -100)), 'seat')]
    it.append(tack((45, -12, -4.0), 30))
    cam = G.Cam((1.0, 0.75, 0.9), (45, 80, -10), 300)
    G.render(it, cam, o('rear_A_bush'), 'Rear tack through the rear spool-station bore, centred by a printed bush',
             labels=[('printed centring bush in the spot face', (45 + 8, 96, -2.5)), ('tack screw (comes out before the Ø41 hole-saw)', (45, 96, 0.5)),
                     ('front tack (own hole)', (45, -12, -4)), ('runner', (58, 40, -8)), ('car seat (ESTIMATE)', (80, 140, -30))],
             notes=[('rough concept', (0, 160, 20))])


@shot
def rear_A_bush_2():
    r = runner_local(0, 0, 1)
    it = [(r, 'part', True), bush(45, 96) + (True,), tack((45, 96, -0.3), 40) + (False,), seat_slab(60, 135) + (True,)]
    cam = G.Cam((1.0, 0.02, 0.06), (45, 96, -18), 230)
    G.render(it, cam, o('rear_A_bush_2'), 'Section at the rear spool station: bush centres the tack in the M6 bore',
             labels=[('bush flange in the Ø21 spot face', (45, 103, -2.8)), ('bush spigot in the Ø6.6 bore', (45, 93, -10)),
                     ('tack 4 × 40 into the car seat', (45, 96, -30)), ('runner', (45, 75, -8)), ('car seat (ESTIMATE)', (45, 125, -35))],
             notes=[('rough concept', (45, 60, -40))], clip=(-1, 0, 0, 45))


@shot
def rear_B_longer():
    def fn():
        K12.K['run_tail'] = 131.0
        f, b, meta = K12.runner(0, 0, 1, tail=131.0)
        def g(P):
            d = f(P)
            d = K12._ss(d, SS.cyl_z(P, (45, 124.0), 6.5, -6.0, 20), 1.0)     # Ø13 well from the top
            d = K12._ss(d, SS.cyl_z(P, (45, 124.0), 2.3, -60, 20), 0.5)      # tack bore
            return d
        return g, b
    r = deci(build_cached('runner_0_0_tail131b', fn), 0.4); K12.K['run_tail'] = 118.0
    it = [(r, 'part'), tack((45, 124.0, -6.0), 30), tack((45, -12, -4.0), 30)]
    zt = 0.5
    old = [(np.array([[30, 100, zt], [30, 118, zt], [60, 118, zt], [60, 100, zt]]), 0x2b2a28, 2.5, 4, 1.0)]
    old += [(np.array([[29, 131, zt], [61, 131, zt]]), RED, 2.0, 0, 1.0)]
    cam = G.Cam((0.75, 0.75, 1.0), (45, 70, -8), 360)
    G.render(it, cam, o('rear_B_longer'), 'Runner lengthened 13 mm at the back, with its own rear tack hole (old end dashed)',
             labels=[('old runner end (dashed)', (60, 118, zt)), ('+13 mm', (60, 128, zt)), ('own rear tack hole', (45, 124, -6)),
                     ('front tack', (45, -12, -4)), ('rear spool station stays as it was', (45, 96, -5))],
             notes=[('rough concept', (0, 150, 10))], lines=old)


@shot
def rear_C_tape():
    r = runner_local(0, 0, 1)
    tape = (rbox((26, 40, 1.2), (45, 100, -16.7), 0.4), 'tape')
    it = [(r, 'part'), tape, tack((45, -12, -4.0), 30), (rbox((26, 40, 1.2), (45, 30, -16.7), 0.4), 'tape')]
    cam = G.Cam((0.9, 0.35, -0.55), (45, 40, -12), 430)
    G.render(it, cam, o('rear_C_tape'), 'Front tacks only; a tape pad holds the rear of the runner',
             labels=[('tape pad at the rear (no rear screw)', (45, 105, -17.4)), ('front tack screw', (45, -12, -34)),
                     ('optional 2nd tape pad', (45, 30, -17.4)), ('runner (seen from below)', (60, 70, -8))],
             notes=[('rough concept', (45, 160, -20))])


# ====================================================================== back gap
def spine_scene(fwd=22.0):
    M, info, items = scene('M', 0, fwd)
    return M, info, items


def gap_cam(info): return G.Cam((-1.0, -0.12, 0.22), (0, info['y_kr'] - 10, info['z_c'] - 5), 420)


def allclip(it, keep=('screw', 'steel')): return [(m, k, k not in keep) for m, k in it]


@shot
def gap_B_block():
    M, info, items = spine_scene(22.0)
    lay = [m for n, m, k, g in items if n.startswith('layer')]
    bb = np.vstack([m.bounds for m in lay]); lo, hi = bb.min(0), bb.max(0)
    blk = rbox(hi - lo - np.array([0, 0, 0]), (lo + hi) / 2, 3.0)
    it = car('M') + chair_items(M) + kit(items, skip=('spool',) + tuple(n for n, m, k, g in items if n.startswith('layer'))) + [(blk, 'part')]
    it = allclip(it)
    G.render(it, gap_cam(info), o('gap_B_block'), f'One solid printed back block, made to this car\'s gap ({info["stack"]:.0f} mm here, instead of layers)',
             labels=[('one block, printed to the measured gap', (lo + hi) / 2 + np.array([1, 0, -15])), ('key (in the chair rail)', (1, info['y_kr'] + 6, info['z_c'] + 20)),
                     ('foot against the seat back', (1, lo[1] - 7, info['z_c'] - 30))],
             clip=(1, 0, 0, 0.01))


@shot
def gap_C_screw():
    M, info, items = spine_scene(22.0)
    lay = [m for n, m, k, g in items if n.startswith('layer')]
    bb = np.vstack([m.bounds for m in lay]); lo, hi = bb.min(0), bb.max(0)
    yk, yf = hi[1], lo[1]; zc = info['z_c']
    rod = cyl(4.0, (yk - yf) + 30, (0, (yk + yf) / 2 - 5, zc + 8), (0, 1, 0), 24)
    knob = cyl(17, 12, (0, yf + 8, zc + 8), (0, 1, 0), 18)
    knob2 = cyl(13, 4, (0, yf + 1.5, zc + 8), (0, 1, 0), 36)
    nut = cyl(7.5, 6, (0, yk - 5, zc + 8), (0, 1, 0), 6)
    it = car('M') + chair_items(M) + kit(items, skip=('spool',) + tuple(n for n, m, k, g in items if n.startswith('layer'))) + \
        [(rod, 'steel'), (knob, 'part'), (knob2, 'part'), (nut, 'screw')]
    it = allclip(it)
    G.render(it, gap_cam(info), o('gap_C_screw'), 'Screw-adjust stop: wind the printed knob out until the foot meets the seat back',
             labels=[('threaded rod M8 (fixed in the key)', (0, yk - 3, zc + 12)), ('printed knob: turn to close the gap', (1, yf + 8, zc + 22)),
                     ('foot', (1, yf - 7, zc - 30)), ('key (in the chair rail)', (1, info['y_kr'] + 6, info['z_c'] + 25))],
             notes=[('rough concept', (0, yf - 40, zc + 80))], clip=(1, 0, 0, 0))


# ====================================================================== forward rows / slot
def runner_holes(name, pts=(), slots=()):
    def fn():
        f, b, meta = K12.runner(0, 0, 1)
        def g(Pp):
            d = f(Pp)
            for y in pts:
                d = K12._ss(d, SS.cyl_z(Pp, (45, y), 3.3, -60, 20), 0.5)
                d = K12._ss(d, SS.cyl_z(Pp, (45, y), 5.5, -60, -11.0), 0.6)     # nut/washer pocket from below
            for y0, y1 in slots:
                st = SS.stadium_z(Pp, (45, (y0 + y1) / 2), 6.6, y1 - y0 + 6.6, -60, 20) if False else None
                q = np.stack([Pp[:, 1], Pp[:, 0], Pp[:, 2]], -1)
                d2 = np.hypot(np.maximum(np.abs(q[:, 0] - (y0 + y1) / 2) - (y1 - y0) / 2, 0), q[:, 1] - 45) - 3.3
                d = K12._ss(d, np.maximum(d2, -60 - Pp[:, 2]), 0.5)
                d3 = np.hypot(np.maximum(np.abs(q[:, 0] - (y0 + y1) / 2) - (y1 - y0) / 2, 0), q[:, 1] - 45) - 5.8
                d = K12._ss(d, np.maximum(d3, Pp[:, 2] + 11.0), 0.6)
            return d
        return g, b
    return deci(build_cached(name, fn), 0.4)


@shot
def fwd_A_rows():
    r = runner_holes('runner_rows', pts=(-33.4 - 25, 54.5 - 25))
    it = [(r, 'part'), (mirror(r), 'part')]
    cam = top_cam((0, 15, 0), 260)
    G.render(it, cam, o('fwd_A_rows'), 'Rows of chair-bolt holes in the runner, 25 mm apart',
             labels=[('front bolt, row 0 (as drawn)', (45, -33.4, 3.5)), ('front bolt, row +25 (chair 25 mm forward)', (45, -58.4, 0.5)),
                     ('rear bolt, row 0', (-45, 54.5, 3.5)), ('rear bolt, row +25', (-45, 29.5, 0.5))],
             notes=[('rough concept', (0, -110, 0))])


@shot
def fwd_A_rows_2():
    r = runner_holes('runner_rows', pts=(-33.4 - 25, 54.5 - 25))
    it = [(r, 'part'), (mirror(r), 'part')] + chair_items() + chair_items(T(0, -25, 0), ghost=True) + m6_chair()
    cam = G.Cam((1, -0.02, 0.1), (0, 0, 70), 850)
    lines = [(np.array([[95, -90, -30], [95, -90, 420]]), 0x2b2a28, 2, 6, 0.9), (np.array([[95, -115, -30], [95, -115, 420]]), RED, 2, 6, 1.0)]
    G.render(it, cam, o('fwd_A_rows_2'), 'Same runners, chair at 0 and at +25 mm forward (ghost): no new holes in the car seat',
             labels=[('chair at 0', (60, 40, 150)), ('chair +25 mm (ghost)', (95, -115, 300)), ('runner stays put', (60, 60, -10))],
             lines=lines)


@shot
def fwd_C_slot():
    r = runner_holes('runner_slot', slots=((-33.4 - 30, -33.4), (54.5 - 30, 54.5)))
    it = [(r, 'part'), (mirror(r), 'part')]
    cam = top_cam((0, 15, 0), 260)
    G.render(it, cam, o('fwd_C_slot'), 'Long slot instead of rows: the chair bolt can sit anywhere along it',
             labels=[('long slot (front bolt), 30 mm of travel', (45, -48, 3.5)), ('long slot (rear bolt)', (-45, 40, 3.5))],
             notes=[('rough concept', (0, -110, 0))])


# ====================================================================== extras
def extras_pair(name, flag, add_lots=False):
    K12.EXTRAS = flag
    def rfn():
        f, b, meta = K12.runner(0, 0, 1)
        if not add_lots: return f, b
        def g(Pp):
            d = f(Pp)
            for y in (-60, -10, 30, 70, 108):              # side zip tunnels (along x)
                q = np.stack([Pp[:, 1], Pp[:, 2], Pp[:, 0]], -1)
                d = K12._ss(d, SS.stadium_z(q, (y, -9.0), 10.0, 4.0, 20, 80), 1.0)
            for y in (-75, -50, 5, 125 - 15):              # spare screw points (vertical)
                d = K12._ss(d, SS.cyl_z(Pp, (52, y), 2.3, -60, 20), 0.5)
            return d
        return g, b
    r = deci(build_cached(f'runner_extras_{name}', rfn), 0.4)
    def ffn():
        f, b = K12.foot()
        if not add_lots: return f, b
        def g(Pp):
            d = f(Pp)
            p = np.stack([Pp[:, 1], Pp[:, 2], Pp[:, 0]], -1)
            for x in (-30, -20, 20, 30):
                for z in (-36, 36):
                    d = K12._ss(d, SS.cyl_z(p, (x, z), 2.3, -5, 20), 0.5)
            for x in (-60, 60):
                for z in (-15, 15):
                    q = np.stack([Pp[:, 1], Pp[:, 2], Pp[:, 0]], -1)
                    d = K12._ss(d, np.maximum(np.hypot(np.maximum(np.abs(q[:, 0] - x) - 4, 0), q[:, 1] - z) - 2.0, np.abs(q[:, 2] - 7) - 20), 0.8)
            return d
        return g, b
    ft = build_cached(f'foot_extras_{name}', ffn, 0.6)
    K12.EXTRAS = True
    # foot: stack frame (u along x here) -> stand it up beside the runner: u -> -y
    A = np.eye(4); A[:3, 0] = (0, -1, 0); A[:3, 1] = (1, 0, 0); A[:3, 2] = (0, 0, 1)
    ft = tf(deci(ft, 0.5), T(-90, 40, 30) @ A)
    return [(r, 'part'), (ft, 'part')]


@shot
def extras_B_none():
    it = extras_pair('none', False)
    cam = G.Cam((0.8, -1.0, 0.75), (-30, 20, 5), 470)
    G.render(it, cam, o('extras_B_none'), 'No extras: runner and foot with only the holes they need',
             labels=[('runner: no zip slot, no spare screw point', (60, 20, -8)), ('foot: 4 screws only, no zip slots', (-90 - 60, 33, 30))])


@shot
def extras_C_lots():
    it = extras_pair('lots', True, True)
    cam = G.Cam((0.8, -1.0, 0.75), (-30, 20, 5), 470)
    G.render(it, cam, o('extras_C_lots'), 'Lots of extras: zip slots and spare screw holes everywhere',
             labels=[('side zip tunnels along the runner', (60, -10, -9)), ('spare screw points', (52, -75, 1)),
                     ('foot: extra screw holes + zip slots', (-90 - 60, 33, 30))], notes=[('rough concept', (0, 150, -20))])


# ====================================================================== tilt
@shot
def tilt_B_15():
    r15 = os.path.join(CACHE, 'runner_15_0.stl')
    ms = [runner_local(0, 0, 1), deci(trimesh.load(r15), 0.4), runner_local(30, 0, 1)]
    it = []
    for i, m in enumerate(ms): it.append((tf(m, T(0, (i - 1) * 250, 0)), 'part'))
    cam = G.Cam((1, -0.15, 0.25), (45, 15, -45), 900)
    G.render(it, cam, o('tilt_B_15'), 'Fewer angles: one runner each for 0°, 15° and 30°',
             labels=[('0°', (45, -250, -8)), ('15° (rough concept)', (45, 60, -40)), ('30°', (45, 330, -80))])


@shot
def tilt_C_adjust():
    ang = 15.0
    L = 200.0; y0, y1 = -88.0, 112.0
    bot = rbox((30, L, 8), (45, (y0 + y1) / 2, -88), 2.0)
    top = rbox((30, L, 8), (0, -L / 2, 4), 2.0)
    Rt = T(45, y1, -84) @ trimesh.transformations.rotation_matrix(math.radians(-ang), (1, 0, 0)) @ T(0, 0, 0)
    top = tf(top, Rt)
    knuck = [(cyl(6, 9, (45 + dx, y1, -84), (1, 0, 0), 32), 'part') for dx in (-10.5, 0, 10.5)]
    pin = (cyl(2.5, 36, (45, y1, -84), (1, 0, 0), 24), 'steel')
    # notched support: a toothed rack on the bottom half + a swing prop under the top half
    teeth = []
    for k in range(6):
        y = -70 + k * 12
        tooth = trimesh.creation.extrude_polygon(Polygon([(0, 0), (12, 0), (12, 6)]), 30)
        tooth.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, (0, 1, 0)))
        tooth.apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, (1, 0, 0)))
        tooth.apply_translation((30, y, -84)); teeth.append((tooth, 'part'))
    ptop = B.apply(Rt, (0, -150, -0)); pbot = np.array([45, -34.0, -80])
    v = ptop[:3] - pbot; Lp = np.linalg.norm(v)
    prop = cyl(5, Lp, (pbot + ptop[:3]) / 2, v, 24)
    # side cheeks with pin positions
    cheek = extrude(Polygon([(-88, 0), (20, 0), (20, 16), (-88, 52)]), 3, 0)
    cheek.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, (0, 1, 0)) @ trimesh.transformations.rotation_matrix(math.pi / 2, (0, 0, 1)))
    lines = []
    it = [(bot, 'part'), (top, 'part'), pin, (prop, 'alu')] + knuck + teeth
    cam = G.Cam((1.0, -0.6, 0.35), (45, 10, -65), 400)
    G.render(it, cam, o('tilt_C_adjust'), 'One adjustable wedge: two printed halves, a hinge at the back, a prop in a notched rack',
             labels=[('top half (chair bolts here)', B.apply(Rt, (0, -60, 8))), ('hinge + pin at the back', (45, y1, -78)),
                     ('prop: set the angle in a notch', (pbot + ptop[:3]) / 2), ('notched rack on the bottom half', (45, -40, -84)),
                     ('bottom half (on the car seat)', (45, 60, -92))], notes=[('rough concept, 0–30°', (45, -100, -60))])


# ====================================================================== dovetail
@shot
def rail_C_dovetail():
    B.chair_parts()
    zc = 70.0
    it = [(m, k, True) for m, k in chair_items(skip=('top_back', 'left_wing', 'right_wing'))]
    sh = B.CM.SHEAR
    w = lambda x, d, z: sh @ np.array([x, d, z, 1.0])
    hm, hh, dp = K['rail_mouth'] / 2, K['rail_head'] / 2, K['rail_depth']
    dv = K['rail_dove'] - (hh - hm)
    lines = []
    for s_ in (-1, 1):       # undercut pocket outline in the section plane, red
        poly = [(s_ * hm, dv), (s_ * hh, dv + (hh - hm)), (s_ * hh, dp), (s_ * hm, dp), (s_ * hm, dv)]
        lines.append((np.array([w(x, d, zc - 0.3) for x, d in poly]), RED, 3.5, 0, 1.0))
        # and along the rail length (the pocket edge)
    # finger probe (Ø12 rough) poking into the pocket
    fing = cyl(6.0, 60, tuple(w(-hm - 1, -25, zc + 25)[:3]), (0.35, -1, 0.6), 32)
    cam = G.Cam((-0.1, 0.75, 1.0), tuple(w(0, 3, zc)), 120)
    G.render(it, cam, o('rail_C_dovetail'), 'Dovetail rail (earlier sketch), cut across: with the key out the undercut is a 13 mm finger gap',
             labels=[('undercut pocket (red): 13 mm finger gap, kit off', tuple(w(-hh + 1, dp - 1, zc))),
                     ('same on the other side', tuple(w(hh - 1, dp - 1, zc))),
                     ('dovetail rail in the chair back (chair change)', tuple(w(0, dp, zc - 30))),
                     ('mouth 20 wide, head 30 wide, 7 deep', tuple(w(0, -1, zc)))],
             lines=lines, clip=(0, 0, -1, zc), extra_tag='earlier sketch')


if __name__ == '__main__':
    names = sys.argv[1:] or list(SHOTS)
    for n in names:
        t = time.time()
        try:
            SHOTS[n]()
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAILED', n)
        print(n, f'{time.time() - t:.1f}s', flush=True)
