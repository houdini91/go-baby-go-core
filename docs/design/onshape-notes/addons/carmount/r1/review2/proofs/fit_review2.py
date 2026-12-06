#!/usr/bin/env python3
"""carmount REVIEW 2: consolidated fit / legroom re-run, 13 ESTIMATE car shells x mode A/B x R2-A/R2-B x 0/10/20/30 deg.

One model for all three experts (they used three different stacks, see REVIEW2.md section 1). Kinematics = review1
fit_legroom.py / mech r2 fit_r2.py (2D rigid chair, 5y P95 child, chair frame mm, -Y front, Z up). EVERY CAR NUMBER IS AN
ESTIMATE (shells +-10-15 %, 10 of 13 are class analogies, dash / wheel / ledge / seat-back thickness are guesses).

Frame: car z 0 = ORIGINAL seat top. y: the mode-A wall face (seat-back front, raked 5 deg like the chair back) passes y 110
at the chair underside.
Unified assumptions (ESTIMATE; the review picks one value where the experts disagreed):
  DECK_A 28   chair underside above the seat top in mode A (2020 rail 20 + wedge floor 8; mech)
  LEDGE -20   mode-B ledge top relative to the old seat top (seat-pan thickness, guess; ID -20+12, mech 0)
  DECK_B 32   chair underside above the ledge in mode B (rail 20 + 12 wedge floor; ID)       -> B underside at +12
  TSB 40      removed seat-back thickness in mode B (mech, safety; ID 50). Sensitivity run with TSB 0 (seat back = body).
  JAW 6       jaw leg + pad in front of the wall face
  mode A rim  = seat-back top (rear_wall_above_seat); mode B rim = the LOWEST solid body rim (sidewall top; Dune 4.83 in)
  front: vertical wall at L (length_rear_wall_to_dash); dash top 230 above the seat top; wheel rim bottom 150 behind the
         front wall, 40 above the dash (review1 M-class guesses)
Families: R2-A rim-rest (back bears on the jaw at the rim, rotate about that contact; never below the deck)
          R2-B low wedge (rear-bottom edge stays on the deck, chair slides forward until the back clears the rim)
Outputs (+ = rearward / up), relative to mode A 0 deg R2 pose: hip_back, seat_rise; leg = straight-leg margin wheel OFF
(capped +300 = clear over the dash); knee_wheel = bent-knee to wheel rim, wheel ON (need >= 25); head_clr = head to the
rim / rear deck (open car, no roll bar); cg_z for the tip check; raise / set-forward of the wedge; stay length.
Checks of the expert claims:
  W1 the mech wedge formula  raise = h_w(1 - cos + 0.0875 sin),  set_fwd = h_w(sin - 0.0875(1 - cos)) + JAW  vs the placement
  W2 stay length (jaw rim corner to the chair's B296 hole) is the SAME at all 4 angles (mech) vs one hole per angle (ID)
Negative controls (must be red): C1 R2-B pose without its forward slide intrudes the wall; C2 a 250 mm cockpit behind a
700 vertical wall gives a negative leg margin; C3 trade slope at 30 deg = tan 35 +- 0.05; C4 mode B with TSB 0 and the
mode-A rim/deck gives NO rearward gain (|gain| < 1 mm), i.e. the mode-B gain comes from the inputs, not the code.
usage: python fit_review2.py [out.json]
"""
import json, math, os, sys
import numpy as np

EST = os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1/research/cars/estimates/estimates.json')
IN = 25.4
DECK_A, LEDGE, DECK_B, JAW = 28.0, -20.0, 32.0, 6.0
DASH, WHEEL_BACK, WHEEL_UP = 230.0, 150.0, 40.0
HIP = np.array([20., 85.]); KNEE = np.array([-250., 65.]); SHANK = 360; CALF = 45
HEAD = np.array([60., 588.]); HEAD_R = 75; RB = np.array([110., 0.]); CG = np.array([-50., 201.])
B296 = np.array([110 + 0.0875 * 296, 296.])
NEED = float(np.linalg.norm(KNEE - HIP) + SHANK)
PICK = {'S': 'costway_mercedes_amg_cla45_12v', 'M': 'pw_jeep_wrangler_12v', 'L': 'pw_dune_racer_12v'}


