#!/usr/bin/env python3
"""carmount ROUND 4: seat-out 20 mm beams (D-cm-009 item 2). Paper beam model, ESTIMATE spans (13 car shells).
Two 20 mm tubes carry the chair, one under each bolt column (x +-45), printed saddle clamps at the bolts,
printed end shoes on the ledges. Checks orientation (front-to-back vs side-to-side), section (PVC alone and options),
load cases, and gives the per-bolt vertical stiffness k_v that feeds the wobble model (r4_wobble.py).

Load cases (same design loads as reviews 1-3, rule = allowable / stress >= 2.0):
  LC1 850 N down (4 x 212.5 at the bolts).
  LC2 1.4 kN forward hard stop. NEW in round 4: the overturning couple is carried in the beam, not only the 850 N.
      Chair+child CG 201 above the chair underside (+12 deck) -> about the chair's front edge (y -82) the rear bolts pull
      up 2 x 1,062 N (review 2/3 used 1,084) and the front edge pushes down 2 x 1,062 + 255 N. Push 700 N per tube axial.
  Hot (60 C car in the sun): PVC allowable x0.6 and E 2,400 (ESTIMATE; PVC-U Vicat ~80 C).
Spans: front-to-back = opening_L + 20 (shoe centres on the 0.8 in ledges); side-to-side = opening_W + 20.
Positions (front-to-back): chair rear edge 15 mm in front of the rear support; rear row +55.5, front row +143.4,
front edge bearing +192 (the front saddles are 80 mm long and reach under the chair's front edge).
Controls: C1 review-1 PVC 20 rail, 850 N, span 320, cross-car, cold -> must reproduce 0.86 (red).
          C2 a PVC tube with zero load must give an infinite margin; a 10x load must fail (instrument sees load).
          C3 deflection formula vs closed form PL^3/48EI for a centre load (must match to 1e-6).
usage: python3 r4_beam.py  (writes r4_beam.json)"""
import json, math
import numpy as np

IN = 25.4
E_ = json.load(open('docs/design/onshape-notes/addons/carmount/r1/research/cars/estimates/estimates.json'))


def tube_I(do, di): return math.pi / 64 * (do ** 4 - di ** 4)


# name: list of (E cold, E hot, I, c (outer fibre), allow cold, allow hot, label)
PVC = (3000., 2400., tube_I(20, 16), 10., 45., 27., 'PVC 20x2')
SECTIONS = {
    'pvc': [PVC],
    'pvc_dowel16': [PVC, (12000., 11000., tube_I(16, 0), 8., 50., 45., 'beech dowel 16')],
    'pvc_cf16': [PVC, (110000., 105000., tube_I(16, 14), 8., 400., 360., 'carbon tube 16x14 (pultruded)')],
    'pvc_al16': [PVC, (69000., 68000., tube_I(16, 13), 8., 110., 100., 'aluminium tube 16x1.5')],
    'al20': [(69000., 68000., tube_I(20, 16), 10., 110., 100., 'aluminium tube 20x2')],
    'steel20': [(205000., 205000., tube_I(20, 16), 10., 235., 235., 'steel tube 20x2')],
    'pvc_x2': [PVC, PVC],
    'steel20sq': [(205000., 205000., (20 ** 4 - 16 ** 4) / 12, 10., 235., 235., 'steel square tube 20x20x2')],
    'al20sq': [(69000., 68000., (20 ** 4 - 16 ** 4) / 12, 10., 110., 100., 'aluminium square tube 20x20x2')],
}
LABEL = {'pvc': '20 mm PVC alone', 'pvc_dowel16': 'PVC + 16 mm wood dowel inside', 'pvc_cf16': 'PVC + 16 mm carbon tube inside',
         'pvc_al16': 'PVC + 16 mm aluminium tube inside', 'al20': '20 mm aluminium tube instead', 'steel20': '20 mm steel tube instead', 'pvc_x2': '2 PVC tubes side by side per side',
         'steel20sq': '20x20 steel square tube instead', 'al20sq': '20x20 aluminium square tube instead'}


def EI(sec, hot): return sum((s[1] if hot else s[0]) * s[2] for s in sec)


