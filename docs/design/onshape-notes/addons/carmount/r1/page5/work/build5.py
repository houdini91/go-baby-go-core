#!/usr/bin/env python3
"""carmount r1 page 5: APPROXIMATE CONCEPT meshes of the round-4 kit, placed with the real chair (l62) in the ESTIMATE
car shells, for STATIC renders only (the page ships PNGs, no mesh). Reuses page4/work/build.py as a library
(chair, cars, seat shell, screws, GLB writer). Writes work/assets/{meshes.b64.txt, scenes.json} + work/grams.json.
New parts (all orange, all APPROXIMATE): corner pads, bolt spacers, tube jaws + end caps (seat in), end shoes + saddles
(seat out), tilt strips (per angle, with push lip and rear toe). Steel 20x20x2 square tubes are drawn as hardware.
Grams: PETG 1.27 g/cm3, 1.2 mm walls at 100 % + 30 % infill (volume and area of the concept mesh); round 3 by the
same rule from page4's meshes for a like-for-like comparison."""
import base64, importlib.util, json, math, os, struct, sys
import numpy as np, trimesh
import manifold3d as mf

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('p4', os.path.join(HERE, '../../page4/work/build.py'))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
box, cyl, xform, T, Rx, FLIP, apply, add, inst = P.box, P.cyl, P.xform, P.T, P.Rx, P.FLIP, P.apply, P.add, P.inst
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


def part(name, geom, label_name):
    n = add(name, geom, 'part'); GRAMS.setdefault(label_name, []).append(grams(MESHES[n])); return n


def sqtube(L):
    g = box(-10, 10, 0, L, -10, 10) - box(-8, 8, -1, L + 1, -8, 8)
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


