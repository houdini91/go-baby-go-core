#!/usr/bin/env python3
"""carmount r1/back: load on the back fastening and margins per candidate. ESTIMATE (paper model, round-4 conventions).
Load split (round 4): the chair rocks forward about its front-bottom edge; bottom bolts give k_rot_b = k_v * S_fwd
(corner pads: S = 2(46.6^2 + 134.5^2)); the back fastening is a spring k_b at height h_b (the plate screws, ~30 mm below
the seat-back rim) -> moment share f = k_b h^2 / (k_b h^2 + k_rot_b), force on the back = f M / h_b.
Cases: W  wobble, 50 N at the headrest (h 591)             -> M 29.6 N m (round-4 limit load)
       B  service braking 0.5 g, chair + 5y P95 25.6 kg at CG z 204 -> M 25.6 N m (ESTIMATE decel)
       H  hard stop 1.4 kN (round-4 LC2): couple 2 x 1,062 N x 144.5 = 307 N m
Capacities at 60 C use round-4 rules (PP punching/shear 5 MPa hot, 10 cold; bearing 10 hot). Need: service >= 2.0.
Hard stop: the bottom alone already carries it at >= 2.20 (round 4), so the back may act as a fuse; reported, not required.
Controls: K1 k_b -> 0 gives f -> 0 (the back carries nothing); K2 a rigid back (k_b 1e6) gives f -> 1 (all of it)."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(HERE, 'gap.json')))
S_FWD = 2 * (46.6 ** 2 + 134.5 ** 2)
M = {'W': 50 * 591.0, 'B': 25.6 * 0.5 * 9.81 * 204.0, 'H': 2 * 1062 * 144.5}
D_BELOW = 30.0
def share(kb, kv, h): kr = kv * S_FWD; return kb * h * h / (kb * h * h + kr)
print('K1 f(k_b 1e-6) =', round(share(1e-6, 75, 200), 6), ' K2 f(k_b 1e6) =', round(share(1e6, 75, 200), 4))
rims = {}
for r in rows:
    if r['deg'] == 0: rims[(r['car'], r['mode'])] = r['rim'] - (3.0 if r['mode'] == 'A' else -12.0)   # rim above the chair underside
hs = {m: sorted(v - D_BELOW for (c, mm), v in rims.items() if mm == m) for m in 'AB'}
print('h_b seat in', round(min(hs['A'])), '..', round(max(hs['A'])), '; seat out', round(min(hs['B'])), '..', round(max(hs['B'])))
F = {}
for case in M:
    worst = 0; best = 1e9
    for m in 'AB':
        for h in hs[m]:
            for kb in (20, 50, 100):
                for kv in (75, 150):
                    f = share(kb, kv, h) * M[case] / h; worst = max(worst, f); best = min(best, f)
    F[case] = (best, worst); print(f'{case}: back force {best:6.0f} .. {worst:6.0f} N (pull-out, worst car / k sweep)')
# lateral: 50 N at the headrest sideways, back takes a share as shear; upper bound 50 * 591 / h_b over all screws
S_LAT = 2 * (159 ** 2 + 69 ** 2)
lat = max(kb * h * h / (kb * h * h + kv * S_LAT) * 50 * 591 / h for m in 'AB' for h in hs[m] for kb in (20, 50, 100) for kv in (75, 150))
print(f'lateral (50 N sideways at the headrest) back shear worst {lat:.0f} N')
IN = {   # per-fastener capacity at 60 C (cold in brackets), N; n = fasteners per plate
 'a self-tapper 4.5 in 2.5 PP skin': dict(n=3, pull=math.pi * 4.5 * 2.5 * 0.5 * 5, shear=4.5 * 2.5 * 10, src='thread strip pi d t 0.5 x 5 MPa (ESTIMATE)'),
 'b well nut M5 (rubber limited)': dict(n=2, pull=200.0, shear=10 * 2.5 * 10, src='no supplier pull-out data found; 200 N ESTIMATE; skin punch around bulge 589'),
 'c nylon push rivet (Essentra)': dict(n=3, pull=78 / 2.0, shear=6 * 2.5 * 10 * 0.5, src='Essentra 49/78/245 N extraction by size (dry); 78 /2 hot+moist'),
 'd zip tie, 2 holes 10 apart': dict(n=1, pull=2 * 10 * 2.5 * 5, shear=2 * 10 * 2.5 * 5, src='PP bridge 2 planes 10 x 2.5 x 5 MPa; tie 220 N not limiting'),
 'e VHB LSE 40x50 (not counted)': dict(n=1, pull=0.0, shear=0.0, src='3M: PP needs LSE tape or primer; no PP value retrieved -> 0 for design'),
}
out = {'F': F, 'cand': {}}
for k, c in IN.items():
    P = c['n'] * c['pull']; Sh = c['n'] * c['shear']
    mW = P / F['W'][1] if F['W'][1] else 0; mB = P / F['B'][1]; mH = P / F['H'][1]; mL = Sh / lat
    out['cand'][k] = dict(pull=round(P), shear=round(Sh), mW=round(mW, 2), mB=round(mB, 2), mH=round(mH, 2), mLat=round(mL, 2))
    print(f'{k:34s} pull {P:5.0f} shear {Sh:5.0f} | margin wobble {mW:4.2f} brake {mB:4.2f} lateral {mL:4.2f} hard-stop {mH:4.2f}  [{c["src"]}]')
json.dump(out, open(os.path.join(HERE, 'loads.json'), 'w'), indent=1)
