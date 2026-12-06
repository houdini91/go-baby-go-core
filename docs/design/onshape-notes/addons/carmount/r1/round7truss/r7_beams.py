#!/usr/bin/env python3
"""carmount ROUND 7 side-question (lead/owner): single beams that are easy to cut at home. Same round6pvc model
(r6pvc_checks.py exec'd read-only up to its layout loop): free span (r4c layout 2) and 'feet + bridge' (plain feet, best foot x),
wall/ledge span s = Wc/2 - 10, 13 ESTIMATE cars, worst car, need >= 2.0. Rectangular sections: corner fibre Mv/Wv + Mh/Wh
(r4c rule); round: hypot. Allowables are strengths at 60 C (wood: wet + hot, see ALLOW_NOTE). usage: python3 r7_beams.py"""
import json, math
R1 = 'docs/design/onshape-notes/addons/carmount/r1'
HERE = R1 + '/round7truss/'
src = open(R1 + '/round6pvc/r6pvc_checks.py').read(); G = {'__name__': 'r6'}
exec(src[:src.index('rows = []')], G)
CAR, k_of, free_span, feet_case, mmax, beam_loads = G['CAR'], G['k_of'], G['free_span'], G['feet_case'], G['mmax'], G['beam_loads']
LOG = []
def log(s=''): print(s); LOG.append(s)

def mymarg(sec, Mv, Mh):
    if 'Wv' in sec:
        s = abs(Mv) / sec['Wv'] + abs(Mh) / sec['Wh']; return sec['allow'] / s if s > 1e-12 else 99.
    M = math.hypot(Mv, Mh); return sec['allow'] * sec['W'] / M if M > 1e-9 else 99.
G['marg'] = mymarg                       # free_span / feet_case look marg up in G at call time

def rect(name, b, h, allow, rho, t=None):   # b = width (sideways, y), h = height (vertical)
    if t: A = b * h - (b - 2 * t) * (h - 2 * t); Iv = (b * h**3 - (b - 2*t) * (h - 2*t)**3) / 12; Ih = (h * b**3 - (h - 2*t) * (b - 2*t)**3) / 12
    else: A = b * h; Iv = b * h**3 / 12; Ih = h * b**3 / 12
    return dict(name=name, Wv=Iv / (h / 2), Wh=Ih / (b / 2), allow=allow, kg_m=A * rho * 1e-6, A=A)
def tube(name, do, di, allow, rho):
    I = math.pi / 64 * (do**4 - di**4); A = math.pi / 4 * (do**2 - di**2)
    return dict(name=name, W=I / (do / 2), allow=allow, kg_m=A * rho * 1e-6, A=A)
# allowables (strength at 60 C, ESTIMATE): wood EN 338 / EN 636 char. bending 30 MPa x kmod 0.7 (service class 3 wet,
# short-term) x 0.8 (60 C) = 17 MPa; plywood edgewise same 17. 6061-T6 yield 240 (r4c alu). GRP pultruded flexural 207 x 0.8
# hot = 165. Roll-wrapped CF tube 360 (r4c CF allowable; local crushing at clamps not modelled). EMT mild steel 235 (r4c steel).
ALLOW_NOTE = 'wood/ply 17 MPa = 30 char x 0.7 wet x 0.8 hot; Al 6061-T6 240; GRP 165; CF tube 360; EMT 235; PVC 27 (r6pvc)'
SECS = [rect('hardwood 40x40', 40, 40, 17., 700),
        rect('birch ply 18x80 upright', 18, 80, 17., 680),
        rect('birch ply 2x laminated 36x80', 36, 80, 17., 680),
        rect('Al 6061 25x25x2', 25, 25, 240., 2700, t=2),
        rect('Al 6061 30x30x2', 30, 30, 240., 2700, t=2),
        rect('GRP pultruded 30x30x3', 30, 30, 165., 1850, t=3),
        tube('CF roll-wrapped 30x27', 30, 27, 360., 1550),
        tube('steel EMT 3/4in (23.4x1.07)', 23.4, 23.4 - 2 * 1.07, 235., 7850),
        G['SEC'][0]]                                     # PVC 40x3 = r6pvc reference row
log('ALLOWABLES: ' + ALLOW_NOTE)
log('CONTROL r6pvc PVC 40x3 free span 8 km/h widest: %.2f (r6pvc 0.59)' % free_span(G['SEC'][0], 1.0, CAR[-1][0] / 2 - 10))
SP = [8.0, 6.0, 4.0]; FS = list(range(60, 151, 10)); rows = []
for sec in SECS:
    r = dict(name=sec['name'])
    for v in SP:
        k = k_of(v)
        r[f'free{v:.0f}'] = round(min(free_span(sec, k, Wc / 2 - 10) for Wc, Wo, _ in CAR), 2)
        r[f'feet{v:.0f}'] = round(max(min(feet_case(sec, k, Wc / 2 - 10, f, bridge=True)[0] for Wc, Wo, _ in CAR) for f in FS), 2)
    # sideways: forward load only (r6pvc free span: 1400k/4 per beam per side at x +-150), widest car, 8 km/h
    s = CAR[-1][0] / 2 - 10; Mh = mmax(2 * s, [(-150, 350.), (150, 350.)])
    r['side8'] = round(mymarg(sec, 0., Mh), 2)
    r['kg'] = (round(2 * (CAR[0][0] - 20) / 1000 * sec['kg_m'], 2), round(2 * (CAR[-1][0] - 20) / 1000 * sec['kg_m'], 2))
    rows.append(r)
    log(f"{sec['name']:30s} free 8/6/4: {r['free8']:5.2f} {r['free6']:5.2f} {r['free4']:5.2f} | feet+bridge 8/6/4: {r['feet8']:5.2f} {r['feet6']:5.2f} {r['feet4']:5.2f}"
        f" | sideways-only 8 km/h {r['side8']:5.2f} | 2 beams {r['kg'][0]:.2f}-{r['kg'][1]:.2f} kg")
json.dump(rows, open(HERE + 'r7_beams.json', 'w'), indent=1)
open(HERE + 'r7_beams.log', 'w').write('\n'.join(LOG) + '\n')