def margin(sec, M, hot):
    k = M / EI(sec, hot)            # curvature
    return min((s[5] if hot else s[4]) / max((s[1] if hot else s[0]) * k * s[3], 1e-12) for s in sec)


def moments(L, loads):
    """simply supported, loads [(a, F down)], returns max |M|"""
    Rb = sum(F * a for a, F in loads) / L; Ra = sum(F for _, F in loads) - Rb
    xs = np.linspace(0, L, 2001); M = Ra * xs
    for a, F in loads: M = M - F * np.clip(xs - a, 0, None)
    return float(np.abs(M).max())


def defl(L, loads, x, ei):
    d = 0.0
    for a, F in loads:
        b = L - a
        if x <= a: d += F * b * x * (L * L - b * b - x * x) / (6 * L * ei)
        else: d += F * a * (L - x) * (2 * L * x - x * x - a * a) / (6 * L * ei)
    return d


S0 = 15.0; RR, FR, FE = S0 + 55.5, S0 + 143.4, S0 + 192.0


def k_bolt(L, ei, k_shoe=400.0):
    """per-bolt vertical stiffness for the two rocking modes; shoes as springs (ESTIMATE 400 N/mm each end)."""
    P = 100.0
    # lateral rocking: both bolts of one tube move the same way
    ld = [(RR, P), (FR, P)]
    dl = [defl(L, ld, x, ei) for x in (RR, FR)]
    Rb = P * (RR + FR) / L; Ra = 2 * P - Rb
    sh = [(Ra / k_shoe) * (1 - x / L) + (Rb / k_shoe) * (x / L) for x in (RR, FR)]
    k_lat = P / np.mean([a + b for a, b in zip(dl, sh)])
    # fore-aft rocking: rear up, front down
    ld = [(RR, -P), (FR, P)]
    dl = [abs(defl(L, ld, x, ei)) for x in (RR, FR)]
    k_fa = P / np.mean(dl)
    return float(k_lat), float(k_fa)


