#!/usr/bin/env python3
"""carmount ROUND 4: minimal tilt (2 wedge strips, no riser), seat-front overhang, legroom, sideways tip, and the
back-wobble question (D-cm-009 items 1 and 3). 2D rigid chair, 5y P95 child, 13 ESTIMATE car shells.

POSE (no riser, no setback): the chair's rear-bottom edge sits on the seat (deck 3 mm: pucks / strip floor), the chair
turns front-up about it and slides forward only until its back clears the seat-back top (= review-2 family R2-B,
fit_review2.place_low, unchanged code). Mode B (seat out): deck = chair underside 8 mm above the ledge (tube in the
end shoe, saddle on top), i.e. 12 mm below the old seat top.
SEAT FRONT EDGE: measured seat depth from cars.json where the listing gives it, else min(14 in, 0.55 x cockpit L)
(the page-4 shell rule). OVERHANG = how far the chair's front-bottom edge passes the seat's front edge (> 0 = hangs
over, FAIL); STRIP = the strip's front end must stay >= 10 mm inside the seat. Mode B: the chair's front edge must
stay behind the front shoe (opening front + 10).
WOBBLE (round-3 lumped model, re-implemented; limit <= 3 mm at the headrest under 50 N):
  base: 4 bolts, k_v per bolt (seat in: 75..600 N/mm sweep ESTIMATE; seat out: from the tube, r4_beam.json)
  back options: B0 nothing; B1 chair back touching the seat back (rearward only, k_sb 100 N/mm at the contact
  height h_c = rim - deck, lowest car); B2 = B1 + 2 printed corner cheeks on the seat-back FRONT face that hold the
  chair's lower back sideways (k_ch 200 N/mm total ESTIMATE, 0.3 mm play), screwed from the front.
  Forward (head pushed forward) is the bottom mount only in every option: nothing between chair and seat back can pull.
  Carbon tubes: they make the chair itself stiff, which is what lets the model treat it as rigid; their own lateral
  bending at the headrest is computed (2 x 6 mm rods at x +-108.5, E 120 GPa, ESTIMATE) and added.
Controls: W1 rigid base, no back -> < 0.01 mm. W2 round-3 numbers reproduced (k_v 150, 0 deg, no tie 2.86 / fin 1.09)
  with the round-3 inputs. F1 the review-2 C1..C4 controls (via fit_review2.main). F2 overhang control: a 400 mm deep
  chair on a 203 mm seat must hang over. T1 tip control (600 mm CG on a 300 W toy must fail)."""
import io, contextlib, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../review2/proofs'))
import fit_review2 as F

IN = 25.4
CARS = {c['id']: c for c in json.load(open(os.path.join(HERE, '../../research/cars/cars.json')))}
EST = json.load(open(F.EST))
DECK_A, DECK_B = 3.0, -12.0       # chair underside vs old seat top (mode A on pucks; mode B on tube saddles)
ANG = (0, 10, 20, 30)
STRIP_W, STRIP_MIN = 24.0, 12.0   # strip width; strip thickness under the rear bolt (nut + 10 mm thread)


def seat_depth(cid):
    d = CARS.get(cid, {}).get('seat', {}).get('depth', {}).get('v')
    e = EST[cid]
    return (d * IN, 'listing') if d else (min(14 * IN, 0.55 * e['length_rear_wall_to_dash']['v'] * IN), 'shell rule')


def chair_pt(R, t, y, z=0.0): return R @ np.array([y, z]) + t


def pose(th, car, deck_extra=0.0):
    R, t = F.place_low(th, car)
    return R, t


def strips(th, R, t, car):
    """strip under each bolt column: vertical gap seat->chair at the two bolt rows and the strip ends."""
    if th == 0: return None
    rear = chair_pt(R, t, 54.5)[1] - car.zu; front = chair_pt(R, t, -33.4)[1] - car.zu
    lift = max(0.0, STRIP_MIN - rear)      # raise the chair if the strip would be too thin under the rear bolt
    return dict(rear=rear + lift, front=front + lift, lift=lift)