def main():
    chair = P.load_chair()
    configs = {}; facts = {}
    add('m6_long', P.screw(70, washer_d=20), 'screw'); add('m6_short', P.screw(30, washer_d=20), 'screw')
    add('m6_down', P.screw(45, washer_d=0), 'screw'); add('nut_m6', P.nut(), 'screw'); add('m6_cross', P.screw(30, head_d=10, head_h=4), 'screw')
    for key, (cid, title) in P.CARS.items():
        d = P.car_dims(cid); rim = d['rim']; sh = d['sh']
        body_in = P.load_car(cid, True)
        keep = [c for c in body_in.split(only_watertight=False) if not (abs(c.bounds[0][1]) < 0.5 and abs(c.bounds[1][1] - d['D']) < 0.5 and abs(c.bounds[1][2] - sh) < 0.5)]
        Dl = LISTING_D.get(cid)
        if Dl: d['D'] = Dl                      # measured seat depth from the listing (same rule as r4_fit_wobble.py)
        f = P.seat_fn(d)
        add(f'car_{key}_body', trimesh.util.concatenate(keep), 'car'); add(f'car_{key}_out', P.load_car(cid, False), 'car')
        add(f'seat_{key}', P.seat_shell(d, f), 'seat')
        # ---------------- (a) no tilt, seat in: corner pads; bolts through the seat; 2 tubes under the skin
        xs = np.linspace(-150, 150, 61); ys = np.linspace(P.GAP, P.GAP + 200, 41); X, Y = np.meshgrid(xs, ys)
        MA0 = pose_low(0, rim, 0.0)
        pads_car = [apply(MA0, (x, y, 0)) for x, y in PADS]
        fb = [float(f(np.linspace(p[0] - 15, p[0] + 15, 7)[:, None], np.linspace(p[1] - 15, p[1] + 15, 7)[None, :]).max()) for p in pads_car]
        z0 = max(fb) + 2.0                                       # thinnest pad 2 mm
        MA = pose_low(0, rim, z0)
        A = [inst(f'car_{key}_body', group='car', clip='car'), inst(f'seat_{key}', label='car seat (bumpy, hollow)', group='seat', clip='car')]
        A += [inst('chair_' + n, MA, label=('the chair (real CAD)' if n == 'base' else None), explode=(0, 0, 200), group='chair') for n in P.CHAIR_PARTS]
        ph = []
        for i, ((x, y), p) in enumerate(zip(PADS, pads_car)):
            h = z0 - fb[i]; ph.append(round(h, 1))
            n = part(f'pad_{key}_{i}', corner_pad(h).translate((p[0], p[1], fb[i])), 'corner pad')
            A.append(inst(n, label=(f'4 corner pads, {GRAMS["corner pad"][-1]:.0f} g each here ({min(ph):.0f}-{h:.0f} mm, picked in the dry fit)' if i == 1 else None), explode=(0, 0, 90), group='pad'))
        # bolt spacers: fill the gap chair -> seat at each bolt so the skin is not pulled up
        holes_car = [apply(MA, (hx, hy, 0)) for hx, hy in HOLES]
        for i, p in enumerate(holes_car):
            fz = float(f(p[0], p[1])); h = max(z0 - fz, 0.8)
            n = part(f'spacer_{key}_{i}', cyl(12, 0, h, seg=32).translate((p[0], p[1], fz)) - cyl(3.3, -1, h + 1, p[0], p[1], seg=16).translate((0, 0, fz)), 'bolt spacer')
            A.append(inst(n, explode=(0, 0, 90), group='pad', label=('4 bolt spacers (fill the gap at each screw)' if i == 3 else None)))
            A.append(inst('m6_long', MA @ T(HOLES[i][0], HOLES[i][1], P.CB_FLOOR), explode=(0, 0, 330), group='m6', label=('chair\'s own 4 x M6 (unchanged holes)' if i == 1 else None)))
        # tubes under the skin, front end cap on the inside of the front skirt
        y_front = d['D'] - P.SKIN - 0.5; y_rear = P.SKIN + 8; tube_z = {}
        for s in (-1, 1):
            xt = s * TUBE_X; line = np.linspace(y_rear, y_front, 60)
            ztop = float((f(np.full_like(line, xt), line) - P.SKIN).min()) - 0.3; tube_z[s] = ztop
            tn = add(f'tubeA_{key}', sqtube(y_front - 10 - y_rear), 'screw')
            A.append(inst(tn, T(xt, y_rear, ztop - 10), explode=(0, 0, -170), group='tube', label=('2 steel square tubes 20x20 under the seat skin, cut to the seat depth' if s < 0 else None)))
            cap = part(f'capA_{key}_{s}', box(-13, 13, 0, 10, -13, 13) + box(-7.8, 7.8, -8, 0.1, -7.8, 7.8), 'tube end cap')
            A.append(inst(cap, T(xt, y_front - 10, ztop - 10), explode=(0, 120, -170), group='tube', label=('end cap: pushes on the seat\'s front skirt' if s < 0 else None)))
            for hx, hy in HOLES:
                if np.sign(hx) != s: continue
                p = apply(MA, (hx, hy, 0))
                jm = T(xt, p[1], ztop - 10) @ (np.diag([s, 1, 1, 1.0]) if s < 0 else np.eye(4))
                jn = part(f'jaw_{key}_{s}_{hy:.0f}', jaw(), 'jaw')
                A.append(inst(jn, jm, explode=(0, 0, -230), group='jaw', label=('4 jaws clamp the tube; the chair M6 pulls them up' if (s < 0 and hy > 0) else None)))
                A.append(inst('nut_m6', T(p[0], p[1], ztop - 10 - 13 - 2.5), explode=(0, 0, -300), group='nut'))
        configs[f'a_{key}'] = dict(scene='a', car=key, insts=A, title=f'No tilt, seat in — {title}')
        facts[key] = dict(title=title, cid=cid, sh=round(sh, 1), z0=round(z0, 1), pads=ph, D=round(d['D']), W=round(d['W']), ol=round(d['ol']), rim=round(rim))
        # ---------------- (c) tilt on the seat: strips per angle
        for th in (10, 20, 30):
            Mt = pose_low(th, rim, z0)
            # rear lift so the strip is >= 12 under the rear bolt (as r4_fit_wobble)
            rz = apply(Mt, (45, 54.5, 0))[2] - z0
            if rz < 12: Mt = T(0, 0, 12 - rz) @ Mt
            C = [inst(f'car_{key}_body', group='car', clip='car'), inst(f'seat_{key}', label='car seat', group='seat', clip='car')]
            C += [inst('chair_' + n, Mt, explode=(0, 0, 230), group='chair') for n in P.CHAIR_PARTS]
            zs = z0 - 2.0
            for s in (-1, 1):
                sn = part(f'strip_{key}_{th}_{s}', strip(Mt, zs, s), f'tilt strip {th}°')
                C.append(inst(sn, explode=(0, 0, 100), group='strip', label=(f'2 tilt strips {th}° ({GRAMS[f"tilt strip {th}°"][-1]:.0f} g each): push lip at the front, low toe at the back' if s > 0 else None)))
            for hx, hy in HOLES:
                C.append(inst('m6_short', Mt @ T(hx, hy, P.CB_FLOOR), explode=(0, 0, 330), group='m6'))
            fe = apply(Mt, (0, -90, 0)); over = (d['D']) - fe[1]
            front_ok = over >= 0
            for s_ in (-1, 1):
                xt = s_ * TUBE_X
                C.append(inst(f'tubeA_{key}', T(xt, y_rear, tube_z[s_] - 10), group='tube', explode=(0, 0, -170)))
                C.append(inst(f'capA_{key}_{s_}', T(xt, y_front - 10, tube_z[s_] - 10), group='tube', explode=(0, 120, -170)))
                for cy in (70.0, -60.0):        # the strip's 2 down screws (chair y), straight down into the jaws
                    p = apply(Mt, (45.0 * -s_, cy, 0.0)); p = (45.0 * s_, p[1])
                    jm = T(xt, p[1], tube_z[s_] - 10) @ (np.diag([s_, 1, 1, 1.0]) if s_ < 0 else np.eye(4))
                    C.append(inst(f'jaw_{key}_{s_}_{"54" if cy > 0 else "-33"}', jm, group='jaw', explode=(0, 0, -230),
                                  label=('jaws slide on the tube to meet the strip screws' if (s_ < 0 and cy > 0) else None)))
                    C.append(inst('m6_down', T(p[0], p[1], z0 + 6), group='m6', explode=(0, 0, 200)))
            configs[f'c_{key}_{th}'] = dict(scene='c', car=key, angle=th, insts=C, fits=bool(front_ok), overhang=round(float(-over), 1),
                                            title=f'Tilt {th}° on 2 strips, seat in — {title}' + ('' if front_ok else f': DOES NOT FIT (chair {-over:.0f} mm over the seat front)'))
            facts[key][f'tilt{th}'] = dict(front_margin=round(float(over), 1), slide=round(float(apply(MA, (0, 110, 0))[1] - apply(Mt, (0, 110, 0))[1]), 1))
        # ---------------- (b) no tilt, seat out: 2 tubes on 4 end shoes, 4 saddles
        ztop_l = sh; zt_tube = ztop_l + 4 - 10             # tube centre: top 4 above the ledge
        zc = ztop_l + 8.0
        MB = pose_low(0, rim, zc)
        B = [inst(f'car_{key}_out', label='car with the seat taken out (ledges + opening)', group='car', clip='car')]
        B += [inst('chair_' + n, MB, label=('the chair' if n == 'base' else None), explode=(0, 0, 200), group='chair') for n in P.CHAIR_PARTS]
        ol = d['ol']; Lt = ol - 4
        for s in (-1, 1):
            xt = s * TUBE_X
            tn = add(f'tubeB_{key}', sqtube(Lt), 'screw')
            B.append(inst(tn, T(xt, 2, zt_tube), explode=(0, 0, -120), group='tube', label=('2 steel square tubes 20x20, cut to the opening length' if s < 0 else None)))
            for end, yy, M_ in (('rear', 0.0, T(xt, 0, ztop_l)), ('front', ol, T(xt, ol, ztop_l) @ np.diag([1, -1, 1, 1.0]))):
                sn = part(f'shoe_{key}_{s}_{end}', shoe(), 'end shoe')
                B.append(inst(sn, M_, explode=(0, (-60 if end == 'rear' else 60), -60), group='shoe',
                              label=(f'4 end shoes on the ledges ({GRAMS["end shoe"][-1]:.0f} g each), 1 M5 + backing bar each' if (s < 0 and end == 'front') else None)))
            pr = apply(MB, (45 * s, 54.5, 0)); pf = apply(MB, (45 * s, -33.4, 0))
            sr = part(f'saddleR_{key}_{s}', saddle(40), 'saddle (rear)'); sf = part(f'saddleF_{key}_{s}', saddle(80), 'saddle (front, to the chair edge)')
            B.append(inst(sr, T(xt, pr[1] - 20, zt_tube) @ (np.diag([s, 1, 1, 1.0])), explode=(0, 0, 70), group='saddle',
                          label=(f'4 saddles clamp the tubes and take the chair M6 ({GRAMS["saddle (rear)"][-1]:.0f} / {GRAMS["saddle (front, to the chair edge)"][-1]:.0f} g)' if s < 0 else None)))
            B.append(inst(sf, T(xt, apply(MB, (0, -90, 0))[1] - 80 + 0.0, zt_tube) @ (np.diag([s, 1, 1, 1.0])), explode=(0, 0, 70), group='saddle'))
            for p in (pr, pf):
                B.append(inst('m6_long', T(p[0], p[1], zc + P.CB_FLOOR), explode=(0, 0, 330), group='m6'))
                B.append(inst('nut_m6', T(p[0], p[1], zt_tube - 13 - 2.5), explode=(0, 0, -200), group='nut'))
        configs[f'b_{key}'] = dict(scene='b', car=key, insts=B, title=f'No tilt, seat out — {title}')
        facts[key].update(zc_out=round(zc, 1), tube_len_out=round(Lt), tube_len_in=round(y_front - 10 - y_rear))
        # seat out + tilt 20 / 30 (strips on the saddles)
        for th in (20, 30):
            Mt = pose_low(th, rim, zc); rz = apply(Mt, (45, 54.5, 0))[2] - zc
            if rz < 12: Mt = T(0, 0, 12 - rz) @ Mt
            BT = [i for i in B if i['group'] in ('car', 'tube', 'shoe', 'saddle', 'nut')]
            BT += [inst('chair_' + n, Mt, explode=(0, 0, 230), group='chair') for n in P.CHAIR_PARTS]
            for s in (-1, 1):
                sn = part(f'stripB_{key}_{th}_{s}', strip(Mt, zc - 0.5, s), f'tilt strip {th}° (seat out)')
                BT.append(inst(sn, explode=(0, 0, 100), group='strip', label=(f'same 2 strips, {th}°, on the saddles' if s < 0 else None)))
            fe = apply(Mt, (0, -90, 0)); fits = fe[1] <= ol - 10
            configs[f'b_{key}_{th}'] = dict(scene='b', car=key, angle=th, insts=BT, fits=bool(fits),
                                            title=f'Tilt {th}° on strips, seat out — {title}' + ('' if fits else ': DOES NOT FIT (past the front shoe)'))
        if key == 'M':
            configs.update(install(MA, A, d, f, z0))
    # ---------------- round-3 grams, same rule, from page4's meshes
    r3 = round3_grams()
    os.makedirs(OUT, exist_ok=True)
    P.write_glb(os.path.join(OUT, 'meshes.glb'), MESHES)
    raw = open(os.path.join(OUT, 'meshes.glb'), 'rb').read()
    open(os.path.join(OUT, 'meshes.b64.txt'), 'w').write(base64.b64encode(raw).decode())
    os.remove(os.path.join(OUT, 'meshes.glb'))
    json.dump(dict(configs=configs, facts=facts, kinds=KIND), open(os.path.join(OUT, 'scenes.json'), 'w'), separators=(',', ':'))
    g = {k: v for k, v in GRAMS.items()}
    json.dump(dict(r4=g, r3=r3, facts=facts, fits={k: (v.get('fits'), v.get('overhang')) for k, v in configs.items() if 'fits' in v}),
              open(os.path.join(HERE, 'grams.json'), 'w'), indent=1)
    print(json.dumps(dict(facts=facts, fits={k: v.get('fits') for k, v in configs.items() if 'fits' in v}), indent=0))
    print('meshes', len(MESHES), 'tris', sum(len(t.faces) for t in MESHES.values()))


