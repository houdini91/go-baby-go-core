# lane 18 task 1: what the release shaft / key / arm root need for >= 2x the PETG cross-layer allowable at a 50 N thumb stall
# (catch jammed), and what the room around the shaft axis allows (measured on the 8cb5 export = 9f8f geometry, l18/shaft_room*.py).
# Allowables (review_r5/mount_research.md 1, strength.md basis): 18 MPa across layers (tension), 18 MPa interlayer shear; 40 along.
import numpy as np, math
from ddtorsion import dd
F = 50.0
T_geo = 0.796 * F * 7.61        # press along u = (-0.796 d', 0.608 t'), arm tip 7.61 above the axis at rest (ARM_B 8.79 @ 30 deg)
T = 6.8 * F                      # reviewer / ACCEPTANCE figure (includes the jaw contact offset), used as the bar
ALLOW = 18.0; BAR = 2.0
CAL = (16 / (math.pi * 5.0 ** 3)) / dd(2.5, 2.5, 0.025)      # grid -> exact for the round (staircase boundary overestimates tau)
print(f"torque at the 50 N stall: geometric {T_geo:.0f} N mm, reviewer {T:.0f} N mm (used); bar tau <= {ALLOW / BAR:.1f} MPa; grid calibration {CAL:.3f}")
print("shaft / key section (tau at 340 N mm, x the 18 MPa cross-layer allowable):")
for r, f, what in [(1.75, 1.25, 'as built: Ø3.5 double-D +-1.25 (the key in the hub)'), (1.75, 1.75, 'as built: Ø3.5 round (shaft body)'),
                   (2.5, 1.9, 'Ø5 double-D +-1.9'), (2.5, 2.5, 'Ø5 round'), (2.75, 2.75, 'Ø5.5 round'), (2.9, 2.9, 'Ø5.8 round'),
                   (3.0, 3.0, 'Ø6 round'), (3.0, 2.4, 'Ø6 double-D +-2.4'), (3.25, 2.6, 'Ø6.5 double-D +-2.6'), (3.5, 2.8, 'Ø7 double-D +-2.8')]:
    tau = T * dd(r, f, 0.025) * CAL
    print(f"  {what:45s} tau {tau:5.1f} MPa -> {ALLOW / tau:4.2f} x")
# arm root: tip force = T / L_arm; root moment at the hub radius
L, rh = 8.79, 2.6; Ft = T / L; M = Ft * (L - rh)
print(f"arm root: tip force {Ft:.1f} N, root moment {M:.0f} N mm (at the hub r {rh})")
for w, t, kt, what in [(3.6, 2.4, 1.5, 'as built 3.6 wide x 2.4 thick, Kt 1.5'), (5.0, 3.5, 1.3, '5.0 x 3.5 (full hub width), root R1, Kt 1.3'),
                       (6.0, 3.5, 1.3, '6.0 x 3.5, Kt 1.3'), (7.0, 3.5, 1.2, '7.0 x 3.5, root R1.5, Kt 1.2'), (7.5, 4.0, 1.2, '7.5 x 4.0, Kt 1.2')]:
    s = kt * M / (t * w * w / 6.0)
    print(f"  {what:45s} sigma {s:5.1f} MPa -> {ALLOW / s:4.2f} x cross-layer ({40.0 / s:4.2f} x along-layer: the arm prints flat)")
print("room (measured, axis d' 6.7 z 237.5): plug child-side (-d') face r 3.5-3.9 from the axis at t' -22..3 (r 3.52 at t' 2),")
print("  button travel cavity wall r 3.4 (d' 10.1) at t' -23.4..-20.1, hub cavity r 2.78 inside the pod; skin >= 1.2 + 0.2 journal gap")
for t, face in [(-23.2, 3.4), (-10.0, 3.87), (0.0, 3.74), (2.0, 3.52), (4.0, 3.30)]:
    print(f"  t' {t:6.1f}: nearest wall r {face:4.2f} -> max shaft r {face - 1.2 - 0.2:4.2f} (Ø{2 * (face - 1.4):3.1f})")
print("the axis cannot move: paddle r 6.5 x turn 30 deg gives the 3.36 lift (chord); the paddle tip must stay inside the catch's C-slot")
print("  (d' <= 14.5 - tip R1: axis shift <= +0.5), and the turn is fixed by the button travel 3.5 at the arm tip (z 245.1).")
