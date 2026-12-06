#!/usr/bin/env python3
"""Review1 fit / legroom sweep (side section, x = 0). Plain 2D kinematics of the rigid chair, ESTIMATE car shells.

Frame: chair_facts (mm, -Y front, Z up). Car frame: z 0 = the deck the chair underside sits on at 0 deg; the car rear wall
follows the chair back rear plane (y = 110 + 0.0875 z) up to its rim at height h_w. The chair back may not cross that wall
below the rim. Per car class (S/M/L, ID r1 envelope, ESTIMATE) and per angle, each GEOMETRY FAMILY places the tilted chair:
  F0  r1 baseline: pivot = chair rear-bottom edge, deck stays at z 0, chair slides forward until the back clears the rim.
  F1  rim pivot: back rests on the wall rim (contact at the rim height), i.e. rotate about the rim; underside rear lifts.
  F2  drop-in: back on the rim, rear-bottom edge LOWERED into the seat-out cavity (z_rb = -50 / -100).
  F3  raise:  back on the rim, rear-bottom edge RAISED (z_rb = +50 / +100), or free above the rim.
Leg margin = straight-leg length available from the hip minus the 5y P95 need (630), capped at +300 (= clear over the dash).
Outputs per pose: hip shift (+ = rearward), seat (hip) rise, head-top position vs rim, straight-leg reach margin to a 45 deg
toe board / dash (wheel off), knee-to-wheel-rim clearance (wheel on, bent knee), CG for the tip check.
Child: 5y P95 (worst legroom). Hip joint (20, 85), knee centre (-250, 65), shank+heel 320 + 40 heel radius, calf r 45,
head top (55, 663), head r 75: ESTIMATES from chair_facts / anthro_calc (BKL 382).
Negative controls (must be red): (C1) the F0 pose WITHOUT its forward slide must report wall intrusion > 0;
(C2) a 250 mm cockpit closed by a vertical 700 mm front wall must give a negative leg margin at every angle and family.
"""
import json, math, sys
import numpy as np

CARS = {  # ESTIMATE (ID r1 html.py envelope + my dash guesses); cock = wall foot to footwell front, floor = footwell drop
    'S': dict(wall=220, cock=400, floor=80, dash=200, cav=60),
    'M': dict(wall=265, cock=480, floor=100, dash=230, cav=100),
    'L': dict(wall=310, cock=560, floor=120, dash=260, cav=140),
}
HIP = np.array([20., 85.]); KNEE = np.array([-250., 65.]); SHANK = 320 + 40; CALF = 45
HEAD = np.array([60., 588.]); HEAD_R = 75; CG = np.array([-50., 201.])
BACK = lambda s: np.array([110 + 0.0875 * s, s])   # chair back rear plane, chair frame
RB = BACK(0.0)
SLOPE = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0   # toe board rise per mm forward: 1.0 = 45 deg (default), 1e6 = vertical front wall (worst)

def rot(th):  # backward tilt: top goes +y
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
    return np.array([[c, s], [-s, c]])

def wall_y(z): return 110 + 0.0875 * z

def intrusion(R, t, hw):
    """max distance the back rear plane sits behind the wall, over car heights 0..hw"""
    worst = 0.0
    for s in np.linspace(0, 391, 400):
        p = R @ BACK(s) + t
        if 0 <= p[1] <= hw: worst = max(worst, p[0] - wall_y(p[1]))
    return worst

def place_on_rim(th, hw, z_rb):
    """rotate, then translate so the rear-bottom edge is at height z_rb and the back line touches the rim corner"""
    R = rot(th); rim = np.array([wall_y(hw), hw])
    if z_rb >= hw:  # whole chair above the rim: free; cap the rear-bottom edge at the wall line + 0 (no rear-deck credit)
        t = np.array([wall_y(hw) - (R @ RB)[0], z_rb - (R @ RB)[1]]); return R, t
    d = R @ np.array([0.0875, 1.0]); d /= np.linalg.norm(d)        # back line direction after rotation
    k = (hw - z_rb) / d[1]                                          # distance along the back from RB to rim height
    rb = rim - k * d                                                # RB in car frame
    return R, rb - R @ RB

def place_f0(th, hw):
    R = rot(th); t = -(R @ RB) + RB                                 # pivot about RB, RB stays put
    need = intrusion(R, t, hw); return R, t - np.array([need, 0]), need

