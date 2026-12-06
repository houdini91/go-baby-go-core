#!/usr/bin/env python3
"""carmount r2 MECH: per-car tilt / legroom sweep on the 13 ESTIMATE car shells (research/cars/estimates/estimates.json).

Same 2D rigid-chair kinematics and child as review1/proofs/fit_legroom.py (5y P95, ESTIMATE +-30 mm), extended to
real-car numbers (ESTIMATE +-10-15 %, see the estimates README). Frame: chair_facts mm, -Y front, Z up.
Car frame z 0 = the ORIGINAL car seat top (mode A reference); y: chair back rear plane at 0 deg in mode A = wall line.

Assumptions (all ESTIMATE, stated in proposal.md):
  deck: mode A chair underside 28 above the seat (2020 rail 20 + 8 wedge floor); mode B feet on the ledge at the old
        seat-top height (shell), chair underside 32 above it; "B-low" variant hangs the rails 40 lower (seat-pan depth).
  jaw:  the jaw's inner leg + pad puts the chair back 6 mm ahead of the wall face (R2-A and R2-B alike).
  wall: raked 5 deg like the chair back (review1 convention). Mode A rim = seat-back top (rw). Mode B: seat back
        (thickness TSB = 40, ESTIMATE) leaves; the wall line moves back by TSB; the rim is the BODY rim = side-wall top
        (sw; Dune: the 4.83 in solid rear body, README).
  front: shells have no dash or wheel. Vertical front wall at L (worst case); dash top 230 above the seat top;
        wheel rim bottom 150 behind the front wall, 40 above the dash (review1 M-class guesses).
Families (all keep the back line through the rim corner, i.e. they all sit on the tan(theta+5) line):
  R2B  rear-bottom edge stays on the deck, chair slides forward until the back clears the rim (review1 F0).
  R2A  back bears on the jaw at the rim, contact at the rim height on the back (review1 F1).
  HOLD the per-car wedge: the LOWEST rear raise that keeps the hip at or behind its own 0 deg position (my pick).
Negative controls (must be red): C1 F0 without its slide intrudes the wall; C2 a 250 cockpit behind a 700 vertical
wall gives a negative leg margin; C3 the trade line: rise/rearward slope at 30 deg must equal tan(35) +-0.05.
"""
import json, math, os, sys
import numpy as np

EST = os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1/research/cars/estimates/estimates.json')
IN = 25.4
DA, DB, BLOW, TSB, JAW = 28.0, 32.0, 40.0, 40.0, 6.0
DASH, WHEEL_BACK, WHEEL_UP = 230.0, 150.0, 40.0
HIP = np.array([20., 85.]); KNEE = np.array([-250., 65.]); SHANK = 360; CALF = 45
HEAD = np.array([60., 588.]); HEAD_R = 75; RB = np.array([110., 0.])
NEED = float(np.linalg.norm(KNEE - HIP) + SHANK)

def BACK(s): return np.array([110 + 0.0875 * s, s])
def rot(th):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th)); return np.array([[c, s], [-s, c]])

class Car:
    def __init__(s, wall_y0, z_under, rim_z, floor_z, front_y, dash_z):
        s.wy0, s.zu, s.rim, s.floor, s.front, s.dash = wall_y0, z_under, rim_z, floor_z, front_y, dash_z
    def wall_y(s, z): return s.wy0 + 0.0875 * (z - s.zu)          # wall face, raked like the back, through (wy0, zu)

def intrusion(R, t, car):
    w = 0.0
    for s_ in np.linspace(0, 391, 300):
        p = R @ BACK(s_) + t
        if car.floor <= p[1] <= car.rim: w = max(w, p[0] - car.wall_y(p[1]))
    return w

def place(th, car, z_rb):
    """rear-bottom edge at height z_rb (car frame), back line through the rim corner (minus the jaw)"""
    R = rot(th); rim = np.array([car.wall_y(car.rim) - JAW, car.rim])
    d = R @ np.array([0.0875, 1.0]); d /= np.linalg.norm(d)
    if z_rb >= car.rim:
        return R, np.array([rim[0], z_rb]) - R @ RB
    rb = rim - (car.rim - z_rb) / d[1] * d
    return R, rb - R @ RB

def place_rimrest(th, car):
    R = rot(th); rim = np.array([car.wall_y(car.rim) - JAW, car.rim])
    s_c = car.rim - car.zu                                             # contact at the rim's height on the back
    return R, rim - R @ BACK(s_c)