def run():
    out = {'sections': {k: [s[6] for s in v] for k, v in SECTIONS.items()}, 'cars': {}, 'summary': {}}
    # controls
    c1 = 45.0 / (212 * (160 - 45) / 464.0)
    m_c1 = margin([PVC], moments(320, [(115, 212), (205, 212)]), hot=False)
    c2a = margin([PVC], 0.0, False); c2b = margin([PVC], 10 * moments(320, [(115, 212), (205, 212)]), False)
    ei = EI([PVC], False); c3 = defl(300, [(150, 100)], 150, ei) - 100 * 300 ** 3 / (48 * ei)
    out['controls'] = dict(C1_review1_pvc_320=round(m_c1, 2), C1_review1_value=round(c1, 2), C2_zero=('inf' if c2a > 1e6 else c2a),
                           C2_tenx=round(c2b, 3), C3_formula_err=c3)
    print(f'C1 review-1 PVC rail span 320, 850 N: model {m_c1:.2f} (review 1: 0.86) -> {"RED ok" if m_c1 < 2 and abs(m_c1-0.86) < 0.02 else "MISMATCH"}')
    print(f'C2 zero load margin {"inf" if c2a > 1e6 else c2a}; 10x load {c2b:.3f} -> {"RED ok" if c2b < 1 else "NOT RED"}')
    print(f'C3 deflection formula error {c3:.2e} mm')
    rows = []
    for cid, e in E_.items():
        sr = e['seat_removed']; Lfa = sr['opening_L']['v'] * IN + 20; Lx = sr['opening_W']['v'] * IN + 20
        for orient, L in (('front-to-back', Lfa), ('side-to-side', Lx)):
            for key, sec in SECTIONS.items():
                if orient == 'front-to-back':
                    lc1 = moments(L, [(RR, 212.5), (FR, 212.5)])
                    lc2 = moments(L, [(RR, -1062.0), (FE, 1062.0 + 127.5)])
                    hz = 0.0
                else:   # tube under each bolt row, loads at x +-45 about the centre; push 2 x 350 horizontal per tube
                    a1, a2 = L / 2 - 45, L / 2 + 45
                    lc1 = moments(L, [(a1, 212.5), (a2, 212.5)])
                    lc2 = moments(L, [(a1, 1062.0 + 64), (a2, 1062.0 + 64)])     # front-row tube (the edge bears on it)
                    hz = moments(L, [(a1, 350.0), (a2, 350.0)])
                    lc2 = math.hypot(lc2, hz)
                m1c, m1h = margin(sec, lc1, False), margin(sec, lc1, True)
                m2c, m2h = margin(sec, lc2, False), margin(sec, lc2, True)
                kl, kf = k_bolt(Lfa, EI(sec, True)) if orient == 'front-to-back' else (None, None)
                # Euler, pinned, full span, 700 N per tube (front-to-back only; side-to-side takes push in bending)
                pcr = math.pi ** 2 * EI(sec, True) / L ** 2
                rows.append(dict(car=cid, orient=orient, sec=key, span=round(L), lc1_cold=round(m1c, 2), lc1_hot=round(m1h, 2),
                                 lc2_cold=round(m2c, 2), lc2_hot=round(m2h, 2), buckle=round(pcr / 700, 2) if orient == 'front-to-back' else None,
                                 k_lat=None if kl is None else round(kl), k_fa=None if kf is None else round(kf)))
    out['rows'] = rows
    print('\nWorst over 13 cars (spans front-to-back %d..%d, side-to-side %d..%d mm):' % (
        min(r['span'] for r in rows if r['orient'] == 'front-to-back'), max(r['span'] for r in rows if r['orient'] == 'front-to-back'),
        min(r['span'] for r in rows if r['orient'] == 'side-to-side'), max(r['span'] for r in rows if r['orient'] == 'side-to-side')))
    print(f"{'orientation':14s} {'section':34s} {'850N cold':>9s} {'850N hot':>8s} {'stop cold':>9s} {'stop hot':>8s} {'buckle':>6s} {'k_lat':>6s} {'k_fa':>6s}  verdict")
    for orient in ('front-to-back', 'side-to-side'):
        for key in SECTIONS:
            s = [r for r in rows if r['orient'] == orient and r['sec'] == key]
            w = {k: min(r[k] for r in s) for k in ('lc1_cold', 'lc1_hot', 'lc2_cold', 'lc2_hot')}
            b = min(r['buckle'] for r in s) if orient == 'front-to-back' else None
            kl = min(r['k_lat'] for r in s) if orient == 'front-to-back' else None
            kf = min(r['k_fa'] for r in s) if orient == 'front-to-back' else None
            ok = min(w.values()) >= 2 and (b is None or b >= 2)
            out['summary'][f'{orient}|{key}'] = dict(w, buckle=b, k_lat=kl, k_fa=kf, PASS=ok, label=LABEL[key])
            print(f"{orient:14s} {LABEL[key]:34s} {w['lc1_cold']:9.2f} {w['lc1_hot']:8.2f} {w['lc2_cold']:9.2f} {w['lc2_hot']:8.2f} "
                  f"{(b if b is not None else float('nan')):6.2f} {(kl or 0):6.0f} {(kf or 0):6.0f}  {'PASS' if ok else 'FAIL'}")
    # how many PVC tubes in parallel would be needed (front-to-back, hot, stop case)
    w = min(r['lc2_hot'] for r in rows if r['orient'] == 'front-to-back' and r['sec'] == 'pvc')
    out['pvc_tubes_needed_per_side'] = math.ceil(2.0 / w)
    print(f'\nPVC alone, front-to-back, worst hard-stop hot margin {w:.2f}: {math.ceil(2.0 / w)} tubes per side would be needed (side by side, sharing).')
    # regression: the round-3 bridge base keel ribs (10 x 70 PETG, in-layer 40 x hot 1/3) under the same stop case
    rib = [(1., 1., 10 * 70 ** 3 / 12, 35., 40., 40 / 3, 'PETG rib 10x70')]
    m3 = min(margin(rib, moments(L, [(L / 2 - 45, 1062.), (L / 2 + 45, 1062.)]), True) for L in (420.,))
    out['round3_ribs_stop_hot'] = round(m3, 2)
    print(f'Regression: round-3 bridge-base rib 10x70 under the same hard-stop uplift (span 420, hot): {m3:.2f} (round 3 checked 850 N only: 2.44)')
    json.dump(out, open('r4_beam.json', 'w'), indent=0)
    return out


if __name__ == '__main__':
    run()
