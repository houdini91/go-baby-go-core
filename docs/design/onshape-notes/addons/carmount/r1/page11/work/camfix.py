"""page11 camera / cut / hide overrides on the generated sc/*/assets/scenes.json (render tuning only)."""
import json, glob, os
def load(c): p = f'sc/{c}/assets/scenes.json'; return p, json.load(open(p))
def inst_center(J, cfg, grp):
    # translation of the first chair inst = chair pose; use it to place targets in car coords
    for i in J['configs'][cfg]['insts']:
        if i['group'] == grp: m = i['m']; return m
def chairM(J, cfg):
    import numpy as np
    for i in J['configs'][cfg]['insts']:
        if i['mesh'] == 'chair_base': return np.array(i['m']).reshape(4, 4).T
def P(M, p):
    import numpy as np
    return (M @ np.array([p[0], p[1], p[2], 1.0]))[:3].round(1).tolist()
LOW = [-1.0, 0.5, 0.1]
SEATCUT = {'groups': ['car', 'seat'], 'plane': [1, 0, 0, 80]}
fix = {}
def setshot(cfg, name, **o):
    p, J = load(cfg); M = chairM(J, cfg); sh = J['shots'][name]['o']
    for k, v in o.items():
        if callable(v): v = v(M)
        if v is None: sh.pop(k, None)
        else: sh[k] = v
    json.dump(J, open(p, 'w'))
setshot('hero', 'hero', camera=lambda M: [[-1.0, 0.7, 0.1], P(M, (40, -20, -10)), 720], cut=SEATCUT, hide=['m6'])
setshot('hero', 'lock', camera=lambda M: [[-1, 0.35, 0.12], P(M, (45, -30, 0)), 270])
for D in (11, 22, 44):
    setshot(f'spine{D}', f'spine{D}', camera=lambda M: [[-0.85, -0.9, 0.4], P(M, (25, 125, 80)), 520],
            cut={'groups': ['car', 'seat'], 'plane': [1, 0, 0, 0]}, hide=['spool', 'm6'])
for th in (10, 30):
    setshot(f'tilt{th}', f'tilt{th}', camera=lambda M: [[-1.0, 0.45, 0.12], P(M, (45, 10, 20)), 900], cut=SEATCUT, hide=['m6'])
setshot('extras', 'extras_rubber', camera=lambda M: [[-1, 0.25, 0.08], P(M, (45, 40, -10)), 430], cut=SEATCUT, hide=['chair', 'spine', 'bscrew', 'fscrew'])
setshot('extras', 'extras_foot', hide=['chair', 'runner', 'spool', 'rubber', 'm6'])
setshot('cutseat', 'cutseat', camera=lambda M: [[-1.0, -0.2, 0.25], P(M, (45, 60, 40)), 850], cut=SEATCUT, hide=['m6'])
setshot('after', 'after', camera=lambda M: [[-1.0, 0.7, 0.1], P(M, (40, -20, -10)), 720], cut=SEATCUT, hide=['m6'])
for i in ('i1', 'i2', 'i7'):
    setshot('install', i, camera=lambda M: [[-1.0, 0.55, 0.28], P(M, (45, 40, 40)), 1050], cut=SEATCUT)
for i in ('i4', 'i5', 'i6'):
    setshot('install', i, camera=lambda M: [[-1.0, 0.45, 0.45], P(M, (30, 60, 20)), 800], cut=SEATCUT)
setshot('install', 'i3', camera=lambda M: [[-1, 0.15, 0.12], P(M, (0, 125, 80)), 430])
print('ok')