def BACK(s): return np.array([110 + 0.0875 * s, s])


def rot(th):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th)); return np.array([[c, s], [-s, c]])


class Car:
    def __init__(s, wall_y0, z_under, rim_z, floor_z, front_y, dash_z):
        s.wy0, s.zu, s.rim, s.floor, s.front, s.dash = wall_y0, z_under, rim_z, floor_z, front_y, dash_z
    def wall_y(s, z): return s.wy0 + 0.0875 * (z - s.zu)
    @property
    def hw(s): return s.rim - s.zu


def intrusion(R, t, car):
    w = 0.0
    for s_ in np.linspace(0, 391, 300):
        p = R @ BACK(s_) + t
        if car.zu - 1 <= p[1] <= car.rim: w = max(w, p[0] - (car.wall_y(p[1]) - JAW))
    return w


def place_low(th, car):  # R2-B
    R = rot(th); t = np.array([car.wall_y(car.zu) - JAW, car.zu]) - R @ RB
    return R, t - np.array([intrusion(R, t, car), 0.0])


def place_rimrest(th, car):  # R2-A
    R = rot(th); rim = np.array([car.wall_y(car.rim) - JAW, car.rim])
    t = rim - R @ BACK(car.hw)
    if (R @ RB + t)[1] < car.zu - 0.01: return place_low(th, car)
    return R, t


def evaluate(R, t, car):
    hip = R @ HIP + t; knee = R @ KNEE + t; head = R @ HEAD + t; cg = R @ CG + t
    u = (knee - hip) / np.linalg.norm(knee - hip)
    reach = 1200
    for L in np.arange(0, 1200, 2.0):
        p = hip + u * L
        if p[1] - CALF < (car.floor if p[0] > car.front else car.dash) and p[0] < car.front + 1: reach = L; break
    wheel = np.array([car.front + WHEEL_BACK, car.dash + WHEEL_UP])
    kw = np.linalg.norm(knee - wheel) - CALF - 25
    rimc = np.array([car.wall_y(car.rim), car.rim]); dh = np.linalg.norm(head - rimc)
    if head[0] > rimc[0]: dh = min(dh, head[1] - car.rim)
    rb = R @ RB + t
    return dict(hip_y=float(hip[0]), hip_z=float(hip[1]), leg=float(min(reach - NEED, 300)), knee_wheel=float(kw),
                head_z=float(head[1] + HEAD_R), head_clr=float(dh - HEAD_R), cg_z=float(cg[1]), cg_y=float(cg[0]),
                raise_=float(rb[1] - car.zu), set_fwd=float(car.wall_y(car.zu) - JAW - rb[0]),
                stay=float(np.linalg.norm((R @ B296 + t) - np.array([car.wall_y(car.rim) - JAW, car.rim]))))


def cars(tsb=40.0):
    E = json.load(open(EST))
    for cid, e in E.items():
        sh, sw, L, rw = (e[k]['v'] * IN for k in ('seat_above_floor', 'sidewall_above_seat', 'length_rear_wall_to_dash', 'rear_wall_above_seat'))
        body = 4.83 * IN if cid == 'pw_dune_racer_12v' else sw
        ledge_z = LEDGE
        yield cid, e, {'A': Car(110.0, DECK_A, rw, -sh, 110.0 - L, DASH),
                       'B': Car(110.0 + tsb, ledge_z + DECK_B, body, -sh, 110.0 - L, DASH)}


def car_geom(cid, mode, tsb=40.0):
    for c, e, modes in cars(tsb):
        if c == cid: return e, modes[mode]


