# lane 17 (mech review 3 / 5): hand estimates, ESTIMATE only.
# (1) release shaft double-D key in torsion and the release-arm root in bending at a thumb force F (reviewer: T = 6.8 N mm per N
#     of press, key tau ~ 0.2 T MPa; arm root sigma scaled from the reviewer's 41-69 MPa at 30-50 N with Kt 1.5).
# (2) tenon 13 in its sleeve: a 300 N forward (y) or vertical (z) pad load at the pad face makes a moment at the joint; the tenon
#     carries it as a bearing couple over its length (resultants at 1/6 and 5/6 of the length -> lever 2/3 L).
# (3) 60 C: PETG strength ~1/3 of room temperature (r5 strength.md:55); the carbon-pin fuse does not derate.
TAU_ALLOW = 22.0   # PETG interlayer shear, MPa (the shaft prints on its flat)
SIG_ALLOW = 45.0   # PETG in-plane bending, MPa (typical, not measured)
for F in (11.0, 17.9, 30.0, 50.0):
    T = 6.8 * F; tau = 0.2 * T; sig = 69.0 * F / 50.0
    print(f"press {F:5.1f} N: shaft torque {T:6.1f} N mm, key tau {tau:5.1f} MPa (x allow {TAU_ALLOW / tau:4.2f}); arm root sigma {sig:5.1f} MPa (x allow {SIG_ALLOW / sig:4.2f})")
L_T, W_T, H_T = 13.0, 16.0, 24.0
for depth, xs in (('D0', 104.0), ('D1', 92.0), ('D2', 80.0), ('D3', 68.0)):
    xe = 128.4; face = xs - 27.5           # pad face x at the chest (F20: xs - 4.5 - 20 - 3)
    lever = xe - L_T / 2 - face             # from the pad face to the tenon's mid-length
    for dirn, b in (('forward y (bears on the 24-tall faces)', H_T), ('vertical z (bears on the 16-wide faces)', W_T)):
        M = 300.0 * lever; Fc = M / (2.0 / 3.0 * L_T); p = Fc / (b * L_T / 2.0)
        print(f"{depth} pad face x {face:5.1f}, lever {lever:5.1f}: 300 N {dirn}: M {M / 1000:5.1f} N m, couple {Fc:6.0f} N, bearing {p:5.1f} MPa")
print("60 C: divide every PETG margin by ~3 (fuse unchanged): lateral corner wing dent 352 N -> ~117 N, below the 348 N fuse;"
      " forward corner wing dent 298 -> ~100 N; teeth 1.99 x fuse -> ~0.66 x; catch 2.77 -> ~0.92 x (l17/dirs17.log x 1/3)")
