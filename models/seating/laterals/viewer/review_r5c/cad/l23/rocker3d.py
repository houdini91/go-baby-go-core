# lane 23, option (a): a STACKED rocker (pivot about z) between the button and the E8 bolt, with what lane 22's 2D search lacked:
#  - the button may carry a plunger along U into the flat face's insertion shadow (l23/shadow.py): its end face (normal U) is where
#    tip 1 rolls; the plunger must stay inside the shadow (assembly along U through the face) and inside the room;
#  - z-stacking: layer 1 = plunger + arm 1 + hub, layer 2 = arm 2 + hub, the bolt window is cut in layer 2 only; layer 3 = the
#    spring (P1: in the bolt) -> parts in different layers may overlap in plan;
#  - assembly: the rocker goes in through the bolt slot (t' 10.95 x z 27.3) -> hull width <= 10.6 and hull diameter <= 14.3 (turns in
#    the 14.6 plug), pivot in the plug (t' >= -13) so its trunnion grooves run from the slot.
# Tip 2 rolls on the floor of a window in the bolt's front face (normal +d'), the floor >= 1.5 above the bolt bottom (12.9 latched).
# Kinematics exact for round tips (rho = arm half-width 3.5: full-round arm ends, lane 22 fix) on flat faces. Stroke: bolt 8.9 to the stop (release at 8.3).
# Forces calibrated to lane 21's rocker model (l21/link_press.py: press 11.7 / 12.8 N at r 1.0, Fs 9.79 -> factor 1 + 0.975 mu):
#   P1 (spring on the bolt, L0 15.25 -> 0.885 N latched, margin 1.0): press = Fs(x) ratio (1 + 0.975 mu); return = Fs ratio / (1 + 0.975 mu)
#   P2 (spring on the button along U, rocker desmodromic): L0 = 6.35 + B + 0.1; press = Fspring(s_rel) + 0.3 N; return = preload - 0.3 N
# Jam: 50 N on the button at the latch, bolt fixed: arm 1 bending (w 7, layer h 9) and two Ø6 trunnions (stub 2) <= 9 MPa (2 x the 18 MPa cross-layer allowable).
# usage: <py> l23/rocker3d.py [P1|P2]   CONTROL=1: unlimited room, no shadow / assembly / window limits (must find fits)
import sys, os, math, numpy as np
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity
sys.path.insert(0, 'l9'); import sframe
SPR = sys.argv[1] if len(sys.argv) > 1 else 'P1'; CTL = os.environ.get('CONTROL') == '1'
U = np.array([0.6083, -0.7958]); E = np.array([0.7958, 0.6083]); K = 1.18
X_REL, X_STOP, RHO, HUB, AW, CLR = 8.3, 8.9, 3.5, 4.5, 3.5, 0.3   # hub R 4.5 carries two Ø6 trunnions
car = sframe.loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl'); carw = sframe.load('GBG-SP-AR-L-L-LO-r5c carrier.stl')
def sec(z):
    # filled outline: union of every loop, the old turn-mechanism slits (e.g. the release-shaft tunnel z 234.8-239.2) closed, holes filled
    s = car.section([0, 0, 1], [0, 0, z]); P = unary_union([Polygon(e[:, [1, 0]]).buffer(0) for e in s.discrete if len(e) > 3]).buffer(0.8).buffer(-0.8)
    P = max(P.geoms, key=lambda g: g.area) if P.geom_type == 'MultiPolygon' else P
    return Polygon(P.exterior)
ZS = (231.0, 244.0, 252.0, 258.0)   # 234.8-239.2 skipped: the deleted release-shaft tunnel splits the old section
ROOM = box(-80, -60, 40, 80) if CTL else unary_union([sec(z) for z in ZS]).buffer(0)
if not CTL:
    R = None
    for z in ZS: R = sec(z).buffer(-1.2) if R is None else R.intersection(sec(z).buffer(-1.2))
    ROOM = R
