#!/usr/bin/env python3
"""carmount ROUND 4b: gate-3 paper check of D-cm-011 (seat-out: 2-3 x 20 mm PVC pipes SIDE TO SIDE into side-wall
brackets, optional ledge extensions) and the owner follow-up (seat-in with NO tubes), fasteners per D-cm-014.
Same loads, allowables and margin rule as round 4 (r4_beam.py / strength_r4.log): margin = allowable / stress >= 2.0,
judged HOT (60 C car in the sun): PVC allow 45 -> 27 MPa, E 3000 -> 2400; PETG allow /3 (13.33 bend, 8.33 bearing);
PP/PE skin: bearing 10 MPa, punching shear 5 MPa hot. Cars: 13 ESTIMATE shells (research/cars/estimates).
All numbers ESTIMATE (paper beams, simply supported, no CAD).

Chair (research/chair/chair_facts.md): footprint y -90 (front) .. +110, bolts A1-A4 at x +-45, y -33.4 / +54.5.
Load cases (round 4):
  LC1 850 N down, 4 x 212.5 at the bolts.
  LC2 forward hit 1.4 kN + 1 g (255 N), no tipping couple (reviews 1-3 style).
  LC3 hard stop: 1.4 kN forward with the tipping couple. About the chair front edge: rear bolts pull up 2 x 1,062 N,
      front edge pushes down 2 x 1,062 + 255 N. Tipping moment M_tip = 2,124 x 144.5 = 306.9 kN.mm.
usage: python3 r4b_checks.py   (writes r4b_checks.json; prints the log)"""
import json, math

IN = 25.4
HERE = 'docs/design/onshape-notes/addons/carmount/r1'
CARS = json.load(open(HERE + '/research/cars/estimates/estimates.json'))
W_COCK = sorted((k, e['width']['v'] * IN, e['seat_removed']['opening_W']['v'] * IN) for k, e in CARS.items())
W1G, M_TIP, Y_FE, Y_FB, Y_RB = 255.0, 2124.0 * 144.5, -90.0, -33.4, 54.5
OUT = {'controls': {}, 'seat_out': {}, 'brackets': {}, 'seat_in': {}}


def I_tube(do, di): return math.pi / 64 * (do ** 4 - di ** 4)


# material layer: (E cold, E hot, I, outer fibre c, allow cold, allow hot, name)
def pvc(do, t): return (3000., 2400., I_tube(do, do - 2 * t), do / 2, 45., 27., f'PVC {do}x{t}')
def cf(d): return (110000., 105000., I_tube(d, 0), d / 2, 400., 360., f'carbon rod {d}')   # round-4 CF allowables
def dowel(d): return (12000., 11000., I_tube(d, 0), d / 2, 50., 45., f'wood dowel {d}')
CF2x8 = (110000., 105000., 2 * (I_tube(8, 0) + 50.27 * 16), 8., 400., 360., '2 x carbon 8 stacked, bonded')
PIPES = {'20x2.0 (metric pressure)': (20, 2.0), '20x1.5 (conduit)': (20, 1.5), '21.3x2.77 (1/2in sch40)': (21.3, 2.77)}


def sections(do, t):
    di = do - 2 * t; p = pvc(do, t)
    s = {'PVC alone': [p], '+ carbon rod 6': [p, cf(6)], '+ carbon rod 8': [p, cf(8)],
         f'+ wood dowel {di:.1f} fitted': [p, dowel(di)]}
    if di >= 15.8: s['+ 2 carbon 8 bonded (fills bore)'] = [p, CF2x8]
    return s


STEEL = {'steel 20x20x2 sq': [(205e3, 205e3, (20 ** 4 - 16 ** 4) / 12, 10., 235., 235., 'steel 20x20x2')],
         'steel 30x30x2 sq': [(205e3, 205e3, (30 ** 4 - 26 ** 4) / 12, 15., 235., 235., 'steel 30x30x2')],
         'steel 30x30x3 sq': [(205e3, 205e3, (30 ** 4 - 24 ** 4) / 12, 15., 235., 235., 'steel 30x30x3')],
         'steel 40x40x2 sq': [(205e3, 205e3, (40 ** 4 - 36 ** 4) / 12, 20., 235., 235., 'steel 40x40x2')]}