def run():
    out = {'status': 'ESTIMATE', 'deck': dict(A=DECK_A, B=DECK_B)}
    # F1: review-2 controls with the round-4 stack
    F.DECK_A, F.DECK_B = DECK_A, DECK_B
    buf = io.StringIO()
    sys.argv = ['x', os.devnull]
    with contextlib.redirect_stdout(buf): F.main()
    ctl = [l for l in buf.getvalue().splitlines() if l.startswith('C') or 'controls red' in l]
    out['F1'] = ctl; print('\n'.join(ctl))
    rows = []
    for cid, e, modes in F.cars(40.0):
        D, src = seat_depth(cid)
        ref = F.evaluate(*F.place_rimrest(0, modes['A']), modes['A'])
        tsb = 40.0
        for mode, car in modes.items():
            for th in ANG:
                R, t = pose(th, car)
                st = strips(th, R, t, car)
                if st and st['lift'] > 0: t = t + np.array([0.0, st['lift']])
                ev = F.evaluate(R, t, car)
                fe = chair_pt(R, t, -90.0)                           # chair front-bottom edge
                if mode == 'A':
                    seat_front = 110.0 - D                           # wall face at y 110 (deck), front is -y
                    over = seat_front - fe[0]                        # > 0: the chair edge is in front of the seat edge
                    strip_in = chair_pt(R, t, -96.0)[0] - seat_front   # strip front incl. its 6 mm push lip, >= 10 inside
                else:
                    ol = e['seat_removed']['opening_L']['v'] * IN
                    seat_front = 110.0 + tsb - ol - 10               # front shoe face (opening front + 10)
                    over = seat_front - fe[0]; strip_in = chair_pt(R, t, -96.0)[0] - seat_front
                slide = (F.car_geom(cid, mode)[1].wall_y(car.zu) - F.JAW) - chair_pt(R, t, 110.0)[0]
                rows.append(dict(car=cid, mode=mode, deg=th, D=round(D), D_src=src, overhang=round(float(over), 1),
                                 strip_in=round(float(strip_in), 1), slide=round(float(slide), 1),
                                 strip=None if not st else {k: round(v, 1) for k, v in st.items()},
                                 hip_back=round(ev['hip_y'] - ref['hip_y'], 1), seat_rise=round(ev['hip_z'] - ref['hip_z'], 1),
                                 legs_clear=bool(ev['leg'] >= 300), leg=round(ev['leg']), knee_wheel=round(ev['knee_wheel']),
                                 cg_z=round(ev['cg_z'], 1), hw=round(car.hw)))
    out['rows'] = rows
    # F2 overhang control
    car = F.car_geom('costway_mercedes_amg_cla45_12v', 'A')[1]; R, t = F.place_low(0, car)
    c_over = (110.0 - 203.0) - chair_pt(R, t, -400.0)[0]
    out['F2'] = round(float(c_over), 1); print(f'F2 control: 400-deep chair on a 203 seat overhangs {c_over:.0f} mm -> {"RED ok" if c_over > 0 else "NOT RED"}')
    # tip (tip_review2 formula, unchanged)
    t15 = math.tan(math.radians(15)); tips = []
    for r in rows:
        e = EST[r['car']]; W = (e['overall_in'].get('W') or (e['width']['v'] + 8)) * IN
        h = 80 + e['seat_above_floor']['v'] * IN + r['cg_z'] + 30; m = ((W - 90) / 2) / (h * t15); r['tip'] = round(m, 2); tips.append(m)
    ctl_t = ((300 - 90) / 2) / (600 * t15)
    out['T1'] = round(ctl_t, 2); print(f'T1 tip control {ctl_t:.2f} -> {"RED ok" if ctl_t < 1 else "NOT RED"}; worst tip margin {min(tips):.2f}')
    # summaries
    S = {}
    for mode in 'AB':
        for th in ANG:
            s = [r for r in rows if r['mode'] == mode and r['deg'] == th]
            fit = [r for r in s if r['overhang'] <= 0 and r['strip_in'] >= 10]
            S[f'{mode}_{th}'] = dict(fits=len(fit), n=len(s), hip=(min(r['hip_back'] for r in s), max(r['hip_back'] for r in s)),
                                     rise=(min(r['seat_rise'] for r in s), max(r['seat_rise'] for r in s)),
                                     slide=(min(r['slide'] for r in s), max(r['slide'] for r in s)),
                                     legs_clear=sum(r['legs_clear'] for r in s), knee_lt25=sum(r['knee_wheel'] < 25 for r in s),
                                     tip_min=min(r['tip'] for r in s),
                                     strip_front=(None if th == 0 else (min(r['strip']['front'] for r in s), max(r['strip']['front'] for r in s))),
                                     no_fit=[r['car'] for r in s if not (r['overhang'] <= 0 and r['strip_in'] >= 10)])
            print(mode, f'{th:2d}', {k: v for k, v in S[f'{mode}_{th}'].items() if k != 'no_fit'}, 'NO FIT:', len(S[f'{mode}_{th}']['no_fit']))
    out['summary'] = S
    print('\nS/M/L per angle: overhang (<=0 ok) / strip inside (>=10) / slide / hip_back / rise / strip rear,front / legs / knee')
    sml = {}
    for k, cid in F.PICK.items():
        for mode in 'AB':
            for r in rows:
                if r['car'] == cid and r['mode'] == mode:
                    ok = r['overhang'] <= 0 and r['strip_in'] >= 10
                    sml[f"{k}_{mode}_{r['deg']}"] = dict(r, fits=ok)
                    print(k, mode, r['deg'], r['overhang'], r['strip_in'], r['slide'], r['hip_back'], r['seat_rise'], r['strip'], r['legs_clear'], r['knee_wheel'], 'FITS' if ok else 'DOES NOT FIT', f"D {r['D']} ({r['D_src']})")
    out['sml'] = sml
    out['wobble'] = wobble(rows)
    json.dump(out, open(os.path.join(HERE, 'r4_fit_wobble.json'), 'w'), indent=0, default=float)


