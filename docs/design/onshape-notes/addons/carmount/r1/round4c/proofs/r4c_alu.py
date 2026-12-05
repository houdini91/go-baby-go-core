#!/usr/bin/env python3
"""round 4c follow-up: ALUMINIUM tubes in layouts B (ladder + pads + rear bridge) and C (ladder + pads, no bridge).
Reuses r4c_checks.py (run in-process; it rewrites its own log unchanged). Allowable = yield, as steel (235) in r4c:
6061-T6 240 MPa, 6063-T5 145 MPa (60 C knock-down negligible for Al, < 5 %, ESTIMATE). E 69 GPa, 2.70 g/cm3.
Deflection: LC1 850 N static (chair + child), elastic beam, at the load points on each beam (pads x+-150 take all the
down load in B/C). Widest-car wall span governs.  usage: python3 r4c_alu.py"""
import runpy, io, contextlib, math, json
with contextlib.redirect_stdout(io.StringIO()): G = runpy.run_path('r4c_checks.py')
SECS, MIX, LAYS, CAR, check, margin, It, Ir, defl, beam_forces, pad_share = (G[k] for k in
    ('SECS', 'MIX', 'LAYS', 'CAR', 'check', 'margin', 'It', 'Ir', 'defl', 'beam_forces', 'pad_share'))
LOG, OUT = [], {}
def log(s=''): print(s); LOG.append(s)
def al_rect(b, h, t, fy): return dict(layers=[(69e3, Ir(b, h, t), Ir(h, b, t), h / 2, b / 2, fy)], round=False, E=69e3, kg_m=2.7e-3 * (b * h - (b - 2*t) * (h - 2*t)))
def al_round(d, t, fy): return dict(layers=[(69e3, It(d, d - 2*t), It(d, d - 2*t), d / 2, d / 2, fy)], round=True, E=69e3, kg_m=2.7e-3 * math.pi / 4 * (d*d - (d - 2*t)**2))
for k in ('steel 40x20x2 rect (40 upright)', 'steel 30x30x3 sq'): SECS[k]['E'] = 205e3
SIZES = [('20x20x2', lambda f: al_rect(20, 20, 2, f)), ('25x25x2', lambda f: al_rect(25, 25, 2, f)),
         ('30x30x2', lambda f: al_rect(30, 30, 2, f)), ('40x20x2 (40 up)', lambda f: al_rect(20, 40, 2, f)),
         ('round 25x2', lambda f: al_round(25, 2, f)), ('round 30x2', lambda f: al_round(30, 2, f))]
for nm, fn in SIZES:
    for al, fy in (('6061-T6', 240.), ('6063-T5', 145.)): SECS[f'Al {al} {nm}'] = fn(fy)

def lay_B(sec): return dict(MIX['2r 40x20x2 both, bridge on REAR only'], secs=[sec, sec])
def lay_C(sec): return dict(LAYS['1+ ladder + outer pads x+-150 (down loads)'], secs=[sec, sec])
P_BR = 2124. * 144.5 / 190 / 2
def bridge_m(sec): return margin(SECS[sec], P_BR * 105, 350 * 105)

def sag(lay, sec, Wc):
    """LC1 static deflection at the loaded points, worst beam, mm (span = wall bracket)"""
    s = Wc / 2 - 10; L = 2 * s; F = beam_forces(lay)['LC1']; E = SECS[sec]['E']; I = SECS[sec]['layers'][0][1]; worst = 0
    for P in F:
        Fl, Fp = pad_share(s, lay['xl'], lay.get('xpad', 0), P) if lay.get('xpad') else (P, 0)
        loads = [(-lay['xl'], Fl), (lay['xl'], Fl), (-lay['xpad'], Fp), (lay['xpad'], Fp)]
        for xq in (lay['xl'], lay['xpad']):
            worst = max(worst, sum(f * defl(L, s + x, s + xq) for x, f in loads if f) / (E * I))
    return worst

