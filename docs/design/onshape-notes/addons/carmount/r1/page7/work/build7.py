#!/usr/bin/env python3
"""carmount r1 page 7 (basic design review, seat out = side-to-side ALUMINIUM ladder, D-cm-015..017): APPROXIMATE CONCEPT meshes of the round-4/4b kit + the back mount, placed with
the real chair (l62) in the ESTIMATE car shells, for STATIC renders only (the page ships PNGs, no mesh). Reuses page4/work/build.py as a library
(chair, cars, seat shell, screws, GLB writer). Writes work/assets/{meshes.b64.txt, scenes.json} + work/grams.json.
New parts (all orange PETG, all APPROXIMATE): corner pads, seat-in spools (round 4b), end shoes + saddles (seat out),
tilt strips, back plate + back wedge per angle (r1/back). Steel 20x20x2 tubes = kind 'steel'. Every label names its material.
Grams: PETG 1.27 g/cm3, 1.2 mm walls at 100 % + 30 % infill (volume and area of the concept mesh)."""
import base64, importlib.util, json, math, os, struct, sys
import numpy as np, trimesh
import manifold3d as mf

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('p4', os.path.join(HERE, '../../page4/work/build.py'))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
box, cyl, xform, T, Rx, FLIP, apply, add, inst, place_axis = P.box, P.cyl, P.xform, P.T, P.Rx, P.FLIP, P.apply, P.add, P.inst, P.place_axis
MESHES, KIND = P.MESHES, P.KIND
OUT = os.path.join(HERE, 'assets')
HOLES = P.HOLES
TUBE_X = 61.0          # tube centre, beside the bolt column (bolt x 45)
GRAMS = {}
LISTING_D = {c['id']: c['seat']['depth']['v'] * 25.4 for c in json.load(open(os.path.join(HERE, '../../research/cars/cars.json')))
             if c.get('seat', {}).get('depth', {}).get('v')}


def grams(t):
    V = abs(t.volume) / 1000.0; A = t.area / 100.0; sh = min(V, A * 0.12)
    return round((sh + 0.30 * (V - sh)) * 1.27, 1)


GK = {}; CUR = ['M']


def part(name, geom, label_name):
    n = add(name, geom, 'part'); g = grams(MESHES[n]); GRAMS.setdefault(label_name, []).append(g)
    GK.setdefault(CUR[0], {}).setdefault(label_name, {})[name] = g; return n


def sqtube(L):
    g = box(-10, 10, 0, L, -10, 10) - box(-8, 8, -1, L + 1, -8, 8)   # 20x20x2 steel
    return g


def pose_low(theta, rim, zu):
    """review-2 place_low: rear-bottom edge on the deck at the wall, slide forward until the back clears the rim."""
    R = Rx(theta) @ FLIP
    def pt(M, yc, zc): q = M @ np.array([0, yc, zc, 1.0]); return q[1], q[2]
    ry0, rz0 = pt(R, 110, 0)
    t = [P.GAP - ry0, zu - rz0]; M = T(0, *t) @ R; intr = 0.0
    for s in np.linspace(0, 391, 400):
        y, z = pt(M, 110 + 0.0875 * s, s)
        if z <= rim: intr = max(intr, P.GAP - y)
    t[0] += intr; return T(0, *t) @ R


# ------------------------------------------------------------------ parts (chair frame unless noted)
PADS = [(-140, -74), (140, -74), (-88, 95), (88, 95)]       # corner pads: front under the arm rests, rear at the chamfer


def corner_pad(h):
    g = mf.Manifold.cylinder(max(h, 1.0), 15, 13, 40)            # 45-ish chamfered disc, cup on top
    return g


def jaw():
    """clamp block on the tube, bolt beside it (local: tube along y, tube centre x 0; bolt at x -16)"""
    g = box(-24, 13, -18, 18, -13, 13) - box(-10.3, 10.3, -19, 19, -10.3, 10.3)
    g = g - cyl(3.3, -20, 20, -16, 0, seg=16) - xform(cyl(3.2, -20, 20, seg=16), T(0, 0, 0) @ np.array([[0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1.0]]))
    return g


def saddle(L):
    """seat-out saddle: flat top under the chair, wraps the tube top, long version reaches the chair front edge"""
    g = box(-24, 13, 0, L, -13, 18) - box(-10.3, 10.3, -1, L + 1, -13.5, 10.3)
    return g


def shoe():
    """end shoe: sits on the ledge (local z 0 = ledge top), holds the tube end 4 below to 16 below (tube top +4)"""
    g = box(-16, 16, 0, 30, 0, 6) + box(-16, 16, 0, 14, -26, 0)
    g = g - box(-10.3, 10.3, -1, 15, -16.3, 4.3)
    g = g - cyl(2.7, -20, 20, 0, 22, seg=16)
    return g


