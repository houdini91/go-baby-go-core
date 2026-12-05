#!/usr/bin/env python3
"""carmount ROUND 6pvc: gate-3 paper check, seat-out PVC at real 12 V speeds (D-cm-025). Numbers only, no renders.
Reuses round 4c (r4c_checks.py, its definitions are exec'd read-only up to LAYS; nothing in round4c is written).
Same rules: 13 ESTIMATE cars, HOT 60 C, PVC E 2400 / allow 27 MPa, PETG allow 13.33 bend, margin >= 2.0.
Speed scaling: hard-stop decel a = v^2 / (2 d). Baseline 1.4 kN (5.5 g on 255 N) = 8 km/h with d = 4.6 cm.
k = (v / 8)^2 scales the forward load (1400 k), the tipping uplift (2124 k per pair of rear bolts) and the front-edge
down (2124 k + 255). LC1 850 N bump and the 255 N weight do not scale.  usage: python3 r6pvc_checks.py"""
import json, math
import numpy as np
R1 = 'docs/design/onshape-notes/addons/carmount/r1'
HERE = R1 + '/round6pvc/'
src = open(R1 + '/round4c/proofs/r4c_checks.py').read(); G = {}
exec(src[:src.index('LAYS = {')], G)                      # r4c sections, margin(), mmax(), pad_share(), check() helpers
CAR, It, mmax, pad_share, r4c_margin = G['CAR'], G['It'], G['mmax'], G['pad_share'], G['margin']
LOG, OUT = [], {}
def log(s=''): print(s); LOG.append(s)

# ---------------- speeds ----------------
g = 9.81; D_STOP = 0.046
def k_of(v): return (v / 8.0) ** 2
SPEEDS = [('12 V high gear 8 km/h', 8.0), ('typical 12 V 6 km/h', 6.0), ('typical 12 V 5 km/h', 5.0), ('low gear 4 km/h', 4.0)]
log('SPEEDS (hard stop, stop distance d = 4.6 cm ESTIMATE):')
for nm, v in SPEEDS:
    a = (v / 3.6) ** 2 / (2 * D_STOP) / g
    log(f'  {nm:24s} {a:4.2f} g  forward {1400*k_of(v):5.0f} N  rear uplift {2124*k_of(v):5.0f} N   (d 2.5 cm: {(v/3.6)**2/(2*.025)/g:4.1f} g; d 8 cm: {(v/3.6)**2/(2*.08)/g:4.1f} g)')
OUT['speeds'] = {nm: dict(v=v, k=round(k_of(v), 3), g=round((v / 3.6) ** 2 / (2 * D_STOP) / g, 2)) for nm, v in SPEEDS}

# ---------------- sections ----------------
RHO_PVC = 1.40e-3
def pvc(do, t): di = do - 2 * t; I = It(do, di); return dict(name=f'PVC {do}x{t}', W=I / (do / 2), I=I, A=math.pi / 4 * (do ** 2 - di ** 2),
                                                          kg_m=RHO_PVC * math.pi / 4 * (do ** 2 - di ** 2), allow=27., do=do, t=t)
SEC = [pvc(40, 3.0), pvc(40, 2.4), pvc(32, 2.4), pvc(32, 1.8), pvc(20, 2.0)]
def marg(sec, Mv, Mh): M = math.hypot(Mv, Mh); return sec['allow'] * sec['W'] / M if M > 1e-9 else 99.

# ---------------- chair loads per beam per side (ladder beams y -80 / +100, r4c linear share) ----------------
YS = [-80., 100.]
def beam_loads(k):
    yb = sum(YS) / 2; s2 = sum((y - yb) ** 2 for y in YS); ycg = (-33.4 + 54.5) / 2
    lin = lambda P, M: [(P / 2 + (M - P * yb) * (y - yb) / s2) / 2 for y in YS]   # per side
    U = 2124. * k; D = U + 255.
    return {'LC1': (lin(850., 850. * ycg), 0.), 'LC3': (lin(255., -90 * D - 54.5 * U), 1400. * k / 4)}

# ---------------- 1D FE beam with pinned ends (optional) and feet (compression-only or both ways) ----------------
from functools import lru_cache
def fe(s, loads, feet=(), feet_both=False, ends=True):
    return _fe(round(s, 2), tuple((round(x, 3), round(f, 4)) for x, f in loads), tuple(feet), feet_both, ends)