def margin(sec, M, hot=True):
    """same curvature in every layer (centred insert); the first layer to reach its allowable governs"""
    if M <= 0: return float('inf')
    ei = sum((s[1] if hot else s[0]) * s[2] for s in sec); k = M / ei
    return min((s[5] if hot else s[4]) / ((s[1] if hot else s[0]) * k * s[3]) for s in sec)


def mmax(L, loads):
    """simply supported span L, point loads [(x from centre, F)] -> max |M| (exact, checked at load points + centre)"""
    pts = [(L / 2 + x, F) for x, F in loads]
    Rb = sum(F * a for a, F in pts) / L; Ra = sum(F for _, F in pts) - Rb
    best = 0.0
    for xs in [a for a, _ in pts] + [L / 2]:
        best = max(best, abs(Ra * xs - sum(F * (xs - a) for a, F in pts if a < xs)))
    return best


# ---------------- pipe loads per layout ----------------
def layout_loads(n):
    """returns {pipe: {'LC1': [(x,F)], 'LC2v','LC2h','LC3v','LC3h'}} per pipe, plus bracket end loads.
    2 pipes: F under the front bolts with an 80 mm saddle reaching the front edge (round 4), R under the rear bolts.
    3 pipes: E at the chair front edge (y -80, bearing only, 4 saddles x +-45/+-135), F, R as above (F and R bolted).
    Rigid chair; vertical share by lever (equal pipe stiffness, ESTIMATE); forward shared by the BOLTED pipes."""
    P = {}
    if n == 2:
        P['R'] = dict(LC1=[(-45, 212.5), (45, 212.5)], LC2v=[(-45, W1G / 4), (45, W1G / 4)],
                      LC2h=[(-45, 350.), (45, 350.)], LC3v=[(-45, -1062.), (45, -1062.)], LC3h=[(-45, 350.), (45, 350.)])
        P['F'] = dict(LC1=[(-45, 212.5), (45, 212.5)], LC2v=[(-45, W1G / 4), (45, W1G / 4)],
                      LC2h=[(-45, 350.), (45, 350.)], LC3v=[(-45, 1189.5), (45, 1189.5)], LC3h=[(-45, 350.), (45, 350.)])
    else:
        ys = {'E': -80., 'F': Y_FB, 'R': Y_RB}; yb = sum(ys.values()) / 3; s2 = sum((y - yb) ** 2 for y in ys.values())
        ycg = (Y_FB + Y_RB) / 2                                            # 4 equal bolt loads => CG at the bolt centre
        share = {k: 850 / 3 + 850 * (ycg - yb) * (y - yb) / s2 for k, y in ys.items()}
        piv = ys['E']; M = M_TIP + W1G * (Y_FE - piv) * -1               # moment about the E pipe (10 mm behind the edge)
        lev = {k: ys[k] - piv for k in ('F', 'R')}; sl = sum(v * v for v in lev.values())
        up = {k: M * lev[k] / sl for k in lev}
        down_E = sum(up.values()) + W1G
        for k in ('F', 'R'):
            P[k] = dict(LC1=[(-45, share[k] / 2), (45, share[k] / 2)], LC2v=[(-45, W1G / 6), (45, W1G / 6)],
                        LC2h=[(-45, 350.), (45, 350.)], LC3v=[(-45, -up[k] / 2), (45, -up[k] / 2)], LC3h=[(-45, 350.), (45, 350.)])
        P['E'] = dict(LC1=[(x, share['E'] / 4) for x in (-135, -45, 45, 135)], LC2v=[(x, W1G / 12) for x in (-135, -45, 45, 135)],
                      LC2h=[], LC3v=[(x, down_E / 4) for x in (-135, -45, 45, 135)], LC3h=[])
    return P


def pipe_margins(sec, L, P):
    res = {}
    for lc in ('LC1', 'LC2', 'LC3'):
        worst = float('inf')
        for p in P.values():
            if lc == 'LC1': M = mmax(L, [(x, F) for x, F in p['LC1'] if abs(x) < L / 2])
            else:
                Mv = mmax(L, [(x, F) for x, F in p[lc + 'v'] if abs(x) < L / 2])
                Mh = mmax(L, [(x, F) for x, F in p[lc + 'h'] if abs(x) < L / 2])
                M = math.hypot(Mv, Mh)
            worst = min(worst, margin(sec, M))
        res[lc] = worst
    return res


def spans(Wc, Wo, mode):
    # wall bracket: pipe-end support 10 mm off the wall face; ledge extension: support at the ledge's inner edge (= opening)
    return Wc - 20 if mode == 'wall' else Wo


