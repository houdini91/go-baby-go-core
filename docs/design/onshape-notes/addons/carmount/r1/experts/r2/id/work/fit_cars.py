#!/usr/bin/env python3
"""ID r2: QUESTION 1 on the 13-car ESTIMATE shells (S/M/L picks), R2-A rim-rest vs R2-B low wedge, mode A and B, 0/10/20/30.
Kinematics copied from review1/proofs/fit_legroom.py (2D rigid chair, 5y P95 child, chair frame -y front, z up, z0 = chair
underside at 0 deg; rear wall follows the chair back plane y = 110 + 0.0875 z + jaw). Car numbers: estimates.json (ESTIMATE
+-10-15 %). Assumptions (ESTIMATE): mode A deck = 20 rail + 12 wedge plate on the seat line; mode B deck top = ledge top
(feet hang the rails) + 12; jaw front plate 5 mm; seat-back thickness removed in mode B T_SB = 50; mode B rim = body rim
(Dune 4.83 in photo note, else sidewall-above-seat); dash top = seat line + sidewall; vertical front wall (worst); wheel rim
bottom 150 behind the front wall, 40 above the dash top (fit_legroom convention).
Controls (must be red): C1 unshifted F0 30 deg intrudes the wall; C2 250 cockpit / vertical 700 wall gives a negative leg
margin; C3 mode B with T_SB 0 and rim = mode-A rim/deck must give NO rearward gain over mode A (the gain is from the inputs).
usage: python fit_cars.py out.json"""
import json, math, sys, os
import numpy as np
I = 25.4
EST = os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1/research/cars/estimates/estimates.json')
E = json.load(open(EST))
PICK = {'S': 'costway_mercedes_amg_cla45_12v', 'M': 'pw_jeep_wrangler_12v', 'L': 'pw_dune_racer_12v'}
BODY_RIM = {'pw_dune_racer_12v': 4.83 * I}
HIP = np.array([20., 85.]); KNEE = np.array([-250., 65.]); SHANK = 360; CALF = 45
HEAD = np.array([60., 588.]); HEAD_R = 75; CG = np.array([-50., 201.])
NEED = float(np.linalg.norm(KNEE - HIP) + SHANK)
JAW = 5.0; T_SB = 50.0
def BACK(s): return np.array([110 + 0.0875 * s, s])
RB = BACK(0.0)
def rot(th):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th)); return np.array([[c, s], [-s, c]])
def wall_y(z, off): return 110 + JAW + 0.0875 * z + off     # off >0 = wall further back (mode B)
def intrusion(R, t, hw, off):
    w = 0.0
    for s in np.linspace(0, 391, 400):
        p = R @ BACK(s) + t
        if 0 <= p[1] <= hw: w = max(w, p[0] - wall_y(p[1], off))
    return w
def place_A(th, hw, off):   # R2-A rim-rest: back line through the rim corner (rotate about the contact at rim height)
    R = rot(th); rim = np.array([wall_y(hw, off), hw]); return R, rim - R @ BACK(hw)
def place_B(th, hw, off):   # R2-B: pivot rear-bottom edge on the deck, slide forward until clear
    R = rot(th); t = -(R @ RB) + RB + np.array([JAW + off, 0]); n = intrusion(R, t, hw, off)
    return R, t - np.array([n, 0])
def evaluate(R, t, c):
    hip = R @ HIP + t; knee = R @ KNEE + t; head = R @ HEAD + t
    u = (knee - hip) / np.linalg.norm(knee - hip)
    yb = wall_y(0, c['off']) - c['cock']
    reach = 1200
    for L in np.arange(0, 1200, 2.0):
        p = hip + u * L
        if p[1] - CALF < (c['dash'] if p[0] < yb else -c['floor']) and p[0] < yb + 1: reach = L; break
    wheel = np.array([yb + 150, c['dash'] + 40])
    # straight leg under the wheel (wheel on): leg top at the wheel's y vs the rim bottom; leg must pass BELOW (+ = clear)
    if (wheel[0] - hip[0]) * u[0] > 0 and abs(u[0]) > 1e-6:
        k = (wheel[0] - hip[0]) / u[0]; zl = hip[1] + u[1] * k
        under = wheel[1] - (zl + CALF) if k <= NEED else 999
    else: under = 999
    kw = np.linalg.norm(knee - wheel) - CALF - 25
    rim = np.array([wall_y(c['hw'], c['off']), c['hw']])
    headc = np.linalg.norm(head - rim) - HEAD_R
    z0 = c['z0']
    return dict(hip_fwd=round(float(110 - hip[0]), 0),  # hip ahead of the ORIGINAL seat-back face at deck level (+ = forward)
                hip_z=round(float(hip[1] + z0), 0), leg=round(float(min(reach - NEED, 300)), 0), under_wheel=round(float(under), 0),
                knee_wheel=round(float(kw), 0), head_top=round(float(head[1] + HEAD_R + z0), 0), head_rim=round(float(headc), 0),
                rb=[round(float((R @ RB + t)[0]), 0), round(float((R @ RB + t)[1]), 0)])
