#!/usr/bin/env python3
"""carmount r1/back: gap between the chair's rear M5 holes and the car seat-back face, per car x mode x tilt.
Re-uses the round-4 pose (review-2 place_low, round-4 decks + strip lift). ESTIMATE car shells. Frame: chair mm,
car z 0 = old seat top, +y rearward. Seat-back face raked 5 deg (review-2 assumption), JAW 0 (chair touches the face).
Outputs per hole: car height, height below the rim (>0 = the hole faces the seat back), gap along the chair-back normal.
Control G1: at 0 deg every hole below the rim must have gap 0 (+-0.5). Control G2: a chair rotated 30 deg about the rim
contact with NO slide must intrude (negative gap) -> shows the gap sign is live."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../review2/proofs'))
import fit_review2 as F
F.JAW = 0.0
DECK = {'A': 3.0, 'B': -12.0}
HOLES = {'z231': 231.0, 'z296': 296.0, 'z373': 373.0}
STRIP_MIN = 12.0

def pt(R, t, y, z): return R @ np.array([y, z]) + t

def run():
    rows = []
    for cid, e, modes in F.cars(40.0):
        for mode, car in modes.items():
            car.zu = car.zu - (F.DECK_A if mode == 'A' else (F.LEDGE + F.DECK_B)) + (DECK['A'] if mode == 'A' else F.LEDGE + 20 + DECK['B'])
            for th in (0, 10, 20, 30):
                R, t = F.place_low(th, car)
                if th:
                    rear = pt(R, t, 54.5, 0)[1] - car.zu; lift = max(0.0, STRIP_MIN - rear)
                    t = t + np.array([0, lift]); R, t2 = R, t
                    t = t - np.array([F.intrusion(R, t, car), 0])
                rc = np.linalg.solve(R, np.array([car.wall_y(car.rim), car.rim]) - t)   # rim corner in chair frame
                s_rim = float(rc[1]); dz = 0
                n = R @ np.array([1.0, 0.0])          # chair-back outward normal (rearward)
                for h, z in HOLES.items():
                    p = pt(R, t, 110 + 0.0875 * z, z)
                    below = car.rim - p[1]
                    # gap along the chair normal to the wall face y = wall_y(z)
                    # solve p + s n on the wall: p_y + s n_y = wy0 + 0.0875 (p_z + s n_z - zu)
                    s = (car.wall_y(p[1]) - p[0]) / (n[0] - 0.0875 * n[1])
                    hit_z = p[1] + s * n[1]
                    rows.append(dict(car=cid, mode=mode, deg=th, hole=h, z=round(float(p[1]), 1), below_rim=round(float(below), 1),
                                     gap=round(float(s), 1), hit_below_rim=round(float(car.rim - hit_z), 1), rim=round(car.rim, 1), s_rim=round(s_rim, 1)))
    return rows

if __name__ == '__main__':
    rows = run()
    g1 = max(abs(r['gap']) for r in rows if r['deg'] == 0 and r['below_rim'] > 0)
    print(f'G1 control 0 deg max |gap| below rim = {g1:.2f} -> {"OK" if g1 < 0.5 else "RED (model wrong)"}')
    car = list(F.cars(40.0))[1][2]['A']; R = F.rot(30)
    t = np.array([car.wall_y(car.zu), car.zu]) - R @ F.RB; g2 = -F.intrusion(R, t, car)
    print(f'G2 control: 30 deg, no slide: gap {g2:.1f} -> {"RED ok" if g2 < 0 else "NOT RED"}')
    for mode in 'AB':
        for h in HOLES:
            for th in (0, 10, 20, 30):
                s = [r for r in rows if r['mode'] == mode and r['hole'] == h and r['deg'] == th]
                ok = [r for r in s if r['hit_below_rim'] >= 15]     # fastener lands >= 15 below the rim edge
                gaps = [r['gap'] for r in ok]
                print(mode, h, f'{th:2d}', f'lands on face {len(ok):2d}/{len(s)}',
                      f'gap {min(gaps):5.1f}..{max(gaps):5.1f}' if gaps else 'gap  -')
    import collections
    for mode in 'AB':
        for th in (0, 10, 20, 30):
            sr = sorted({(r['car'], r['s_rim']) for r in rows if r['mode'] == mode and r['deg'] == th}, key=lambda x: x[1])
            print('rim on chair back', mode, th, 'chair z', sr[0][1], '..', sr[-1][1])
    for th in (10, 20, 30):
        print(f'wedge gap at d below the rim, {th} deg: d20 {20*math.tan(math.radians(th)):.1f}  d40 {40*math.tan(math.radians(th)):.1f}  d60 {60*math.tan(math.radians(th)):.1f}')
    json.dump(rows, open(os.path.join(os.path.dirname(__file__), 'gap.json'), 'w'), indent=0)
