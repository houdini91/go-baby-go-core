#!/usr/bin/env python3
"""carmount ROUND 3 (D-cm-007): chair-top WOBBLE under a 50 N push at the headrest, with and without the back tie.
Lumped stiffness model, all ESTIMATE:
  base rocking: 4 clamped bolts (pucks) at +-70 across / +-75 fore-aft, each on the car seat (or ledge) with local
    vertical stiffness k_v (seat shell + its own fixings): 75..600 N/mm per bolt (sweep). k_theta = 4 k_v a^2.
  push height h_top above the base contact: 410 (0 deg) .. vertical height of the headrest at tilt (+40 with riser H40).
  back tie = FIN + SLOT PAD: a 14-thick printed fin clamped on the chair's B296 pair drops into a slot pad on the seat
    back / body top. Lateral: fin cantilever 60 mm (k = 3EI/L^3, E 1000 MPa PETG at 60 C, fin 80 long x 14) in series
    with the pad on the shell in-plane (500 N/mm). Fore-aft: preloaded contact of the chair back on the seat back
    (k_sb 100..300 N/mm normal) at the contact height h_c, kept closed by the M5 / zip-tie lock.
  pin/hole play 0.2 mm at the fin -> +0.2 h_top/h_fin at the head (lateral only, no preload sideways).
Limit: <= 3 mm at the headrest under 50 N (justified in ROUND3.md: half the angular play the chair's own side pads
were accepted with, 0.9 mm at 60 mm -> 6 mm at 400 mm).
Controls: W1 k_v -> 1e9 and no tie gives < 0.01 mm (instrument sees only the modelled compliance); W2 tie stiffness 0
gives exactly the no-tie value; W3 hand calc k_v 150, 0 deg lateral, no tie = 50*410^2/(4*150*70^2) = 2.86 mm."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../review2/proofs'))
import fit_review2 as F
E, FIN_L, FIN_B, FIN_T, K_PAD_IN = 1000.0, 60.0, 80.0, 14.0, 500.0
k_fin = 3 * E * (FIN_B * FIN_T ** 3 / 12) / FIN_L ** 3
k_lat = 1 / (1 / k_fin + 1 / K_PAD_IN)
HEAD = np.array([60.0 + 0.0875 * 390, 390.0])

def wob(kv, th, riser, tie, ksb=150.0, a_lat=70.0, a_fa=75.0, F_=50.0):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
    h_top = 20 + riser + (-s * (HEAD[0] - 110) + c * HEAD[1])          # rotate about the rear-bottom edge
    h_fin = 20 + riser + (-s * (F.B296[0] - 110) + c * F.B296[1]) - 30
    h_c = 20 + riser + 150                                                 # contact height, mid-range h_w (ESTIMATE)
    out = {}
    for d, a, kt, hh, play in (('lat', a_lat, k_lat, h_fin, 0.2), ('fa', a_fa, ksb, h_c, 0.0)):
        k = 4 * kv * a * a + (kt * hh * hh if tie else 0.0)
        out[d] = F_ * h_top * h_top / k + (play * h_top / hh if tie else 0.0)
    return out, h_top

rows = []
for kv in (75, 150, 300, 600):
    for riser in (0, 40):
        for th in (0, 10, 20, 30):
            for tie in (False, True):
                o, h = wob(kv, th, riser, tie)
                rows.append(dict(kv=kv, riser=riser, deg=th, tie=tie, h_top=round(h), lat=round(o['lat'], 2), fa=round(o['fa'], 2)))
w1 = max(wob(1e9, 0, 0, False)[0].values()); w3 = wob(150, 0, 0, False)[0]['lat']
kt0 = k_lat; globals()['k_lat'] = 0.0; w2a = wob(150, 0, 0, True)[0]['lat'] - 0.2 * 410 / 1; globals()['k_lat'] = kt0
print('fin lateral k %.0f N/mm, with pad in series %.0f N/mm' % (k_fin, k_lat))
print('W1 rigid base, no tie: %.4f mm (must be < 0.01)' % w1)
print('W3 hand calc 2.86 vs model %.2f' % w3)
for kv in (75, 150, 300, 600):
    for riser in (0, 40):
        s = [r for r in rows if r['kv'] == kv and r['riser'] == riser]
        no = max(max(r['lat'], r['fa']) for r in s if not r['tie']); yes = max(max(r['lat'], r['fa']) for r in s if r['tie'])
        print(f'k_v {kv:3d} N/mm, riser {riser:2d}: worst over 0-30 deg & both directions: NO tie {no:5.2f} mm  {"PASS" if no<=3 else "FAIL"} | fin+slot {yes:4.2f} mm {"PASS" if yes<=3 else "FAIL"}')
for r in rows:
    if r['kv'] == 150 and r['riser'] == 0: print(r)
# fin travel in the slot between angles (y shift of B296-30 relative to the car), per-car wedge, mode A/B, 13 cars
F.DECK_A, F.DECK_B = 20.0, 20.0
tr = []
for cid, e, modes in F.cars(40.0):
    for mode, car in modes.items():
        ys = []
        for th in (0, 10, 20, 30):
            R, t = F.place_rimrest(th, car); p = R @ (F.B296 + np.array([20, -30])) + t; ys.append(p[0])
        tr.append(max(ys) - min(ys))
print('fin travel in the slot 0->30 deg: %.0f..%.0f mm' % (min(tr), max(tr)))
json.dump(dict(rows=rows, k_fin=k_fin, k_lat=k_lat, W1=w1, W3=w3, fin_travel=(min(tr), max(tr))), open('r3_wobble.json', 'w'), indent=0)