def strip(M, z_seat, side):
    """tilt strip under one bolt column: flat bottom on the seat (car z), top = chair underside, front push lip,
    low rear toe out to x 100 at chair y 85..100."""
    x0, x1 = (33, 57) if side > 0 else (-57, -33)
    top = [apply(M, (x, y, 0.0)) for x in (x0, x1) for y in (-102, 100)]
    bot = [(p[0], p[1], z_seat) for p in top]
    g = mf.Manifold.hull_points(np.array(top + bot, float))
    n = -(M[:3, :3] @ np.array([0, 0, 1.0])); p0 = apply(M, (0, 0, 0))
    g = g.trim_by_plane(tuple(n), float(n @ p0))
    lip = xform(box(x0, x1, -102, -90.2, -1, 8), M)
    tx0, tx1 = (57, 100) if side > 0 else (-100, -57)
    ttop = [apply(M, (x, y, 0.0)) for x in (tx0, tx1) for y in (85, 100)]
    toe = mf.Manifold.hull_points(np.array(ttop + [(p[0], p[1], z_seat) for p in ttop], float)).trim_by_plane(tuple(n), float(n @ p0))
    g = g + lip + toe
    for hx, hy in HOLES:
        if np.sign(hx) == side:
            g = g - xform(cyl(3.3, -40, 5, hx, hy, seg=16), M)
    # lightening windows (through along x = vertical when printed on its side): between the bolt bosses, 6 mm skins,
    # 45 deg corners
    def win(c0, c1):
        a, b = apply(M, (0, c0, 0)), apply(M, (0, c1, 0))      # chair underside points (car y, z)
        ya, yb = sorted((a[1], b[1])); zta, ztb = (a[2], b[2]) if a[1] < b[1] else (b[2], a[2])
        zb = z_seat + 6
        pts = []
        for (y, zt) in ((ya, zta), (yb, ztb)):
            pts.append((y, zt - 7))
        if min(zta, ztb) - 7 - zb < 6 or yb - ya < 14: return None
        poly = [(ya + 6, zb), (yb - 6, zb), (yb, zb + 6), (yb, ztb - 7), (ya, zta - 7), (ya, zb + 6)]
        cs = mf.CrossSection([np.array(poly, float)], mf.FillRule.EvenOdd)
        w = mf.Manifold.extrude(cs, 40).translate((0, 0, -20))
        Mx = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])
        return xform(w, T(apply(M, (45 * side, 0, 0))[0], 0, 0) @ Mx)
    for c0, c1 in ((-84, -47), (-20, 41)):
        w = win(c0, c1)
        if w is not None: g = g - w
    return g




# ------------------------------------------------------------------ page 6 additions
def shift(M, dy):
    return T(0, dy, 0) @ M


def washer(d_out=20.0, t=1.6):
    return cyl(d_out / 2, -t, 0, seg=32) - cyl(3.3, -t - 1, 1, seg=16)


def spool(f, x, y, ztop):
    """round 4b spool (car frame): 60x60x14 PETG plate under the seat skin + Ø40 boss up through a hole-saw hole to
    ztop (chair underside / strip bottom). Returns (geometry, z of the plate underside)."""
    xs = np.linspace(x - 30, x + 30, 7)[:, None]; ys = np.linspace(y - 30, y + 30, 7)[None, :]
    zt = float((f(xs, ys) - P.SKIN).min()) - 0.3
    g = box(x - 30, x + 30, y - 30, y + 30, zt - 14, zt) + cyl(20, zt - 0.1, ztop, x, y, seg=48)
    g = g - cyl(3.3, zt - 20, ztop + 1, x, y, seg=16)
    return g, zt - 14


def wall_face(mesh, z, x=0.0, y_from=160.0):
    """car y of the seat-back / rear-wall face at height z (first hit looking rearward from y_from)."""
    loc, _, _ = mesh.ray.intersects_location([[x, y_from, z]], [[0, -1.0, 0]])
    if len(loc) == 0: print('WALL RAY MISS', z); return 0.0
    return float(loc[:, 1].max())


BACK_X = (-30.0, 30.0); BACK_Z = (231.0, 296.0); PLATE_T = 4.0; LIP = 3.0; WEDGE_W = 40.0


def yr(s): return 110.0 + 0.0875 * s          # chair rear face (chair frame y) at chair height s


def plate_line(M, s, x=0.0):
    return apply(M, (x, yr(s) + PLATE_T, s))


def rim_s(M, rim):
    ss = np.linspace(0, 391, 783); zz = np.array([plate_line(M, s)[2] for s in ss])
    return float(np.interp(rim, zz, ss))


def back_extra(M, rim, wall):
    """forward shift so the plate's rear face keeps LIP mm to the seat-back face up to the rim top (the wedge lip)."""
    g = min(plate_line(M, s)[1] - wall for s in np.linspace(0, 391, 783) if plate_line(M, s)[2] <= rim + LIP)
    return LIP - g


