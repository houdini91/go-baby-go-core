# Chair facts for the car mount + tilt add-on (carmount r1, gate 1)

2026-12-01. Read-only analysis. No Onshape, no MCP, no git.
Machine-readable copy: `chair_facts.json`. Raw numbers: `measured.json`, `child_cg.json`.
Scripts: `analyze.py`, `child_cg.py`, `build_json.py`, `load.py`. Run them with `models/seating/laterals/viewer/.venv/bin/python`; child_cg.py and build_json.py also run with plain python3.

**Source:** chair parts `base, left/right_arm_rest, mid_back, top_back, left/right_wing` from
`<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/` (ASCII STL, metres, ×1000).
- The base and arm-rest hole sections match the 2026-11-17 Main tessellation (`<laptop-notes>/chair_mesh/`).
- Exact hole diameters come from the B-rep (`chair_bodydetails.json`, read with `addons/laterals/tools/hole_inv2.py`).
- The top_back in the l62 set is the version with the headrest receiver.

**Frame:** mm, Z up, **−Y is the front**, mirrored about X = 0. The `left_*` parts sit at +X.

## 1. Envelope and footprint
| | value |
|---|---|
| Overall W × D × H | **330.0 × 249.9 × 391.1**: x ±165, y −90 … +159.9, z 0 … 391.1 |
| Depth without the headrest receiver lens | y −90 … 144 (plain back top). The lens (x ±29, z 330–391) reaches y 160. |
| Footprint at z 0 | **329.6 × 200.0**, a trapezoid: x ±164.8 at the front (y −90), ±152 at y 60, then chamfered to x ±80 at the rear edge y 110. Outline area 606 cm². |
| Flat underside | **590 cm² in ONE plane, z = 0**. It is shared by three parts: base 314 cm² (x ±92.1, y −90…110) and each arm rest 137 cm². The base/arm-rest seam is at x ±80 (0.14 gap). |
| Lowest point | z 0. Nothing hangs below the underside plane. |

Images: `footprint.png` and `underside_holes.png`.

## 2. Bottom holes: the "bike chair" pattern is already there
| id | where (x, y) | spec | status |
|---|---|---|---|
| **A1–A4** | (±45, −33.4), (±45, +54.5) | **Ø6.3 through** (z 0–16). **Ø20 counterbore from the SEAT TOP**, floor at z 16 (4 deep), 1 mm chamfers. The underside is a plain hole in the flat face: **no countersink, no pocket below**. | **Free** (M6) |
| A5 | (0, +34.5) | Ø6.3 through, **Ø30** counterbore from the top, floor at z 16 | **Free** (M6, centre) |

- The pattern is **90 (x) × 87.9 (y)**, centred at (0, 10.55). The centre hole sits 24 mm behind that centre.
- **Reading:** an M6 bolt drops in from the seat side. Its head and a washer up to Ø20 sit in the counterbore, which leaves 16 mm of plastic grip. The nut or thread is in the mount below. The underside face around each hole is part of the one z 0 plane, so the landing is the whole underside, not local bosses.
- This matches NOTES.md: "car ← (M6 4-hole) ← chair base".
- The bolt heads sit on the seat, under the child, so a cushion or cover must go over them.

### Other openings in the underside (keep clear or accept)
| id | where | spec | status |
|---|---|---|---|
| P | x 0, y −45 / −60 / −75 | Ø3.5 with a hex nut pocket (~5.5 AF × 2.4) below | **Used by the pommel.** The M3×25 tips end flush at z 0. Pommel README: "nothing sticks out under the seat, where the tilt mechanism is". |
| N | (±72, −75.8), (±72, +36.7) | 4.5 × 8.2 nut drop slots, ~7.5 deep | **Used**: nuts for the M5 base↔arm-rest bolts |
| R | (±59.3, 100), (±108.5, 92.5) | Ø6.3 teardrop rod channels running up the 5° back (base to z 149; arm-rest pillar to z ~389) | Open below. Unused in the CAD; purpose unknown. |
| S | arm-rest floors: 3 × 30 slots at x ±94.9 / ±109.1, y −67…−38; plus a 45° pair at (±99, 59) / (±109, 70) | Strap slots through the 20 mm floor | **The webbing runs UNDER the floor** between each pair. Leave ~3 mm or a groove at x ±88…116. |

