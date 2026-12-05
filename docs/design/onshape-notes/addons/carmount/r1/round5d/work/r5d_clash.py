#!/usr/bin/env python3
"""round 5d clash check (APPROXIMATE concept meshes, ESTIMATE car shells): Jeep (M) at 0/10/20/30 deg and the narrowest car
(S, 401 mm) at 0/30 deg, seat out. Every new or moved part vs the chair (car-ready base), the car, the tubes, the bridge and
the end shoes; the chair vs the car and the tubes. Intersection volume in mm3 (manifold3d), 0.5 mm3 noise floor.
NEGATIVE CONTROLS (must clash): NC1 saddle 2 mm low (sits into the tubes); NC2 saddle keys vs TODAY's base (no sockets);
NC3 the bridge put back ON TOP of the rear beam (page-8 place) vs the saddle.
usage: <venv python> r5d_clash.py -> r5d_clash.json/.log"""
import json, numpy as np
import build5d as B
P, B7 = B.P, B.B7
B.B8.load_chair8()
LOG, OUT = [], {}
def log(s=''): print(s); LOG.append(s)
def man(i): return B7.xform(P.from_tm(P.MESHES[i['mesh']]), np.array(i['m']).reshape(4, 4).T)
def vol(a, b): return float((a ^ b).volume())
NOISE = 0.5
for key, angles in (('M', (0, 10, 20, 30)), ('S', (0, 30))):
    C = B.ctx(key)
    for th in angles:
        A, M, meta = B.seat_out5d(C, th, labels=False, tag=f'{key}_{th}_c')
        grp = {}
        for i in A: grp.setdefault(i['group'], []).append(man(i))
        def U(gs): 
            out = None
            for g in gs:
                for m in grp.get(g, []): out = m if out is None else out + m
            return out
        chair, car, tube, bridge, shoe, saddle = U(['chair']), U(['car']), U(['tube']), U(['bridge']), U(['shoe']), U(['saddle'])
        bolts = U(['m6'])
        r = {'saddle-chair': vol(saddle, chair), 'saddle-car': vol(saddle, car), 'saddle-tubes': vol(saddle, tube),
             'saddle-bridge': vol(saddle, bridge), 'saddle-shoes': vol(saddle, shoe), 'bridge-car': vol(bridge, car),
             'bridge-shoes': vol(bridge, shoe), 'chair-car': vol(chair, car), 'chair-tubes': vol(chair, tube + bridge),
             'M6 bolts-car': vol(bolts, car)}
        bad = {k: round(v, 1) for k, v in r.items() if v > NOISE}
        log(f'{key} {th:>2} deg: ' + ('all 0' if not bad else str(bad)) + f'   (lift {meta["lift"]} mm, front edge y {meta["front_edge_y"]}, fits {meta["fits"]})')
        OUT[f'{key}_{th}'] = dict(hits={k: round(v, 2) for k, v in r.items()}, lift=meta['lift'])
        if key == 'M' and th in (0, 30):
            nc1 = vol(saddle.translate((0, 0, -2.0)), tube)
            base0 = B7.xform(P.from_tm(P.MESHES['chair0_base']), M)
            nc2 = vol(saddle, base0)
            Lw = B.layout(C, th)
            br_top = B7.xform(B7.altube(300), B.T(0, Lw['yr'], Lw['zt']))
            nc3 = vol(saddle, br_top)
            log(f'   NC1 saddle 2 mm low vs tubes: {nc1:.0f} | NC2 keys vs today\'s base: {nc2:.0f} | NC3 bridge on top of the rear beam vs saddle: {nc3:.0f}  (all must be > 0)')
            OUT[f'{key}_{th}']['controls'] = dict(nc1=round(nc1), nc2=round(nc2), nc3=round(nc3), ok=bool(nc1 > NOISE and nc2 > NOISE and nc3 > NOISE))
json.dump(OUT, open('r5d_clash.json', 'w'), indent=1); open('r5d_clash.log', 'w').write('\n'.join(LOG) + '\n')
