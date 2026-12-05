#!/usr/bin/env python3
"""carmount ROUND 3: second height (lego riser) from legroom and dash, 13 ESTIMATE shells, per-car wedge (R2A family).
Riser r added under the wedge (mode A: DECK_A = 20 + r; mode B: DECK_B = 20 + r). For each r and angle: cars whose
straight legs clear the dash (wheel off), cars with knee >= 25 to the wheel (wheel on), hip_back range, seat rise.
Control C8: r = 0 reproduces r3_fit.log (mode A 20 deg legs 4/13, mode B 30 deg hip +8..+51)."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../review2/proofs'))
import fit_review2 as F
res = {}
for r in (0, 20, 40, 60, 80, 100):
    F.DECK_A, F.DECK_B = 20.0 + r, 20.0 + r
    rows = F.sweep(40.0)
    # re-reference to the r=0 mode-A 0 deg pose: sweep references its own mode-A 0 pose, so add r to seat_rise
    for mode in 'AB':
        for deg in (0, 10, 20, 30):
            s = [x for x in rows if x['fam'] == 'R2A' and x['mode'] == mode and x['deg'] == deg]
            k = f'r{r}_{mode}_{deg}'
            res[k] = dict(legs=sum(x['leg'] >= 300 for x in s), knee_ok=sum(x['knee_wheel'] >= 25 for x in s),
                          worst_leg=round(min(x['leg'] for x in s)), hip=(round(min(x['hip_back'] for x in s)), round(max(x['hip_back'] for x in s))),
                          rise=(round(min(x['seat_rise'] for x in s)) + r, round(max(x['seat_rise'] for x in s)) + r),
                          legs_by_class={c: bool(x['leg'] >= 300) for c, x in ((x['car'], x) for x in s)})
            print(k, {kk: v for kk, v in res[k].items() if kk != 'legs_by_class'})
json.dump(res, open('r3_riser.json', 'w'), indent=0)
print('C8 r0 A20 legs', res['r0_A_20']['legs'], '(r3_fit 4) ; r0 B30 hip', res['r0_B_30']['hip'], '(r3_fit 8..51)')
