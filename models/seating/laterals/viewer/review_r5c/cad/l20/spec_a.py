# lane 20: Concept A (straight push + ONE sliding bolt into the parent wall) -- the dimensioned spec as numbers, S frame (d', t', z)
# of the LEFT side (right = mirror). Single source for l20/*.py. Every number here is a DESIGN value (Phase 1), not as-built.
import math
XH = (0.7958, -0.6083)                 # world +x in (d', t')
U = (-0.7958, 0.6083)                  # press / retract direction (world -x): INBOARD and REARWARD
N_BOLT = (0.6083, 0.7958)              # bearing-face normal on the carrier (the face contains U and z: a pull cannot drive the bolt)
WALL_D = 19.85                         # socket parent wall (plug face 19.5 + XCLR 0.35)
# ---- plug: prismatic 17 x 90 stadium (XD 2.5-19.5, XZ 210-300), mouth -> t' 10, no turn; lane 13 bands kept (0.15 / side)
NECK = 5.5                             # every carrier surface outside the mouth projection >= 5.5 off the wing (collar rear trim)
# ---- slider (button + bar + bolt, ONE printed part, travels along U)
SL_Z = (232.0, 256.0)                  # slider z band (the r5b cap 12 x 24 sets it); prints flat on z 232
E_BOLT = 7.0                           # engagement along U past the wall at the latched position
G_BOLT = 3.0                           # guided length inside the plug when latched
W_N = 6.0                              # bolt width normal to U (along N_BOLT)
L_BOLT = E_BOLT + 0.35 + G_BOLT        # 10.35 along U
STROKE_REL = E_BOLT + 0.3              # retract to clear the wall (release point)
STROKE = E_BOLT + 0.9                  # hard stop: the cap's back face on the collar's cavity floor
T_F = -4.0                             # pocket front face meets the socket wall at t' -4.0 (l20/sweep_fit.log window -5.25..-3.0)
SETBACK_WALL = 1.5 / math.tan(math.radians(52.6 / 2))   # R1.5 on the 52.6 deg wall edge (face // U): 3.04
FLAT_S = (SETBACK_WALL, E_BOLT - 1.5)  # flat contact along x (from the wall) after the wall-edge and bolt-tip R1.5
FLAT_Z = (SL_Z[0] + 1.5, SL_Z[1] - 1.5)
BOLT_FLAT_A = (FLAT_S[1] - FLAT_S[0]) * (FLAT_Z[1] - FLAT_Z[0])   # 51.8 mm2
BOLT_H = SL_Z[1] - SL_Z[0]; BOLT_WN = W_N
BOLT_LEVER = E_BOLT / 2 + 0.35         # bending lever of the load on the bolt from the plug face
POCKET_T = (T_F, T_F + W_N / 0.7958 + 0.5)   # pocket opening on the wall, t' (front face .. rear + 0.5 lead-out)
POCKET_DEPTH_D = E_BOLT * 0.7958 + 0.35      # d' depth of the pocket (tip face // the wall): 5.92
POCKET_Z = (SL_Z[0] - 0.25, SL_Z[1] + 0.25)
BULGE_ADD = 1.5                        # local bulge growth over the pocket (13.5 -> 15.0, outboard only, faired)
# ---- spring: the ONE type (OD 6 x 0.6, free 16, k 1.18, solid ~5.35); preload 1.0 at latched
K = 1.18; FREE = 16.0; SOLID = 5.35; L_LATCH = 15.0
# ---- lead-in on the bolt's rear-outboard corner (meets the mouth lip, then rides the wall)
LEADIN_DEG = 30.0                      # face angle to the insertion direction (t')
# ---- bar: 4.5 thick (d'), slider z band, latched d' 12.0-16.5 in the neck/plug (recessed 3 below the plug face: insertion band)
BAR_D = (12.0, 16.5)
# ---- plug section at the throat with the slider slot (d' 5.45-19.5 x z 231.75-256.25 removed): estimates for strength_a.py
PLUG_SEC = (1125.0, 922000.0, 26000.0, 17.0, 90.0)   # A, I (vertical bending, about d'), I (lateral, about z), width d', height z
