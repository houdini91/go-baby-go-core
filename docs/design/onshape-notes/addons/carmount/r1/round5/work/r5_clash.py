#!/usr/bin/env python3
"""round 5 clash check on the page-8 concept meshes (Jeep, ESTIMATE car shell), 0 deg and 30 deg.
 - every new printed part vs the car-ready chair and the car, seat in (with back key / wedge) and seat out (with wedge)
 - the back key vs the chair along the refit path: chair lifted 0..150 mm along its own back plane (rail slides off)
 NEGATIVE CONTROLS: (1) the same key vs TODAY's base (no rail) must clash; (2) the spool keys vs today's base must clash.
usage: <venv python> r5_clash.py -> r5_clash.json"""
import importlib.util, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('b8', os.path.join(HERE, '../../page8/work/build8.py'))
B8 = importlib.util.module_from_spec(spec); spec.loader.exec_module(B8)
P, B7 = B8.P, B8.B7
B8.load_chair8(); P.add('nut_m6', P.nut(), 'screw')
cid, title = P.CARS['M']; C = B7.ctx_for('M', cid, title)


def man(name, M): return B7.xform(P.from_tm(P.MESHES[name]), np.array(M).reshape(4, 4).T)


NEW = ('bwedge', 'spool', 'strip', 'link', 'pad', 'shoe')
out = {}
for mode in ('A', 'B'):
    for th in (0, 30):
        insts, M, meta = (B7.seat_in if mode == 'A' else B7.seat_out)(C, th, back=True)
        chair = [man(i['mesh'], i['m']) for i in insts if i['group'] == 'chair']
        car = [man(i['mesh'], i['m']) for i in insts if i['group'] in ('car', 'seat')]
        new = [(i['mesh'], man(i['mesh'], i['m'])) for i in insts if i['group'] in NEW]
        hits = []
        for n, g in new:
            for lbl, others in (('chair', chair), ('car', car)):
                v = sum((g ^ o).volume() for o in others)
                if v > 1.0: hits.append((n, lbl, round(v, 1)))
        out[f'seat {"in" if mode == "A" else "out"} {th} deg'] = dict(clashes_over_1mm3=hits or 'NONE', back=dict((k, meta[k]) for k in ('extra', 'rim_s', 'key', 'tongue') if k in meta))
        if mode == 'A':
            wedge = [g for n, g in new if n.startswith('bwedge')][0]
            # refit path: chair moved along its back plane (up), wedge fixed
            up = M[:3, :3] @ np.array([0, 0.0875, 1.0]); up /= np.linalg.norm(up)
            path = []
            for s in (0, 25, 50, 75, 100, 150):
                Tm = np.eye(4); Tm[:3, 3] = up * s
                v = sum((wedge ^ B7.xform(c, Tm)).volume() for c in chair); path.append((s, round(v, 1)))
            out[f'seat in {th} deg refit path (mm lifted, key-vs-chair mm3)'] = path
            M0 = np.array([i['m'] for i in insts if i['mesh'] == 'chair_base'][0])
            v0 = (wedge ^ man('chair0_base', M0)).volume()
            out[f'CONTROL seat in {th} deg: key vs TODAY\'s base (must be > 50 mm3, RED)'] = dict(mm3=round(v0, 1), ok=bool(v0 > 50))
            if th == 0:
                keys = [g for n, g in new if n.startswith('skey')]
                vk = sum((k ^ man('chair0_base', M0)).volume() for k in keys); vk1 = sum((k ^ c).volume() for k in keys for c in chair)
                out['spool keys vs car-ready base mm3'] = round(vk1, 1)
                out['CONTROL spool keys vs TODAY\'s base (must be > 50 mm3, RED)'] = dict(mm3=round(vk, 1), ok=bool(vk > 50))
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, 'r5_clash.json'), 'w'), indent=1)
