"""r5c Concept A, the CHOSEN two-part latch (lane 26 final.py), rebuilt on the generic forces.py model.

Known results this must reproduce (cad/l26/final.log and cad/l26/validate.log, 25 Nov):
  press mu .2 (thumb t' -22 / -27 / -17)  8.20 / 10.02 / 6.94      press mu .3  9.62 / 12.95 / 7.65
  return mu .3 latched                    2.69 / 2.03 / 3.59       return along the stroke (min) 2.06
  re-latch mu .3                          1.86                     insertion (+1 N plug friction) mu .2 3.74 / mu .3 5.00
  spring margins to solid: bolt 8.90, button 1.40
Known FAIL (the lane 25 layout, button only, l25 contacts, Sb 5.20 / return 1.38): press mu .2 10.21 / 13.45 / 8.23, return JAM.
Coordinates: (t', d') of the r5c S frame. The button and the bolt retract along -d'.
"""
import numpy as np
CONCEPT = 'r5c two-part bolt + button (lane 26)'
REL, STOP = 8.3, 8.9
TB3 = (-22.0, -27.0, -17.0)                       # thumb: cap centre and +-5
TS, LC, LB, TC, TBOLT = -23.5, 14.5, 22.0, -2.0, 3.4

REAL = [(-29.0, d, +1.0) for d in np.linspace(13.06, 17.5, 5)] + [(-21.0, d, -1.0) for d in np.linspace(7.66, 18.0, 5)]   # l26/sweep4.py
L25 = [(-29.0, d, +1.0) for d in np.linspace(10.4, 17.5, 5)] + [(-21.0, d, -1.0) for d in np.linspace(10.4, 18.0, 5)]


def bolt_contacts(u, seated=True):
    """l26/twopart.py: bolt t'-faces in the plug channel d' [3.7, 19.5] (+ the socket pocket [19.85, 27.85] when seated)."""
    lo, hi = 12.9 - u, 27.85 - u; C = []
    for a, b in ((3.7, 19.5),) + (((19.85, 27.85),) if seated else ()):
        s, e = max(lo, a), min(hi, b)
        if e > s:
            for d in (s, e): C += [(-2.0, d, +1.0), (8.8, d, -1.0)]
    return C