def sweep(tsb=40.0):
    rows = []
    for cid, e, modes in cars(tsb):
        ref = evaluate(*place_rimrest(0, modes['A']), modes['A'])
        for mode, car in modes.items():
            for fam, pl in (('R2A', place_rimrest), ('R2B', place_low)):
                for th in (0, 10, 20, 30):
                    R, t = pl(th, car); ev = evaluate(R, t, car)
                    ev.update(car=cid, name=e['name'], mode=mode, fam=fam, deg=th, hw=car.hw,
                              hip_back=ev['hip_y'] - ref['hip_y'], seat_rise=ev['hip_z'] - ref['hip_z'],
                              intr=float(intrusion(R, t, car)))
                    rows.append(ev)
    return rows


def main():
    out = {'assumptions': dict(DECK_A=DECK_A, LEDGE=LEDGE, DECK_B=DECK_B, TSB=40, JAW=JAW, DASH=DASH,
                               WHEEL_BACK=WHEEL_BACK, WHEEL_UP=WHEEL_UP, status='ESTIMATE')}
    rows = sweep(40.0); out['rows'] = rows
    out['rows_tsb0'] = [r for r in sweep(0.0) if r['mode'] == 'B']
    # W1 wedge formula vs placement (R2-A rows that rest on the rim)
    w1 = 0.0
    for r in rows:
        if r['fam'] != 'R2A': continue
        th = math.radians(r['deg']); hw = r['hw']
        f_raise = hw * (1 - math.cos(th) + 0.0875 * math.sin(th))
        f_sf = hw * (math.sin(th) - 0.0875 * (1 - math.cos(th))) + JAW
        if r['raise_'] > 0.01 or r['deg'] == 0:
            w1 = max(w1, abs(f_raise - r['raise_']), abs(f_sf - JAW - r['set_fwd']))  # formula is from the wall face, set_fwd from the jaw face
    out['W1_formula_max_err_mm'] = round(w1, 3)
    # W2 stay length spread across the 4 angles per car+mode (R2-A)
    spread = {}
    for r in rows:
        if r['fam'] == 'R2A': spread.setdefault((r['car'], r['mode']), []).append(r['stay'])
    out['W2_stay_spread_mm'] = round(max(max(v) - min(v) for v in spread.values()), 3)
    out['W2_stay_len_range'] = [round(min(min(v) for v in spread.values())), round(max(max(v) for v in spread.values()))]
    # controls
    c = list(cars())[0][2]['A']
    R = rot(30); t = np.array([c.wall_y(c.zu) - JAW, c.zu]) - R @ RB
    c1 = intrusion(R, t, c)
    bad = Car(110., 28., 265., -120., 110. - 250., 700.)
    c2 = max(evaluate(*place_low(th, bad), bad)['leg'] for th in (0, 10, 20, 30))
    m1 = Car(110., 28., 265., -120., -400., 230.)
    R = rot(30)
    def at(zrb):
        rim = np.array([m1.wall_y(m1.rim) - JAW, m1.rim]); d = R @ np.array([0.0875, 1.0]); d /= np.linalg.norm(d)
        rb = rim - (m1.rim - zrb) / d[1] * d; return evaluate(R, rb - R @ RB, m1)
    h1, h2 = at(28), at(128); c3 = (h2['hip_y'] - h1['hip_y']) / (h2['hip_z'] - h1['hip_z'])
    gains = []
    for cid, e, modes in cars(0.0):
        A = modes['A']; Bn = Car(110.0, A.zu, A.rim, A.floor, A.front, A.dash)
        for th in (0, 30):
            gains.append(evaluate(*place_rimrest(th, Bn), Bn)['hip_y'] - evaluate(*place_rimrest(th, A), A)['hip_y'])
    c4 = max(abs(g) for g in gains)
    out['controls'] = dict(C1_unslid_30deg_intrusion_mm=round(c1, 1), C2_tiny_cockpit_best_leg=round(c2, 1),
                           C3_trade_slope_30deg=round(c3, 3), C4_null_modeB_gain_mm=round(c4, 3))
    red = dict(C1=bool(c1 > 0), C2=bool(c2 < 0), C3=bool(abs(c3 - math.tan(math.radians(35))) < 0.05), C4=bool(c4 < 1.0))
    out['controls_red'] = red
    json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'fit_review2.json', 'w'), indent=0)
    for k, v in out['controls'].items(): print(k, v)
    print('controls red:', red)
    print('W1 wedge formula max error mm:', out['W1_formula_max_err_mm'])
    print('W2 stay length spread over 4 angles (mm):', out['W2_stay_spread_mm'], 'range', out['W2_stay_len_range'])
    # summary tables
    print('\nR2-A per car, 30 deg: hip_back / seat_rise / leg(wheel off) / knee_wheel(wheel on) / head_clr / hw')
    for r in rows:
        if r['fam'] == 'R2A' and r['deg'] == 30:
            print(f"{r['car']:38s} {r['mode']} {r['hip_back']:+5.0f} {r['seat_rise']:+5.0f} {('clear' if r['leg'] >= 300 else '%+.0f' % r['leg']):>6s} {r['knee_wheel']:+5.0f} {r['head_clr']:5.0f} hw {r['hw']:4.0f}")
    print('\nmin knee-to-wheel (wheel on) over 10..30, per family/mode, and # cars < 25 at any angle up to 30')
    for fam in ('R2A', 'R2B'):
        for mode in 'AB':
            sel = [r for r in rows if r['fam'] == fam and r['mode'] == mode and r['deg'] > 0]
            bad = {r['car'] for r in sel if r['knee_wheel'] < 25}
            print(fam, mode, 'min %.0f' % min(r['knee_wheel'] for r in sel), 'cars failing', len(bad), '/ 13')
    for fam in ('R2A', 'R2B'):
        for mode in 'AB':
            sel = [r for r in rows if r['fam'] == fam and r['mode'] == mode and r['deg'] == 30]
            print(fam, mode, '30deg hip_back %+.0f..%+.0f seat %+.0f..%+.0f head_clr min %.0f' % (
                min(r['hip_back'] for r in sel), max(r['hip_back'] for r in sel), min(r['seat_rise'] for r in sel),
                max(r['seat_rise'] for r in sel), min(r['head_clr'] for r in sel)))
    for deg in (0, 10, 20, 30):
        for mode in 'AB':
            sel = [r for r in rows if r['fam'] == 'R2A' and r['mode'] == mode and r['deg'] == deg]
            print(f'R2A {mode} {deg:2d} deg: legs clear (wheel off) in {sum(r["leg"] >= 300 for r in sel)}/13, worst leg {min(r["leg"] for r in sel):+.0f}')
    sel = [r for r in out['rows_tsb0'] if r['fam'] == 'R2A' and r['deg'] == 30]
    print('TSB 0 sensitivity, mode B R2A 30 deg hip_back %+.0f..%+.0f' % (min(r['hip_back'] for r in sel), max(r['hip_back'] for r in sel)))
    sel = [r for r in rows if r['fam'] == 'R2A' and r['mode'] == 'B' and r['deg'] == 30]
    print('TSB 40, mode B R2A 30 deg hip_back %+.0f..%+.0f' % (min(r['hip_back'] for r in sel), max(r['hip_back'] for r in sel)))
    print('wedge raise / set-forward ranges, R2-A:')
    for deg in (10, 20, 30):
        sel = [r for r in rows if r['fam'] == 'R2A' and r['deg'] == deg]
        print(deg, 'raise %.0f..%.0f  set_fwd %.0f..%.0f' % (min(r['raise_'] for r in sel), max(r['raise_'] for r in sel),
                                                          min(r['set_fwd'] for r in sel), max(r['set_fwd'] for r in sel)))


if __name__ == '__main__':
    main()