# flat face shadow (whole face, z 244), l23/shadow.py method
a, b = np.array([-42.0, 6.9]), np.array([-19.5, 24.1])
SHADOW = box(-80, -60, 40, 80) if CTL else Polygon([a, b, b + 80 * U, a + 80 * U])
BOLT_COL = box(-2.15, 12.9 - 0.15, 8.8, 27.85)            # bolt + clearance, latched
def rot(v, ang): c, s = math.cos(ang), math.sin(ang); return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])
def kin(C, a1, a2, w):
    # rotate by phi (sign w): tip-centre motion; s = displacement of the flat (normal U) touching tip 1 = (dT1 . U);
    # x = bolt retract = -(dT2 . d')
    def at(phi): return rot(a1, w * phi), rot(a2, w * phi)
    ph = np.linspace(0, math.radians(100), 401); c, sn = np.cos(w * ph), np.sin(w * ph)
    r1 = np.c_[c * a1[0] - sn * a1[1], sn * a1[0] + c * a1[1]]; r2 = np.c_[c * a2[0] - sn * a2[1], sn * a2[0] + c * a2[1]]
    xs = -(r2[:, 1] - a2[1]); ss = (r1 - a1) @ U
    if xs.max() < X_STOP: return None
    i = int(np.argmax(xs >= X_STOP)); ph, xs, ss = ph[:i + 1], xs[:i + 1], ss[:i + 1]
    if np.any(np.diff(xs) <= 0) or np.any(np.diff(ss) <= 0): return None
    return ph, xs, ss
def evaluate(C, a1, a2, w, geom=True):
    k = kin(C, a1, a2, w)
    if k is None: return None
    ph, xs, ss = k; B = ss[-1]; rat = np.gradient(xs, ss)
    out = dict(C=tuple(np.round(C, 1)), L1=round(float(np.linalg.norm(a1)), 1), L2=round(float(np.linalg.norm(a2)), 1), sweep_deg=round(math.degrees(ph[-1]), 1), B=round(float(B), 2))
    jrel = int(np.argmax(xs >= X_REL))
    if SPR == 'P1':
        L0 = 6.35 + X_STOP; Fs = K * (16 - L0 + xs)
        out['press02'] = round(float(np.max(Fs[:jrel + 1] * rat[:jrel + 1] * (1 + 0.975 * 0.2))), 2); out['press03'] = round(float(np.max(Fs[:jrel + 1] * rat[:jrel + 1] * (1 + 0.975 * 0.3))), 2)
        out['return03'] = round(float(np.min(Fs * rat / (1 + 0.975 * 0.3))), 2); out['spring_margin'] = 1.0
    else:
        L0 = 6.35 + B + 0.1; Fb = K * (16 - L0 + ss)
        out['press02'] = out['press03'] = round(float(Fb[jrel] + 0.3), 2); out['return03'] = round(float(K * (16 - L0) - 0.3), 2); out['spring_margin'] = 1.1
        if L0 > 16: return None
    # jam at the latch: 50 N along U on the flat at tip 1 -> moment about C, arm 2 force
    M = 50.0 * abs(a1[0] * U[1] - a1[1] * U[0]); F2 = M / max(abs(a2[0]), 1e-6)
    sig1 = 6 * M / (9 * (2 * AW) ** 2); R_pin = np.linalg.norm(50 * U + F2 * np.array([0, 1.0])); sig_t = (R_pin / 2) * 2.0 * 32 / (math.pi * 6 ** 3)   # two Ø6 trunnions, stub 2, bending across layers
    out['jam_MPa'] = round(float(max(sig1, sig_t)), 2)
    ok_force = out['press02'] <= 12 and out['press03'] <= 15 and out['return03'] >= 1.5 and out['jam_MPa'] <= 9
    out['force_ok'] = ok_force
    if not geom: return out
    # geometry over 9 poses
    viol = {}
    def add(kk, v):
        if v > 1e-6: viol[kk] = round(max(viol.get(kk, 0), v), 2)
    T1c0 = C + a1; n_face0 = T1c0 + RHO * U          # contact point on the plunger end face, latched
    win = []; cps = []
    for f in np.linspace(0, 1, 9):
        j = int(round(f * (len(ph) - 1))); p = ph[j]; r1, r2 = rot(a1, w * p), rot(a2, w * p)
        T1, T2 = C + r1, C + r2; s, x = ss[j], xs[j]
        hub = Point(*C).buffer(HUB); arm1 = LineString([C, T1]).buffer(AW); arm2 = LineString([C, T2]).buffer(AW)
        rk1 = unary_union([hub, arm1]); rk2 = unary_union([hub, arm2])
        add('rocker outside room', unary_union([rk1, rk2]).difference(ROOM).area ** 0.5)
        cp = T1 + RHO * U; cps.append(cp - s * U)       # contact point in the plunger frame
        # plunger: the strip behind the contact along -U, 7 wide (e), moved by s; must clear the rocker (except the tip)
        plg = Polygon([cp - 3.5 * E, cp + 3.5 * E, cp + 3.5 * E - 40 * U, cp - 3.5 * E - 40 * U]).intersection(ROOM if not CTL else box(-80, -60, 40, 80))
        # lane 23 fix (control showed 0.3 on every row): the full-round arm end is tangent to the face AT the rolling contact, so
        # exclude a 2 mm neighbourhood of the contact point cp (the round end clears the face by 0.63 there); overlap anywhere still counts
        add('plunger x rocker', max(0, CLR - rk1.difference(Point(*cp).buffer(2.0)).distance(plg)) + rk1.difference(Point(*cp).buffer(2.0)).intersection(plg).area ** 0.5)
        add('plunger outside room', 0 if CTL else Polygon([cp - 3.5 * E, cp + 3.5 * E, cp + 3.5 * E - 6 * U, cp - 3.5 * E - 6 * U]).difference(ROOM).area ** 0.5)
        # layer 1: rocker vs the full bolt column (moved down x)
        add('layer-1 rocker x bolt', rk1.intersection(affinity.translate(BOLT_COL, 0, -x)).area ** 0.5)
        win.append(affinity.translate(unary_union([rk2, Point(*T2).buffer(RHO)]), 0, x))   # layer 2 swept, bolt frame
        if T2[0] < -2.15 + 0.5 and not CTL: add('tip 2 not on the bolt', -2.15 + 0.5 - T2[0])
        if T2[1] - RHO + x < 14.4 and not CTL: add('window floor < 1.5', 14.4 - (T2[1] - RHO + x))
    cps = np.array(cps)
    if not CTL:
        if not SHADOW.buffer(-0.3).contains(LineString([cps[:, 0].min() * 0 + cps[0] - 3.5 * E, cps[0] + 3.5 * E])): add('plunger face outside the shadow', 1.0)
        ext = np.ptp((cps - cps[0]) @ E) + 2 * 1.5
        if ext > 11.0: add('plunger face > 11 wide', ext - 11.0)
        W = unary_union(win).intersection(BOLT_COL); wtop = W.bounds[3] if not W.is_empty else 0
        out['window_top'] = round(wtop, 2); add('window cuts the bolt root (> 19.35)', max(0, wtop - 19.35))
        hull = unary_union([Point(*C).buffer(HUB), LineString([C, C + a1]).buffer(AW), LineString([C, C + a2]).buffer(AW)]).convex_hull
        mr = hull.minimum_rotated_rectangle; xx, yy = mr.exterior.coords.xy
        e1 = math.hypot(xx[1] - xx[0], yy[1] - yy[0]); e2 = math.hypot(xx[2] - xx[1], yy[2] - yy[1])
        add('rocker too wide for the slot', max(0, min(e1, e2) - 10.6)); add('rocker cannot turn in the plug', max(0, max(e1, e2) - 14.3))
        if C[0] < -13: add('pivot not in the plug', -13 - C[0])
    out['viol'] = viol; out['score'] = round(sum(viol.values()), 2)
    return out
