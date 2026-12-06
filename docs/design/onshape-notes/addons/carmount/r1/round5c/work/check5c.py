#!/usr/bin/env python3
"""round 5c CLASH + LIFT-OFF on the page-10 concept meshes (Jeep, ESTIMATE car shell), seat in / out, 0 and 30 deg.
 - new parts (key, slider, lock screw, nut, self-tappers) vs the car-ready chair and the car  (> 1 mm3 = hit)
 - LIFT-OFF: the chair moved up its own back plane by h; key vs the chair's rail envelope -> the smallest h with 0 overlap
   is the lift needed; also the lifted chair vs the car (new contact only, vs h = 0).
 NEGATIVE CONTROLS (must be RED): key vs TODAY's base (no rail); lock screw vs TODAY's base (no slot);
   key vs rail envelope at h = 0 (must be engaged); chair lifted only 30 mm must still hold the key."""
import importlib.util, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('b10', os.path.join(HERE, '../../page10/work/build10.py'))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
P, B7, C5 = B.P, B.B7, B.C5
B.load_chair10(); P.add('nut_m6', P.nut(), 'screw')
cid, title = P.CARS['M']; C = B7.ctx_for('M', cid, title)


def man(name, M): return B7.xform(P.from_tm(P.MESHES[name]), np.array(M).reshape(4, 4).T)


NEW = ('bwedge', 'block', 'bscrew')
out = {}
for mode in ('A', 'B'):
    for th in (0, 30):
        insts, M, meta = (B7.seat_in if mode == 'A' else B7.seat_out)(C, th, back=True)
        tag = f'seat {"in" if mode == "A" else "out"} {th} deg'
        chair = [man(i['mesh'], i['m']) for i in insts if i['group'] == 'chair']
        car = [man(i['mesh'], i['m']) for i in insts if i['group'] in ('car', 'seat')]
        new = [(i['mesh'], i['group'], man(i['mesh'], i['m'])) for i in insts if i['group'] in NEW]
        hits = []
        for n, gname, g in new:
            for lbl, others in (('chair', chair), ('car', car)):
                if gname == 'bscrew' and lbl == 'car': continue      # self-tappers go INTO the seat back by design
                v = sum((g ^ o).volume() for o in others)
                if v > 1.0: hits.append((n, lbl, round(v, 1)))
        keyg = [g for n, gn, g in new if n.startswith('bkey')][0]
        lockg = [g for n, gn, g in new if n.startswith('lock_')][0]
        M0 = np.array([i['m'] for i in insts if i['mesh'] == 'chair_base'][0])
        base0 = man('chair0_base', M0)
        rail = B7.xform(C5.CM.rail_tool(), M)
        up = M[:3, :3] @ np.array([0, 0.0875, 1.0]); up /= np.linalg.norm(up)
        path = []; lift = None
        car_u = sum(c.volume() for c in car)
        base_car = sum((c ^ o).volume() for c in chair for o in car)
        for h in list(range(0, 160, 2)):
            Tm = np.eye(4); Tm[:3, 3] = up * h
            v = (keyg ^ B7.xform(rail, Tm)).volume()
            vc = sum((keyg ^ B7.xform(c, Tm)).volume() for c in chair)
            if h % 10 == 0 or v < 1.0:
                cc = sum((B7.xform(c, Tm) ^ o).volume() for c in chair for o in car) - base_car
                path.append((h, round(v, 1), round(vc, 1), round(cc, 1)))
            if v < 1.0 and lift is None: lift = h
            if lift is not None and h >= lift + 4: break
        out[tag] = dict(clashes_over_1mm3=hits or 'NONE', back=meta,
                        lift_needed_mm=lift, key_length=62,
                        path='(h mm, key in rail envelope mm3, key vs chair mm3, chair vs car new mm3)', samples=path)
        v0 = (keyg ^ base0).volume(); vl = (lockg ^ base0).volume()
        Tm = np.eye(4); Tm[:3, 3] = up * 30; v30 = (keyg ^ B7.xform(rail, Tm)).volume()
        out[f'CONTROLS {tag}'] = {'key vs TODAY base (RED > 50)': dict(mm3=round(v0, 1), ok=bool(v0 > 50)),
                                  'lock screw vs TODAY base (RED > 20)': dict(mm3=round(vl, 1), ok=bool(vl > 20)),
                                  'key engaged at h 0 (RED > 1000)': dict(mm3=round(path[0][1], 1), ok=bool(path[0][1] > 1000)),
                                  'key still in rail at h 30 (RED > 100)': dict(mm3=round(v30, 1), ok=bool(v30 > 100))}
        print(tag, json.dumps(out[tag]['clashes_over_1mm3']), 'lift', lift, meta['key'], out[f'CONTROLS {tag}'], flush=True)
json.dump(out, open(os.path.join(HERE, 'check5c.json'), 'w'), indent=1)
