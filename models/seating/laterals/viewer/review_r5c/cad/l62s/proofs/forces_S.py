"""r5c-clean S2 (button round 2, D-sp-021): the flush 15 x 32 oval, travel along -d' (unchanged latch), Lee CI 012EG 13 M only.
Built on concepts/S/forces_S.py (round 1; that file reproduces its logs: TH 37.3 CSPR_T -22.1 -> 10.87/19.59/7.52, return 1.13).
Changes vs round 1 (all ESTIMATE, paper model in the (t', d') plane of r5c_S):
 - GUIDES: each guide is a perimeter well wall at t' = tw (normal +t' 'F' = pushes the button toward the wing, or -t' 'R'). The fixed
   wall runs from the floor R_f up to the skin; the button face runs down from the skin minus a 1.0 rim round, as long as it can be
   without passing R_f at the stop. The contact is the OVERLAP at stroke u: [R_f + STOP - u, skin(tw) - 1.0 - u] (constant length
   skin - 1 - STOP - R_f). Internal ribs 'Fi'/'Ri' (fixed rib beside a button fin): [R_f + STOP - u, skin - CAP - STOP]. They are WORSE at rest (the cap must clear them at the stop: overlap at rest = skin - 19.8 - R_f). Round 1 used a fixed d' 6.5..13 front window at
   t' -28.06, which has NO overlap at release (button top there = 13.83 - 8.3 = 5.53): round 1 was optimistic there.
 - SPRINGS: up to 2 button springs, each its own seat t' and installed length (same Lee type); bolt spring installed length LB.
 - THUMB: direction TH (deg off -d' toward +t'); the flush face normal is 37.3 deg. Thumb point on the skin minus DISH (mm).
Env: KS = spring rate factor (tolerance check); CFG = path to a json layout (see layouts in run_S2.sh); TH (deg); EDGE=1 thumbs +-6.5 on the face (else +-5, the rule).
"""
import os, json, math
import numpy as np

CFG = json.load(open(os.environ.get('CFG', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'layout_rec.json'))))
TH_DEG = float(os.environ.get('TH', CFG.get('TH', 37.3)))
TH = math.radians(TH_DEG)
T0, T1 = float(os.environ.get('CT0', -28.063)), float(os.environ.get('CT1', -16.146))   # l55d: thumb zone = the visible cap (env)
L_FACE = 1.2591                                   # on-face length per t' (1 / cos 37.3)
TC_OV = (T0 + T1) / 2
REL, STOP = CFG.get('REL', 8.3), CFG.get('STOP', 8.9)
TC, TBOLT = -2.0, 3.4                              # link (button tip block -> bolt foot), bolt spring seat
LB = float(os.environ.get('LB', CFG['LB']))
SPR = [[t, float(os.environ.get('BI', L))] for t, L in CFG['springs']]                               # [[t', installed length], ...]
GUIDES = CFG['guides']                             # [[tw, 'F'|'R', R_f], ...] a perimeter wall: floor R_f (lowest the button may reach at the stop)
DISH = CFG.get('dish', 1.2)
RIM = float(os.environ.get('RIM', 1.0))   # l55d: guide top below the skin (panel thickness for concept B)
CAP = float(os.environ.get('CAP', 2.3))   # cap 2.0 + 0.3 clearance: the rib top = skin - CAP - STOP
skin = lambda t: 19.97 + 0.765 * (t + 20.0)
EOFF = (6.5 if os.environ.get('EDGE') else 5.0) / L_FACE
TB3 = (TC_OV, TC_OV - EOFF, TC_OV + EOFF)
DIR = (math.sin(TH), -math.cos(TH))
CONCEPT = f"S2 {CFG['name']}: thumb {TH_DEG:.1f} deg off -d'"