res = []; n = 0
for w in (1, -1):
    for Ct in np.arange(-20, -1.9, float(os.environ.get("STEP", 1.0))):
        for Cd in np.arange(3.0, 19.1, float(os.environ.get("STEP", 1.0))):
            C = np.array([Ct, Cd])
            if not CTL and not ROOM.contains(Point(*C).buffer(HUB - 0.5)): continue
            for L1 in np.arange(5.0, 15.1, 1.5):
                for L2 in np.arange(5.0, 15.1, 1.5):
                    for al1 in np.radians([-40, -20, 0, 20, 40]):
                        for al2 in np.radians([-40, -20, 0, 20, 40]):
                            # rolling directions at the start: tip-1 velocity along +U, tip-2 velocity along -d'
                            a1 = rot((np.array([-U[1], U[0]]) * -1 if w > 0 else np.array([-U[1], U[0]])) * L1, al1)
                            a1 = rot(np.array([U[1], -U[0]]) * L1 * (1 if w > 0 else -1), al1)
                            a2 = rot(np.array([-1.0, 0]) * L2 * (1 if w > 0 else -1), al2)
                            n += 1
                            o = evaluate(C, a1, a2, w, geom=False)
                            if o is None or not o['force_ok']: continue
                            o = evaluate(C, a1, a2, w, geom=True); o['w'] = w; res.append(o)
res.sort(key=lambda o: o['score'])
nfit = sum(1 for o in res if o['score'] == 0)
print(f"spring {SPR}{' CONTROL (unlimited room)' if CTL else ''}: layouts {n}, pass force targets {len(res)}, collision-free + assembly-ok {nfit}")
for o in res[:8]: print(o)
