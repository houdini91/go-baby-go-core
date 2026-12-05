#!/usr/bin/env python3
"""ACCESS review numbers (ESTIMATE): reuses round9hinge/work/hinge9.py swing() (read-only, exec'd) for the vertical tool room
at the rear station with the chair swung up, plus side gaps and the lock-bolt tool radius from the l62 chair mesh.
Tools: L-key/T20 L-key (needs 45 mm vertical: short leg + screw), 100 mm driver + hand (200), 150 mm driver + hand (250),
drill + hole saw (260). Writes access9.json."""
import json, math, os, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '../../round9hinge/work/hinge9.py')).read()
head = src.split('# ---------------- 1. strength')[0]
sw = src.split('# ---------------- 2. swing clearance ----------------')[1].split("print('\\n== 2 swing")[0]
ns = {'__file__': os.path.join(HERE, '../../round9hinge/work/hinge9.py')}
exec(head, ns); exec(sw, ns)
cars = ns['cars']; swing = ns['swing']; P = ns['P']
TOOLS = {'lkey': 45, 'drv100': 200, 'drv150': 250, 'holesaw': 260}
CARS = ['pw_jeep_wrangler_12v', 'pw_lightning_mcqueen_12v', 'costway_mercedes_amg_cla45_12v', 'pp_jd_gator_xuv_12v']
out = {'swing': {}, 'side': {}, 'lock': {}}
for k in CARS:
    for th in (0, 30):
        r = {t: swing(cars[k], th, 0, tool=L) for t, L in TOOLS.items()}
        out['swing'][f'{k}|{th}'] = {t: dict(a_tool=v['a_tool'], a_hit=v['a_hit']) for t, v in r.items()}
        print(k[:24].ljust(24), th, {t: (v['a_tool'], v['a_hit']) for t, v in r.items()})
# control: a 600 mm tool must never fit before the hit
c = swing(cars['pw_jeep_wrangler_12v'], 0, 0, tool=600); out['control_600'] = dict(a_tool=c['a_tool'], a_hit=c['a_hit'])
print('CONTROL 600 mm tool Jeep 0:', c['a_tool'], c['a_hit'])
# side room: car inner half width minus chair half width (arm rests 165) and minus the runner ear (85.6)
for k in CARS:
    W = cars[k]['width']['v'] * 25.4; sw_ = cars[k]['sidewall_above_seat']['v'] * 25.4
    out['side'][k] = dict(W=round(W), side_gap_chair=round(W / 2 - 165), side_gap_ear=round(W / 2 - 85.6), wall_above_seat=round(sw_))
    print(k, out['side'][k])
# lock bolt (x 45, y 54.5): radial room to the chair (arm rest, back) by height above the counterbore
pts = P[(P[:, 2] > 20) & (P[:, 2] < 260)]
for zlo, zhi in ((20, 60), (60, 120), (120, 200), (200, 260)):
    s = pts[(pts[:, 2] >= zlo) & (pts[:, 2] < zhi)]
    r = np.hypot(s[:, 0] - 45, s[:, 1] - 54.5)
    out['lock'][f'{zlo}-{zhi}'] = round(float(r.min()), 1)
# control: the same probe at the chair centre must report more room than at x 45
s = pts[(pts[:, 2] >= 60) & (pts[:, 2] < 200)]; out['lock_control_x0'] = round(float(np.hypot(s[:, 0], s[:, 1] - 54.5).min()), 1)
print('lock radial room', out['lock'], 'control x0', out['lock_control_x0'])
json.dump(out, open(os.path.join(HERE, 'access9.json'), 'w'), indent=1)