def log(s=''): print(s); LOG.append(s)
LOG = []

# ---------------- controls ----------------
# C1: reproduce round 4 side-to-side PVC alone, worst car, span opening_W + 20, hot: 850 N 0.25, stop 0.05
p20 = [pvc(20, 2.0)]
c1a = min(margin(p20, mmax(Wo + 20, [(-45, 212.5), (45, 212.5)])) for _, _, Wo in W_COCK)
c1b = min(margin(p20, math.hypot(mmax(Wo + 20, [(-45, 1126.), (45, 1126.)]), mmax(Wo + 20, [(-45, 350.), (45, 350.)]))) for _, _, Wo in W_COCK)
c2 = margin(p20, 10 * mmax(371, [(-45, 212.5), (45, 212.5)]))
c3 = mmax(300, [(0, 100.)]) - 100 * 300 / 4
c4 = margin(STEEL['steel 30x30x3 sq'], mmax(130, [(-45, 212.5), (45, 212.5)]))   # positive: short span must PASS
OUT['controls'] = dict(C1_r4_pvc_850_hot=round(c1a, 3), C1_r4_pvc_stop_hot=round(c1b, 3), C2_10x=round(c2, 3),
                       C3_moment_formula_err=c3, C4_positive_steel30_span130=round(c4, 2))
log('CONTROLS')
log(f' C1 round-4 side-to-side PVC 20x2, hot: 850 N {c1a:.2f} (r4 0.25), stop {c1b:.3f} (r4 0.05) -> {"REPRODUCED" if abs(c1a-0.25)<0.01 and abs(c1b-0.05)<0.01 else "MISMATCH"}')
log(f' C2 10x load on PVC: {c2:.3f} -> {"RED ok" if c2 < 1 else "NOT RED"}')
log(f' C3 centre-load moment vs PL/4: error {c3:.2e}')
log(f' C4 positive control, steel 30x30x3 over 130 mm: {c4:.1f} -> {"GREEN ok (instrument can pass)" if c4 >= 2 else "NOT GREEN"}')

# ---------------- seat-out, side to side ----------------
log('\nSEAT OUT, pipes SIDE TO SIDE. Worst of 13 cars; cockpit wall-to-wall %.0f..%.0f mm, ledge-to-ledge %.0f..%.0f mm (ESTIMATE).'
    % (min(w for _, w, _ in W_COCK), max(w for _, w, _ in W_COCK), min(o for _, _, o in W_COCK), max(o for _, _, o in W_COCK)))
log(' margin = worst over cars, HOT; narrowest car in brackets. Need >= 2.0 on LC1 850 N / LC2 forward hit / LC3 hard stop.')
log(f" {'pipe':26s} {'insert':34s} {'n':>1s} {'span':5s} {'LC1':>11s} {'LC2':>11s} {'LC3':>11s}  verdict")
rows = []
allsecs = [(pn, nm, sec) for pn, (do, t) in PIPES.items() for nm, sec in sections(do, t).items()] + [('(fix)', k, v) for k, v in STEEL.items()]
for pn, nm, sec in allsecs:
    for n in (2, 3):
        P = layout_loads(n)
        for mode in ('wall', 'ledge'):
            per = [(c, pipe_margins(sec, spans(Wc, Wo, mode), P)) for c, Wc, Wo in W_COCK]
            worst = {lc: min(m[lc] for _, m in per) for lc in ('LC1', 'LC2', 'LC3')}
            narrow = min(per, key=lambda r: [w for c, w, _ in W_COCK if c == r[0]][0])[1]
            ok = min(worst.values()) >= 2
            npass = sum(1 for _, m in per if min(m.values()) >= 2)
            rows.append(dict(pipe=pn, insert=nm, n=n, span=mode, worst={k: round(v, 3) for k, v in worst.items()},
                             narrowest={k: round(v, 3) for k, v in narrow.items()}, cars_pass=npass, PASS=ok))
            log(f" {pn:26s} {nm:34s} {n:1d} {mode:5s} " + ' '.join(f"{worst[k]:5.2f}({narrow[k]:4.2f})" for k in ('LC1', 'LC2', 'LC3'))
                + f"  {'PASS' if ok else 'FAIL'} {npass}/13")
