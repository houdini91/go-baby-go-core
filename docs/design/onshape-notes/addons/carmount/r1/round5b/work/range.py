#!/usr/bin/env python3
"""round 5b RANGE: where the chair-back slot meets the car seat back / rear wall, 13 cars x seat in/out x 0/10/20/30.
Poses = page 8 (build7 pose_low / tilt_pose; seat in on the corner pads z0, seat out on the side-to-side ladder zc).
For each chair height s (chair frame, mm) along the slot line x = +-25: ray from the chair's rear face along its outward
normal to the ESTIMATE car mesh -> gap (mm, along the normal) and the car z of the hit vs the rim.
Writes range.json. ESTIMATE car shells."""
import importlib.util, json, os, sys, gc
import numpy as np, trimesh
HERE = os.path.dirname(os.path.abspath(__file__)); R1 = os.path.abspath(os.path.join(HERE, '../..'))
spec = importlib.util.spec_from_file_location('b7', os.path.join(R1, 'page7/work/build7.py'))
B7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(B7)
P = B7.P
CARS = sorted(f[:-len('_with_seat.stl')] for f in os.listdir(P.CAR_DIR + 'stl') if f.endswith('_with_seat.stl'))
SS = np.arange(0.0, 400.0, 2.0)
XS = (-25.0, 25.0)


def z0_of(d, f):
    MA0 = B7.pose_low(0, d['rim'], 0.0)
    pads = [P.apply(MA0, (x, y, 0)) for x, y in B7.PADS]
    return max(float(f(np.linspace(p[0] - 15, p[0] + 15, 7)[:, None], np.linspace(p[1] - 15, p[1] + 15, 7)[None, :]).max()) for p in pads) + 2.0


def profile(mesh, M, rim):
    R3 = M[:3, :3]; n = R3 @ np.array([0, 1.0, -0.0875]); n /= np.linalg.norm(n)
    o = np.array([P.apply(M, (x, 110 + 0.0875 * s, s)) for s in SS for x in XS])
    loc, ri, _ = mesh.ray.intersects_location(o - n * 0.5, np.tile(n, (len(o), 1)), multiple_hits=False)
    gap = np.full(len(o), np.nan); hz = np.full(len(o), np.nan)
    gap[ri] = np.einsum('ij,j->i', loc - o[ri], n); hz[ri] = loc[:, 2]
    gap = gap.reshape(len(SS), 2); hz = hz.reshape(len(SS), 2); cz = o[:, 2].reshape(len(SS), 2)
    sr = B7.rim_s(M, rim) if True else None
    return dict(gap=np.nanmax(gap, 1), hz=np.nanmax(hz, 1), cz=cz[:, 0], below=rim - np.nanmax(hz, 1))


def run():
    B7.PLATE_T = 0.0
    out = {}
    for cid in CARS:
        d = P.car_dims(cid); f = P.seat_fn(d); rim = d['rim']
        z0 = z0_of(d, f); zc = d['sh'] + 4 + 30 + 30 + B7.LINK_CAP
        for mode, zu, seat in (('A', z0, True), ('B', zc, False)):
            mesh = P.load_car(cid, seat)
            for th in (0, 10, 20, 30):
                M = B7.pose_low(0, rim, zu) if th == 0 else B7.tilt_pose(th, rim, zu)
                pr = profile(mesh, M, rim)
                out[f'{cid}|{mode}|{th}'] = dict(car=cid, name=d['name'], mode=mode, deg=th, rim=round(rim, 1), rim_s=round(B7.rim_s(M, rim), 1),
                                                 gap=[None if np.isnan(v) else round(float(v), 1) for v in pr['gap']],
                                                 below=[None if np.isnan(v) else round(float(v), 1) for v in pr['below']])
            del mesh; gc.collect()
        print(cid, {k.split('|', 1)[1]: v['rim_s'] for k, v in out.items() if k.startswith(cid)}, flush=True)
    json.dump(dict(SS=SS.tolist(), rows=out), open(os.path.join(HERE, 'range.json'), 'w'))


if __name__ == '__main__':
    run()
