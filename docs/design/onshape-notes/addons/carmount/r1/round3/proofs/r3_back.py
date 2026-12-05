#!/usr/bin/env python3
"""carmount ROUND 3: back strap geometry + loads, 13 ESTIMATE shells, mode A/B, R2A (per-car wedge) and R2B (generic wedge).
Back strap = 2 printed straps, pinned at the chair's B296 pair (or B373 if B296 is below the car's top edge) and at a
foot pad on the car. Pinned both ends -> carries only axial load -> angle needs NO adjustment, only LENGTH (hole row).
Foot point (car-fixed): mode A = rear face of the car seat back (wall + TSB 40), 30 below its top;
                        mode B = on the rear deck, 30 behind the body edge, on its top surface.
Reports per car/mode/family: strap length at 0/10/20/30, spread (-> hole row needed), and whether B296 is above the top edge.
Load: worst-case 'sole rear tie' = 1.4 kN forward at the CG, 275 N weight, chair pivots on its front-bottom corner, strap
pulls along its own line. (The base is designed to carry 100 %; this is the bound if the rear base bolts were gone.)
Control C6: a foot point exactly at the R2A rim contact must give 0.0 spread (review 2 W2); C7: a foot 100 mm lower must
give a non-zero spread (instrument can see a change)."""
import os, sys, json, math
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../review2/proofs'))
import fit_review2 as F
F.DECK_A, F.DECK_B = 20.0, 20.0
B373 = np.array([110 + 0.0875 * 373, 373.])
FRONT = np.array([-140., 0.]); W = 275.0; FF = 1400.0
rows = []; c6 = 0.0; c7 = 0.0
for cid, e, modes in F.cars(40.0):
    for mode, car in modes.items():
        rimc = np.array([car.wall_y(car.rim), car.rim])
        foot = rimc + (np.array([40.0, -30.0]) if mode == 'A' else np.array([30.0, 0.0]))
        for fam, pl in (('R2A', F.place_rimrest), ('R2B', F.place_low)):
            L = []; above = []; Ls = []; L7 = []; loads = []
            for th in (0, 10, 20, 30):
                R, t = pl(th, car)
                p = R @ F.B296 + t; q = R @ B373 + t
                pick = p if p[1] > car.rim + 15 else q
                above.append(round(float(p[1] - car.rim)))
                L.append(float(np.linalg.norm(pick - foot)))
                Ls.append(float(np.linalg.norm(R @ F.B296 + t - np.array([car.wall_y(car.rim) - F.JAW, car.rim]))))
                L7.append(float(np.linalg.norm(R @ F.B296 + t - (foot + np.array([0, -100])))))
                cg = R @ F.CG + t; fr = R @ FRONT + t
                u = (foot - pick) / np.linalg.norm(foot - pick)
                M = FF * (cg[1] - fr[1]) - W * (cg[0] - fr[0]) * -1  # fwd force about the front corner minus weight restoring
                r = pick - fr; arm = abs(r[0] * u[1] - r[1] * u[0])
                loads.append(round(max(M, 0) / arm / 2))  # per strap
            rows.append(dict(car=cid, mode=mode, fam=fam, L=[round(x) for x in L], spread=round(max(L) - min(L)),
                             b296_above_top=above, sole_tie_N_per_strap=loads))
            if fam == 'R2A': c6 = max(c6, max(Ls) - min(Ls)); c7 = max(c7, max(L7) - min(L7))
json.dump(dict(rows=rows, C6_rimcontact_spread=round(c6, 2), C7_lowfoot_spread=round(c7, 1)), open('r3_back.json', 'w'), indent=0)
print('C6 strap anchored AT the rim contact, R2A: spread %.2f mm (must be ~0, W2)' % c6, 'RED' if c6 < 0.5 else 'NOT RED')
print('C7 foot 100 lower, R2A: spread %.1f mm (must be > 5)' % c7, 'RED' if c7 > 5 else 'NOT RED')
for fam in ('R2A', 'R2B'):
    for mode in 'AB':
        s = [r for r in rows if r['fam'] == fam and r['mode'] == mode]
        print(fam, mode, 'strap length %d..%d, spread over 4 angles %d..%d mm; B296 below top+15 in %d cars at some angle; sole-tie N/strap %d..%d (0..30)' % (
            min(min(r['L']) for r in s), max(max(r['L']) for r in s), min(r['spread'] for r in s), max(r['spread'] for r in s),
            sum(min(r['b296_above_top']) < 15 for r in s),
            min(min(r['sole_tie_N_per_strap']) for r in s), max(max(r['sole_tie_N_per_strap']) for r in s)))
for r in rows:
    if r['car'] in F.PICK.values(): print(r)
