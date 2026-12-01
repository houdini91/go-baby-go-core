# Lane 10, lead decision 3: is button B (fitted from outside, flange snaps past the lip 0.1/side) captive against a child
# pulling/prying it? Needs >= 40 N. Geometry = gbg_sidepad_r5c.fs @ 219d612 (BT_W 12, FL_W 12.8, FL_T 0.6, LIP_W 12.6,
# SL_OUT 13.4, SL_IN 12.4, SL_H 2.4, SL_SPLIT 1.0, recess SL_OUT + 0.2). Run: python3 pulloff.py (stdlib only)
import math
E = 2000.0; SY = 50.0; TAU = 30.0; MU = 0.3; TOL = 0.10          # PETG (MPa), print tolerance per side (P1S, mm)
BT_W, BT_H, FL_W, FL_T, LIP_W = 12.0, 24.0, 12.8, 0.6, 12.6
SL_OUT, SL_IN, SL_H, SPLIT, REC = 13.4, 12.4, 2.4, 1.0, 13.6
def perim(w, h): return math.pi * w + 2 * (h - w)                 # stadium w x h
print("A. what holds the button in (as built):")
ov_lip = (FL_W - LIP_W) / 2; ov_sl = (FL_W - SL_IN) / 2; give = (REC - SL_OUT) / 2
print(f"   flange {FL_W} vs lip opening {LIP_W}: {ov_lip:.2f}/side; flange vs sleeve inner {SL_IN}: {ov_sl:.2f}/side, sleeve can open"
      f" {give:.2f}/side into its recess -> net {ov_sl - give:.2f}/side")
# the flange rim is a 0.4-wide, 0.6-thick ledge round a solid cap: it cannot flex 0.1 (cantilever strain 1.5 t d / L^2)
L = (FL_W - BT_W) / 2; strain = 1.5 * FL_T * 0.1 / L ** 2
print(f"   flange ledge {L:.2f} wide x {FL_T} thick: bending it 0.1 = {100 * strain:.0f} % strain (PETG yields ~4 %) -> it shears/shaves,"
      " it is NOT a snap")
# the split sleeve: C-ring, R from the stadium perimeter; gap opening force (Castigliano, curved beam, F at the split ends)
R = perim((SL_OUT + SL_IN) / 2, BT_H + 1.4) / (2 * math.pi); t = (SL_OUT - SL_IN) / 2; I = SL_H * t ** 3 / 12
dgap = 2 * math.pi * ov_sl
F_open = dgap * E * I / (3 * math.pi * R ** 3)
print(f"   split sleeve (wall {t:.2f}, R {R:.1f}): opening it {ov_sl:.2f}/side needs {F_open:.3f} N at the split -> no stiffness to lean on")
# pull-off = the retention face. Square faces lock (atan(1/mu) = 73 deg); a printed edge is rounded ~0.2, so with 0.1..0.2
# overlap the contact sits ON the round -> effective face angle ~45 deg -> F = P (mu + tan a)/(1 - mu tan a), P = sleeve force
a = math.radians(45); f45 = (MU + math.tan(a)) / (1 - MU * math.tan(a))
print(f"   retention on a rounded 45 deg contact: F = {f45:.2f} x P -> {f45 * F_open:.2f} N via the sleeve;"
      f" via the lip (rigid): shaving the {ov_lip:.2f} ledge over {perim(LIP_W, BT_H + 0.6):.0f} mm")
plough = SY * ov_lip * perim(LIP_W, BT_H + 0.6)
lo = SY * max(0.0, ov_lip - TOL) * perim(LIP_W, BT_H + 0.6)
print(f"   ledge ploughing at the lip ~ sigma_y x overlap x perimeter = {plough:.0f} N nominal, {lo:.0f} N with -{TOL} print tolerance per side")
print(f"   => pull-off as built: {lo:.0f} .. {plough:.0f} N; the same ledge must be shaved going IN, and a {TOL}/side print error"
      " removes it -> NOT reliably >= 40 N: REJECT (lead rule: deepen the snap or the drop-in channel from under the collar)")
print("B. drop-in from under the collar (chosen): flange bigger than the lip, button + sleeve placed from inside, chimney closed by")
for fw in (13.4, 13.8):
    ov = (fw - LIP_W) / 2; shear = TAU * FL_T * perim(LIP_W, BT_H + 0.6)
    bend_t = 1.0
    print(f"   flange {fw} (overlap {ov:.2f}/side, {ov - TOL:.2f} after -{TOL}): flange rim shear {shear:.0f} N; lip ({FL_T} flange on a 2.5 lip)")