@lru_cache(maxsize=None)
def _fe(s, loads, feet=(), feet_both=False, ends=True):
    """beam x in [-s, s] (or [-sf, sf] when no ends), point loads [(x, F)] F>0 down; returns (max|M|, foot reactions{x:R}, end R)."""
    xs = sorted(set([round(v, 3) for v in np.linspace(-s, s, 41)] + [round(x, 3) for x, _ in loads] + [round(f, 3) for f in feet]))
    N = len(xs); ndof = 2 * N; K = np.zeros((ndof, ndof)); F = np.zeros(ndof)
    for i in range(N - 1):
        L = xs[i + 1] - xs[i]; e = np.array([[12, 6*L, -12, 6*L], [6*L, 4*L*L, -6*L, 2*L*L], [-12, -6*L, 12, -6*L], [6*L, 2*L*L, -6*L, 4*L*L]]) / L**3
        d = [2*i, 2*i+1, 2*i+2, 2*i+3]; K[np.ix_(d, d)] += e
    idx = {x: i for i, x in enumerate(xs)}
    for x, f in loads: F[2 * idx[round(x, 3)]] += f
    sup = ([0, N - 1] if ends else [])
    act = set(round(f, 3) for f in feet)
    for _ in range(20):
        fix = [2 * i for i in sup] + [2 * idx[f] for f in act]
        free = [j for j in range(ndof) if j not in fix]
        u = np.zeros(ndof); u[free] = np.linalg.solve(K[np.ix_(free, free)], F[free]) if (ends or feet_both) else np.linalg.lstsq(K[np.ix_(free, free)], F[free], rcond=None)[0]
        R = K @ u - F                                     # support force on the beam, + = down (same sign as loads)
        if feet_both: break
        new = set(f for f in act if R[2 * idx[f]] <= 1e-6)                    # keep feet that push UP (compression)
        for f in [round(f, 3) for f in feet]:
            if f not in act and u[2 * idx[f]] > 1e-12: new.add(f)              # beam moves down through a released foot
        if new == act: break
        act = new
    # moments from element end forces
    Mmax = 0.
    for i in range(N - 1):
        L = xs[i + 1] - xs[i]; e = np.array([[12, 6*L, -12, 6*L], [6*L, 4*L*L, -6*L, 2*L*L], [-12, -6*L, 12, -6*L], [6*L, 2*L*L, -6*L, 4*L*L]]) / L**3
        fe_ = e @ u[[2*i, 2*i+1, 2*i+2, 2*i+3]]; Mmax = max(Mmax, abs(fe_[1]), abs(fe_[3]))
    reac = {f: float(-R[2 * idx[f]]) for f in act}         # force ON the foot, + = pushed down, - = pulled up
    return Mmax, reac, {xs[0]: float(R[0]), xs[-1]: float(R[-1])}

# FE sign check + controls
M1, _, _ = fe(150, [(0, 100.)])
log(f'\nCONTROLS\n  C1 FE simply supported PL/4 (7500): {M1:.0f}')
M2, r2, _ = fe(250, [(-45, 1000.), (45, 1000.)], feet=(-100, 100))
M2b = mmax(500, [(-45, 1000.), (45, 1000.)])
log(f'  C2 feet at +-100 cut the moment vs free span {M2b:.0f}: {M2:.0f}; foot reactions {[round(v) for v in r2.values()]} (R>0 = foot pushed down)')
M3, r3, _ = fe(250, [(-45, -1000.), (45, -1000.)], feet=(-100, 100))
log(f'  C3 NEG compression-only feet take NO uplift: M {M3:.0f} == free span {M2b:.0f}: {abs(M3 - M2b) < 50}; feet active {list(r3)}')
OUT['controls'] = dict(C1=round(M1), C2=(round(M2), round(M2b)), C3=abs(M3 - M2b) < 50)

# ---------------- reproduce r4c: PVC 40x3, layout 2 (pads +-150 + bridge), 5.5 g, widest car, wall ----------------
P40 = SEC[0]
G['SECS']['PVC 40x3'] = G['sec_round']([(2400., P40['I'], P40['I'], 20., 20., 27.)], P40['kg_m'])
lay2 = dict(ys=[-80., 100.], xl=45, xpad=150, bridge=150)
rr, _ = G['check'](lay2, G['SECS']['PVC 40x3'], CAR[-1][0], CAR[-1][1], 'wall')
log(f'  C4 REPRODUCE r4c layout 2, PVC 40x3, widest wall, 5.5 g: LC3 {rr["LC3"]:.2f} (D-cm-025: 0.59)')
OUT['controls']['C4_r4c_pvc40_layout2'] = round(rr['LC3'], 3)