def install(MA, A, d, f, z0):
    out = {}
    lift = T(0, 0, 330)
    grp = lambda gs: [i for i in A if i['group'] in gs]
    def moved(L, M): return [dict(i, m=(M @ np.array(i['m']).reshape(4, 4).T).T.ravel().round(4).tolist()) for i in L]
    mark = []
    fp = [apply(MA, (x, y, 0)) for x, y in [(-165, -90), (165, -90), (152, 60), (80, 110), (-80, 110), (-152, 60)]]
    loop = None
    for a, b in zip(fp, fp[1:] + fp[:1]):
        for t_ in np.linspace(0, 1, 30)[:-1]:
            p = a + (b - a) * t_; q = a + (b - a) * (t_ + 1 / 29)
            zp, zq = float(f(p[0], p[1])) + 0.4, float(f(q[0], q[1])) + 0.4
            c = mf.Manifold.hull_points(np.array([(p[0], p[1], zp), (p[0], p[1], zp + 1.2), (q[0], q[1], zq), (q[0], q[1], zq + 1.2), (p[0] + 1.5, p[1] + 1.5, zp), (q[0] + 1.5, q[1] + 1.5, zq)], float))
            loop = c if loop is None else loop + c
    add('mark5', loop, 'mark'); mark = [inst('mark5', label='pen line round the chair')]
    add('drill', P.screw(90, d=6.5, head_d=10, head_h=40), 'mark')
    drills = [inst('drill', MA @ T(hx, hy, P.CB_FLOOR + 40), label=('drill Ø6.5 straight down through the chair\'s own holes' if i == 1 else None)) for i, (hx, hy) in enumerate(HOLES)]
    base = grp(('car', 'seat'))
    steps = [
        ('1 Put the chair in with its 4 corner pads under it. Swap pads where it rocks', base + grp(('chair', 'pad'))),
        ('2 Draw round it, then drill down through the chair\'s own 4 holes (the chair is the jig)', base + grp(('chair', 'pad')) + mark + drills),
        ('3 Lift the chair off. Unscrew the car seat and fit the 2 tubes + 4 jaws under its skin', base + grp(('pad', 'tube', 'jaw')) + mark),
        ('4 Chair back on the pads, 4 x M6 down into the jaws. Done: nothing at the back', base + grp(('chair', 'pad', 'm6', 'tube', 'jaw', 'nut'))),
    ]
    for i, (txt, L) in enumerate(steps):
        out[f'e_M_{i + 1}'] = dict(scene='e', car='M', step=i + 1, insts=[dict(x, explode=[0, 0, 0]) for x in L], title=txt)
    return out


def round3_grams():
    raw = base64.b64decode(open(os.path.join(HERE, '../../page4/assets/meshes.b64.txt')).read())
    jl = struct.unpack('<I', raw[12:16])[0]; js = json.loads(raw[20:20 + jl]); bo = 20 + jl + 8
    out = {}
    for m in js['meshes']:
        if m['extras']['kind'] != 'part' or not m['name'].endswith(('_M', '_M_0', '_M_10', '_M_20', '_M_30', '_M_in', '_M_out', '_M_outH40')) and not m['name'].startswith(('puck_M', 'puck2')): continue
        p = m['primitives'][0]; a = js['accessors']
        def arr(i, dt, n):
            v = js['bufferViews'][a[i]['bufferView']]; return np.frombuffer(raw, dt, a[i]['count'] * n, bo + v['byteOffset']).reshape(-1, n) if n > 1 else np.frombuffer(raw, dt, a[i]['count'], bo + v['byteOffset'])
        V = arr(p['attributes']['POSITION'], np.float32, 3); F = arr(p['indices'], np.uint32, 1).reshape(-1, 3)
        t = trimesh.Trimesh(V, F, process=True); t.merge_vertices()
        out[m['name']] = grams(t)
    return out


if __name__ == '__main__':
    main()
