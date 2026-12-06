#!/usr/bin/env python3
"""carmount r2 MECH hand numbers (paper; ESTIMATE). Rear M6 tension in the 1.4 kN forward hit, per pose, about the
chair's front-bottom edge (y -90, z 0), with gravity; the stay share bounded by a stiffness ratio; tables from fit_r2.json.
Control: 0 deg must reproduce review1's ~935 N per rear bolt (stay off)."""
import json, math
import numpy as np
F, M, g = 1400.0, 25.6, 9.81
CG = np.array([-50., 201.]); FRONT = np.array([-90., 0.]); REAR = np.array([54.5, 0.]); W = M * g
def rot(th):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th)); return np.array([[c, s], [-s, c]])
def tension(th, dz_cg=0.0, stay_frac=0.0, vert=1.0):
    R = rot(th); cg = R @ (CG + [0, dz_cg]); fr = R @ FRONT; rr = R @ REAR
    # moments about the front edge (car frame, +y rear, z up); forward force = -y at the CG; gravity -z
    arm_f = cg[1] - fr[1]                      # forward force tips the chair forward about the front edge
    m_tip = F * (1 - stay_frac) * arm_f - vert * W * (cg[0] - fr[0])
    n = R @ np.array([0., 1.])                 # bolt axis = chair z
    d = rr - fr; lever = abs(d[0]*n[1] - d[1]*n[0])         # perpendicular lever of a bolt force along chair z
    return max(m_tip, 0) / lever / 2           # per bolt (2 rear bolts)
rows = []
for th in (0, 10, 20, 30):
    for sf in (0.0, 0.15):
        rows.append((th, sf, round(tension(th, 0, sf)), round(tension(th, 30, sf)), round(tension(th, 0, sf, 0.0))))
print("deg stay_share  T/bolt  T(+30 CG)  T(no gravity)")
for r in rows: print(r)
ctl = tension(0)
print(f"CONTROL 0 deg, no stay: {ctl:.0f} N per bolt (review1 cross-check ~935) -> {'ok' if abs(ctl-935)<30 else 'MISMATCH'}")
# stay share bound (rotational stiffness about the front edge, ESTIMATE)
kb = 3000.0                                    # N/mm, M6 + 15 mm PETG wedge web + T-nut, per bolt (ESTIMATE)
for name, krim in (("single-skin PP rim", 0.2), ("blow-moulded box rim", 160.0), ("rigid (upper bound)", 5000.0)):
    ks = 1/(1/krim + 1/52000.)                 # Al flat 25x3, 80 long in series
    rs, rb = ks * 324**2, 2 * kb * 144.5**2
    print(f"stay share of the pitch moment, {name:22s}: {rs/(rs+rb)*100:5.1f} %")
# nut pocket / washer at the 30 deg tension
T30 = tension(30, 30)
for nm, od in (("M6 nut only (AF10)", None), ("Ø18 washer", 18), ("Ø24 fender washer", 24)):
    A = (86.6 - 28.3) if od is None else math.pi/4*(od**2 - 6.4**2)
    s = T30 / A
    print(f"wedge nut pocket {nm:20s}: {T30:.0f} N / {A:.0f} mm2 = {s:.2f} MPa; margin {25/s:.2f} cold, {25/3/s:.2f} at 60 C (2x needed)")
json.dump(dict(rows=rows, T30_cg30=T30), open('mech_r2.json', 'w'))
# wedge-to-rail hold-down (2 rear rail fastenings), tipping about the wedge front-bottom on the rails, raise z above deck
print("\nwedge-to-rail rear hold-down per fastening (CG nominal / +30):")
for th in (0, 10, 20, 30):
    R = rot(th)
    for z in (0, 25, 50, 100):
        out = []
        for dz in (0, 30):
            cg = R @ (CG + [0, dz] - [110, 0]); fe = R @ (FRONT - [110, 0])
            h = cg[1] + z; lever = abs(fe[0]) - 10
            m = F * h - W * (cg[0] - fe[0]); out.append(m / lever / 2)
        print(f"  {th:2d} deg raise {z:3d}: {out[0]:5.0f} / {out[1]:5.0f} N   (wedge base {abs(fe[0]):.0f})")
for nm, od in (("Ø18 washer", 18), ("Ø24 fender washer", 24)):
    A = math.pi/4*(od**2 - 6.4**2); T = 1250
    print(f"wedge-to-rail bolt head on PETG, {nm}: {T} N -> {T/A:.2f} MPa; {25/(T/A):.2f} cold, {25/3/(T/A):.2f} at 60 C")