def evaluate(R, t, car):
    hip = R @ HIP + t; knee = R @ KNEE + t; head = R @ HEAD + t
    u = (knee - hip) / np.linalg.norm(knee - hip)
    def board_z(y): return car.floor if y > car.front else car.dash
    reach = 1200
    for L in np.arange(0, 1200, 2.0):
        p = hip + u * L
        if p[1] - CALF < board_z(p[0]) and p[0] < car.front + 1: reach = L; break
    wheel = np.array([car.front + WHEEL_BACK, car.dash + WHEEL_UP])
    kw = np.linalg.norm(knee - wheel) - CALF - 25
    # head to the car: rim corner and the rear deck behind it (open car: no roof / roll bar modelled)
    rimc = np.array([car.wall_y(car.rim), car.rim])
    dh = np.linalg.norm(head - rimc)
    if head[0] > rimc[0]: dh = min(dh, head[1] - car.rim)
    return dict(hip_y=float(hip[0]), hip_z=float(hip[1]), leg=float(min(reach - NEED, 300)), knee_wheel=float(kw),
                head_z=float(head[1] + HEAD_R), head_clr=float(dh - HEAD_R), rb_z=float((R @ RB + t)[1]))

def cars():
    E = json.load(open(EST))
    for cid, e in E.items():
        sh, sw, L, rw = (e[k]['v'] * IN for k in ('seat_above_floor', 'sidewall_above_seat', 'length_rear_wall_to_dash', 'rear_wall_above_seat'))
        if cid == 'pw_dune_racer_12v': sw_body = 4.83 * IN                     # README: solid rear body top
        else: sw_body = sw
        modes = {
          'A':     Car(110.0, DA, rw, -sh, 110.0 - L, DASH),
          'B':     Car(110.0 + TSB, DB, sw_body, -sh, 110.0 - L, DASH),
          'B-low': Car(110.0 + TSB, DB - BLOW, sw_body, -sh, 110.0 - L, DASH),
        }
        yield cid, e['name'], modes

def hold_raise(th, car, hip0):
    """lowest rear-bottom-edge height (>= deck) that keeps the hip at or behind hip0"""
    for z in np.arange(car.zu, car.zu + 400, 1.0):
        R, t = place(th, car, z)
        if (R @ HIP + t)[0] >= hip0 - 0.5: return z, R, t
    return None

out = {'rows': [], 'controls': {}}
REF_HIP_Y = HIP[0]; REF_HIP_Z = HIP[1] + DA                                  # mode A, 0 deg, R2 deck
for cid, name, modes in cars():
    hip0 = None
    for mode, car in modes.items():
        for fam in ('R2B', 'R2A', 'HOLD'):
            for th in (0, 10, 20, 30):
                if fam == 'R2B':
                    R, t = place(th, car, car.zu); z_rb = car.zu
                elif fam == 'R2A':
                    R, t = place_rimrest(th, car)
                    if (R @ RB + t)[1] < car.zu: R, t = place(th, car, car.zu)    # never below the deck
                else:
                    h0 = evaluate(*place(0, car, car.zu), car)['hip_y']
                    r = hold_raise(th, car, h0); _, R, t = r
                e = evaluate(R, t, car)
                e.update(car=cid, mode=mode, fam=fam, deg=th, intr=float(intrusion(R, t, car)),
                         hip_back=e['hip_y'] - REF_HIP_Y, seat_rise=e['hip_z'] - REF_HIP_Z,
                         raise_rb=e['rb_z'] - car.zu,
                         set_fwd=float(car.wall_y(car.zu) - JAW - (R @ RB + t)[0]))
                out['rows'].append(e)

# controls
c = list(cars())[0][2]['A']
R = rot(30); t = -(R @ RB) + np.array([c.wall_y(c.zu) - JAW, c.zu])
c1 = intrusion(R, t, c); out['controls']['C1_unslid_R2B_30deg_intrusion_mm'] = round(c1, 1)
bad = Car(110., 28., 265., -120., 110. - 250., 700.)
c2 = max(evaluate(*place(th, bad, z), bad)['leg'] for th in (0, 10, 20, 30) for z in (28, 78, 128))
out['controls']['C2_tiny_cockpit_best_leg_margin'] = round(c2, 1)
m = Car(110., 28., 265., -120., -400., 230.)
h1 = evaluate(*place(30, m, 28), m); h2 = evaluate(*place(30, m, 128), m)
slope = (h2['hip_y'] - h1['hip_y']) / (h2['hip_z'] - h1['hip_z'])
out['controls']['C3_trade_slope_30deg'] = round(slope, 3)
ok = c1 > 0 and c2 < 0 and abs(slope - math.tan(math.radians(35))) < 0.05
out['controls_red'] = bool(c1 > 0 and c2 < 0)
out['trade_line_ok'] = bool(abs(slope - math.tan(math.radians(35))) < 0.05)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fit_r2.json'), 'w'), indent=0)
print(f"C1 unslid R2B 30deg intrusion {c1:.1f} mm -> {'RED ok' if c1 > 0 else 'NOT RED'}")
print(f"C2 tiny cockpit best leg margin {c2:.0f} -> {'RED ok' if c2 < 0 else 'NOT RED'}")
print(f"C3 trade slope at 30 deg {slope:.3f} rear mm per mm rise (tan35 = {math.tan(math.radians(35)):.3f})")
