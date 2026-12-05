#!/usr/bin/env python3
"""round 5b back holding, paper ESTIMATE, same basis as r1/back (loads.json worst car; thread strip 5 MPa hot in ~2.5 mm PP,
which gave 265 N for 3 x 4.5 mm screws = 88 N per screw; M5 well nut 200 N assumed, no supplier figure). Need >= 2x.
PP bearing (sideways) at 60 C: 15 MPa ESTIMATE. Chair side: printed washer 16 x 24 on the 20 mm PETG wall, bearing 8.33 MPa hot."""
import json, os
L = dict(wobble=85.0, brake=73.0, side=70.0, hard=879.0)
PULL_SCREW, PULL_WELL, PP_BRG, PETG_BRG = 265.0 / 3, 200.0, 15.0, 8.33
rows, ctrl = [], []


def r(name, cap, load, note='', control=None):
    m = cap / load; v = 'PASS' if m >= 2.0 else 'FAIL'
    d = dict(item=name, capacity_N=round(cap), load_N=load, margin=round(m, 2), verdict=v, note=note)
    if control: d['expect'] = control; d['ok'] = (v == control); ctrl.append(d)
    else: rows.append(d)


r('2 self-tapping 4.5 screws, pull-out, wobble 85 N', 2 * PULL_SCREW, L['wobble'], 'default')
r('2 self-tapping 4.5 screws, pull-out, braking 73 N', 2 * PULL_SCREW, L['brake'])
r('2 screws in PP, sideways 70 N (bearing 2 x 4.5 x 2.5)', 2 * 4.5 * 2.5 * PP_BRG, L['side'], 'pad friction ignored')
r('4 screws (2nd pair where it fits), wobble 85 N', 4 * PULL_SCREW, L['wobble'])
r('2 M5 well nuts (alternative, needs ~16 mm free behind the skin), wobble 85 N', 2 * PULL_WELL, L['wobble'])
r('chair side: printed washer 16 x 24 bearing on the wall, wobble 85 N', 2 * (16 * 24 - 16 * 5.3) * PETG_BRG, L['wobble'])
r('pad: 2 screws clamp the pad, sideways 70 N, pad slots bearing (2 x 4.5 x pad 4 min)', 2 * 4.5 * 4 * PETG_BRG, L['side'])
d = dict(item='hard stop 879 N on 2 screws (INFO: the back is a fuse; the bottom holds the hard stop alone >= 2.2x)', capacity_N=round(2 * PULL_SCREW),
         load_N=L['hard'], margin=round(2 * PULL_SCREW / L['hard'], 2), verdict='INFO (fuse)'); rows.append(d)
r('CONTROL 1 screw, wobble', PULL_SCREW, L['wobble'], control='FAIL')
r('CONTROL 2 screws in 1.5 mm skin, wobble', 2 * PULL_SCREW * 1.5 / 2.5, L['wobble'], control='FAIL')
r('REPRO r1/back (a) 3 screws, wobble (was 3.1x)', 3 * PULL_SCREW, L['wobble'], control='PASS')
for x in rows: print(f"{x['item']:<100} {x['margin']:6.2f} {x['verdict']}")
print('--- controls')
for x in ctrl: print(f"{x['item']:<100} {x['margin']:6.2f} {x['verdict']} expect {x['expect']} {'OK' if x['ok'] else 'BLIND'}")
json.dump(dict(rows=rows, controls=ctrl), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'holding.json'), 'w'), indent=1)