# ------------------------------------------------------------------ wobble
HEAD = np.array([60.0 + 0.0875 * 390, 390.0])


def h_top(th, deck):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
    return deck + (-s * (HEAD[0] - 110) + c * HEAD[1])


def carbon_lat(h):
    I = 2 * (math.pi * 6 ** 2 / 4) * 108.5 ** 2; return 50 * h ** 3 / (3 * 120000 * I)


# lever arms (mm) from each bolt pair to the pivot line, per support layout (pivot-line model; preloaded bolts):
#   rocking stiffness k_rot = k_v * sum(d_i^2) over the 4 bolts. The round-3 model is the special case 4 a^2 (centre pivot).
LAYOUT = {
    # no tilt, seat in: round-3 pucks under the bolts (Ø30): pivots at the puck outer edges
    'pucks_at_bolts': dict(lat=(105, 15), fwd=(15, 102.9), rear=(15, 102.9)),
    # no tilt, seat in: 4 levelling pads at the chair's corners (x +-140, y -80 / +100); bolts pull the chair down between
    'corner_pads': dict(lat=(159, 69), fwd=(46.6, 134.5), rear=(50.5, 138.4)),   # front pads x +-140, rear pads x +-88 (chamfer): diagonal pivot
    # tilt: 2 strips under the bolt columns (x 33..57), front end 15 ahead of the front bolt, chair rear edge on the seat
    'strips': dict(lat=(102, 12), fwd=(56.6, 144.5), rear=(55.5, 143.4)),    # strips run to the chair's front edge (push lip)
    # tilt: strips + a low outboard TOE at the strip's rear end (to x 105 at y 85..100, behind the strap webbing);
    #   at tilt the chair's lower back leaves the seat-back face (it touches only the top corner), so a cheek locator
    #   on the face cannot reach it: sideways stance has to come from the bottom. Diagonal pivot, levers ESTIMATE.
    'strips_toe': dict(lat=(128, 38), fwd=(56.6, 144.5), rear=(55.5, 143.4)),
    # seat out: saddles on the tubes (x 30..75), front saddles to the chair front edge (y -90), rear saddles to y 70
    'saddles': dict(lat=(120, 30), fwd=(56.6, 144.5), rear=(15.5, 103.4)),
}


def wob(kv_lat, kv_fa, th, deck, back, h_c, lay=None, k_sb=100.0, k_ch=200.0, play=0.3, F_=50.0, chair=True, a=None):
    """worst of lateral / forward / rearward at the headrest."""
    h = h_top(th, deck); add = carbon_lat(h) if chair else 0.0
    if a is not None: L = dict(lat=(a[0], a[0]), fwd=(a[1], a[1]), rear=(a[1], a[1]))
    else: L = LAYOUT[lay]
    S = {k: 2 * sum(d * d for d in v) for k, v in L.items()}
    k_lat = kv_lat * S['lat'] + (k_ch * h_c ** 2 if back == 'B2' else 0.0)
    lat = F_ * h * h / k_lat + (play * h / h_c if back == 'B2' else 0.0) + add
    fwd = F_ * h * h / (kv_fa * S['fwd'])
    rear = F_ * h * h / (kv_fa * S['rear'] + (k_sb * h_c ** 2 if back in ('B1', 'B2') else 0.0))
    return dict(lat=lat, fwd=fwd, rear=rear, worst=max(lat, fwd, rear), h=h)


