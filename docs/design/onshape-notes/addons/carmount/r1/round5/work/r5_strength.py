#!/usr/bin/env python3
"""round 5 paper strength of the INTEGRATED interfaces (ESTIMATE; same loads, allowables and margin rule as rounds
4 / 4b / 4c and r1/back: margin = allowable / stress >= 2.0, PETG HOT 60 C: bend 13.33 in-layer, 6.67 across layers,
bearing 8.33, shear 6.0 MPa).
Loads: back (r1/back loads.json, worst car): wobble 85 N, braking 73 N, sideways 70 N, hard stop 879 N (the back is a
fuse there; the bottom holds the hard stop alone). Bottom: LC2 forward 1.4 kN on the 4 bolt columns; LC3 hard stop
rear-bolt uplift 1,062 N each (round 4). Geometry: round5/work/chairmod.py (rail mouth 20, cavity 30, lip 3, key 60
long; sockets 26 x 10 x 3.5; keys 25.6 x 9.6 x 3.3) and page8/work/build8.py (clips 40 wide).
usage: python3 r5_strength.py -> r5_strength.json"""
import json, math, os
B_IN, B_X, BRG, SH = 13.33, 6.67, 8.33, 6.0
rows, ctrl = [], []


def row(name, stress, allow, note, control=False, expect=None):
    m = allow / stress
    r = dict(item=name, stress=round(stress, 2), allow=allow, margin=round(m, 2), verdict='PASS' if m >= 2.0 else 'FAIL', note=note)
    if control:
        r['expect'] = expect; r['ok'] = (r['verdict'] == expect); ctrl.append(r)
    else:
        rows.append(r)
    return m


def lip(F, L=60.0, t=3.0, arm=2.5, allow=B_IN):     # 2 lips, load per mm of key length, cantilever from the side wall
    q = F / (2 * L); return 6 * q * arm / t ** 2


# ---- back rail (chair side, base printed upright: lip bending stays inside a layer)
for nm, F in (('wobble 85 N', 85.0), ('braking 73 N', 73.0)):
    row(f'BACK rail lips, chair side, {nm} pulling the chair off the key', lip(F), B_IN, '2 lips 3 thick, 60 mm of key, arm 2.5 mm, in-layer')
row('BACK rail side walls, sideways 70 N', 70.0 / (60 * 7), BRG, 'bearing on 60 x 7 mm of wall')
row('BACK key flange (wedge side, printed on its side: across layers), wobble 85 N', lip(85.0, t=3.4, arm=2.5), B_X, 'flange 3.4 thick, overhang 4.7, across layers')
hs = row('BACK hard stop 879 N on the rail lips (INFO: the back is a fuse; the bottom holds alone >= 2.2)', lip(879.0), B_IN, 'expected below 2: same role as page 7 (back screws 0.30)')
rows[-1]['verdict'] = 'INFO (fuse)'
row('BACK base back wall with the rail, child push 300 N at z 250 (ESTIMATE load), section z 100',
    300 * 150 / 8108.0, B_IN, 'W from r5_chair_checks C4 (8,108 mm3 after vs 9,348 before; before: margin ' + f'{B_IN / (300 * 150 / 9348.0):.2f})')
row('CONTROL lip 1 mm thick, wobble 85 N', lip(85.0, t=1.0), B_IN, '', True, 'FAIL')
row('CONTROL key only 15 mm long, wobble 85 N, across layers', lip(85.0, L=15.0, t=3.4), B_X, '', True, 'FAIL')

# ---- bottom sockets
A_key = 25.6 * 3.3                      # forward bearing face per key
row('BOTTOM 4 keyed sockets alone, forward 1.4 kN', 1400 / (4 * A_key), BRG, '4 x 25.6 x 3.3 mm faces (keys fit 0.2, tighter than the bolts 0.3)')
row('BOTTOM keys + M6 shanks sharing, forward 1.4 kN', 1400 / (4 * A_key + 4 * 6 * 12.5), BRG, 'shank grip 12.5 under the counterbore (was 16)')
row('FINDING: M6 shanks alone with the 3.5 mm socket (12.5 grip), forward 1.4 kN', 1400 / (4 * 6 * 12.5), BRG, 'page 7: 16 grip 2.29 -> the socket must carry the forward load (it does, row above)')
row('BOTTOM key root shear on the spool / strip / clip, 350 N per key', 350 / (25.6 * 9.6), SH, 'key 25.6 x 9.6 base')
row('BOTTOM rear M6 head pull-through, 1,062 N, Ø20 washer, 12.5 mm left under the counterbore', 1062 / (math.pi * 20 * 12.5), SH, 'page 7: 16 mm')
row('SEAT OUT rear clip arm, 1,062 N uplift at 30.5 mm from the bridge edge, 40 x 38', 6 * 1062 * 30.5 / (40 * 38 ** 2), B_IN, 'printed on its side, in-layer')
row('SEAT OUT front clip arm, 1,189 N down (hard stop) at 31.6 mm from the beam edge, 40 x 38', 6 * 1189 * 31.6 / (40 * 38 ** 2), B_IN, 'front beam pressed down')
row('CONTROL socket only 1.5 deep (key 1.3), forward 1.4 kN', 1400 / (4 * 25.6 * 1.3), BRG, '', True, 'FAIL')
row('CONTROL rear clip arm only 20 tall', 6 * 1062 * 30.5 / (40 * 20 ** 2), B_IN, '', True, 'FAIL')
row('REPRO page 7 M6 shanks, 16 grip', 1400 / (4 * 6 * 16), BRG, 'round 4 strength_r4: 2.285', True, 'PASS')

out = dict(rows=rows, controls=ctrl)
w = max(len(r['item']) for r in rows + ctrl)
for r in rows: print(f"{r['item']:<{w}}  {r['stress']:7.2f} / {r['allow']:5.2f}  {r['margin']:6.2f}  {r['verdict']}")
print('--- controls')
for r in ctrl: print(f"{r['item']:<{w}}  {r['margin']:6.2f}  {r['verdict']} (expect {r['expect']}) {'OK' if r['ok'] else 'BLIND'}")
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r5_strength.json'), 'w'), indent=1)