def evaluate(R, t, car):
    hip = R @ HIP + t; knee = R @ KNEE + t; head = R @ HEAD + t; cg = R @ CG + t
    u = (knee - hip) / np.linalg.norm(knee - hip)
    yb = wall_y(0) - car['cock']                                    # footwell front at floor
    # toe board: from (yb, -floor) rising 45 deg forward (-y) to the dash top, then the dash top runs forward (wheel off)
    def board_z(y):
        if y > yb: return -car['floor']
        return min(car['dash'], -car['floor'] + (yb - y) * SLOPE)
    reach = None                                                    # walk the WHOLE leg from the hip (thigh + shank)
    for L in np.arange(0, 1200, 2.0):
        p = hip + u * L; lowest = p[1] - CALF
        if lowest < board_z(p[0]) and p[0] < yb + 1: reach = L; break
    reach = 1200 if reach is None else reach
    need = np.linalg.norm(KNEE - HIP) + SHANK
    wheel = np.array([yb + 150, car['dash'] + 40])                  # wheel rim bottom, ESTIMATE
    kw = np.linalg.norm(knee - wheel) - CALF - 25
    return dict(hip_back=float(round(hip[0] - HIP[0], 1)), hip_up=float(round(hip[1] - HIP[1], 1)),
                leg_margin=float(round(min(reach - need, 300), 1)), knee_wheel=float(round(kw, 1)),
                head_top_y=float(round(head[0], 0)), head_top_z=float(round(head[1] + HEAD_R, 0)),
                cg=[float(round(cg[0])), float(round(cg[1]))], rb=[float(round((R @ RB + t)[0])), float(round((R @ RB + t)[1]))])

out = {'rows': [], 'controls': {}}
print(f"{'car':3s} {'fam':10s} {'deg':>3s} {'hipBack':>7s} {'hipUp':>6s} {'legMgn':>7s} {'kneeWhl':>7s} {'headTop(y,z)':>13s} {'RB(y,z)':>11s} intr")
for cn, car in CARS.items():
    for th in (0, 10, 20, 30):
        fams = []
        R, t, need = place_f0(th, car['wall']); fams.append(('F0 r1', R, t))
        # F1: contact at the rim height -> rotate about the rim corner
        R1 = rot(th); rim = np.array([wall_y(car['wall']), car['wall']]); s_c = car['wall']
        t1 = rim - R1 @ BACK(s_c); fams.append(('F1 rim', R1, t1))
        for z in (-50, -100):
            if -z <= car['cav']: fams.append((f'F2 drop{z}',) + place_on_rim(th, car['wall'], z))
        for z in (50, 100):
            fams.append((f'F3 raise+{z}',) + place_on_rim(th, car['wall'], z))
        for name, R, t in fams:
            e = evaluate(R, t, car); intr = intrusion(R, t, car['wall'])
            e.update(car=cn, fam=name, deg=th, intrusion=float(round(intr, 1))); out['rows'].append(e)
            print(f"{cn:3s} {name:12s} {th:3d} {e['hip_back']:7.0f} {e['hip_up']:6.0f} {e['leg_margin']:7.0f} {e['knee_wheel']:7.0f} {e['head_top_y']:6.0f},{e['head_top_z']:4.0f} {e['rb'][0]:6.0f},{e['rb'][1]:4.0f} {intr:4.1f}")
# controls
R = rot(30); t = -(R @ RB) + RB; c1 = intrusion(R, t, CARS['M']['wall'])
out['controls']['C1_unshifted_F0_30deg_M_intrusion_mm'] = float(round(c1, 1))
bad = dict(wall=265, cock=250, floor=100, dash=700, cav=100)
global_slope = SLOPE; SLOPE = 1e6
c2 = [evaluate(*place_on_rim(th, 265, z), bad)['leg_margin'] for th in (0, 10, 20, 30) for z in (-50, 0, 50)]
SLOPE = global_slope
out['controls']['C2_tiny_cockpit_max_leg_margin'] = float(max(c2))
ok1, ok2 = c1 > 0, max(c2) < 0
print(f"CONTROL C1 unshifted F0 30deg M: intrusion {c1:.1f} mm -> {'RED (ok)' if ok1 else 'NOT RED: UNDETERMINED'}")
print(f"CONTROL C2 250 cockpit / vertical 700 wall: best leg margin {max(c2):.0f} -> {'RED (ok)' if ok2 else 'NOT RED: UNDETERMINED'}")
out['controls_red'] = bool(ok1 and ok2)
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'fit_legroom.json', 'w'), indent=1)