def table(name, kvs, lay0, lay_t, deck0, rows_out, hc, kv_fa=None):
    res = {}
    for kv in kvs:
        kl, kf = (kv if not isinstance(kv, tuple) else kv[0]), (kv if not isinstance(kv, tuple) else kv[1])
        for back in ('B0', 'B1', 'B2'):
            ws = [wob(kl, kf, th, deck0 + (0 if th == 0 else 9), back, hc, lay=(lay0 if th == 0 else lay_t)) for th in ANG]
            r0 = ws[0]; rt = ws[1:]
            res[f'{kv}|{back}'] = dict(notilt={k: round(r0[k], 2) for k in ('lat', 'fwd', 'rear', 'worst')},
                                       tilt={k: round(max(d[k] for d in rt), 2) for k in ('lat', 'fwd', 'rear', 'worst')})
    rows_out[name] = res
    print(f'\n{name}  (no tilt  ||  worst 10-30 deg), lat/fwd/rear mm, limit 3:')
    for kv in kvs:
        line = []
        for back in ('B0', 'B1', 'B2'):
            r = res[f'{kv}|{back}']
            f = lambda d: f"{d['lat']:.1f}/{d['fwd']:.1f}/{d['rear']:.1f} {'ok' if d['worst'] <= 3 else 'X'}"
            line.append(f'{back} {f(r["notilt"])} || {f(r["tilt"])}')
        print(f'  k_v {str(kv):>12s}: ' + '  |  '.join(line))
    return res


def wobble(rows):
    res = {}
    w1 = wob(1e9, 1e9, 0, 3, 'B0', 150, a=(45, 44), chair=False)['worst']
    r3 = wob(150, 150, 0, 20, 'B0', 150, a=(70, 75), chair=False)
    res['W1'] = w1; res['W2_r3_notie_lat'] = round(r3['lat'], 2)
    print(f'\nW1 rigid base: {w1:.4f} mm (must be < 0.01) | W2 round-3 inputs, no tie, lateral {r3["lat"]:.2f} (round 3: 2.86)')
    print(f'Carbon tubes in the chair (2 x 6 mm at x +-108.5): own lateral bend at the headrest {carbon_lat(393):.3f} mm under 50 N (ESTIMATE)')
    res['carbon_lat_mm'] = round(carbon_lat(393), 3)
    hc = min(r['hw'] for r in rows if r['mode'] == 'A'); res['h_c'] = hc
    print(f'contact height h_c = {hc} mm (lowest seat-back top over 13 cars)')
    T = {}
    table('SEAT IN, pucks at the bolts | tilt strips', (75, 150, 300, 600), 'pucks_at_bolts', 'strips', DECK_A, T, hc)
    table('SEAT IN, corner pads | tilt strips+toe', (75, 150, 300, 600), 'corner_pads', 'strips_toe', DECK_A, T, hc)
    B = json.load(open(os.path.join(HERE, 'r4_beam.json')))['summary']
    ser = lambda k: round(1 / (1 / k + 1 / 2000.0))
    for key in ('front-to-back|pvc', 'front-to-back|pvc_cf16', 'front-to-back|steel20sq'):
        sm = B[key]
        table(f'SEAT OUT, saddles on {sm["label"]} (worst car) | tilt strips+toe', ((ser(sm['k_lat']), ser(sm['k_fa'])),), 'saddles', 'strips_toe', 8.0, T, hc)
    res['tables'] = {k: {kk: vv for kk, vv in v.items()} for k, v in T.items()}
    # forward needs (nothing at the back can pull the chair top back)
    for lay in ('pucks_at_bolts', 'corner_pads'):
        S = 2 * sum(d * d for d in LAYOUT[lay]['fwd']); need = 50 * h_top(0, DECK_A) ** 2 / (3 * S)
        res[f'kv_needed_fwd_{lay}'] = round(need); print(f'k_v needed per bolt for forward <= 3 mm, {lay}: {need:.0f} N/mm')
    return res


if __name__ == '__main__':
    run()
