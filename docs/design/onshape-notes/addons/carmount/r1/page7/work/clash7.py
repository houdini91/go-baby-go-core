#!/usr/bin/env python3
"""page 7 clash check (concept meshes): every seat-out ladder part vs the chair and the car shell, Jeep, 0 deg and 30 deg.
Negative control: the rear beam moved 20 mm back into the rear wall must clash."""
import importlib.util, os, sys, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('b7', os.path.join(HERE, 'build7.py')); B7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(B7)
P = B7.P
P.load_chair(); P.add('nut_m6', P.nut(), 'screw')
cid, title = P.CARS['M']; C = B7.ctx_for('M', cid, title)
def man(name, M): return P.from_tm(B7.MESHES[name]).transform(P.m34(np.array(M).reshape(4, 4).T)) if False else B7.xform(P.from_tm(B7.MESHES[name]), np.array(M).reshape(4, 4).T)
out = {}
for th in (0, 30):
    insts, _, meta = B7.seat_out(C, th)
    chair = [man(i['mesh'], i['m']) for i in insts if i['group'] == 'chair']
    car = [man(i['mesh'], i['m']) for i in insts if i['group'] == 'car']
    new = [(i['mesh'], man(i['mesh'], i['m'])) for i in insts if i['group'] in ('tube', 'link', 'pad', 'shoe', 'strip')]
    worst = []
    for n, g in new:
        for lbl, others in (('chair', chair), ('car', car)):
            v = sum((g ^ o).volume() for o in others)
            if v > 1.0: worst.append((n, lbl, round(v, 1)))
    # part vs part (printed vs alu), excluding designed contact
    for a in range(len(new)):
        for b in range(a + 1, len(new)):
            v = (new[a][1] ^ new[b][1]).volume()
            if v > 1.0: worst.append((new[a][0], new[b][0], round(v, 1)))
    out[th] = worst
    print(f'th {th}: zc {meta["zc"]} yf {meta["yf"]} yr {meta["yr"]}  clashes > 1 mm3:', worst or 'NONE')
# negative control: rear tube 20 mm into the rear wall
ins, _, meta = B7.seat_out(C, 0)
car = [man(i['mesh'], i['m']) for i in ins if i['group'] == 'car']
t = B7.xform(P.from_tm(B7.MESHES['altube_M']), B7.T(0, meta['yr'] - 20 - 15, meta['zc'] - 68))
v = sum((t ^ o).volume() for o in car); print('NEG CONTROL rear tube 35 mm back (must be > 0):', round(v, 1), 'RED' if v > 1 else 'BLIND')
