#!/usr/bin/env python3
"""round 5c back holding WITHOUT the lip, paper ESTIMATE on the r1/back basis (back/work/loads.json: worst car, hot car;
self-tapper 4.5 in ~2.5 mm PP: pull 265 N / 3, shear 338 N / 3; PETG bearing 8.33 MPa hot; need >= 2x).
The page-8 lip sat on the seat-back top and took the key's DOWNWARD (along the seat back) load in bearing. Now:
  - key -> seat back: the 3 self-tappers in SHEAR, at the same time as the wobble PULL (interaction (P/Pc)^2 + (V/Vc)^2 <= 1);
  - chair -> key: the T key in the rail (fore-aft, page 8) and the FRONT LOCK M5 along the rail (up / down).
Downward load: no number in r1/back for it; ESTIMATE = the wobble load 85 N acting down the seat back (a child sliding /
bouncing on a reclined back), conservative; braking 73 N likewise. Hard stop 879 N: INFO, the back is a fuse (round 4)."""
import json, os
L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../back/work/loads.json')))
W, Bk, H = L['F']['W'][1], L['F']['B'][1], L['F']['H'][1]
PULL1, SHEAR1, PETG = 265.0 / 3, 338.0 / 3, 8.33
rows, ctrl = [], []


def r(name, m, note='', control=None):
    v = 'PASS' if m >= 2.0 else 'FAIL'
    d = dict(item=name, margin=round(m, 2), verdict=v, note=note)
    if control: d['expect'] = control; d['ok'] = (v == control); ctrl.append(d)
    else: rows.append(d)


def inter(n, P_, V_, skin=1.0):
    return 1.0 / (((P_ / (n * PULL1 * skin)) ** 2 + (V_ / (n * SHEAR1 * skin)) ** 2) ** 0.5)


r('3 screws, wobble pull 85 N alone (page 8, unchanged)', 3 * PULL1 / W)
r('3 screws, DOWN 85 N in shear alone (was the lip)', 3 * SHEAR1 / W)
r('3 screws, wobble pull 85 N + down 85 N together (interaction)', inter(3, W, W), 'governing')
r('3 screws, braking pull 73 N + down 73 N together', inter(3, Bk, Bk))
lock_brg_floor = 5.0 * 10.0 * PETG          # M5 shank bearing on the 10 mm rail floor (slot side)
lock_brg_nut = 8.0 * 4.0 * PETG             # nut flat bearing in its pocket (key)
lock_thread = 0.6 * 3.14159 * 4.2 * 4.0 * 0.6 * 520   # steel nut threads (not limiting)
r('front lock: M5 bearing on the rail floor, chair-vs-key 85 N along the rail', lock_brg_floor / W)
r('front lock: nut bearing in the key pocket, 85 N along the rail', lock_brg_nut / W)
ring = 3.14159 * 9.2 * 3.6 * 5.0            # nut pulling through the 3.6 mm of key behind it (d 2.6 -> -1), shear 5 MPa hot
r('front lock: nut pull-through the key (chair lifting off the key, 85 N) ', ring / W)
r('chair lifting off with the bottom M6 out (hand-held step): lock alone, 85 N', min(lock_brg_floor, lock_brg_nut, ring) / W)
rows.append(dict(item=f'hard stop {H:.0f} N on 3 screws (INFO: fuse; the bottom holds alone >= 2.2x)', margin=round(3 * PULL1 / H, 2), verdict='INFO (fuse)'))
r('CONTROL 2 screws, pull + down together', inter(2, W, W), control='FAIL')
r('CONTROL 3 screws in 1.5 mm skin, pull + down together', inter(3, W, W, 1.5 / 2.5), control='FAIL')
r('CONTROL undersized lock: M3 shank on a 6 mm floor, 85 N', 3.0 * 6.0 * PETG / W, control='FAIL')
r('REPRO r1/back (a) 3 screws wobble (was 3.13x)', 3 * PULL1 / W, control='PASS')
for x in rows: print(f"{x['item']:<95} {x['margin']:6.2f} {x['verdict']}")
print('--- controls')
for x in ctrl: print(f"{x['item']:<95} {x['margin']:6.2f} {x['verdict']} expect {x['expect']} {'OK' if x['ok'] else 'BLIND'}")
json.dump(dict(loads=dict(wobble=W, brake=Bk, hard=H), rows=rows, controls=ctrl), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'holding5c.json'), 'w'), indent=1)