def run(api):
    B, M = api.Body, api.Mech
    spring = api.use_spring(api.Spring('MW OD 6 x 0.35 x 45, 10 active, closed ends', 0.35, 6.0, 10, 45.0,
                                       source='music wire, G 79 GPa (lane 26 final.py)'))
    k = spring.k
    Sb = lambda u: k * (spring.free - LB + u); Sc = lambda s: k * (spring.free - LC + s)

    def pair(tb, sc, sb, u, contacts=REAL):
        def build():
            btn = B('button', (0, -1)); [btn.guide((t, d), (nt, 0)) for t, d, nt in contacts]
            bolt = B('bolt', (0, -1)); [bolt.guide((t, d), (nt, 0)) for t, d, nt in bolt_contacts(u)]
            m = M(btn, bolt).link(btn, bolt, (TC, 0), (0, -1)).spring(btn, (TS, 0), (0, sc)).spring(bolt, (TBOLT, 0), (0, sb))
            return m.actuator(btn, (tb, 0), (0, -1))
        return build

    press = {mu: [api.solve(pair(t, Sc(REL), Sb(REL), REL), mu) for t in TB3] for mu in (.2, .3)}
    ret_lat = [api.solve(pair(t, Sc(0), Sb(0), 0.0), .3, 'max', reverse=True) for t in TB3]
    ret_str = min((api.solve(pair(t, Sc(u), Sb(u), u), .3, 'max', reverse=True) or -1) for t in TB3 for u in (0.5, 2, 4, 6, REL))

    def relatch_b(u=0.3, wt=0.03):
        def build():
            bolt = B('bolt', (0, +1)); [bolt.guide((t, d), (nt, 0)) for t, d, nt in bolt_contacts(u)]
            return M(bolt).spring(bolt, (TBOLT, 0), (0, Sb(0) - wt)).actuator(bolt, (TBOLT, 0), (0, -1))
        return build
    relatch = api.solve(relatch_b(), .3, 'max')

    def insert_b(mu, u, lead=(7.5, 26.5)):
        def build():
            bolt = B('bolt', (0, -1)); [bolt.guide((t, d), (nt, 0)) for t, d, nt in bolt_contacts(u, seated=False)]
            f = (-0.5 - 0.866 * mu, -0.866 + 0.5 * mu)                       # the lip's push on the 30 deg lead-in, friction included
            return M(bolt).spring(bolt, (TBOLT, 0), (0, Sb(u))).actuator(bolt, (lead[0], lead[1] - u), f, report_axis=(1, 0))
        return build
    ins = {mu: max((api.solve(insert_b(mu, u), mu) or 999) for u in (0, 2, 4, 6, REL)) + 1.0 for mu in (.2, .3)}   # +1 N plug friction

    F = api.fmt
    print(f'spring k {k:.4f} N/mm, solid {spring.solid:.2f}; bolt {Sb(0):.2f}/{Sb(REL):.2f}/{Sb(STOP):.2f} N, button {Sc(0):.2f}/{Sc(REL):.2f}/{Sc(STOP):.2f} N')
    print('press mu .2 (thumb -22/-27/-17):', '/'.join(F(x) for x in press[.2]), '  lane 26:   8.20 /  10.02 /   6.94')
    print('press mu .3                    :', '/'.join(F(x) for x in press[.3]), '  lane 26:   9.62 /  12.95 /   7.65')
    print('return mu .3 latched           :', '/'.join(F(x) for x in ret_lat), '  lane 26:   2.69 /   2.03 /   3.59')
    print(f'return along the stroke (min)  : {ret_str:.2f}   lane 26: 2.06')
    print(f're-latch mu .3                 : {relatch:.2f}   lane 26: 1.86')
    print(f"insertion mu .2 / .3           : {ins[.2]:.2f} / {ins[.3]:.2f}   lane 26: 3.74 / 5.00")
    api.check('PRESS-MU02', max(press[.2]), 'worst of thumb -22/-27/-17')
    api.check('PRESS-MU03', max(press[.3]), 'worst of thumb -22/-27/-17')
    api.check('PRESS-MIN', press[.2][0], 'thumb at the cap centre')
    api.check('RETURN', min(min(ret_lat), ret_str), 'latched and along the stroke')
    api.check('RELATCH', relatch)
    api.check('INSERT', ins[.3], 'mu .3, LP peak + 1 N plug friction')
    api.check('SPRING-SOLID', min(LB - STOP - spring.solid, LC - STOP - spring.solid), 'bolt / button spring at the stop')

    # Known FAIL kept as a reproduced reference (lane 25 two-part, button only): its return jams.
    def l25(tb, S, mode, rev):
        def build():
            btn = B('button', (0, -1)); [btn.guide((t, d), (nt, 0)) for t, d, nt in L25]
            return M(btn).spring(btn, (-2.0, 0), (0, S)).actuator(btn, (tb, 0), (0, -1))
        return build
    p25 = [api.solve(l25(t, 5.20, 'min', False), .2) for t in TB3]
    r25 = [api.solve(l25(t, 1.38, 'max', True), .3, 'max', reverse=True) for t in TB3]
    print('lane 25 layout (known FAIL): press mu .2', '/'.join(F(x) for x in p25), ' lane 25: 10.21/13.45/8.23 ; return mu .3',
          '/'.join(F(x) for x in r25), ' lane 25: JAM/JAM/JAM')
    api.rep.control('lane 25 layout return (known JAM) judged by RETURN', 'FAIL' if all(x is None or x < 1.5 for x in r25) else 'PASS',
                    'reproduces l25/design2.log')