### Side and rear mount holes
| id | where | spec | status |
|---|---|---|---|
| X1 | **Ø6.15 cross channel** along X at y −17.8, z 10.4 | x −158 … 158, **open on both outer walls** (a ray passes clean through) | Free. A full-width Ø6 rod or M6 threaded rod fits. |
| SM | M5 along X at y −75.8 and +36.7, z 10 | Ø5.3, with a Ø9 counterbore on the arm-rest outer wall | Used (arm rest → base nut). A longer M5 could clamp a bracket under the head. |
| — | Ø6.5 pommel rod holes along Y at x ±12, z 7 | From the pan front face y −90 to −33 | Used by the K pommels: keep out |
| B373 | top_back, x ±37.5, z 373 | Ø5.3 teardrop. Axis (0, 0.996, −0.087), square to the back. | Free. x 0 is lost to the headrest socket (decision 1A). |
| B296 | top_back, x ±30, z 296 | Ø5.3, Ø10 × 4.4 counterbore on the child side | Free |
| B231 | mid_back, x ±30, z 231 | Same | Free, but in the **flush zone**: nothing may stick out behind |

## 3. Seat and back planes
- **Seat top: z 20**, flat. The pan is 20 thick: 16 mm under the counterbores, 1.5 mm pommel recess at the front centre.
- **Back front plane: y = 90 + 0.0875 z.** The back reclines **5.0°** from vertical, so the seat-to-back angle is **95°**. There is a fillet at the seat/back junction: y 72 at z 25, y 89 at z 40.
- **Back rear plane: y = 110 + 0.0875 z**, from z 0 to ~330. It is one plane through the base, mid_back and top_back.
  - The car wall sits against it up to z 260, so **no protrusion behind it below z 260**.
  - Above that, the only thing behind it is the headrest receiver lens.
- The arm-rest tops are at z ~150. The wing tops are at z 390.

## 4. Mass and CG of the chair parts
Mass is mesh volume × PETG 1.27 g/cm³. All 7 meshes have 0 open edges and consistent winding, so the signed volume is valid.
**Total volume: 4,260 cm³.**

| Infill assumption | mass | CG (x, y, z) |
|---|---|---|
| **Primary: 1.2 mm shell at 100 % + 20 % infill** | **1.98 kg** | (0, **63.6**, **132.8**) |
| 1.2 mm shell + 40 % infill | 2.84 kg | (0, 62.2, 129.2) |
| Solid (upper bound) | 5.41 kg | (0, 60.7, 125.2) |

- Per part at 20 % infill: base 0.46 kg, each arm rest 0.41, mid_back 0.17, top_back 0.18, each wing 0.17 (from `chair_facts.json`).
- **Not included:** screws, headrest, side-pad kit, pommel, foam and belts. These are probably another 0.4–0.8 kg (ESTIMATE, not measured).
- **The chair CG sits 53 mm behind the M6 pattern centre** and 113 mm above the underside.

## 5. Child seated CG, ages 2–5 (ESTIMATE)
**Method:** a 5-segment model (`child_cg.py`).
- Posture: upright, back on the backrest, bare seat (z 20), thighs on the pan, shanks forward to the pedals.
- Uncertainty: about ±20 mm in z and ±30 mm in y.
- The "on-seat" column leaves out the shanks and feet, which partly rest on the car floor or pedals.

| case | weight kg | sitting ht | **whole-body CG (y, z)** | height above seat | on-seat load kg, CG (y, z) |
|---|---|---|---|---|---|
| 2y P5 | 10.5 | 462 | (−6, 170) | 150 | 9.5, (19, 186) |
| 2y P50 | 12.4 | 495 | (−14, 181) | 161 | 11.3, (13, 198) |
| 3y P50 | 14.2 | 535 | (−26, 188) | 168 | 12.8, (6, 206) |
| 4y P50 | 16.1 | 568 | (−37, 191) | 171 | 14.5, (−2, 211) |
| 5y P50 | 18.3 | 599 | (−48, 195) | 175 | 16.3, (−9, 217) |
| **5y P95** | **23.6** | 643 | **(−60, 207)** | 187 | 21.1, (−16, 231) |

**Chair (20 % infill) + child, combined:**

| case | total kg | CG (y, z) |
|---|---|---|
| 2y P5 | 12.5 | (5, 164) |
| 2y P50 | 14.4 | (−3, 174) |
| 5y P50 | 20.3 | (−37, 189) |
| **5y P95** | **25.6** | **(−50, 201)** |