def back_kit(M, th, rim, wall, tag, labels=True):
    out = []
    sr = rim_s(M, rim)
    pz0 = max(45.0, min(150.0, sr - 70)); pz1 = 325.0
    pts = [(x, yr(s) + u, s) for x in (-45, 45) for s in (pz0, pz1) for u in (0.0, PLATE_T)]
    plate = mf.Manifold.hull_points(np.array(pts, float))
    tooth = mf.Manifold.hull_points(np.array([(x, yr(s) + u, s) for x in (-10, 10) for s in (sr - 32, sr - 16) for u in (PLATE_T - 0.5, PLATE_T + 2.5)], float))
    pn = part(f'bplate_{tag}', xform(plate + tooth, M), 'back plate')
    lab_plate = f'PETG printed: back plate ({GRAMS["back plate"][-1]:.0f} g) on the chair back; its tooth hooks the wedge' + (' (long: low seat back)' if pz0 < 150 else '')
    out.append(inst(pn, label=lab_plate if labels else None, explode=(0, 60, 0), group='bplate'))
    # wedge, car frame (y, z) section extruded along x
    def yf(z):
        ss = np.linspace(0, 391, 783); P_ = np.array([plate_line(M, s) for s in ss]); return float(np.interp(z, P_[:, 2], P_[:, 1]))
    zb = rim - 50
    poly = [(wall - 10, rim), (wall, rim), (wall, zb), (yf(zb), zb), (yf(rim + LIP), rim + LIP), (wall - 10, rim + LIP)]
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))
    if a < 0: poly = poly[::-1]
    cs = mf.CrossSection([np.array(poly, float)], mf.FillRule.Positive)
    Mx = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])
    w = xform(mf.Manifold.extrude(cs, WEDGE_W).translate((0, 0, -WEDGE_W / 2)), Mx)
    pocket = mf.Manifold.hull_points(np.array([(x, yr(s) + u, s) for x in (-10.6, 10.6) for s in (sr - 33, sr - 10) for u in (PLATE_T - 1, PLATE_T + 3.1)], float))
    w = w - xform(pocket, M)
    wn = part(f'bwedge_{tag}', w, f'back wedge {th}°')
    out.append(inst(wn, label=(f'PETG printed: back wedge for {th}° ({GRAMS[f"back wedge {th}°"][-1]:.0f} g, one per angle): lip on the seat-back top, pocket for the tooth'
                               if th else f'PETG printed: back pad for no tilt ({GRAMS["back wedge 0°"][-1]:.0f} g): lip on the seat-back top, pocket for the tooth') if labels else None,
                    explode=(0, 0, 0), group='bwedge'))
    # 3 self-tapping screws from the front, tip 3 mm behind the 2.5 mm skin
    for i, (x, dz) in enumerate(((-10, 12), (10, 12), (0, 36))):
        z = rim - dz; y0 = yf(z) - 1.0; L = y0 - (wall - 5.5)
        g = P.screw(L, d=4.5, head_d=8.5, head_h=1.2)
        out.append(inst(add(f'st_{tag}_{i}', place_axis(g, (x, y0, z), (0, -1, 0)), 'screw'),
                        label=('STEEL (stock): 3 self-tapping screws 4.5 mm from the front; tips end ≤ 3 mm behind the seat back' if (i == 2 and labels) else None),
                        explode=(0, 50, 0), group='bscrew'))
    # 4 x M5x30: head in the chair counterbore (child side), nut captive in the plate
    R3 = M[:3, :3]; ax = R3 @ np.array([0, 1.0, 0])
    for i, (x, s) in enumerate([(x, s) for s in BACK_Z for x in BACK_X]):
        o = apply(M, (x, yr(s) - 20 + 4, s))
        out.append(inst(add(f'm5b_{tag}_{i}', place_axis(P.screw(30, d=5, head_d=8.5, head_h=5), o, ax), 'screw'),
                        label=('STEEL (stock): 4 × M5×30 in the chair\'s back holes' if (i == 1 and labels) else None), explode=(0, 60, 0), group='bm5'))
        on = apply(M, (x, yr(s) + 2.0, s))
        out.append(inst(add(f'm5n_{tag}_{i}', place_axis(P.nut(af=8, h=4, d=5), on, ax), 'screw'),
                        label=('STEEL (stock): 4 M5 nuts, held in the plate' if (i == 3 and labels) else None), explode=(0, 60, 0), group='bm5'))
    return out, dict(rim_s=round(sr), plate_z0=round(pz0))


L_CAR_IN = 'CAR (grey): car body, cut open'
L_SEAT = 'CAR (grey): the original car seat, bumpy and hollow (about 2.5 mm plastic)'
L_CAR_OUT = 'CAR (grey): car with its seat taken out (ledges + opening)'
L_CHAIR = 'CHAIR (light): the existing GbG chair, real CAD'


def m6(L, washer_d=20):
    n = f'm6_{L}_{washer_d}'
    if n not in MESHES: add(n, P.screw(L, washer_d=washer_d), 'screw')
    return n


def hw_under(x, y, zb, tag, i, label=None, grp='nut'):
    """Ø20 washer + M6 nut under a plate whose underside is at zb"""
    if 'washer20' not in MESHES: add('washer20', washer(), 'screw')
    return [inst('washer20', T(x, y, zb), explode=(0, 0, -300), group=grp, label=label),
            inst('nut_m6', T(x, y, zb - 1.6 - 2.5), explode=(0, 0, -300), group=grp)]