OUT['seat_out']['rows'] = rows
best_pvc = max((r for r in rows if r['pipe'] != '(fix)'), key=lambda r: min(r['worst'].values()))
log(f"\n Best owner-stock variant: {best_pvc['pipe']} {best_pvc['insert']}, {best_pvc['n']} pipes, {best_pvc['span']} span: "
    f"worst {min(best_pvc['worst'].values()):.2f}, narrowest car {min(best_pvc['narrowest'].values()):.2f}")
# load that is really the problem: rear pipe uplift, and what section the hard stop needs
for n in (2, 3):
    P = layout_loads(n); up = -sum(F for _, F in P['R']['LC3v'])
    log(f" {n} pipes: rear pipe hard-stop uplift {up:.0f} N at x +-45 (3rd pipe only trims it {2124 - up:+.0f} N)")
Lw = max(Wc for _, Wc, _ in W_COCK) - 20
Mreq = 2 * math.hypot(mmax(Lw, [(-45, 1062.), (45, 1062.)]), mmax(Lw, [(-45, 350.), (45, 350.)]))
log(f" Widest car, wall span {Lw:.0f}: 2x hard-stop moment {Mreq/1e3:.0f} N.m -> PVC 20x2 hot carries {27*I_tube(20,16)/10/1e3:.1f} N.m "
    f"({Mreq/(27*I_tube(20,16)/10):.0f}x short); steel needs W >= {Mreq/235:.0f} mm3 (20x20x2 has 787)")
OUT['seat_out']['M_req_2x_Nmm'] = round(Mreq)

# ---------------- side-wall brackets (D-cm-014) ----------------
log('\nSIDE-WALL BRACKET, rear pipe end, hard stop (2 pipes): V = 1,062 N up, H = 350 N forward, both IN the wall plane.')
V, H = 1062., 350.; R = math.hypot(V, H); e = 22.0                      # pipe centre 22 mm off the wall face (ESTIMATE)
bear_M5 = 5 * 2.5 * 10.0; pull_st = 220.0                              # per screw, hot: M5 bearing in 2.5 PP; self-tap pull-out (round 3)
pry = R * e / 40.0                                                     # 2 screw rows 40 apart -> tension in the top row
br = {}
for name, cap_shear, cap_ten in (('self-tapping / wood screws, one skin (back face unreachable)', bear_M5, pull_st),
                                 ('M5 + nut + printed backing plate, back face reachable', bear_M5, 5 * 2 * (40 + 40) * 2.5 / 2),
                                 ('M5 through BOTH skins of a blow-moulded wall + crush sleeve', 2 * bear_M5, 5 * 2 * (40 + 40) * 2.5 / 2)):
    n_sh = math.ceil(2 * R / cap_shear); n_t = math.ceil(2 * pry / cap_ten)
    br[name] = dict(per_screw_shear=cap_shear, per_screw_tension=cap_ten, screws_needed_shear=n_sh, screws_needed_pry=n_t)
    log(f" {name:62s}: shear {cap_shear:.0f} N/screw -> {n_sh} screws for 2x; pry {pry:.0f} N -> {n_t}; 4 screws give {4*cap_shear/R:.2f}x")
ledge = 5 * 2 * (60 + 30) * 2.5                                        # M5 x2 + 60x30 printed bar under the ledge, punching
log(f" Ledge extension foot, 2 x M5 + printed 60x30 bar under the ledge (nut reachable with seat out): uplift {ledge:.0f} N cap -> {ledge/V:.2f}x on uplift;"
    f" forward 350 N by 2 M5 bearing {2*bear_M5:.0f} N -> {2*bear_M5/H:.2f}x")
OUT['brackets'] = dict(rows=br, R_end=round(R), ledge_uplift_margin=round(ledge / V, 2), ledge_fwd_margin=round(2 * bear_M5 / H, 2))
OUT['brackets']['control_one_M5_bearing'] = round(bear_M5 / R, 2)
log(f" control: 1 M5 in 2.5 PP vs the end load {bear_M5/R:.2f} -> {'RED ok' if bear_M5/R < 1 else 'NOT RED'}")

# ---------------- seat in, NO tubes ----------------
log('\nSEAT IN, NO TUBES: chair 4 x M6 through the seat skin (2.5 mm PP) into printed parts underneath; corner pads stay.')
si = []
def row(name, stress, allow, note, ctrl=False):
    m = allow / stress; si.append(dict(item=name, stress=round(stress, 2), allow=allow, margin=round(m, 2), PASS=m >= 2, control=ctrl, note=note))
    log(f" {'CONTROL ' if ctrl else ''}{name:70s} {stress:6.2f} / {allow:5.2f} MPa -> {m:5.2f} {'PASS' if m >= 2 else 'FAIL'}")
