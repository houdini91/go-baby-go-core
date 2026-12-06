#!/usr/bin/env python3
"""R2 safety body check per REAL car (13 estimate shells), R2-A rim-rest (F1) vs R2-B low wedge (F0), modes A/B, 0/10/20/30.
Kinematics copied from review1/proofs/fit_legroom.py (same chair section, same 5y P95 child, same controls C1/C2).
Car inputs from research/cars/estimates/estimates.json (ALL ESTIMATE, +-10-15 % scale, analogy rows are placeholders).
Mapping (ESTIMATE, stated so it can be argued with):
  deck stack: chair underside = seat line (A) or ledge (B) + 25 (2020 rail 20 + wedge base 5).
  h_w  (rim above chair underside) = rear_wall_above_seat - 25        (A: the seat back is the wall; B: body rim, shells keep the same height)
  cock (wall foot -> footwell front) = length_rear_wall_to_dash; mode B adds T_SB (removed seat-back thickness, ESTIMATE 40)
  floor drop below chair underside = seat_above_floor + 25; dash top above chair underside = sidewall_above_seat - 25; front wall VERTICAL (shell)
  wheel rim bottom: 150 behind the footwell front, 40 above the dash top (review-1 guess); B_low: deck 60 lower into the seat-out opening.
  head: 5y P95 head centre (60,588) r 75; rear deck = half-plane behind the wall line at the rim height; roll bars NOT modelled.
  2y P5 (H9): hip (56,80), knee 172 ahead, knee->sole 200 + 20 toe (Snyder via anthro_calc, ESTIMATE); pedal on the floor 60 behind the front wall.
  tip: ground->floor 89 (CLA sill 3.3 in, ESTIMATE), half track (overall W - 90)/2, 25.6 kg only, car mass ignored. margin = ht/(h_cg tan15).
"""
import json, math, os, sys
import numpy as np
H = os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1/')
E = json.load(open(H + 'research/cars/estimates/estimates.json'))
I = 25.4; STACK = 25; T_SB = 40; B_LOW = 60
HIP = np.array([20., 85.]); KNEE = np.array([-250., 65.]); SHANK = 360; CALF = 45
HEAD = np.array([60., 588.]); HEAD_R = 75; CG = np.array([-50., 201.])
HIP2 = np.array([56., 80.]); LEG2 = 172 + 200 + 20
RB = np.array([110., 0.])
def BACK(s): return np.array([110 + 0.0875 * s, s])
def wall_y(z): return 110 + 0.0875 * z
def rot(th):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th)); return np.array([[c, s], [-s, c]])
def intrusion(R, t, hw):
    w = 0.0
    for s in np.linspace(0, 391, 400):
        p = R @ BACK(s) + t
        if 0 <= p[1] <= hw: w = max(w, p[0] - wall_y(p[1]))
    return w
def f0(th, hw):  # R2-B: rear-edge pivot, deck stays, slide forward until the back clears the rim
    R = rot(th); t = -(R @ RB) + RB; return R, t - np.array([intrusion(R, t, hw), 0])
def f1(th, hw):  # R2-A: back bears on the rim corner (rotate about the contact at the rim height)
    R = rot(th); rim = np.array([wall_y(hw), hw]); return R, rim - R @ BACK(hw)
def leg_margin(hip, knee, yb, floor, dash):
    u = (knee - hip) / np.linalg.norm(knee - hip)
    def bz(y): return -floor if y > yb else dash          # vertical front wall to the dash top, free beyond (wheel off)
    for L in np.arange(0, 1200, 2.0):
        p = hip + u * L
        if p[1] - CALF < bz(p[0]) and p[0] < yb + 1: return min(L - (np.linalg.norm(KNEE - HIP) + SHANK), 300)
    return 300
def head_clear(head, hw):  # head circle vs the rear-wall/deck block (y >= wall line, z <= rim)
    wy = wall_y(hw)
    if head[0] >= wy: return head[1] - hw - HEAD_R
    return math.hypot(max(0, wy - head[0]), max(0, head[1] - hw)) - HEAD_R
def run(car, mode, fam, th):
    sh, sw, rw, L = (car[k]['v'] * I for k in ('seat_above_floor', 'sidewall_above_seat', 'rear_wall_above_seat', 'length_rear_wall_to_dash'))
    drop = B_LOW if mode == 'B_low' else 0
    hw = rw - STACK + drop; floor = sh + STACK - drop; dash = sw - STACK + drop
    cock = L + (T_SB if mode.startswith('B') else 0)
    R, t = (f1 if fam == 'A' else f0)(th, hw)
    t = t + np.array([T_SB if mode.startswith('B') else 0, 0])   # B: the wall is T_SB further back (reported as hip gain)
    yb = wall_y(0) + (T_SB if mode.startswith('B') else 0) - cock
    hip = R @ HIP + t; knee = R @ KNEE + t; head = R @ HEAD + t; cg = R @ CG + t
    hw_eff_wall = hw
    wheel = np.array([yb + 150, dash + 40])
    kw = np.linalg.norm(knee - wheel) - CALF - 25
    lm = leg_margin(hip, knee, yb, floor, dash)
    hd = head_clear(head - np.array([T_SB if mode.startswith('B') else 0, 0]), hw)
    hip2 = R @ HIP2 + t; pedal = np.array([yb + 60, -floor + 30])
    ped = np.linalg.norm(pedal - hip2) - LEG2
    W = (car.get('overall_in') or {}).get('W') or car['width']['v'] / 0.66
    ht = (W * I - 90) / 2; hcg = 89 + sh + STACK - drop + cg[1]; tip = ht / (hcg * math.tan(math.radians(15)))
    return dict(hip_back=hip[0] - HIP[0], seat=hip[1] - HIP[1] - drop, leg=lm, knee_whl=kw, head=hd,
                head_top=head[1] + HEAD_R - drop, pedal_short=ped, tip=tip, hw=hw)
rows = []
fmt = "{:34s} {:5s} {:3s} {:>3d} hip{:+5.0f} seat{:+5.0f} leg{:+5.0f} knW{:+5.0f} head{:+5.0f} ped{:+5.0f} tip{:5.2f}"
for cid, car in E.items():
    for mode in ('A', 'B', 'B_low'):
        for fam in ('A', 'B'):
            for th in (0, 10, 20, 30):
                r = run(car, mode, fam, th); r.update(car=cid, mode=mode, fam='R2-' + fam, deg=th); rows.append(r)
                print(fmt.format(cid, mode, r['fam'][-1], th, r['hip_back'], r['seat'], r['leg'], r['knee_whl'], r['head'], r['pedal_short'], r['tip']))
# controls (must be red)
R = rot(30); t = -(R @ RB) + RB; c1 = intrusion(R, t, 240)
bad = dict(seat_above_floor={'v': 4}, sidewall_above_seat={'v': 28}, rear_wall_above_seat={'v': 9}, length_rear_wall_to_dash={'v': 10}, width={'v': 20}, overall_in={'W': 28})
c2 = max(run(bad, 'A', f, th)['leg'] for f in 'AB' for th in (0, 10, 20, 30))
print(f"CONTROL C1 unshifted F0 30deg hw240: intrusion {c1:.1f} -> {'RED (ok)' if c1 > 0 else 'NOT RED: UNDETERMINED'}")
print(f"CONTROL C2 254 cockpit / 711 dash: best leg margin {c2:.0f} -> {'RED (ok)' if c2 < 0 else 'NOT RED: UNDETERMINED'}")
json.dump(dict(rows=rows, controls=dict(C1=c1, C2=c2)), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'body_cars.json'), 'w'), indent=0, default=float)
