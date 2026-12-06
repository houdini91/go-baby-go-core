"""fit2d concept: lane 22's printed ROCKER between the flat-face button (moves along world -x) and the E8 bolt (retracts along
-d'), at the cap's own level z 244, on the REAL carrier + button sections. Port of cad/l22/rocker_fit.py (logic unchanged).

Known results (cad/l22/rocker_fit_E8.0.log and rocker_fit_ctl_E8.0.log, run on the 8cb5 export, lane 17):
  real room   : option A r 0.9 / 1.0 and B r 0.9 / 1.0 -> 0 collision-free layouts of 4 x 1562 (the rocker was dead before CAD)
  control room: option A r 0.9 -> 179, A r 1.0 -> 215, B -> 0  (394 in total)
usage: python fit2d.py examples/r5c_rocker.py <8cb5 stl dir> [E]
"""
import math
import numpy as np
CONCEPT = 'r5c rocker link (lane 22)'
FRAME = 'r5c_S'
CLR, HUB, AW, BARW = 0.3, 3.5, 3.5, 4.5
TIP = AW
U = np.array([0.6083, -0.7958])            # button travel in plot coords (t', d')


def setup(fit, args):
    from shapely.geometry import Point
    E = float(args[0]) if args else 8.0
    ZL = 244.0
    carrier = fit.section('GBG-SP-AR-L-L-LO-r5c carrier@L', 2, ZL)
    cap0 = fit.section('GBG-SP-BT-r5c button@L', 2, ZL)
    bnd = cap0.buffer(TIP, quad_segs=16).exterior; pts = []
    for i in range(0, 400):
        p = np.array(bnd.interpolate(i / 400, normalized=True).coords[0]); q = np.array(bnd.interpolate((i + 1) / 400, normalized=True).coords[0])
        tdir = q - p; n = np.array([tdir[1], -tdir[0]]); n /= (np.linalg.norm(n) + 1e-12)
        if cap0.buffer(TIP).contains(Point(p + 0.5 * n)): n = -n
        if n @ U > 0.5: pts.append(p)
    print(f'E {E}: bolt stroke to the stop {E + 0.9}; room at z {ZL}: carrier outline - 1.2; push-face samples {len(pts)}')
    return dict(E=E, S2=E + 0.9, room=carrier.buffer(-1.2), cap0=cap0, pts=pts)


def candidates(ctx):
    for opt in ('A', 'B'):
        for r in (0.9, 1.0):
            for c1 in ctx['pts']:
                for L1 in np.arange(6.0, 16.5, 1.0):
                    yield (c1, float(L1), r, opt)


def score(ctx, cand, room):
    from shapely.geometry import Point, LineString, box
    from shapely.ops import unary_union
    from shapely import affinity
    c1, L1, r, opt = cand; S2 = ctx['S2']; cap0 = ctx['cap0']
    capsule = lambda a, b, w: LineString([tuple(a), tuple(b)]).buffer(w)
    L2 = r * L1
    if L2 < 4.6: return None
    h = math.asin(min(0.999, (S2 / 2) / L2))
    sgn = 1 if opt == 'A' else -1
    a2L = (90 - math.degrees(h)) if opt == 'A' else (270 + math.degrees(h))
    a1L = a2L - 37.4
    def vec(a, L): return np.array([math.sin(math.radians(a)), math.cos(math.radians(a))]) * L
    pin = c1 - vec(a1L, L1); tip2L = pin + vec(a2L, L2)
    faceL = tip2L[1] - TIP
    viol = 0.0; worst = {}
    def add(k, v):
        nonlocal viol
        if v > 1e-6: viol += v; worst[k] = round(max(worst.get(k, 0), v), 2)
    sb_end = 0.0
    for k in range(9):
        f = k / 8; th = sgn * 2 * math.degrees(h) * f
        t1 = pin + vec(a1L + th, L1); t2 = pin + vec(a2L + th, L2)
        sb = (t1 - c1) @ U; s2 = tip2L[1] - t2[1]
        cap = affinity.translate(cap0, *(U * sb))
        face = faceL - s2
        tongue = box(-2.0, 12.9 - s2, 8.65, min(27.85 - s2, 19.5))
        t_lo, t_hi = sorted([t2[0], -2.0])
        bar = box(t_lo, face - BARW, t_hi, face)
        bolt = unary_union([tongue, bar])
        hub = Point(*pin).buffer(HUB)
        arm1 = capsule(pin, pin + (t1 - pin) * max(0, 1 - (TIP + 0.5) / L1), AW); arm2 = capsule(pin, pin + (t2 - pin) * max(0, 1 - (TIP + 0.5) / L2), AW)
        rock_body = unary_union([hub, arm1, arm2])
        rocker = unary_union([rock_body, Point(*t1).buffer(TIP), Point(*t2).buffer(TIP)])
        add('rocker outside room', rocker.difference(room).area ** 0.5)
        add('bar outside room', bar.difference(room).area ** 0.5)
        add('rocker body x cap', max(0, CLR - rock_body.distance(cap)) + rock_body.intersection(cap).area ** 0.5)
        add('tip2 x cap', max(0, CLR - Point(*t2).buffer(TIP).distance(cap)))
        add('rocker body x bolt', max(0, CLR - rock_body.distance(bolt)) + rock_body.intersection(bolt).area ** 0.5)
        add('tip1 x bolt', max(0, CLR - Point(*t1).buffer(TIP).distance(bolt)))
        add('bolt x cap', max(0, CLR - bolt.distance(cap)) + bolt.intersection(cap).area ** 0.5)
        if k == 8: sb_end = sb
    return viol, worst, dict(pin=[round(float(x), 2) for x in pin], L1=L1, L2=round(L2, 2), r=r, opt=opt, button_travel=round(float(sb_end), 2))
