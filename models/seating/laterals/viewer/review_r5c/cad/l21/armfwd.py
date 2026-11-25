# lane 21: the arm's (and tenon fuse's) first-gives for FORWARD (-y) loads with the SAME method as the r5b 570 N sideways value
# (review_r5/cad/strength_r5b/sf_r5b.py arm_sf: analytic rounded-rect sections 22 x 31/30 at u 0.3..L, Tsai-Hill X by layer angle,
# Kt 1.55 at the root, S 22; tenon_sf for the fuse), all 8 arm/kit/pad configs, at the pad centre (lean) AND the pad corners.
# Also re-derives the lateral lean / corner values (must reproduce 1.90 / 1.24) as the method check.
# usage: ~/go-baby-go-core/models/seating/laterals/viewer/.venv/bin/python l21/armfwd.py
import os, sys, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
SB = os.path.abspath(os.path.join(H, '..', '..', '..', 'review_r5', 'cad', 'strength_r5b'))
os.chdir(SB); sys.argv = ['x', 'zero']
g = {'__name__': 'x'}; exec(open('sf_r5b.py').read().split("if __name__ == '__main__':")[0], g)
L, np_ = g['L'], g['np']; P = 300.0
def loads(vec, where):
    S = []
    for cfg in g['CONFIGS']:
        pts = L.pad_points(*cfg)
        for Pw in ([pts['centre']] if where == 'centre' else pts['corners']):
            S.append((f'{where}', cfg, Pw, np.array(vec, float)))
    return S
out = {}
for name, vec in (('lateral +x', [P, 0, 0]), ('inward -x', [-P, 0, 0]), ('forward -y', [0, -P, 0]), ('back +y', [0, P, 0]), ('up +z', [0, 0, P]), ('down -z', [0, 0, -P])):
    for where in ('centre', 'corners'):
        Ls = loads(vec, where)
        arm = {}
        for a in ('S', 'L'): arm.update({(a,) + k: v for k, v in g['arm_sf'](a, Ls).items()})
        ten = g['tenon_sf'](Ls)
        ka = min(arm, key=arm.get); kt = min(ten, key=ten.get)
        out[f'{name} {where}'] = dict(arm_sf=round(arm[ka], 3), arm_N=round(P * arm[ka]), arm_at=f'arm {ka[0]} u {ka[1]}',
                                       fuse_sf=round(ten[kt], 3), fuse_N=round(P * ten[kt]), fuse_at=kt[0])
        o = out[f'{name} {where}']
        print(f"{name:11s} {where:8s} arm SF {o['arm_sf']:.2f} = {o['arm_N']:4d} N ({o['arm_at']}) | tenon fuse SF {o['fuse_sf']:.2f} = {o['fuse_N']:4d} N ({o['fuse_at']})", flush=True)
json.dump(out, open(os.path.join(H, 'armfwd.json'), 'w'), indent=1)