def ctx_for(key, cid, title):
    d = P.car_dims(cid); rim = d['rim']; sh = d['sh']
    body_in = P.load_car(cid, True)
    keep = [c for c in body_in.split(only_watertight=False) if not (abs(c.bounds[0][1]) < 0.5 and abs(c.bounds[1][1] - d['D']) < 0.5 and abs(c.bounds[1][2] - sh) < 0.5)]
    Dl = LISTING_D.get(cid)
    if Dl: d['D'] = Dl
    f = P.seat_fn(d)
    body = trimesh.util.concatenate(keep); out_m = P.load_car(cid, False)
    add(f'car_{key}_body', body, 'car'); add(f'car_{key}_out', out_m, 'car')
    add(f'seat_{key}', P.seat_shell(d, f), 'seat')
    MA0 = pose_low(0, rim, 0.0)
    pads_car = [apply(MA0, (x, y, 0)) for x, y in PADS]
    fb = [float(f(np.linspace(p[0] - 15, p[0] + 15, 7)[:, None], np.linspace(p[1] - 15, p[1] + 15, 7)[None, :]).max()) for p in pads_car]
    z0 = max(fb) + 2.0
    w_in = wall_face(body, rim - 25); w_out = wall_face(out_m, rim - 25)
    return dict(key=key, cid=cid, title=title, d=d, f=f, rim=rim, sh=sh, z0=z0, wall_in=w_in, wall_out=w_out)


def tilt_pose(th, rim, zu):
    Mt = pose_low(th, rim, zu); rz = apply(Mt, (45, 54.5, 0))[2] - zu
    if rz < 12: Mt = T(0, 0, 12 - rz) @ Mt
    return Mt


def seat_in(C, th, back=False, labels=True):
    key, d, f, rim, z0 = C['key'], C['d'], C['f'], C['rim'], C['z0']; tag = f'{key}_{th}_{"k" if back else "n"}'
    M = pose_low(0, rim, z0) if th == 0 else tilt_pose(th, rim, z0)
    extra = back_extra(M, rim, C['wall_in']) if back else 0.0
    M = shift(M, extra)
    lab = (lambda t: t) if labels else (lambda t: None)
    A = [inst(f'car_{key}_body', group='car', clip='car', label=lab(L_CAR_IN)), inst(f'seat_{key}', label=lab(L_SEAT), group='seat', clip='car')]
    A += [inst('chair_' + n, M, label=(lab(L_CHAIR) if n == 'base' else None), explode=(0, 0, 230), group='chair') for n in P.CHAIR_PARTS]
    meta = dict(extra=round(extra, 1))
    if th == 0:
        ph = []
        for i, (x, y) in enumerate(PADS):
            p = apply(M, (x, y, 0))
            fb = float(f(np.linspace(p[0] - 15, p[0] + 15, 7)[:, None], np.linspace(p[1] - 15, p[1] + 15, 7)[None, :]).max())
            h = max(z0 - fb, 1.0); ph.append(round(h, 1))
            n = part(f'pad_{tag}_{i}', corner_pad(h).translate((p[0], p[1], fb)), 'corner pad')
            A.append(inst(n, label=(lab(f'PETG printed: 4 corner pads, {GRAMS["corner pad"][-1]:.0f} g each here ({h:.0f} mm; heights picked in the dry fit)') if i == 1 else None), explode=(0, 0, 90), group='pad'))
        meta['pads'] = ph
        for i, (hx, hy) in enumerate(HOLES):
            p = apply(M, (hx, hy, 0))
            g, zb = spool(f, p[0], p[1], z0)
            n = part(f'spool_{tag}_{i}', g, 'spool')
            A.append(inst(n, label=(lab(f'PETG printed: 4 spools ({GRAMS["spool"][-1]:.0f} g each): Ø40 boss through a hole-saw hole in the seat + 60×60×14 plate under the seat skin') if i == 3 else None),
                          explode=(0, 0, -150), group='spool'))
            L = int(math.ceil((P.CB_FLOOR + z0 - zb + 1.6 + 5 + 2) / 5) * 5)
            A.append(inst(m6(L), M @ T(hx, hy, P.CB_FLOOR), explode=(0, 0, 330), group='m6',
                          label=(lab(f'STEEL (stock): the chair\'s own 4 × M6×{L} + Ø20 washers, straight down through the seat') if i == 1 else None)))
            A += hw_under(p[0], p[1], zb, tag, i, label=(lab('STEEL (stock): Ø20 washer + M6 nut under each spool') if i == 2 else None))
            meta['m6_len'] = L
    else:
        zs = z0 - 2.0
        for s in (-1, 1):
            sn = part(f'strip_{tag}_{s}', strip(M, zs, s), f'tilt strip {th}°')
            A.append(inst(sn, explode=(0, 0, 100), group='strip', label=(lab(f'PETG printed: 2 tilt strips for {th}° ({GRAMS[f"tilt strip {th}°"][-1]:.0f} g each)') if s > 0 else None)))
        for i, (hx, hy) in enumerate(HOLES):
            A.append(inst(m6(30), M @ T(hx, hy, P.CB_FLOOR), explode=(0, 0, 330), group='m6',
                          label=(lab('STEEL (stock): chair\'s 4 × M6×30 into nuts held in the strips') if i == 1 else None)))
        k = 0
        for s_ in (-1, 1):
            for cy in (70.0, -60.0):
                p = apply(M, (45.0 * -s_, cy, 0.0)); p = (45.0 * s_, p[1])
                g, zb = spool(f, p[0], p[1], zs)
                if g.is_empty() or g.volume() < 1000 or p[1] > d['D'] - 35: k += 1; continue
                n = part(f'spoolT_{tag}_{k}', g, 'spool')
                A.append(inst(n, explode=(0, 0, -150), group='spool', label=(lab('PETG printed: 4 spools under the seat skin (same as no tilt)') if k == 0 else None)))
                L = int(math.ceil((z0 + 6 - zb + 1.6 + 5 + 2) / 5) * 5)
                A.append(inst(m6(L, 0), T(p[0], p[1], z0 + 6), group='m6', explode=(0, 0, 200),
                              label=(lab(f'STEEL (stock): 4 × M6×{L} from the strips down into the spools') if k == 3 else None)))
                A += hw_under(p[0], p[1], zb, tag, k, label=(lab('STEEL (stock): Ø20 washer + M6 nut') if k == 1 else None))
                k += 1
        fe = apply(M, (0, -90, 0)); over = d['D'] - fe[1]
        meta.update(fits=bool(over >= 0), overhang=round(float(-over), 1), front_margin=round(float(over), 1))
    if back:
        B, bm = back_kit(M, th, rim, C['wall_in'], tag, labels); A += B; meta.update(bm)
    return A, M, meta