def free_span(sec, k, s):
    """r4c layout 2 in my FE terms (front down -> pads +-150 to the ends; rear uplift via bridge at +-150; fwd at 45/150)."""
    (Pf, Pr), Fh = beam_loads(k)['LC3']; worst = 99.
    for i, Pv in enumerate((Pf, Pr)):
        xv = 150 if s > 150 else 45
        Mv = mmax(2 * s, [(-xv, Pv), (xv, Pv)]); Mh = mmax(2 * s, [(-150, Fh), (150, Fh)])      # layout 2: bridges carry fwd to +-150 on both beams
        worst = min(worst, marg(sec, Mv, Mh))
    (Pf1, Pr1), _ = beam_loads(k)['LC1']
    worst = min(worst, marg(sec, mmax(2 * s, [(-150, Pf1), (150, Pf1)]), 0))
    return worst
m_my = free_span(P40, 1.0, CAR[-1][0] / 2 - 10)
log(f'  C5 my free-span model, same case: {m_my:.2f} (must match C4 within ~5 %)')
OUT['controls']['C5_my_free_span'] = round(m_my, 3)

# ---------------- feet layouts ----------------
H_FOOT = 100.     # floor to pipe centre under the chair, ESTIMATE (seat line 107-135 mm above the floor in the 13 cars)
def feet_case(sec, k, s, f, screwed=False, ends=True, bridge=True, xfront=138.):   # 5d front block grips x 124-152
    """front beam: down at +-xfront onto feet at +-f; rear beam: LC1 down onto feet, LC3 uplift via the 5d bridge (ends at
    +-150) or at +-45 into the ends (plain feet) / screwed feet. Forward: ends (+ screwed feet). Returns margin, foot loads."""
    out = 99.; footR = []
    for lc, ((Pf, Pr), Fh) in beam_loads(k).items():
        for i, Pv in enumerate((Pf, Pr)):
            xv = 150. if (i == 1 and Pv < 0 and bridge and not screwed) else (xfront if i == 0 else 45.)
            Mv, R, _ = fe(s, [(-xv, Pv), (xv, Pv)], feet=(-f, f), feet_both=screwed, ends=ends)
            xh = 150. if (i == 1 and bridge) else (xfront if i == 0 else 45.)
            Mh, Rh, _ = (fe(s, [(-xh, Fh), (xh, Fh)], feet=(-f, f), feet_both=True, ends=ends) if (Fh and screwed) else
                         ((mmax(2 * s, [(-xh, Fh), (xh, Fh)]), {}, None) if Fh else (0., {}, None)))
            out = min(out, marg(sec, Mv, Mh))
            footR.append((lc, i, max([v for v in R.values()] + [0]), max([-v for v in R.values()] + [0]), max([abs(v) for v in Rh.values()] + [0])))
    return out, footR

PULL, SHEAR = 220., 125.          # self-tapping screw into one 2.5 mm skin, hot (round 3/4b)
def bridge_margin(k, mat):
    (Pf, Pr), _ = beam_loads(k)['LC3']; M = -Pr * 105.
    if mat == 'PETG 40x30 printed': return 13.33 * 40 * 30 ** 2 / 6 / M
    return mat['allow'] * mat['W'] / M

def end_loads(k, s, f):
    (Pf, Pr), Fh = beam_loads(k)['LC3']; _, _, Ef = fe(s, [(-138, Pf), (138, Pf)], feet=(-f, f)); _, _, Er = fe(s, [(-150, Pr), (150, Pr)], feet=(-f, f))
    return max(abs(v) for v in Er.values()), max(abs(v) for v in Ef.values()), Fh