- The combined CG moves **forward of the front M6 row** (y −33.4) for the bigger children. Under braking and forward tilt, the front bolts are the pivot and the rear bolts take tension.

**Sources:**
- **Weight and stature:** CDC 2000 growth charts, `wtage.csv` and `statage.csv` from cdc.gov/growthcharts/data/zscore/. Copies are in this folder. Sexes are averaged, at 24.5 / 36.5 / 48.5 / 60.5 months.
- **Sitting height:** stature × the sitting-height/stature ratio, 0.575 at 2 y down to 0.552 at 5 y. The ratio follows the trend in Fredriks et al. 2005, *Arch Dis Child* 90:807. Cross-checked against Snyder et al. 1977, UM-HSRI-77-17 (NIST AnthroKids): 5y P50 605 there vs 599 here.
- **Buttock–knee length:** Snyder 1977, via `docs/design/onshape-notes/research/anthro_calc.py`.
- **Segment mass fractions** (head 19 → 15 %, trunk 47 %, arms 10 %, thighs 15 → 18 %, shank+foot 9 → 10.5 %): an ESTIMATE following Jensen 1986 (*J Biomech* 19:359) and Jensen 1989 (*J Biomech* 22:529) for children, Schneider & Zernicke 1992 (*J Biomech* 25:145) for infants, and de Leva 1996 for the adult end point. I set the values from those papers' trends; I did not read them off tables. Treat them as ±2 pp.
- **Segment positions** (fractions of sitting height): my own estimates. A tilt or stability check should sweep ±30 mm.

## 6. Faces free to clamp or bolt to
1. **The underside plane z 0** (590 cm²). The M6 pattern lands here.
   - Keep clear: pommel screw tips (x 0, y −45…−75), the strap-slot pairs under the arm-rest floors, and the nut slots (cover them only if re-access isn't needed).
2. **The arm-rest outer walls.**
   - Vertical, normal (±0.996, 0.087, 0): toed in 5° toward the rear. x 165 at y −87 down to x 152 at y 73, z 0–149. **About 208 cm² each, flat.**
   - Only the M5 Ø9 counterbores (y −75.8 / 36.7, z 10) and the X1 Ø6.15 exit (y −17.8, z 10.4) break them.
   - This is a natural place for side brackets or a tilt-pivot axis. X1 already runs full width at z 10.4.
3. **The arm-rest front faces** (y −90, outboard of x ±60): free, but the child's legs are between them.
4. **The rear M5 rows z 296 / 373.** The rear above z 260 is open air.
5. **Not free:**
   - the rear plane below z 260 (car wall);
   - the pan front face (pommel hook and rods);
   - the seat top (child).

## 7. Keep-out zones
| what | zone |
|---|---|
| Headrest receiver | lens x ±29, y 113–160, z 330–391. M5 knobs behind at x 0, z 360 / 379. The mast and pad sit above z 391 at x ±103, y ~95–170 (approximate). |
| Side pads + carriers (r5c) | x ±(60–162), y −30…107, z 130–320. Carrier: x 115–161, y 27–107, z 168–320. Pad LOW: x 60–95, y −30…58, z 130–215. |
| Pommel | x ±40, y −245…−28, z 14–105. Ø6.5 rods enter the pan front face at x ±12, z 7. M3 tips are flush at z 0. |
| Child legs and feet | x ±~90, forward of y −90, from about z −100 (pedals) to 110 |
| Car rear wall | behind y = 110 + 0.0875 z, z 0–260 |
| Strap webbing | under the arm-rest floors, x ±(88–116), y −68…−37 and 50…80, z −3…0 |

## Images
- `underside_holes.png`: the z 0 section with every hole labelled. It is drawn as seen from above through the seat; mirror L/R for the view from below.
- `side_profile_mounts.png`: silhouette plus the x 0 section, the seat and back planes, the M5 rows, the flush zone, keep-outs and the chair CG.
- `footprint.png`: the z 0 contact outline over the plan silhouette, with the M6 pattern and the CG.

## Open / not measured
- What the Ø30 centre counterbore and the R rod channels were designed for. Ask the owner, or check the chair FS feature names.
- Whether the printed chair actually has M6 bolts or a bracket fitted today.
- The real print settings. The mass depends mostly on infill.