# ------------------------------------------------------------------ page 7: seat out = side-to-side ALUMINIUM ladder (round 4c, D-cm-015..017)
AL_G_PER_MM = (30 * 30 - 26 * 26) * 2.70e-3        # 6061-T6 30x30x2: 224 mm2 x 2.70 g/cm3 = 0.605 g/mm
ALU = {}                                            # key -> dict(tube_len, bridge, kg)
LINK_CAP = 8.0                                      # printed link cap over the bridge (holds a captive M6 nut)


def altube(L):
    """30x30x2 square tube along x, centred on x 0, y 0; z 0..30"""
    return box(-L / 2, L / 2, -15, 15, 0, 30) - box(-L / 2 - 1, L / 2 + 1, -13, 13, 2, 28)


def link7(yf, yr, zt, zc):
    """printed link (local x 0 = link centre): 40 wide, from the front beam to the rear beam, top = chair underside;
    36+ deep between the beams; only a cap over the bridge at the rear."""
    g = box(-20, 20, yr - 15, yf + 15, zt, zc)                            # car y: rear beam yr (small), front beam yf
    g = g - box(-21, 21, yr - 16, yr + 15.3, zt - 1, zt + 30.3)          # notch: the rear end sits on the bridge
    return g


def pad7(h, wrap=True):
    """30x30 printed pad on a beam top, with 2 side skirts that key it on the 30 mm tube (local z 0 = tube top)"""
    g = box(-15, 15, -15, 15, 0, h)
    if wrap: g = g + box(-15, 15, -18.3, -15.3, -10, 0.5) + box(-15, 15, 15.3, 18.3, -10, 0.5) + box(-15, 15, -18.3, 18.3, 0, 3)
    return g


def shoe7(side, ymin=-30.0):
    """end shoe, right-hand (side +1) version, local: x 0 = inner side-wall face, y 0 = beam centre, z 0 = ledge top.
    floor on the ledge under the tube end, cheeks on both tube sides, end wall against the side wall with a Ø40 boss
    out through a hole-saw hole in the wall; 2 x M5 holes through the floor beside the tube."""
    g = box(-42, -0.5, -30, 30, 0, 4)                                     # floor on the ledge
    g = g + box(-42, -6.5, -18.3, -15.3, 4, 34) + box(-42, -6.5, 15.3, 18.3, 4, 34)   # cheeks
    g = g + box(-6.5, -0.5, -30, 30, 0, 50)                              # end wall
    boss = xform(cyl(20, 0, 10.5, seg=40), np.array([[0, 0, 1, -0.5], [0, 1, 0, 0], [-1, 0, 0, 24], [0, 0, 0, 1.0]]))
    g = g + boss
    for xx, yy in m5_xy(ymin): g = g - cyl(2.7, -5, 10, xx, yy, seg=16)
    if ymin > -30: g = g - box(-60, 20, -40, ymin, -20, 80)          # rear shoe: trimmed clear of the rear wall
    if side < 0: g = xform(g, np.diag([-1, 1, 1, 1.0]))
    return g


def m5_xy(ymin):
    """the 2 uplift M5 per shoe (local x from the wall face, y from the beam centre); both in front at the rear wall"""
    return [(-23, -24), (-23, 24)] if ymin <= -30 else [(-32, 24), (-14, 24)]


def bar7(ymin=-32.0):
    """printed backing bar under the ledge (local z 0 = ledge underside), 2 x M5 holes"""
    g = box(-40, -6, max(-32, ymin), 32, -6, 0)
    for xx, yy in m5_xy(ymin): g = g - cyl(2.7, -7, 1, xx, yy, seg=16)
    return g