rows = []
log('\nLAYOUTS per speed, worst of 13 cars (wall span s = Wc/2-10). "f" = smallest/largest foot x that passes 2x in ALL cars.')
FS = list(range(60, 151, 10))
for nm, v in SPEEDS:
    k = k_of(v); log(f'\n== {nm} (k {k:.3f})')
    for sec in SEC:
        fsw = min(free_span(sec, k, Wc / 2 - 10) for Wc, Wo, _ in CAR)
        res = {}
        for lab, kw in (('feet+bridge', dict(bridge=True)), ('feet, no bridge', dict(bridge=False)),
                        ('screwed feet + ends', dict(screwed=True)), ('screwed feet only (no wall brackets)', dict(screwed=True, ends=False))):
            best = None
            for f in FS:
                m = min(feet_case(sec, k, Wc / 2 - 10, f, **kw)[0] for Wc, Wo, _ in CAR)
                if best is None or m > best[1]: best = (f, m)
            passing = [f for f in FS if min(feet_case(sec, k, Wc / 2 - 10, f, **kw)[0] for Wc, Wo, _ in CAR) >= 2]
            res[lab] = dict(best_f=best[0], best_m=round(best[1], 2), pass_f=(passing[0], passing[-1]) if passing else None)
        kg = 2 * (CAR[-1][0] - 20) / 1000 * sec['kg_m']
        log(f"  {sec['name']:10s} free-span(r4c L2) {fsw:5.2f} | " + ' | '.join(f"{l}: {d['best_m']:.2f}@{d['best_f']}{' PASS f'+str(d['pass_f']) if d['pass_f'] else ''}" for l, d in res.items()) + f" | 2 pipes {kg:.2f} kg")
        rows.append(dict(speed=nm, sec=sec['name'], free_span=round(fsw, 2), **res, kg_2pipes=round(kg, 2)))
    up, dn, fw = end_loads(k, CAR[-1][0] / 2 - 10, 100)
    log(f'  feet+bridge END fixings (widest, feet +-100): rear end uplift {up:.0f} N, front end {dn:.0f} N, forward {fw:.0f} N/end'
        f' -> 2 x M5+nut bar {2250/up if up else 99:.2f}x, self-tappers for 2x {math.ceil(2*max(up, 1)/PULL)}, d40 boss fwd {1000/fw:.2f}x')
    for mat in ('PETG 40x30 printed', P40, SEC[2]):
        log(f"  rear bridge 300 mm as {mat if isinstance(mat, str) else mat['name']}: {bridge_margin(k, mat):.2f}")
OUT['rows'] = rows

# ---------------- screwed feet: pull-out per foot ----------------
log('\nSCREWED FEET (2 self-tappers each, 220 N pull-out / 125 N shear each, hot, one 2.5 mm skin), feet at x +-100, widest car, no wall brackets:')
for nm, v in SPEEDS:
    k = k_of(v); m, fr = feet_case(SEC[0], k, CAR[-1][0] / 2 - 10, 100., screwed=True, ends=False)
    up = max(r[3] for r in fr); dn = max(r[2] for r in fr); sh = max(r[4] for r in fr)
    pry = sh * H_FOOT / 50.          # foot 100 mm tall, 2 screws 50 apart front-back: tension in the back screw
    need_t = 2 * (up / 2 + pry); log(f'  {nm:24s} uplift/foot {up:4.0f} N, down {dn:4.0f}, forward shear {sh:4.0f} (+prying {pry:4.0f} N on a 100 mm post)'
        f' -> 2 screws: pull {2*PULL/(up + 2*pry) if up + pry else 99:.2f}x, shear {2*SHEAR/sh if sh else 99:.2f}x;'
        f' screws/foot for 2x: {math.ceil(2*(up + 2*pry)/PULL)} (pull), {math.ceil(2*sh/SHEAR)} (shear)')
    OUT.setdefault('screwed_feet', {})[nm] = dict(uplift=round(up), down=round(dn), shear=round(sh), pry=round(pry),
        pull_margin_2=round(2 * PULL / (up + 2 * pry), 2), shear_margin_2=round(2 * SHEAR / sh, 2))
log('  long foot: one printed sled per side under BOTH pipes, 150 mm screw spacing front-back, 100 mm tall:')
for nm, v in SPEEDS:
    k = k_of(v); m, fr = feet_case(SEC[0], k, CAR[-1][0] / 2 - 10, 100., screwed=True, ends=False)
    up = max(r[3] for r in fr); sh = max(r[4] for r in fr)
    per = lambda n: up / n + sh * H_FOOT / 150 / (n / 2)          # n screws, half in the back row
    n2 = next(n for n in range(2, 40, 2) if PULL / per(n) >= 2)
    log(f'    {nm:24s} uplift {up:4.0f} N + fwd {sh:3.0f} N: 4 screws {PULL/per(4):.2f}x, 6 screws {PULL/per(6):.2f}x; screws/sled for 2x: {n2}')
    OUT.setdefault('sled', {})[nm] = dict(m4=round(PULL / per(4), 2), m6=round(PULL / per(6), 2), n_2x=n2)
