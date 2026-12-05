# Item 8: carbon-pin skin 1.00 (rule >= 1.2)
**Real? YES, but only over the last 2 mm of each pin (the tenon tip).**
- carbon_skin.py (l51): 1.00 at x 115.4 on all 8 pins, "outside 0.4 %"; its control (SKIN=3) is red (1.40). Point = 0.25 from the pin end (pin x 115.15..137.15; tenon tip x 115.1).
- Section (tools_C/sec.py, stl_l51 L-LO carrier, vertical rays at y 33.5/42.5): tenon top z 193.77 @x115.3, 194.22 @115.6, 194.59 @116.0, 194.97 @117, 195.00 from 118 = an ~R2 round on the tenon TIP edges.
- Radial ray probe from each pin axis (tools_C/cs2.py): skin min **0.77** over x tip+0.25..+2.0; **1.85** from tip+2 to the arm. Same on all 4 L pins.
- Baseline (negative history): l16 54c8 1.50 / l17 8cb5 1.50 (carriers 1.40), min then on the y side, no tip round; first 1.00 = fs37d (l37/checks/carbonskin_fs37d.log).

**Cause (FS file:line, fs47i):** lane 34 (c5a33a9) joins the tenon BEFORE the collar rounds (`gbg_sidepad_r5c.fs:2918-2921`, union `tnu`).
The collar-box edge scans `convexIn(context, body, [-40, 30, -44, tCut+1, 165, COL_Z1], 1)` at **2973** (collar round R3..1.5),
2991 (seam), 3013 (round 2), 3029 (round 3), 3048 (D1 re-check) take edges by midpoint; the tenon tip edges sit at
d' -45..-34, t' -29..-15, z 171..195 (sframe.toS of the tip corners) = partly inside the box, and the fillet propagates round
the tangent tip loop (R3 corners). Lane 8's rule "not round the tenon (hidden in the depth piece)" (line 2884) only covered the arm-root scan.

**Fix (C.diff):** new `convexInK(..., cid)` = convexIn minus edges adjacent to `qCreatedBy(cid + "ten", FACE)` (same test as line 2884);
the 5 collar-box scans call it. No other geometry changes; the tenon is inside the depth-piece sleeve (not reachable, not a kit_sharp target).

**Proof (local):** with the tip un-rounded the tenon section is the plain 16 x 24 R3 rrLoft (TEN_*, line 57): pin (±4.5, ±9) to the top
flat z ±12 = 3.0 - 1.15 = **1.85** = the skin measured on stl_l51 everywhere the round does not reach (cs2.py "x>=tip+2" 1.85).
Pins end flush at the tip by design (lane 16), so 1.85 holds to the end face. Forces / plug sweep / |x| untouched (hidden part).
Risk: the tip loses its accidental lead-in; l16-l33 built and fitted without it (depth piece sleeve CL 0.2).
CAD acceptance: carbon_skin.py >= 1.2 (expect ~1.85 at x 115.4), control SKIN=3 red; kit_sharp must not list the tenon (inside the sleeve).

**Status: CAD-READY.**
