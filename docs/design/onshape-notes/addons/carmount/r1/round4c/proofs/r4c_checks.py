#!/usr/bin/env python3
"""carmount ROUND 4c: gate-3 paper check, seat-out SIDE-TO-SIDE beams (D-cm-011/015), layouts that might pass 2x.
Same loads, allowables, cars and margin rule as round 4b (r4b_checks.py): margin = allowable/stress >= 2.0, HOT (60 C).
Chair bolts A1-A4 at x +-45, y -33.4/+54.5; chair front edge y -90; chair underside flat z0 plane, x +-152..165 wide
front-to-rear (chair_facts s.1/s.6). Beams simply supported at +-s:  wall bracket s = Wc/2 - 10, ledge s = Wo/2 (ESTIMATE).
Load cases: LC1 850 N down; LC2 1.4 kN forward + 255 N down (no tipping couple); LC3 hard stop = LC2 forward with the
tipping couple M_tip = 306.9 kN.mm about the front edge (rear bolts 2 x 1,062 N up in round 4b's 2-beam layout).
Bending: round sections hypot(Mv, Mh) (as 4b); rectangular steel: linear sum sigma = Mv/Wx + Mh/Wy (corner fibre).
All numbers ESTIMATE (paper beams, rigid chair, no CAD).  usage: python3 r4c_checks.py"""
import json, math
IN = 25.4
R1 = 'docs/design/onshape-notes/addons/carmount/r1'
CARS = json.load(open(R1 + '/research/cars/estimates/estimates.json'))
CAR = sorted((e['width']['v'] * IN, e['seat_removed']['opening_W']['v'] * IN, k) for k, e in CARS.items())
W1G, M_TIP, YE, YFB, YRB = 255.0, 2124.0 * 144.5, -90.0, -33.4, 54.5
LOG, OUT = [], {}
def log(s=''): print(s); LOG.append(s)
def It(do, di): return math.pi / 64 * (do ** 4 - di ** 4)
def Ir(b, h, t): return (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12

# section: dict(layers=[(E_hot, I_v, I_h, c_v, c_h, allow_hot)], round=bool, kg_m)
def sec_round(layers, kg): return dict(layers=layers, round=True, kg_m=kg)
PVC = (2400., It(20, 16), It(20, 16), 10., 10., 27.)
CF2 = (105000., 2 * (It(8, 0) + 50.27 * 16), 2 * It(8, 0) + 0, 8., 4., 360.)   # 2 rods stacked vertically, bonded
def steel(b, h, t): return sec_round([(205e3, Ir(b, h, t), Ir(h, b, t), h / 2, b / 2, 235.)], 7.85e-3 * (b * h - (b - 2*t) * (h - 2*t)))
SECS = {'PVC 20x2': sec_round([PVC], 0.16), 'PVC 20x2 + 2 carbon 8 bonded': sec_round([PVC, CF2], 0.32),
        'steel 20x20x2 sq': steel(20, 20, 2), 'steel 40x20x2 rect (40 upright)': steel(20, 40, 2),
        'steel 40x20x1.5 rect (40 upright)': steel(20, 40, 1.5), 'steel 30x30x3 sq': steel(30, 30, 3)}
for k in SECS:
    if k.startswith('steel'): SECS[k]['round'] = False

def margin(sec, Mv, Mh):
    L = sec['layers']; kv = Mv / sum(l[0] * l[1] for l in L); kh = Mh / sum(l[0] * l[2] for l in L)
    if sec['round']: return min(l[5] / math.hypot(l[0] * kv * l[3], l[0] * kh * l[4]) if (Mv or Mh) else 9e9 for l in L)
    return min(l[5] / (l[0] * kv * l[3] + l[0] * kh * l[4]) if (Mv or Mh) else 9e9 for l in L)

def mmax(L, loads):
    """simply supported span L, point loads [(x from centre, F)] -> max |M|"""
    pts = [(L / 2 + x, F) for x, F in loads if abs(x) < L / 2]
    if not pts: return 0.0
    Rb = sum(F * a for a, F in pts) / L; Ra = sum(F for _, F in pts) - Rb; best = 0.0
    for xs in [a for a, _ in pts] + [L / 2]:
        best = max(best, abs(Ra * xs - sum(F * (xs - a) for a, F in pts if a < xs)))
    return best

def defl(L, a, x):   # deflection at x of a simply supported beam, unit load at a (EI = 1), positions from left end
    b = L - a
    if x > a: x, a, b = L - x, b, a
    return b * x * (L * L - b * b - x * x) / (6 * L)

def pad_share(s, xl, xp, P):
    """rigid chair on a beam: symmetric pairs at +-xl (link, bolted, both ways) and +-xp (pad, compression only).
    Returns (F_link, F_pad) per side for a total P per side (P>0 = down)."""
    if P <= 0 or xp >= s or abs(xp - xl) < 1e-6: return P, 0.0
    L = 2 * s; A = lambda x: s + x
    c = lambda at, frm: defl(L, A(frm), A(at)) + defl(L, A(-frm), A(at))
    c11, c12, c21, c22 = c(xl, xl), c(xl, xp), c(xp, xl), c(xp, xp)
    # F1 c11 + F2 c12 = F1 c21 + F2 c22 ; F1 + F2 = P
    F2 = P * (c11 - c21) / ((c11 - c21) - (c12 - c22)); F2 = min(max(F2, 0.0), P)
    return P - F2, F2

def beam_forces(lay):
    """per-beam vertical forces (down +) in each LC, per side (one load point each side), and which beams take forward.
    beams at y (list); links rigid at +-45 tie all beams; chair rigid. Returns dict LC -> list of per-beam down force per side."""
    ys = lay['ys']; n = len(ys); out = {}
    def linear(Ptot, Mabout0):   # least-squares share of a load Ptot (down) with moment sum(F y) = Mabout0 over beams
        yb = sum(ys) / n; s2 = sum((y - yb) ** 2 for y in ys)
        return [Ptot / n + (Mabout0 - Ptot * yb) * (y - yb) / s2 for y in ys]
    ycg = (YFB + YRB) / 2
    out['LC1'] = linear(850., 850. * ycg)
    out['LC2'] = linear(W1G, W1G * ycg)
    # LC3: chair loads D down at y -90, U up at y 54.5 (D - U = 255): sum F y = -90 D - 54.5 U
    D, U = 2124. + W1G, 2124.
    out['LC3'] = linear(W1G, -90 * D - 54.5 * U)
    if lay.get('front_edge_on_front_beam'):   # 4b 2-beam model: front beam takes the edge, rear the bolt uplift
        out['LC3'] = [D, -U]
    if lay.get('rear_tie'):                      # uplift taken by rear ties to the floor; front edge down on the beams
        out['LC3'] = linear(D, -90 * D)
    if lay.get('toe'):                           # toe-stop to floor takes the front edge (down) and the forward load
        out['LC3'] = [0.0] * n
    return {k: [v / 2 for v in vs] for k, vs in out.items()}   # per side

def check(lay, sec, Wc, Wo, mode):
    s = Wc / 2 - 10 if mode == 'wall' else Wo / 2
    F = beam_forces(lay); n = len(lay['ys']); res = {}; ends = []
    fwd_beams = 0 if lay.get('toe') else n
    for lc in ('LC1', 'LC2', 'LC3'):
        worst = 9e9
        for i, Pv in enumerate(F[lc]):
            xl = lay['xl']; xp = lay.get('xpad', 0)
            if lay.get('bridge') and Pv < 0 and (lay.get('bridge_on') is None or i in lay['bridge_on']):   # bridge carries uplift out
                xl = lay['bridge']
            if xp: Fl, Fp = pad_share(s, xl, xp, Pv)
            else: Fl, Fp = Pv, 0.0
            loads_v = [(-xl, Fl), (xl, Fl)] + ([(-xp, Fp), (xp, Fp)] if Fp else [])
            Mv = mmax(2 * s, loads_v)
            Fh = (1400. / 2 / fwd_beams) if (lc != 'LC1' and fwd_beams) else 0.0
            xh = lay['bridge'] if (lay.get('bridge') and (lay.get('bridge_on') is None or i in lay['bridge_on'])) else lay['xl']
            Mh = mmax(2 * s, [(-xh, Fh), (xh, Fh)])
            sc = SECS[lay['secs'][i]] if lay.get('secs') else sec
            m = margin(sc, Mv, Mh); worst = min(worst, m); ends.append((lc, i, Pv, Fh, m))
        res[lc] = worst
    return res, ends

LAYS = {
 'L0 4b baseline: 2 beams at the bolt rows (CONTROL, must reproduce 4b)': dict(ys=[YFB, YRB], xl=45, front_edge_on_front_beam=True),
 '1 ladder: beams y -80/+100, links at x+-45': dict(ys=[-80., 100.], xl=45),
 '1+ ladder + outer pads x+-150 (down loads)': dict(ys=[-80., 100.], xl=45, xpad=150),
 '2 ladder + pads + steel bridge to x+-150 (uplift)': dict(ys=[-80., 100.], xl=45, xpad=150, bridge=150),
 '3a ladder + pads + rear ties to floor': dict(ys=[-80., 100.], xl=45, xpad=150, rear_tie=True),
 '3b ladder + pads + rear ties + front toe/strap': dict(ys=[-80., 100.], xl=45, xpad=150, rear_tie=True, toe=True),
 '4 three beams y -80/+10/+100 + ladder + pads': dict(ys=[-80., 10., 100.], xl=45, xpad=150),
 '4+3b three beams + pads + ties + toe': dict(ys=[-80., 10., 100.], xl=45, xpad=150, rear_tie=True, toe=True),
}
MIX = {
 '2m bridge; front 20x20x2 + rear 40x20x2': dict(ys=[-80., 100.], xl=45, xpad=150, bridge=150, secs=['steel 20x20x2 sq', 'steel 40x20x2 rect (40 upright)']),
 '2m bridge; front 20x20x2 + rear 30x30x3': dict(ys=[-80., 100.], xl=45, xpad=150, bridge=150, secs=['steel 20x20x2 sq', 'steel 30x30x3 sq']),
 '1m pads; front 20x20x2 + rear 30x30x3': dict(ys=[-80., 100.], xl=45, xpad=150, secs=['steel 20x20x2 sq', 'steel 30x30x3 sq']),
 '1m pads; front 40x20x2 + rear 30x30x3': dict(ys=[-80., 100.], xl=45, xpad=150, secs=['steel 40x20x2 rect (40 upright)', 'steel 30x30x3 sq']),
 '2r 40x20x2 both, bridge on REAR only': dict(ys=[-80., 100.], xl=45, xpad=150, bridge=150, bridge_on=[1], secs=['steel 40x20x2 rect (40 upright)']*2),
 '2r 40x20x1.5 both, bridges both': dict(ys=[-80., 100.], xl=45, xpad=150, bridge=150, secs=['steel 40x20x1.5 rect (40 upright)']*2),
 '2r front 40x20x2, rear 40x20x2 + bridge rear; ': dict(ys=[-80., 100.], xl=45, xpad=150, bridge=150, bridge_on=[1], secs=['steel 40x20x2 rect (40 upright)']*2),
 '3b PVC+2CF front, rear ties + toe (as above)': dict(ys=[-80., 100.], xl=45, xpad=150, rear_tie=True, toe=True),
}

log('ROUND 4c, seat-out SIDE-TO-SIDE. 13 ESTIMATE cars, cockpit %.0f-%.0f mm (wall), opening %.0f-%.0f (ledge). HOT. need >= 2.0'
    % (CAR[0][0], CAR[-1][0], CAR[0][1], CAR[-1][1]))
# ---- controls
c_ok = {}
r, _ = check(LAYS[list(LAYS)[0]], SECS['PVC 20x2'], CAR[-1][0], CAR[-1][1], 'wall')
c_ok['C1 L0 PVC hard stop widest wall (4b 0.04)'] = round(r['LC3'], 3)
r, _ = check(LAYS[list(LAYS)[0]], SECS['PVC 20x2 + 2 carbon 8 bonded'], CAR[-1][0], CAR[-1][1], 'wall')
c_ok['C1 L0 PVC+2CF hard stop widest wall (4b 2-pipe wall 0.3x)'] = round(r['LC3'], 3)
ra, _ = check(dict(LAYS['1+ ladder + outer pads x+-150 (down loads)'], xpad=45), SECS['steel 20x20x2 sq'], CAR[-1][0], CAR[-1][1], 'wall')
rb, _ = check(LAYS['1 ladder: beams y -80/+100, links at x+-45'], SECS['steel 20x20x2 sq'], CAR[-1][0], CAR[-1][1], 'wall')
c_ok['C2 NEG pads moved to x45 == plain ladder'] = all(abs(ra[k] - rb[k]) < 1e-9 for k in ra)
c_ok['C2c rigid flat chair on a sagging beam: elastic share sends ALL down load to the outer pads'] = pad_share(250, 45, 150, 1000)
c_ok['C2b pad beyond the support takes nothing'] = pad_share(140, 45, 150, 1000) == (1000, 0.0)
c_ok['C3 pads never take uplift'] = pad_share(250, 45, 150, -1000) == (-1000, 0.0)
c_ok['C4 PL/4 moment formula err'] = mmax(300, [(0, 100.)]) - 7500.
big = dict(SECS['steel 20x20x2 sq']); c_ok['C5 NEG: 10x LC1 on steel 20x20, widest wall, loads +-45 (must be red)'] = round(margin(big, 10 * 212.5 * (282 - 45), 0), 3)
c_ok['C6 positive: steel 20x20 span 130 loads at +-45 green'] = round(margin(big, mmax(130, [(-45, 1062.), (45, 1062.)]), 0), 2)
r, _ = check(dict(LAYS['2 ladder + pads + steel bridge to x+-150 (uplift)'], bridge=45), SECS['steel 20x20x2 sq'], CAR[-1][0], CAR[-1][1], 'wall')
r1, _ = check(LAYS['1+ ladder + outer pads x+-150 (down loads)'], SECS['steel 20x20x2 sq'], CAR[-1][0], CAR[-1][1], 'wall')
c_ok['C7 bridge at x45 == no bridge'] = abs(r['LC3'] - r1['LC3']) < 1e-9
r, _ = check(dict(LAYS['3a ladder + pads + rear ties to floor'], rear_tie=False), SECS['steel 20x20x2 sq'], CAR[-1][0], CAR[-1][1], 'wall')
c_ok['C8 tie removed == layout 1+'] = abs(r['LC3'] - r1['LC3']) < 1e-9
for k, v in c_ok.items(): log(f' CONTROL {k}: {v}')
OUT['controls'] = c_ok

# ---- sweep
rows = []
log(f"\n {'layout':52s} {'section':32s} {'sup':5s} {'LC1':>11s} {'LC2':>11s} {'LC3':>11s} cars  kg(widest)")
for ln, lay in LAYS.items():
    for sn, sec in SECS.items():
        for mode in ('wall', 'ledge'):
            per = []
            for Wc, Wo, k in CAR:
                r, ends = check(lay, sec, Wc, Wo, mode); per.append((Wc, r))
            worst = {lc: min(r[lc] for _, r in per) for lc in ('LC1', 'LC2', 'LC3')}
            narrow = per[0][1]; npass = sum(1 for _, r in per if min(r.values()) >= 2)
            Lb = (CAR[-1][0] - 20) if mode == 'wall' else CAR[-1][1] + 40
            kg = len(lay['ys']) * Lb / 1000 * sec['kg_m'] + (2 * 0.30 * SECS['steel 20x20x2 sq']['kg_m'] if lay.get('bridge') else 0)
            wmax = max((Wc for Wc, r in per if min(r.values()) >= 2), default=0)
            rows.append(dict(layout=ln, section=sn, support=mode, worst=worst, narrowest=narrow, cars_pass=npass, widest_pass=wmax, kg=round(kg, 2)))
            log(f" {ln[:52]:52s} {sn[:32]:32s} {mode:5s} " + ' '.join((f"{worst[c]:5.2f}({narrow[c]:4.2f})" if worst[c] < 1e6 else '   tied    ') for c in ('LC1', 'LC2', 'LC3'))
                + f" {npass:2d}/13 {kg:4.2f}")
log('\n mixed sections per beam (front, rear), widest-car kg includes 2 x 300 mm steel 20x20x2 bridges where used:')
for ln, lay in MIX.items():
    for mode in ('wall', 'ledge'):
        per = [(Wc, check(lay, SECS['PVC 20x2 + 2 carbon 8 bonded'], Wc, Wo, mode)[0]) for Wc, Wo, k in CAR]
        worst = {lc: min(r[lc] for _, r in per) for lc in ('LC1', 'LC2', 'LC3')}; npass = sum(1 for _, r in per if min(r.values()) >= 2)
        Lb = (CAR[-1][0] - 20) if mode == 'wall' else CAR[-1][1] + 40
        kg = sum(Lb / 1000 * SECS[x]['kg_m'] for x in lay['secs']) if lay.get('secs') else 2 * Lb / 1000 * 0.32
        kg += (len(lay['bridge_on']) if lay.get('bridge_on') else 2) * 0.30 * SECS['steel 20x20x2 sq']['kg_m'] if lay.get('bridge') else 0
        rows.append(dict(layout=ln, section='mixed', support=mode, worst=worst, cars_pass=npass, kg=round(kg, 2)))
        log(f" {ln[:52]:52s} {mode:5s} " + ' '.join((f"{worst[c]:5.2f}" if worst[c] < 1e6 else ' tied') for c in ('LC1', 'LC2', 'LC3')) + f" {npass:2d}/13 {kg:4.2f} kg")
OUT['rows'] = rows
log('\n governing beam, widest car (584), wall:')
for ln, lay in list(MIX.items())[:7] + [('2 uniform 40x20x2 + bridges', LAYS['2 ladder + pads + steel bridge to x+-150 (uplift)'])]:
    r, ends = check(lay, SECS['steel 40x20x2 rect (40 upright)'], CAR[-1][0], CAR[-1][1], 'wall')
    lc, i, Pv, Fh, m = min(ends, key=lambda e: e[4])
    log(f'   {ln[:46]:46s}: {lc} {"front" if i == 0 else "rear"} beam, V/side {Pv:.0f} N, fwd/side {Fh:.0f} N -> {m:.2f}')

# ---- plain PVC: how many pipes would it take, best case (loads at the pads +-150, LC1 only, everything else tied down)
for mode in ('wall', 'ledge'):
    need = []
    for Wc, Wo, k in CAR:
        s = Wc / 2 - 10 if mode == 'wall' else Wo / 2
        M1 = 425. * max(s - 150, 0); cap = 27. * It(20, 16) / 10 / 2
        need.append(math.ceil(M1 / cap) if M1 else 1)
    log(f' plain PVC 20x2, LC1 only, all load at x+-150 ({mode}): pipes needed for 2x, narrow..wide = {need[0]}..{need[-1]}')
OUT['pvc_pipes_needed_best_case'] = need

# ---- fixings (D-cm-014), recommended layout 2 with steel 20x20x2, widest car, wall
def end_loads(lay, Wc, Wo, mode):
    """worst end reaction per beam end: vertical (+down on the support) and forward, over LCs"""
    s = Wc / 2 - 10 if mode == 'wall' else Wo / 2
    F = beam_forces(lay); n = len(lay['ys']); fb = 0 if lay.get('toe') else n; worst = []
    for lc in ('LC1', 'LC2', 'LC3'):
        for Pv in F[lc]:
            H = 1400. / 2 / fb if (lc != 'LC1' and fb) else 0.0
            worst.append((lc, Pv, H, math.hypot(Pv, H)))
    return worst
log('\nFIXINGS per beam end (worst car, symmetric; V + = down on the support), D-cm-014 hierarchy, hot PP 2.5 mm:')
BEAR_M5, PULL_ST, BOSS40, M5_BAR = 125., 220., 1000., 2250.
for ln in ('2 ladder + pads + steel bridge to x+-150 (uplift)', '3b ladder + pads + rear ties + front toe/strap'):
    E = end_loads(LAYS[ln], CAR[-1][0], CAR[-1][1], 'wall')
    up = max([-v for _, v, _, _ in E] + [0]); dn = max(v for _, v, _, _ in E); H = max(h for _, _, h, _ in E); R = max(r for *_, r in E)
    log(f' {ln}: end uplift {up:.0f} N, down {dn:.0f} N, forward {H:.0f} N, resultant {R:.0f} N')
    log(f'   wall, self-tapping into one skin (back face unreachable): {math.ceil(2*R/BEAR_M5)} screws/end for 2x (4 give {4*BEAR_M5/R:.2f}x)')
    log(f'   wall, printed d40 boss in a hole-saw hole + 2 self-tap: {2*BOSS40/R if R else 9:.2f}x in-plane with 1 boss... '
        f'boss bearing 1000 N -> {math.ceil(2*R/BOSS40)} boss/end')
    if up: log(f'   ledge foot 2 x M5 + nut + printed 60x30 bar: uplift {M5_BAR/up:.2f}x; forward by 2 M5 bearing {2*BEAR_M5/H if H else 9:.2f}x')
    log(f'   ledge foot with a d40 boss through the ledge (if the ledge is >= 50 wide; ESTIMATE 19+-13): forward {BOSS40/H if H else 9:.2f}x')
    OUT.setdefault('fixings', {})[ln] = dict(uplift=round(up), down=round(dn), fwd=round(H), R=round(R),
        selftap_needed=math.ceil(2 * R / BEAR_M5), boss_needed=math.ceil(2 * R / BOSS40))
log(' Split fixing (recommended): ledge/leg shoe takes DOWN in compression; 2 x M5 + nut + printed bar under the ledge takes UPLIFT;')
log('   a printed d40 boss in a hole-saw hole in the side wall inner skin takes FORWARD (bearing 2.5 x 40 x 10 MPa = 1000 N).')
log(f'   rear end: uplift 860 -> 2 x M5 bar {M5_BAR/860:.2f}x | forward 350 -> 1 boss {BOSS40/350:.2f}x | front end down 987 on a 30 x 19 ledge shoe: '
    f'{10/(987/(30*19)):.2f}x bearing (ledge ESTIMATE) | self-tap only: control-red 4 screws {4*BEAR_M5/1047:.2f}x')
OUT['split_fixing'] = dict(uplift_M5bar=round(M5_BAR/860, 2), fwd_boss=round(BOSS40/350, 2), down_ledge=round(10/(987/(30*19)), 2))
# ties for 3b
tie_up = 2124. * 144.5 / 190. ; tie_each = tie_up / 2
log(f' 3b rear ties: uplift {tie_up:.0f} N total ({tie_each:.0f} per tie at the link rear y+100) -> floor: self-tap {math.ceil(2*tie_each/PULL_ST)}/tie;'
    f' M5 + nut + 40x40 printed plate under the floor (car on its side) 1000 N each -> {math.ceil(2*tie_each/1000)}/tie')
log(f' 3b toe/strap: 1,400 N forward + 2,379 N front-edge down into the footwell floor; a 45 deg front strap pair = 2 x {1400/2/math.cos(math.pi/4):.0f} N tension'
    f' -> {math.ceil(2*1400/2/math.cos(math.pi/4)/1000)} M5+nut+plate per strap; floor height and battery bays UNDETERMINED')
log(' control: one self-tap vs the worst end: %.2f -> %s' % (BEAR_M5 / R, 'RED ok' if BEAR_M5 / R < 1 else 'NOT RED'))
OUT['tie'] = dict(total=round(tie_up), each=round(tie_each))
# printed (PETG) bridge instead of steel: section needed
P = 2124. * 144.5 / 190 / 2; Mb = P * (150 - 45); Wn = 2 * Mb / 13.33
log(f'\nPrinted PETG bridge instead of steel (uplift {P:.0f} N per side): 2x needs W {Wn:.0f} mm3 = 40 wide x {math.sqrt(6*Wn/40):.0f} deep'
    f' x 300 long, ~{40*math.sqrt(6*Wn/40)*300*1.27e-3*0.6:.0f} g per beam at 60% fill -> too big a print (D-cm-009)')
# ---- recommended B and runner-up C, per car; bridge self-check
REC = {'B (REC) 2 x 40x20x2 + rear bridge 40x20x2 300, ladder links + pads': (MIX['2r 40x20x2 both, bridge on REAR only'], 2, 1),
       'C (runner-up) 2 x 30x30x3, ladder links + pads, no bridge': (dict(LAYS['1+ ladder + outer pads x+-150 (down loads)'], secs=['steel 30x30x3 sq']*2), 2, 0)}
log('\nRECOMMENDED / RUNNER-UP per car (wall span; ledge in brackets), worst LC margin, steel kg (bridge 40x20x2 x 300):')
for nm, (lay, nb, nbr) in REC.items():
    cells = []
    for Wc, Wo, k in CAR:
        rw = min(check(lay, SECS['PVC 20x2'], Wc, Wo, 'wall')[0].values()); rl = min(check(lay, SECS['PVC 20x2'], Wc, Wo, 'ledge')[0].values())
        kg = sum((Wc - 20) / 1000 * SECS[x]['kg_m'] for x in lay['secs']) + nbr * 0.3 * SECS['steel 40x20x2 rect (40 upright)']['kg_m']
        cells.append(f'{Wc:.0f}:{rw:.2f}({rl:.2f}) {kg:.2f}kg')
    log(f' {nm}'); log('   ' + ' | '.join(cells))
    OUT.setdefault('rec', {})[nm] = cells
P = 2124. * 144.5 / 190 / 2; Mv = P * 105; Mh = 350 * 105
for bn in ('steel 40x20x2 rect (40 upright)', 'steel 20x20x2 sq'):
    log(f' rear bridge {bn} (uplift {P:.0f} + fwd 350 per side, lever 105): {margin(SECS[bn], Mv, Mh):.2f}')
log(f' NEG: front beam of B as 20x20x2 instead: {min(check(dict(MIX["2r 40x20x2 both, bridge on REAR only"], secs=["steel 20x20x2 sq", "steel 40x20x2 rect (40 upright)"]), SECS["PVC 20x2"], CAR[-1][0], CAR[-1][1], "wall")[0].values()):.2f} (must be red)')
for b, h, tag in ((40, 30, 'NEG too shallow'), (40, 36, 'REC')):
    st = 1062 * 45.5 / (b * h ** 2 / 6); vol = b * h * 195 * 1.27e-3 * 0.6
    log(f' printed PETG link {tag}: rear-bolt uplift 1,062 N cantilevered 45.5 mm (y 54.5 -> rear beam y 100), {b} x {h}: '
        f'{st:.1f} MPa vs 13.33 hot -> {13.33/st:.2f}x; ~{vol:.0f} g at 60 % fill')
json.dump(OUT, open(R1 + '/round4c/proofs/r4c_checks.json', 'w'), indent=1, default=str)
open(R1 + '/round4c/proofs/r4c_checks.log', 'w').write('\n'.join(LOG) + '\n')