# forward 1.4 kN, 4 bolts sharing
row('fwd: bare M6 shanks bearing in the 2.5 skin (round 3: 0.43)', 350 / (6 * 2.5), 10., 'reproduces round 3', ctrl=True)
row('fwd: printed top-hat boss d40 in a 40 mm hole-saw hole, 4 sharing', 350 / (40 * 2.5), 10., 'skin sandwiched by spacer + plate, cannot buckle')
row('fwd: same, d30 boss', 350 / (30 * 2.5), 10., 'thinner boss')
row('fwd: same, only 2 of 4 bosses sharing (loose fit), d40', 700 / (40 * 2.5), 10., 'sensitivity: drill-fit slop')
row('fwd: boss shear in PETG, d40 boss root 2.5 tall (in-layer)', 350 / (math.pi / 4 * 40 ** 2 - math.pi / 4 * 6.5 ** 2), 6.0, 'boss is solid round the M6')
row('fwd: friction only, rubber pads mu 0.6 x front load 2,379 N', 1400 / (0.6 * 2379) * 10, 10., 'not a designed path (stress scaled)')
# hard-stop uplift 1,062 N per rear bolt
row('uplift: M6 + 20 washer under the skin, punching', 1062 / (math.pi * 20 * 2.5), 5., 'washer only', ctrl=True)
row('uplift: printed backing plate 50x50 per bolt, punching', 1062 / (2 * (50 + 50) * 2.5), 5., 'plate under the skin')
row('uplift: printed backing plate 60x60 per bolt, punching', 1062 / (2 * (60 + 60) * 2.5), 5., '')
row('uplift: plate 60x60x14 bending (P.L/8 over 60, width 60)', 1062 * 60 / 8 / (60 * 14 ** 2 / 6), 13.33, 'PETG hot, printed flat')
row('uplift: plate 60x60x8 bending (too thin)', 1062 * 60 / 8 / (60 * 8 ** 2 / 6), 13.33, '', ctrl=True)
row('uplift: M6 nut pocket in plate, 10 mm under the nut (shear-out d10 x 10)', 1062 / (math.pi * 10 * 10), 6.0, 'captive nut: too shallow', ctrl=True)
row('uplift: M6 nut + 20 washer under the 14 mm plate (seat out = nut reachable)', 1062 / (math.pi / 4 * (20 ** 2 - 6.5 ** 2)), 8.33, 'bearing under washer')
row('down: corner pad 30x30, 1/4 of 850 N + rocking (round 4)', 0.47, 10., 'unchanged')
# whole car seat tipping on its own fixings (new: applies to round 4 seat-in too)
h_seat = 60.; lever_W = 200.; depth = 300.
Mseat = 1400 * (213 + h_seat) - W1G * lever_W; up_seat = Mseat / depth
log(f" NEW: whole car seat tips on its own fixings: 1.4 kN x {213+h_seat:.0f} - 255 x {lever_W:.0f} = {Mseat/1e3:.0f} N.m over ~{depth:.0f} mm seat depth"
    f" -> {up_seat:.0f} N pull at the seat's REAR fixings (ESTIMATE; also true for the round-4 tube version)")
for nm, cap in (('self-tapping screws into the body, 220 N each (D-cm-014 seat-to-body)', 220.), ('M5 + captive nut in printed 60x30 bar under the ledge', 5 * 2 * (60 + 30) * 2.5)):
    n = math.ceil(2 * up_seat / cap); log(f"   {nm}: {n} needed for 2x  (2 give {2*cap/up_seat:.2f}x)")
OUT['seat_in'] = dict(rows=si, seat_tip_uplift_N=round(up_seat), self_tap_needed=math.ceil(2 * up_seat / 220.),
                      m5_bar_needed=math.ceil(2 * up_seat / (5 * 2 * (60 + 30) * 2.5)))
ctrl_ok = all(r['margin'] < 2 for r in si if r['control'])
log(f" seat-in controls all red: {ctrl_ok}")
OUT['controls']['seat_in_controls_red'] = ctrl_ok
json.dump(OUT, open(HERE + '/round4b/proofs/r4b_checks.json', 'w'), indent=1)
open(HERE + '/round4b/proofs/r4b_checks.log', 'w').write('\n'.join(LOG) + '\n')
