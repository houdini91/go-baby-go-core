# lane 22: does lane 21's ROCKER (printed, pivot about z, rolling tips, arm ratio r = bolt / button travel 0.9 or 1.0) FIT between
# the flat-face button (moves along U = world -x = (-0.7958 d', +0.6083 t')) and the E8 bolt (retracts along -d' by 8.9 to the stop)?
# 2D layout search at the cap's own level (z 244; the cap spans z 232-256, so anything at this level must clear its swept volume).
# Kinematics (S frame, right-handed d', t', z): a tip at r from the pin moves w x r = w (-r_t, r_d).
#   bolt retract needs w r2_t > 0; cap drive needs w (0.796 r1_t + 0.608 r1_d) > 0. Rolling tips (arms _|_ their travels at mid):
#   A: w > 0, r2 = +t' (tip2 behind the pin), r1 = (0.608, 0.796) (tip1 outboard-rear);  37.4 deg apart, pin in front of both tips
#   B: w < 0, r2 = -t' (tip2 in front),      r1 = (-0.608, -0.796) (tip1 inboard-front); 37.4 deg apart, pin behind both tips
#   (the 142.6-deg pair puts the pin between the tips and drives the bolt OUTWARD: wrong sense, not searched).
# Parts, per pose (9 poses latched -> stop):
#   cap = button section at z 244 (cad/stl, 8cb5), moved along U by s_b = (tip1 - tip1_latched) . U;
#   rocker = hub disk R 3.5 + arm capsules 7 wide + tip disks R 1.5 (tip1 rolls on the cap's push face, tip2 on the bar's +d' face);
#   bolt = tongue (t' -2.0..8.65, d' 12.9..27.85 latched) + a forward bar 4.5 wide (d') whose +d' face carries tip2, t' from tip2 to -2;
#   room = the carrier section's outline at z 244 offset -1.2 (walls), the plug throat therefore d' 3.7..18.3.
# Contact point search: every point of the cap's push face (cap boundary + 1.5, outward normal . U > 0.5) x L1 6..16 x r x A/B.
# (l22 fix after the negative control: arm ends = full rounds R 3.5 = the tips; the bar starts at tip2, not 2.5 in front of it.)
# Score = sum of violations (mm): rocker / bar outside the room, rocker or bar overlapping the cap (beyond the tip1 contact),
# rocker overlapping the bolt (beyond the tip2 contact), bolt bar overlapping the cap. Clearances 0.3.
# usage: <py> l22/rocker_fit.py [E]   (E = bolt engagement, default 8.0 -> stroke to the stop E + 0.9)
import sys, os, math, numpy as np
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
E = float(sys.argv[1]) if len(sys.argv) > 1 else 8.0
S2 = E + 0.9; ZL = 244.0; CLR = 0.3; HUB = 3.5; AW = 3.5; TIP = AW; BARW = 4.5   # arm ends are full rounds: tip R = arm half-width
U = np.array([0.6083, -0.7958])            # in plot coords (t', d')
def sec(name, mirror=False):
    m = sframe.loadS(name, mirror)
    s = m.section([0, 0, 1], [0, 0, ZL]); polys = []
    for e in s.discrete:
        if len(e) > 3: polys.append(Polygon(e[:, [1, 0]]))
    return max(polys, key=lambda p: p.area)
carrier = sec('GBG-SP-AR-L-L-LO-r5c carrier.stl'); room = carrier.buffer(-1.2)
if os.environ.get('CONTROL') == '1': room = box(-80, -60, 40, 80)   # negative control: unlimited room (must find fits at a short stroke)
cap0 = sec('GBG-SP-BT-r5c button.stl')
# push face sample: points on cap0.buffer(TIP) boundary whose outward normal . U > 0.5
bnd = cap0.buffer(TIP, quad_segs=16).exterior; pts = []
for i in range(0, 400):
    p = np.array(bnd.interpolate(i / 400, normalized=True).coords[0]); q = np.array(bnd.interpolate((i + 1) / 400, normalized=True).coords[0])
    tdir = q - p; n = np.array([tdir[1], -tdir[0]]); n /= (np.linalg.norm(n) + 1e-12)
    if cap0.buffer(TIP).contains(Point(p + 0.5 * n)): n = -n
    if n @ U > 0.5: pts.append(p)
def capsule(a, b, w): return LineString([tuple(a), tuple(b)]).buffer(w)
def run(c1, L1, r, opt):
    L2 = r * L1
    if L2 < 4.6: return None
    h = math.asin(min(0.999, (S2 / 2) / L2))
    sgn = 1 if opt == 'A' else -1
    a2L = (90 - math.degrees(h)) if opt == 'A' else (270 + math.degrees(h))
    a1L = a2L - 37.4
    # polar angle in (d', t'); convert to plot coords (t', d')
    def vec(a, L): return np.array([math.sin(math.radians(a)), math.cos(math.radians(a))]) * L
    pin = c1 - vec(a1L, L1); tip2L = pin + vec(a2L, L2)
    faceL = tip2L[1] - TIP
    viol = 0.0; worst = {}
    def add(k, v):
        nonlocal viol
        if v > 1e-6: viol += v; worst[k] = max(worst.get(k, 0), v)
    for k in range(9):
        f = k / 8; th = sgn * 2 * math.degrees(h) * f
        t1 = pin + vec(a1L + th, L1); t2 = pin + vec(a2L + th, L2)
        sb = (t1 - c1) @ U; s2 = tip2L[1] - t2[1]
        cap = affinity.translate(cap0, *(U * sb))
        face = faceL - s2
        tongue = box(-2.0, 12.9 - s2, 8.65, min(27.85 - s2, 19.5))
        t_lo, t_hi = sorted([t2[0], -2.0])
        bar = box(t_lo, face - BARW, t_hi, face)   # the bar starts AT the tip (it runs from the tip to the tongue)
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
    return viol, worst, dict(pin=np.round(pin, 2), L1=L1, L2=round(L2, 2), r=r, opt=opt, button_travel=round(sb_end, 2), half_sweep_deg=round(math.degrees(h), 1))
print(f"E {E}: bolt stroke to the stop {S2}; room at z {ZL}: carrier outline - 1.2; push-face samples {len(pts)}")
best = {}
for opt in ('A', 'B'):
    for r in (0.9, 1.0):
        res = []
        for c1 in pts:
            for L1 in np.arange(6.0, 16.5, 1.0):
                o = run(c1, L1, r, opt)
                if o: res.append(o)
        res.sort(key=lambda x: x[0]); v, w, d = res[0]
        nfit = sum(1 for x in res if x[0] < 1e-6)
        print(f"option {opt} r {r}: {len(res)} layouts, collision-free {nfit}; best total violation {v:.2f} mm: {d} worst {{{', '.join(f'{k}: {x:.2f}' for k, x in w.items())}}}", flush=True)