def btn_contacts(u):
    C = []
    for tw, side, rf in GUIDES:
        # telescoping wall: fixed wall rf .. skin - RIM, button face skin - RIM - u - Lb .. skin - RIM - u, Lb = skin - RIM - STOP - rf
        lo, hi = rf + STOP - u, skin(tw) - RIM - u
        if side.endswith('i'):      # internal fixed rib + button fin: the rib top must clear the cap (CAP 2) at the stop
            hi = skin(tw) - CAP - STOP
        if hi - lo > 0.05:
            C += [(tw, d, +1.0 if side[0] == 'F' else -1.0) for d in np.linspace(lo, hi, 5)]
    return C


def bolt_contacts(u, seated=True):
    lo, hi = 12.9 - u, 27.85 - u; C = []
    for a, b in ((3.7, 19.5),) + (((19.85, 27.85),) if seated else ()):
        s, e = max(lo, a), min(hi, b)
        if e > s:
            for d in (s, e): C += [(-2.0, d, +1.0), (8.8, d, -1.0)]
    return C


L25 = [(-29.0, d, +1.0) for d in np.linspace(10.4, 17.5, 5)] + [(-21.0, d, -1.0) for d in np.linspace(10.4, 18.0, 5)]


def run(api):
    B, M = api.Body, api.Mech
    # l62s: spring from env (SPR = json {sid,d,od,n,L0,G,solid,src}); default = Lee CI 012EG 13 M (reproduces l59b)
    sp = json.loads(os.environ.get('SPR') or '{}')
    if sp:
        spring = api.use_spring(api.Spring(sp['sid'], sp['d'], sp['od'], sp['n'], sp['L0'], G=sp['G'] * float(os.environ.get('KS', 1.0)), source=sp.get('src', '')))
        SOLID = sp.get('solid', spring.solid)
    else:
        k0 = 79000 * 0.30 ** 4 / (8 * 5.24 ** 3 * 10.14)
        spring = api.use_spring(api.Spring('Lee CI 012EG 13 M', 0.30, 5.54, 10.14, 44.45, G=79000 * 0.061 / k0 * float(os.environ.get('KS', 1.0)),
                                       source='leespring.com catalogue: rate 0.061, solid 4.01, free 44.45'))
        SOLID = 4.01
    k = spring.k; FREE = spring.free
    Sb = lambda u: k * (FREE - LB + u)
    Sc = lambda s: [(t, k * (FREE - L + s)) for t, L in SPR]

    def pair(tb, u, dirn=DIR, contacts=None):
        def build():
            btn = B('button', (0, -1)); [btn.guide((t, d), (nt, 0)) for t, d, nt in (contacts or btn_contacts(u))]
            bolt = B('bolt', (0, -1)); [bolt.guide((t, d), (nt, 0)) for t, d, nt in bolt_contacts(u)]
            m = M(btn, bolt).link(btn, bolt, (TC, 0), (0, -1)).spring(bolt, (TBOLT, 0), (0, Sb(u)))
            for t, f in Sc(u):
                m.spring(btn, (t, 0), (0, f))
            return m.actuator(btn, (tb, skin(tb) - DISH - u), dirn)
        return build

    US = (0.0, 2.0, 4.0, 6.0, REL)
    press = {mu: [api.solve(pair(t, REL), mu) for t in TB3] for mu in (.2, .3)}
    press_u = max((api.solve(pair(t, u), .2) or 999) for t in TB3 for u in US)
    press_u3 = max((api.solve(pair(t, u), .3) or 999) for t in TB3 for u in US)
    ret_lat = [api.solve(pair(t, 0.0, dirn=(0, -1)), .3, 'max', reverse=True) for t in TB3]
    ret_str = min((api.solve(pair(t, u, dirn=(0, -1)), .3, 'max', reverse=True) or -1) for t in TB3 for u in (0.5, 2, 4, 6, REL))

    def relatch_b(u=0.3, wt=0.03):
        def build():
            bolt = B('bolt', (0, +1)); [bolt.guide((t, d), (nt, 0)) for t, d, nt in bolt_contacts(u)]
            return M(bolt).spring(bolt, (TBOLT, 0), (0, Sb(0) - wt)).actuator(bolt, (TBOLT, 0), (0, -1))
        return build
    relatch = api.solve(relatch_b(), .3, 'max')

    def insert_b(mu, u):
        def build():
            bolt = B('bolt', (0, -1)); [bolt.guide((t, d), (nt, 0)) for t, d, nt in bolt_contacts(u, seated=False)]
            f = (-0.5 - 0.866 * mu, -0.866 + 0.5 * mu)
            return M(bolt).spring(bolt, (TBOLT, 0), (0, Sb(u))).actuator(bolt, (7.5, 26.5 - u), f, report_axis=(1, 0))
        return build
    ins = {mu: max((api.solve(insert_b(mu, u), mu) or 999) for u in US) + 1.0 for mu in (.2, .3)}

    F = api.fmt
    ov = {u: [(round(min(c[1] for c in btn_contacts(u) if c[0] == g[0]), 2), round(max(c[1] for c in btn_contacts(u) if c[0] == g[0]), 2))
              if any(c[0] == g[0] for c in btn_contacts(u)) else None for g in GUIDES] for u in (0.0, REL)}
    print(CONCEPT)
    print(f"spring k {k:.4f}; bolt LB {LB} -> {Sb(0):.2f}/{Sb(REL):.2f}/{Sb(STOP):.2f} N; button springs "
          + '; '.join(f"t' {t} L {L} -> {k * (FREE - L):.2f}/{k * (FREE - L + REL):.2f} N" for t, L in SPR))
    print(f"guide overlap d' at u 0: {ov[0.0]}  at release: {ov[REL]}")
    print("guide floors R_f (button skirt bottom at the stop): " + ', '.join(f"t' {g[0]:.2f} {g[1]} d' {g[2]}" for g in GUIDES))
    print(f"thumbs t' {np.round(TB3, 2)} dir (t',d') {np.round(DIR, 3)} dish {DISH}")
    print('press mu .2 (centre/-/+):', '/'.join(F(x) for x in press[.2]), f'  worst over the stroke {press_u:.2f}')
    print('press mu .3             :', '/'.join(F(x) for x in press[.3]), f'  worst over the stroke {press_u3:.2f}')
    print('return mu .3 latched    :', '/'.join(F(x) for x in ret_lat), f'  along the stroke (min) {ret_str:.2f}')
    print(f're-latch mu .3          : {relatch:.3f}')
    print(f'insertion mu .2 / .3    : {ins[.2]:.2f} / {ins[.3]:.2f}')
    api.check('PRESS-MU02', max(max(x or 999 for x in press[.2]), press_u), 'worst thumb, at release and along the stroke')
    api.check('PRESS-MU03', max(max(x or 999 for x in press[.3]), press_u3), 'worst thumb, along the stroke')
    api.check('PRESS-MIN', press[.2][0] or 0, 'thumb at the oval centre, mu .2; lowest of the 3 thumbs %.2f' % min(x or 0 for x in press[.2]))
    api.check('RETURN', min(min(x or -1 for x in ret_lat), ret_str), 'latched and along the stroke')
    api.check('RELATCH', relatch)
    api.check('INSERT', ins[.3], 'mu .3, LP peak + 1 N plug friction')
    marg = [L - STOP - SOLID for t, L in SPR] + [LB - STOP - SOLID]
    api.check('SPRING-SOLID', min(marg), 'button ' + '/'.join(f'{m:.2f}' for m in marg[:-1]) + f' bolt {marg[-1]:.2f} (solid %.2f)' % SOLID)

    def l25(tb):
        def build():
            btn = B('button', (0, -1)); [btn.guide((t, d), (nt, 0)) for t, d, nt in L25]
            return M(btn).spring(btn, (-2.0, 0), (0, 1.38)).actuator(btn, (tb, 0), (0, -1))
        return build
    r25 = [api.solve(l25(t), .3, 'max', reverse=True) for t in (-22.0, -27.0, -17.0)]
    print('lane 25 layout (known FAIL) return mu .3', '/'.join(F(x) for x in r25))
    api.rep.control('lane 25 layout return (known JAM) judged by RETURN', 'FAIL' if all(x is None or x < 1.5 for x in r25) else 'PASS',
                    'reproduces l25/design2.log')
