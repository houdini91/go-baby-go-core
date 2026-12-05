# review1 proofs (gate-3 style quick checks, 2026-12-01)

Python: `models/seating/laterals/viewer/.venv/bin/python` (plain `python3` for tip.py). Run from this folder.
**Every car number is an ESTIMATE.** `research/cars/estimates/` (annot, img, stl) was EMPTY when these ran, so no car shells were used. S/M/L = the ID r1 envelope (rim 220/265/310 above the deck, wall-to-footwell-front 400/480/560, footwell drop 80/100/120) plus my guesses for the dash top (200/230/260), the wheel rim (150 behind the footwell front, 40 above the dash) and the seat-out cavity (60/100/140).

| check | command | result | control (must be red) |
|---|---|---|---|
| fit / legroom, 45° toe board | `fit_legroom.py fit_legroom.json 1.0` → `fit_legroom.log` | see REVIEW1 §2 | C1: the r1 rear-edge pivot without its forward slide intrudes into the M wall by 161.9 mm (red). C2: a 250 cockpit behind a vertical 700 wall gives a −465 leg margin (red) |
| fit / legroom, vertical front wall (worst) | `fit_legroom.py fit_legroom_vertical.json 1e6` → `fit_legroom_vertical.log` | straight legs clear at 30° only in the rim-rest and raised families | same C1, C2 (red) |
| hip loss vs rim height | `wall_sweep.py` → `wall_sweep.log` | 30°, rear-edge pivot: hip forward loss ≈ 0.61·h_w − 55 mm; break-even h_w ≈ 90–100 | h_w 0 must move the hip BACK: −54.6 mm (red as expected) |
| strength | `strength.py strength_review1.json` → `strength_review1.log` | PVC and printed rails FAIL; 2020 across with the full forward load FAILs (1.59/1.14/0.85); fore-aft 2020 2.66 and 2040 2.46 PASS; dovetail knobs 1.79 FAIL; wall-shoe bolts in PE 0.50 FAIL; rim jaw 4.0 PASS | PVC 520 span (mech's 98 MPa) 0.46 red |
| tip, 15° sideways at 30° tilt | `tip.py` → `tip.log` | worst margin 1.47 (S car, mode A, raise +100); PASS | a 600 mm CG on a 300 W toy: 0.65 (red) |
| kit-off trap, bare 2020 rail end | `probe.py trap trap_meshes/rail_open --fixed rail --box=-25,-30,-30:60,30,30 --step 0.75 --into 1,0,0 --ctl-at 0,0,13` → `trap_rail_open.log` | **FAIL**: 58.5 mm (= the box; the real depth is the whole rail) inside the T-cavity | 7.5 slot: red |
| kit-off trap, rail top T-slot (wedge off) | `… --box=30,-30,-30:90,30,40 --into 0,0,-1 --ctl-at 60,0,10` → `trap_rail_topslot.log` | PASS, 1.5 mm | red (18.0) |
| kit-off trap, rail end in a 4 mm foot cap | `trap_meshes/rail_capped --fixed cap,rail …` → `trap_rail_capped.log` | reads FAIL 57.0, but the region is the SIDE slot run along its length (the axial depth measure counts groove length). Across the groove it is the 1.5 mm top-slot case. Read as: end trap closed; groove < 10 deep. Flagged for CAD re-check | red (58.5) |
| kit-off trap, ID bare plate dovetail | `trap_meshes/dovetail --fixed plate --box=-30,40,-16:30,100,40 --into 0,0,-1 --ctl-at 25,70,15` → `trap_dovetail.log` | PASS, 1.5 mm (20 wide mouth: a 12 finger fits) | red (30.0) |

Notes:
- strength.py divides every allowable by 3 for its "60 C" column. That is right for PETG and wrong for aluminium (unchanged at 60 °C); PE/PP and PVC lose about half. Read the 60 C column only for printed parts.
- Concept meshes (`make_trap_meshes.py`) are APPROXIMATE: a simplified 2020 B-type profile and the ID r1 channel.
- The fit model is a 2D rigid-chair section with a 5y P95 child (hip (20, 85), knee (−250, 65), shank + heel 360, head top (55, 663)); ESTIMATE ±30 mm. It has no car shells.