def run(tag, lay_fn, sec, bridge):
    lay = lay_fn(sec); m = []
    for Wc, Wo, k in CAR:
        for mode in ('wall', 'ledge'): m.append(min(check(lay, SECS[sec], Wc, Wo, mode)[0].values()))
    mins = min(m); mb = bridge_m(sec) if bridge else 9e9
    kg = [2 * (Wc - 20) / 1000 * SECS[sec]['kg_m'] + (0.3 * SECS[sec]['kg_m'] if bridge else 0) for Wc, _, _ in CAR]
    d = sag(lay, sec, CAR[-1][0]); ok = min(mins, mb) >= 2
    return dict(layout=tag, section=sec, worst=round(mins, 2), narrow=round(min(m[:2]), 2), bridge=round(mb, 2) if bridge else None,
                kg_min=round(min(kg), 2), kg_max=round(max(kg), 2), sag_mm_584=round(d, 2), PASS=ok)

rows = []
log('ALUMINIUM in B (ladder + pads + rear bridge, same tube) and C (ladder + pads). Worst over 13 cars, wall+ledge, all LCs; need 2.0.')
log(f" {'layout':3s} {'section':32s} {'worst':>6s} {'narrow':>6s} {'bridge':>6s} {'kg 401..584':>12s} {'sag@584 mm':>10s}  verdict")
for tag, fn, br in (('B', lay_B, True), ('C', lay_C, False)):
    for sec in [k for k in SECS if k.startswith('Al')] + ['steel 40x20x2 rect (40 upright)', 'steel 30x30x3 sq']:
        r = run(tag, fn, sec, br); rows.append(r)
        log(f" {tag:3s} {sec[:32]:32s} {r['worst']:6.2f} {r['narrow']:6.2f} {str(r['bridge'] or '-'):>6s} {r['kg_min']:5.2f}..{r['kg_max']:4.2f}  {r['sag_mm_584']:8.2f}    {'PASS' if r['PASS'] else 'FAIL'}")
# mixed: Al rear beam / bridge different from front? try every front x rear pair in B and C
log('\n mixed front/rear (B: bridge = rear section), passing only, lightest 6:')
mx = []
als = [k for k in SECS if k.startswith('Al')]
for tag, base, br in (('B', MIX['2r 40x20x2 both, bridge on REAR only'], True), ('C', LAYS['1+ ladder + outer pads x+-150 (down loads)'], False)):
    for f in als:
        for rr in als:
            lay = dict(base, secs=[f, rr])
            w = min(min(check(lay, SECS[f], Wc, Wo, md)[0].values()) for Wc, Wo, _ in CAR for md in ('wall', 'ledge'))
            mb = bridge_m(rr) if br else 9e9
            if min(w, mb) >= 2:
                kg = (CAR[-1][0] - 20) / 1000 * (SECS[f]['kg_m'] + SECS[rr]['kg_m']) + (0.3 * SECS[rr]['kg_m'] if br else 0)
                mx.append((kg, tag, f, rr, w, mb))
for kg, tag, f, rr, w, mb in sorted(mx)[:6]: log(f"   {tag} front {f[3:]:24s} rear {rr[3:]:24s} worst {w:.2f} bridge {mb if mb < 1e6 else 0:.2f}  {kg:.2f} kg @584")
# controls
log('\nCONTROLS')
c1 = run('B', lay_B, 'steel 40x20x2 rect (40 upright)', True)
log(f" C1 steel B reproduces r4c: worst {c1['worst']} (2.02), bridge {c1['bridge']} (3.69)")
c2 = run('B', lay_B, 'Al 6063-T5 20x20x2', True)
log(f" C2 NEG weakest Al (6063 20x20x2) in B must be red: {c2['worst']}")
# deflection formula check: centre load PL^3/48EI
L, Pc, EI = 500., 1000., 69e3 * 1e4
log(f" C3 defl() centre load vs PL^3/48EI: {Pc*defl(L, 250, 250)/EI:.4f} vs {Pc*L**3/48/EI:.4f}")
OUT = dict(rows=rows, mixed=[dict(kg=round(a, 2), layout=b, front=c, rear=d, worst=round(e, 2)) for a, b, c, d, e, _ in sorted(mx)[:10]])
json.dump(OUT, open('r4c_alu.json', 'w'), indent=1); open('r4c_alu.log', 'w').write('\n'.join(LOG) + '\n')
