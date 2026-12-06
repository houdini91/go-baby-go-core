# MECH proposal: r5c-flush-oval (A flush collar, B oval button)
Files: `oval_forces.py` + `forces_runs.log` / `forces_pick.log` (forces.py, both controls red, VALID-MU0 0.00), `oval_strength.json` + `strength.log`.

## Ruled out first (A, rigid, straight push, PINCH-5 by closest-point distance)
Statement: in a straight push the seated closest-point distance between the collar's leading face and the wing is >= 5. Every sight line across the joint crosses at least that distance. So **no rigid geometry reads as a continuous surface**. The smallest visible feature is a joint >= 5.0 wide (today 5.5, with a measured 5.51).
- **Lap / skirt in a wing recess:** the skirt slides parallel to the wing at normal clearance g. Its leading edge passes the wing corner at distance g, so g >= 5. The skirt then stands g + 1.5 skin = >= 6.5 proud, or the recess is >= 6.5 deep (wing shape and kit-off look change). That is worse than today. OUT.
- **Recessed seat (collar into a wing pocket):** the same g >= 5, now as a ring all around the outline, plus a pocket in the wing. OUT.
- **Scarf / chamfered joint at angle th:** the closest distance is a*sin(th), so the visible width is 5/sin(th) >= 5. A square face is already optimal. OUT.
- **Leaning on the instrument:** faces with normal.v <= 0.3 are not judged by pinch.py, and `--keep` excludes points. A tangential lip that escapes the filter is still a shear pinch for a finger. Not used.
- Only non-rigid route (out of scope, one line): a soft TPU lip that touches the wing could read as zero gap.

## A pick: "flush skin + soft cove" (the 5.5 neck becomes a designed groove)
1. The collar outer skin is the wing's outer surface extrapolated along -t' (G1, same d' 27.0 general outline at the joint; the bulge starts at t' -10, behind the face). Proud goes from **0.8-0.9 to 0.0**.
2. The collar rear edge rolls into the neck with **R 4** (kit side). The flat 5.5-off rear face, the "small wings" (6.0 above / ~5 below the plug), becomes a rolled lip. The wing mouth rim keeps its existing round (no wing change).
3. Neck floor = plug top, filleted to both walls, **constant depth ~4** all around (today 2-5 on the parent side).
   Result: a U groove, narrowest **5.5** at the valley (closest point, unchanged: rounds only remove material, so the distance can only grow). It is about **10 mm wide at the surface**, reads like the pommel arm groove, and has no shadow slot.
   **Smallest remaining visible feature = this groove.** Pinch margin 0.5 mm, so the neck must not shrink with tolerance.

## B pick: 12 (t') x 24 (z) stadium, cap t' -27..-15 (rear edge kept at -15, so the tip block, bolt and link TC -2 are unchanged)
- **Webs:** 3 -> **2 webs, 4.3 thick, slots 4.9 (< 5)**. They sit at z 235.8-240.1 / 247.9-252.2 and leave the cap where its rim starts to curve (rim t' ~-15.4 at z 236 / 252). Centre rib **7.2** (today 6.6). The 3 webs at z 230.8/257.2 fall outside a 232-256 stadium. Three webs inside 12 leave 0.95 ribs: OUT.
- **Forces** (forces.py, same spring MW 6 x 0.35 x 45, button spring moved to the cap centre t' -21, skirt guides -27 / -21). Thumb positions -21 / -26 / -16:
  press mu .2 **8.27 / 10.09 / 7.00** (worst 10.09 <= 12; centre 8.27 >= 8, thin); mu .3 13.06 <= 15; return mu .3 **1.82** latched / 1.85 stroke; re-latch 1.86; insert 5.00; solid margin 1.40.
  Keeping the spring at -23.5 drops the centre press to 7.98: **PRESS-MIN FAIL**. Rear guide -17..-23: worst 9.9-10.5, return 1.79-1.92.
- **Plug strength:** total slot width 9.8 vs 13.8 today, and the outer slot edges move about 5 mm inward from the z-extreme fibres. That is material added only, so >= today (2.02 / 2.04 x fuse at t' -11.8 / -13.27). Expected higher, not measured.
- **STR-STALL is the binding item** (50 N, worst thumb -26, lever 11.7 to the web exit t' -14.3, 9 MPa):
  2 webs 4.3 x 6.3 = **10.28 MPa, 0.88 FAIL** (today 3 x 4.0 x 6.3 = 7.75). Fix: **web depth >= 6.73 at the exit section** (4.3 x 6.8 -> 8.83 MPa, 1.02). The other route, total web width >= 9.8 at h 6.3, breaks slot < 5. Full bar at t' -21 (24-6.6 wide): 8.25 MPa, 1.09.
- **Snap arms:** move to t' -22.5..-19.5 (centred on the stadium; the rim at -17.6 loses 1 mm in z), z ends 232 / 256. They stay forward of the crease band (-24.3) and clear of the webs (t' >= -15).
- **Tell strip:** the z-low wall is now a semicircle. Make it an **arc strip** on R 6 + clearance, ±60 deg (chord ~10). It prints flat, at the same z-low place. Repeat the lane 28 ray test.
- **Collar-top flag (lane 33):** the window at t' -24..-20.8 now overlaps the A roll (R4 from t' -20). Move it to about t' -26..-23.

## What the proof must show
1. pinch.py straight push 60, cove collar + plug vs wing, 3 seeds: 0 mm2, min seated gap >= 5.5 nominal. Include the mouth-lip spot from the smoke test (d' 2.8, t' -17.2, z 236, 0.5-0.9 mm2) and the overtravel control red.
2. Look: parent / front / standing 3/4 / close-up renders vs the wing. Proud 0.0 +-0.1 everywhere; groove depth constant; no flat rear face.
3. forces.py on the CAD contacts (real skirt guide d' ranges, spring at -21): PRESS-MIN >= 8 with margin (8.27 is thin).
4. STR-STALL on the measured web section at t' -14.3 (re-measure h: WEB_FLOOR 5.3 may make it smaller than l26's 6.3). Plug sweep >= 2.02 x at -11.8 / -13.27.
5. assembly.py: button + bolt pair dropping along -d' through the stadium + 2 slots; snap-arm flex zones apart; printcheck z-high on the bed.
6. probe close (U 8.9), trap kit-off, edge probe R1.5 on the stadium rim and slot mouths. Tell rays latched / unlatched.
Owner-visible deviations: groove about 10 wide (vs a 5.5 line); thumb ends 1 mm from the stadium rim.