def seat_out(C, th, back=False, labels=True):
    key, d, rim, sh = C['key'], C['d'], C['rim'], C['sh']; tag = f'{key}_{th}_{"k" if back else "n"}_o'
    wx = d['W'] / 2                                   # inner side-wall face (ESTIMATE shell)
    zb = sh + 4.0; zt = zb + 30.0                     # tube on the shoe floor on the side ledges
    zc = zt + 30.0 + LINK_CAP                         # chair underside: bridge + link cap
    MB = pose_low(0, rim, zc); M = MB if th == 0 else tilt_pose(th, rim, zc)
    extra = back_extra(M, rim, C['wall_out']) if back else 0.0
    MB = shift(MB, extra); M = shift(M, extra)
    lab = (lambda t: t) if labels else (lambda t: None)
    B = [inst(f'car_{key}_out', label=lab(L_CAR_OUT), group='car', clip='car')]
    B += [inst('chair_' + n, M, label=(lab(L_CHAIR) if n == 'base' else None), explode=(0, 0, 230), group='chair') for n in P.CHAIR_PARTS]
    yf = float(apply(MB, (0, -80, 0))[1]); yr = max(float(apply(MB, (0, 100, 0))[1]), 20.0)
    Lt = round(2 * wx - 14.0)
    tn = f'altube_{key}'
    if tn not in MESHES: add(tn, altube(Lt), 'alu')
    if 'albridge' not in MESHES: add('albridge', altube(300), 'alu')
    if 'm5_25' not in MESHES: add('m5_25', P.screw(25, d=5, head_d=8.5, head_h=4), 'screw')
    if 'm5_65u' not in MESHES: add('m5_65u', xform(P.screw(65, d=5, head_d=8.5, head_h=4), np.diag([1, -1, -1, 1.0])), 'screw')
    if 'm6_65u' not in MESHES: add('m6_65u', xform(P.screw(65, d=6, head_d=10, head_h=6, washer_d=20), np.diag([1, -1, -1, 1.0])), 'screw')
    if 'nut_m5' not in MESHES: add('nut_m5', P.nut(8, 4, 5), 'screw')
    kg = (2 * Lt + 300) * AL_G_PER_MM / 1000
    ALU[key] = dict(tube_len=Lt, bridge=300, total_mm=2 * Lt + 300, kg=round(kg, 2))
    B.append(inst(tn, T(0, yf, zb), explode=(0, 60, -110), group='tube',
                  label=lab(f'ALUMINIUM 6061-T6 (silver): 2 × 30×30×2 square tube, side to side, cut to {Lt} mm (cockpit width)')))
    B.append(inst(tn, T(0, yr, zb), explode=(0, -60, -110), group='tube'))
    B.append(inst('albridge', T(0, yr, zt), explode=(0, -60, -40), group='tube',
                  label=lab('ALUMINIUM 6061-T6: rear bridge, the same tube, 300 mm, on the rear beam')))
    for s in (-1, 1):
        ln = part(f'link_{tag}_{s}', link7(yf, yr, zt, zc).translate((45 * s, 0, 0)), 'link')
        B.append(inst(ln, explode=(0, 0, 60), group='link',
                      label=(lab(f'PETG printed: 2 links, front beam to rear bridge, take the chair\'s M6 ({GRAMS["link"][-1]:.0f} g each)') if s < 0 else None)))
        fp = part(f'padF_{tag}_{s}', pad7(zc - zt).translate((150 * s, yf, zt)), 'pad (front)')
        B.append(inst(fp, explode=(0, 0, 60), group='pad', label=(lab(f'PETG printed: 2 front pads on the front beam ({GRAMS["pad (front)"][-1]:.0f} g each)') if s > 0 else None)))
        rp = part(f'padR_{tag}_{s}', pad7(LINK_CAP, wrap=False).translate((135 * s, yr, zt + 30)), 'pad (rear)')
        B.append(inst(rp, explode=(0, 0, 60), group='pad', label=(lab(f'PETG printed: 2 rear pads on the bridge ends ({GRAMS["pad (rear)"][-1]:.0f} g each)') if s > 0 else None)))
        # bridge end -> rear beam: M5 up from under the beam, through beam + bridge into a nut in the rear pad
        B.append(inst('m5_65u', T(135 * s, yr, zb), explode=(0, 0, -150), group='lbolt',
                      label=(lab('STEEL (stock): M5×65 up through rear beam + bridge into the rear pad (uplift)') if s < 0 else None)))
        # link cap -> bridge -> rear beam: M6 up from under, captive nut in the link cap
        B.append(inst('m6_65u', T(45 * s, yr, zb), explode=(0, 0, -150), group='lbolt',
                      label=(lab('STEEL (stock): M6×65 + Ø20 washer up through rear beam + bridge into a nut in the link') if s > 0 else None)))
        for yb, end in ((yf, 'front'), (yr, 'rear')):
            ym = -30.0 if end == 'front' else 1.5 - yb
            sn = part(f'shoe_{tag}_{s}_{end}', shoe7(s, ym).translate((s * wx, yb, sh)), 'end shoe')
            B.append(inst(sn, explode=(s * 70, 0, 30), group='shoe',
                          label=(lab(f'PETG printed: 4 end shoes on the side ledges ({GRAMS["end shoe"][-1]:.0f} g each), Ø40 boss into a hole-saw hole in the side wall') if (s < 0 and end == 'front') else None)))
            bn = part(f'bar_{tag}_{s}_{end}', xform(bar7(ym), np.diag([s, 1, 1, 1.0])).translate((s * wx, yb, sh - 10.3)), 'backing bar')
            B.append(inst(bn, explode=(s * 40, 0, -120), group='shoe',
                          label=(lab(f'PETG printed: backing bar under the ledge ({GRAMS["backing bar"][-1]:.0f} g)') if (s > 0 and end == 'rear') else None)))
            for xx, yy in m5_xy(ym):
                B.append(inst('m5_25', T(s * (wx + xx), yb + yy, sh + 4), explode=(s * 70, 0, 120), group='nut',
                              label=(lab('STEEL (stock): 2 × M5×25 + nut per shoe, down through the ledge and bar (uplift)') if (s > 0 and end == 'front' and yy > 0) else None)))
                B.append(inst('nut_m5', T(s * (wx + xx), yb + yy, sh - 10.3 - 6 - 2), explode=(s * 40, 0, -160), group='nut'))
    if th == 0:
        for i, (hx, hy) in enumerate(HOLES):
            p = apply(MB, (hx, hy, 0))
            L = int(math.ceil((P.CB_FLOOR + zc - zt + 1.6 + 5 + 2) / 5) * 5)
            B.append(inst(m6(L), MB @ T(hx, hy, P.CB_FLOOR), explode=(0, 0, 330), group='m6',
                          label=(lab(f'STEEL (stock): the chair\'s own 4 × M6×{L} + Ø20 washers, down through the links') if i == 1 else None)))
            B += hw_under(p[0], p[1], zt, tag, i, label=(lab('STEEL (stock): Ø20 washer + M6 nut under each link') if i == 2 else None))
    meta = dict(extra=round(extra, 1), tube_len=Lt, zc=zc, yf=round(yf, 1), yr=round(yr, 1), alu_kg=round(kg, 2))
    if th:
        for s in (-1, 1):
            sn = part(f'stripB_{tag}_{s}', strip(M, zc, s), f'tilt strip {th}° (seat out)')
            B.append(inst(sn, explode=(0, 0, 100), group='strip', label=(lab(f'PETG printed: the same 2 tilt strips, {th}°, on the links') if s < 0 else None)))
        for i, (hx, hy) in enumerate(HOLES):
            B.append(inst(m6(30), M @ T(hx, hy, P.CB_FLOOR), explode=(0, 0, 330), group='m6',
                          label=(lab('STEEL (stock): chair\'s 4 × M6×30 into nuts in the strips') if i == 1 else None)))
        for i, (hx, hy) in enumerate(HOLES):       # strips to the links: M6 down through strip + link, nut under the link
            p = apply(MB, (hx, hy, 0)); ztop = float(apply(M, (hx, hy, 0))[2])
            L = int(math.ceil((ztop - 8 - zt + 1.6 + 5 + 2) / 5) * 5)
            B.append(inst(m6(L, 0), T(p[0], p[1], ztop - 8), group='m6', explode=(0, 0, 200),
                          label=(lab(f'STEEL (stock): 4 × M6×{L} from the strips down through the links') if i == 3 else None)))
            B += hw_under(p[0], p[1], zt, tag, i, label=(lab('STEEL (stock): Ø20 washer + M6 nut under each link') if i == 2 else None))
        fe = apply(M, (0, -90, 0)); meta['fits'] = bool(fe[1] <= d['ol'] - 10)
    if back:
        K, bm = back_kit(M, th, rim, C['wall_out'], tag, labels); B += K; meta.update(bm)
    return B, M, meta