log('  NEG: same at 8 km/h with feet at x +-150 and ONE screw: ' + str(round(PULL / (max(r[3] for r in feet_case(SEC[0], 1, 282, 150, screwed=True, ends=False)[1])), 2)))

# ---------------- P1: PVC continuously supported on the floor / cut-down seat shell, cradle feet <= 100 mm ----------------
log('\nP1 PVC resting on floor / seat shell (continuous or feet every <= 100 mm): bending gone, check the pipe wall.')
for nm, v in SPEEDS:
    k = k_of(v); (Pf, _), Fh = beam_loads(k)['LC3']; P = Pf     # front pipe, per saddle (one per side)
    for sec in SEC[:4]:
        Rm = (sec['do'] - sec['t']) / 2; L = 30.
        ring_flat = 6 * (0.318 * P * Rm) / (L * sec['t'] ** 2)       # pipe on a FLAT floor, saddle 30 long: ring bending (point-ish)
        ring_cradle = 6 * (0.05 * P * Rm) / (L * sec['t'] ** 2)     # 120 deg cradles top and bottom (ESTIMATE coefficient)
        bear = P / (sec['do'] * L)
        Mspan = mmax(100, [(0, P)])                                  # worst: whole saddle load mid-way between feet 100 apart
        log(f'  {nm:24s} {sec["name"]:10s} P {P:4.0f} N: bearing {bear:4.2f} MPa ({27/bear:4.1f}x) | ring on flat floor {27/ring_flat:4.2f}x'
            f' | ring in 120 deg cradles {27/ring_cradle:4.2f}x | 100 mm feet span {marg(sec, Mspan, 0):4.2f}x')
log('  creep: sustained load = chair + child weight only (255 N over 2 pipes): pipe stress < 1 MPa, PVC 60 C long-term ~5-8 MPa -> no creep issue (ESTIMATE)')
log('  NB P1 holds DOWN loads only; uplift (rear) and forward still need a tie: screwed feet (above) or P2.')

# ---------------- P2: cut-down original seat base as the platform ----------------
log('\nP2 cut-down original seat shell as platform; chair through it with the 4b spools; PVC spacers between chair and shell.')
for nm, v in SPEEDS:
    k = k_of(v)
    spool_f = 2.86 / k; spool_up = min(2.82, 3.28, 2.20) / k            # round 4b, linear in the scaled loads
    for h in (0., 40., 80.):
        Mseat = 1400 * k * (213 + 60 + h) - 255 * 200; up = max(Mseat / 300, 0)
        sp = 350 * k * h; spm = SEC[0]['allow'] * SEC[0]['W'] / sp if sp else 99   # PVC 40x3 spacer, cantilever h, fwd 350k per bolt
        log(f'  {nm:24s} spacer {h:3.0f} mm: spools fwd {spool_f:4.2f}x, uplift {spool_up:4.2f}x | spacer 40x3 bending {min(spm, 99):5.2f}x |'
            f' seat-to-car rear pull {up:4.0f} N -> self-tappers for 2x: {math.ceil(2*up/PULL)}; 2 x M5+nut bar {2*5*2*(60+30)*2.5/2/up if up else 99:.2f}x')
    OUT.setdefault('P2', {})[nm] = dict(spool_fwd=round(spool_f, 2), spool_up=round(spool_up, 2),
        seat_pull_0=round(max((1400 * k * 273 - 255 * 200) / 300, 0)), screws_0=math.ceil(2 * max((1400 * k * 273 - 255 * 200) / 300, 0) / PULL))
log(f'  NEG P2: 8 km/h, bare M6 shank bearing in the 2.5 mm shell (no spool): {10/(350/(6*2.5)):.2f}x -> must be red (4b: 0.43)')

json.dump(OUT, open(HERE + 'r6pvc_checks.json', 'w'), indent=1, default=str)
open(HERE + 'r6pvc_checks.log', 'w').write('\n'.join(LOG) + '\n')