def car(cid, mode, tsb=T_SB, rimB=None):
    r = E[cid]; g = lambda k: r[k]['v'] * I
    sh, sw, rw, L = g('seat_above_floor'), g('sidewall_above_seat'), g('rear_wall_above_seat'), g('length_rear_wall_to_dash')
    if mode == 'A': z0 = sh + 32; hw = sh + rw - z0; T = 0.0
    else:
        z0 = sh + 12; T = tsb; hw = (BODY_RIM.get(cid, sw) if rimB is None else rimB) + sh - z0
    return dict(z0=z0, hw=hw, off=T, T=T, cock=L + T, floor=z0, dash=sh + sw - z0)
out = {'rows': [], 'controls': {}, 'cars': PICK}
hdr = f"{'car':3s} {'mode':4s} {'cpt':4s} {'deg':>3s} {'h_w':>4s} {'hipFwd':>6s} {'hipZ':>5s} {'dHipZ':>5s} {'legOff':>6s} {'legUnderWhl':>11s} {'kneeWhl':>7s} {'headTop':>7s} {'head-rim':>8s} RB(y,z)"
print(hdr)
for cn, cid in PICK.items():
    base = None
    for mode in 'AB':
        c = car(cid, mode)
        for cpt, fn in (('R2-A', place_A), ('R2-B', place_B)):
            for th in (0, 10, 20, 30):
                R, t = fn(th, c['hw'], c['off']); e = evaluate(R, t, c)
                if base is None: base = e
                e.update(car=cn, cid=cid, mode=mode, cpt=cpt, deg=th, h_w=round(c['hw']), d_hip_z=e['hip_z'] - base['hip_z'],
                         d_hip_fwd=e['hip_fwd'] - base['hip_fwd'], intr=round(intrusion(R, t, c['hw'], c['off']), 1))
                out['rows'].append(e)
                print(f"{cn:3s} {mode:4s} {cpt:4s} {th:3d} {c['hw']:4.0f} {e['hip_fwd']:6.0f} {e['hip_z']:5.0f} {e['d_hip_z']:+5.0f} {e['leg']:6.0f} {e['under_wheel']:11.0f} {e['knee_wheel']:7.0f} {e['head_top']:7.0f} {e['head_rim']:8.0f} {e['rb']}")
# controls
R = rot(30); t = -(R @ RB) + RB + np.array([JAW, 0]); c1 = intrusion(R, t, 265 - 32, 0)
bad = dict(z0=100, hw=233, off=0, T=0, cock=250, floor=100, dash=700)
c2 = max(evaluate(*place_A(th, 233, 0), bad)['leg'] for th in (0, 10, 20, 30))
cA = car(PICK['M'], 'A'); r = E[PICK['M']]; sh = r['seat_above_floor']['v'] * I
cB = car(PICK['M'], 'B', tsb=0, rimB=cA['hw'] + 12)    # same rim corner height above the chair underside, same wall
gA = evaluate(*place_A(30, cA['hw'], 0), cA)['hip_fwd']; gB = evaluate(*place_A(30, cB['hw'], 0), cB)['hip_fwd']
out['controls'] = dict(C1_intrusion=round(c1, 1), C2_best_leg=c2, C3_modeB_gain_with_null_inputs=gA - gB)
ok = [c1 > 0, c2 < 0, abs(gA - gB) < 1]
print(f"CONTROL C1 unshifted F0 30deg: intrusion {c1:.1f} -> {'RED ok' if ok[0] else 'UNDETERMINED'}")
print(f"CONTROL C2 tiny cockpit: best leg margin {c2:.0f} -> {'RED ok' if ok[1] else 'UNDETERMINED'}")
print(f"CONTROL C3 mode B with T_SB 0 + same rim: gain {gA-gB:.1f} mm (must be 0: the mode-B gain comes only from the inputs) -> {'ok' if ok[2] else 'UNDETERMINED'}")
out['controls_ok'] = all(ok)
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'fit_cars.json', 'w'), indent=1)