def main():
    chair = P.load_chair()
    configs = {}; facts = {}
    add('nut_m6', P.nut(), 'screw')
    for key, (cid, title) in P.CARS.items():
        CUR[0] = key
        C = ctx_for(key, cid, title)
        facts[key] = dict(title=title, cid=cid, sh=round(C['sh'], 1), z0=round(C['z0'], 1), D=round(C['d']['D']), W=round(C['d']['W']),
                          ol=round(C['d']['ol']), rim=round(C['rim']), wall_in=round(C['wall_in'], 1), wall_out=round(C['wall_out'], 1))
        A, MA, m = seat_in(C, 0); configs[f'a_{key}'] = dict(scene='a', car=key, insts=A, title=f'No tilt, seat in — {title}'); facts[key]['a'] = m
        for th in (10, 20, 30):
            A, _, m = seat_in(C, th)
            configs[f'c_{key}_{th}'] = dict(scene='c', car=key, angle=th, insts=A, fits=m['fits'], overhang=m['overhang'],
                                            title=f'Tilt {th}° on 2 strips, seat in — {title}' + ('' if m['fits'] else f': DOES NOT FIT (chair {m["overhang"]:.0f} mm over the seat front)'))
            facts[key][f'c{th}'] = m
        B, _, m = seat_out(C, 0); configs[f'b_{key}'] = dict(scene='b', car=key, insts=B, title=f'No tilt, seat out — {title}'); facts[key]['b'] = m
        for th in (20, 30):
            B, _, m = seat_out(C, th)
            configs[f'b_{key}_{th}'] = dict(scene='b', car=key, angle=th, insts=B, fits=m['fits'],
                                            title=f'Tilt {th}° on strips, seat out — {title}' + ('' if m['fits'] else ': DOES NOT FIT (past the front shoe)'))
            facts[key][f'b{th}'] = m
        if key == 'M':
            for th in (0, 10, 20, 30):
                A, MK, m = seat_in(C, th, back=True)
                configs[f'kA_{key}_{th}'] = dict(scene='k', car=key, angle=th, insts=A, title=f'Back mount, seat in, {"no tilt" if th == 0 else f"{th}° tilt"} — {title}')
                facts[key][f'kA{th}'] = m
                if th == 0: configs.update(install(C, A, MK))
            for th in (0, 30):
                B, _, m = seat_out(C, th, back=True)
                configs[f'kB_{key}_{th}'] = dict(scene='k', car=key, angle=th, insts=B, title=f'Back mount, seat out, {"no tilt" if th == 0 else f"{th}° tilt"} — {title}')
                facts[key][f'kB{th}'] = m
    print('EMPTY', [n for n, t in MESHES.items() if len(t.faces) == 0])
    print(json.dumps(facts['M'], indent=0)[:3000])
    os.makedirs(OUT, exist_ok=True)
    P.write_glb(os.path.join(OUT, 'meshes.glb'), MESHES)
    raw = open(os.path.join(OUT, 'meshes.glb'), 'rb').read()
    open(os.path.join(OUT, 'meshes.b64.txt'), 'w').write(base64.b64encode(raw).decode())
    os.remove(os.path.join(OUT, 'meshes.glb'))
    json.dump(dict(configs=configs, facts=facts, kinds=KIND), open(os.path.join(OUT, 'scenes.json'), 'w'), separators=(',', ':'))
    json.dump(dict(grams_by_car=GK, facts=facts, fits={k: v.get('fits') for k, v in configs.items() if 'fits' in v}),
              open(os.path.join(HERE, 'grams.json'), 'w'), indent=1)
    print(json.dumps(dict(facts=facts['M'], fits={k: v.get('fits') for k, v in configs.items() if 'fits' in v}), indent=0))
    print(json.dumps({k: {l: list(v.values())[:2] for l, v in g.items()} for k, g in GK.items() if k == 'M'}, indent=0))
    print('ALU', json.dumps(ALU)); json.dump(ALU, open(os.path.join(HERE, 'alu.json'), 'w'), indent=1)
    print('meshes', len(MESHES), 'tris', sum(len(t.faces) for t in MESHES.values()))


def install(C, A, MA):
    key, f = C['key'], C['f']
    out = {}
    grp = lambda gs: [i for i in A if i['group'] in gs]
    loop = None
    fp = [apply(MA, (x, y, 0)) for x, y in [(-165, -90), (165, -90), (152, 60), (80, 110), (-80, 110), (-152, 60)]]
    for a, b in zip(fp, fp[1:] + fp[:1]):
        for t_ in np.linspace(0, 1, 30)[:-1]:
            p = a + (b - a) * t_; q = a + (b - a) * (t_ + 1 / 29)
            zp, zq = float(f(p[0], p[1])) + 0.4, float(f(q[0], q[1])) + 0.4
            c = mf.Manifold.hull_points(np.array([(p[0], p[1], zp), (p[0], p[1], zp + 1.2), (q[0], q[1], zq), (q[0], q[1], zq + 1.2), (p[0] + 1.5, p[1] + 1.5, zp), (q[0] + 1.5, q[1] + 1.5, zq)], float))
            loop = c if loop is None else loop + c
    add('mark6', loop, 'mark'); mark = [inst('mark6', label='pen line round the chair (marker)')]
    add('drill', P.screw(90, d=6.5, head_d=10, head_h=40), 'mark')
    drills = [inst('drill', MA @ T(hx, hy, P.CB_FLOOR + 40), label=('drill Ø6.5 straight down through the chair\'s own 4 holes (chair = jig)' if i == 1 else None)) for i, (hx, hy) in enumerate(HOLES)]
    base = grp(('car', 'seat'))
    def nolab(L, keep=()): return L   # page rule: every part keeps its material label
    steps = [
        ('1 Bench: bolt the back plate to the chair, hook on the back wedge. Put the whole chair in on its corner pads and push it back (foam tape tacks the wedge)',
         nolab(base, ('car', 'seat')) + grp(('chair', 'pad', 'bplate', 'bwedge', 'bm5'))),
        ('2 Draw round the chair, then drill down through its own 4 holes (the chair is the drill guide)', nolab(base) + nolab(grp(('chair', 'pad', 'bplate', 'bwedge'))) + mark + drills),
        ('3 Lift the chair off. Screw the wedge to the seat back (3 screws). Take the seat out, hole-saw Ø40 at the 4 holes, fit the spools, put the seat back',
         nolab(base) + nolab(grp(('pad',))) + grp(('bwedge', 'bscrew', 'spool', 'nut')) + mark),
        ('4 Chair back on: the plate tooth drops into the wedge. 4 × M6 down into the spools. Done', nolab(base) + nolab(grp(('chair', 'pad', 'bplate', 'bwedge', 'bm5', 'spool', 'nut'))) + grp(('m6',))),
    ]
    for i, (txt, L) in enumerate(steps):
        out[f'e_M_{i + 1}'] = dict(scene='e', car='M', step=i + 1, insts=[dict(x, explode=[0, 0, 0]) for x in L], title=txt)
    return out


if __name__ == '__main__':
    main()
