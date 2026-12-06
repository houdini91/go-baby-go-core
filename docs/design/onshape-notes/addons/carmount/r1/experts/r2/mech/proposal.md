# carmount r2: MECHANICAL proposal (2026-12-02)

Every car number is an **ESTIMATE**. The car shells are ±10–15 %, and 10 of the 13 are class analogies, so they fall into about 6 distinct shapes. The shells have no dash and no wheel: I assumed a dash top 230 mm above the seat and the wheel rim 150 mm behind the front wall. The child model is ±30 mm. All work is in `work/`:
- `fit_r2.py` → `fit_r2.json` and `table_r2.md`, with every car, mode, angle and family. Controls C1 and C2 are red. C3 reproduces the trade line, slope 0.700 = tan 35°.
- `mech_r2.py` → `mech_r2.log`. Its control reproduces review 1's 935 N (I got 939).
- Sketch: `sketch_rimrest.svg`. The chair outline is approximate, drawn from the chair_facts planes. It is not a section.

## 1. QUESTION 1: can tilt keep the rearward position?
**Nothing beats the 0.7 line while the chair back touches the rim. That is geometry, not design.** Any pose with the back line through the rim corner moves the hip along the back. At angle θ the hip gains tan(θ+5°) mm of rearward position per mm of rise: 0.27, 0.47 and 0.70 at 10°, 20° and 30°. Rim-rest, back stay as pivot, raise and drop are all points on this one line (C3 = 0.700).

**The only way off the line is to move the rim itself. That is mode B.** With the seat out:
- the wall moves back by the seat-back thickness (ESTIMATE 40);
- the stop becomes the lower body rim (side-wall top);
- h_w (the rim height above the chair underside) falls from 124–282 mm to 57–146 mm.

Below h_w ≈ 89 mm, tilt moves the hip back. This break-even is the same at 10, 20 and 30°.

**At 30°, R2-A rim-rest (hip / rise / legs with the wheel off / knee to the wheel rim with it on).** Hip and rise are measured from mode A at 0°; + means further back or up.

| car (ESTIMATE) | mode A (on the seat) | mode B (seat out) |
|---|---|---|
| PW Jeep / Barbie Jeep | −12 / +56 / clear / **−5** | **+52** / +51 / clear / 58 |
| PW Dune Racer | −54 / +71 / clear / 76 | **+44** / +54 / clear / 172 |
| PP Gator, RZR, TY327424 | −49 / +69 / clear / 61 | **+61** / +48 / clear / 167 |
| Jumbo Jeep truck | −84 / +82 / clear / −26 | +42 / +54 / clear / 48 |
| Silverado | −49 / +69 / clear / −40 | +30 / +59 / clear / 12 |
| CLA45, McQueen, Veneno, Land Rover, Porsche | −43…−89 / +67…+84 / clear / −36…+9 | +17 / +64 / clear / −15…−22 |

- **Mode B keeps the hip behind its mode-A 0° position at 30° in all 13 cars** (+17 to +61 mm). In 7 of 13 it is also behind its own mode-B 0° position (+34).
- **Legs (straight, wheel off):** at 0° every car is short, by 3–217 mm. In mode B every car clears over the dash from 20°. In mode A, 7 cars clear from 20° and 6 only at 30°.
- **Wheel on, 30°:** the knee is under 25 mm from the wheel rim in 9 of 13 cars in mode A and 6 of 13 in mode B. **30° with the wheel on is a per-car check (H8).**
- **Head:** at least 177 mm from the rim or rear deck in every pose. These are open cars; I did not model a roof or roll bar.
- The R2-B low wedge in mode A loses 28–124 mm at 30°.
- "B-low", hanging the deck 40 mm into the cavity, lowers the seat by 36 mm but loses rearward position from 10°. Use it only at 0°.
- To hold the 0° position in mode A, the rear-edge raise must be h_w·(1 − tan5°/tan(θ+5°)) − 60 / 74 / 78 mm (10 / 20 / 30°). That comes to **86–169 mm at 30°**, so I reject it.
- The 0–30° tables for all 13 cars, with seat rise, head and both wheel cases, are in `work/table_r2.md`.

## 2. Pick: R2-A rim-rest, per-car wedges. Runner-up: R2-B
**What the parent does:**
1. Measure the rim height above the seat (mode A) or above the ledge (mode B).
2. Print the 4 wedges from one parametric file.
3. Lay the 2020 deck in. The front feet bear on the front wall of the seat opening (mode B) or hook the seat's front lip (mode A).
4. Hook the jaw over the rim.
5. Drop the keyed wedge onto the rails and bolt its 2 rear T-nuts.
6. Drop the chair on and fit its 4 × M6.
7. Fit the stay: 2 × M5 at z296, and 1 bolt into the jaw.

The angle is changed with the child out (Q1a).

The child touches only the chair. The back rests on a rounded pad on the jaw.

**Why it is mechanically better than R2-B:**
- The back is supported in compression at every angle.
- R2-A rotates about the rim contact, so **the stay length is the same at all 4 angles. That means one stay hole per car.** R2-B's contact slides up the back by 0.03, 0.10 and 0.22·h_w, so it would need a slot or 4 holes.

**Parametric wedge**, using h_w = rim − deck (deck 28 mm in mode A, 32 mm in mode B):
- **rear raise = h_w·(1 − cos θ + 0.0875 sin θ)**, which is 0.030, 0.090 and 0.178·h_w;
- **set-forward = h_w·(sin θ − 0.0875(1 − cos θ)) + 6 mm for the jaw**, measured from the wall face (in mode B, the body wall);
- front height = raise + 200 sin θ.

**Print:** the wedge on its side, with the notches as vertical slots; the jaw on its back, so the hook needs no supports. CAD effort is about 1 day: one parametric wedge feature, plus the jaw, plus the feet.

R2-B is the runner-up. It keeps the lowest seat, head and CG (rise +34 instead of +48…+84) and is about equal in mode B. Pick it if the therapist caps the seat rise.

## 3. Role questions
1. **Load share in the 1.4 kN forward hit.** The stay runs nearly parallel to the back, so it is a keeper, not a tie. By stiffness it takes 0 % (single-skin rim), 12 % (blow-moulded box rim, ESTIMATE 160 N/mm) or 79 % at most (rigid rim). **The deck therefore carries 100 % of the forward load.**
   - **Orientation: 2020 FORE-AFT (2.66×)**, with the load running along the rail into the front feet.
   - The feet bear in compression on the opening's front wall: about 0.9 MPa on 2 × 40 × 20 mm, against 20 MPa for PE. Their bolts take no shear: an M5 in 2.5 mm PE is good for only 175 N.
   - 2040 across is rejected because it has no natural front stop and its bolts would carry the load in bearing.
   - Use 2 × 2020 cross members with stock corner brackets so the frame sits on the side ledges.
2. **Rim jaw.**
   - The slot is 6 mm wide, with snap-in PETG shims of 0/1/2 mm for rims 2–4 mm thick. The hook is **20 mm deep and 100 mm wide**.
   - Design load is 500 N (more than 2× the 12 % share, and covers rebound). Rim lip shear-out on 2 mm × 100 mm is 2.5 MPa, about 4× cold and about 2× at 60 °C (ESTIMATE PE). The printed jaw is 2.7× at 60 °C (review 1 scaled).
   - **Back pad:** 2 × 40 × 30 mm pads at x ±60, R ≥ 1.5. At 500 N they bear 0.2 MPa. The contact on the back is at z = h_w: 124–282 in mode A and 57–146 in mode B.
   - Above z 260 (mode A in the Jumbo, Land Rover and Porsche), the pads must stay under z 325 and outside x ±29, to clear the headrest lens and the B296 counterbores.
   - **Stay:** an Al flat 25 × 3, 3.3×, unaffected at 60 °C. Its length is |296 − h_w| along the back, with one hole per car.
3. **Rear M6 tension.**
   - **Chair to wedge, per bolt:** the tension FALLS with tilt: 939, 861, 756 and 629 N at 0, 10, 20 and 30°. With the CG 30 mm higher, the worst case is 1,084 N. Moving the chair as a block does not change this.
   - **Wedge to rail, at the 2 rear T-nuts:** the tension grows with tilt and raise. At 30° it is 986 N with no raise, plus 4.3 N per mm of raise. R2-A's worst case, raise 50, is **1,200 / 1,300 N** (CG +30). Raise 100 gives 1,515 N, which is review 1's "1,505".
   - **Nut pocket and heads on PETG: use Ø24 fender washers.** At 1,250 N they bear 2.97 MPa, 8.4× cold and 2.8× at 60 °C. A Ø18 washer drops to 1.48× at 60 °C (FAIL), and a bare nut to 0.65× hot.
4. **Mode A load path:** rails → bolted through the car seat shell, with feet hooked over the seat's front lip → the seat's own 2–6 screws or knobs → the body. **The weakest link is the seat's own fixing** (unknown plastic bosses). Coupon (d) decides it.

## 4. What gate 3 and the coupons must show
| item | limit |
|---|---|
| fit, per car, on the owner's measured h_w, cockpit length and seat-back thickness | knee to wheel ≥ 25 mm or wheel off; head ≥ 50 mm; no wall intrusion; C1, C2 and C3 red |
| (a) rim jaw on a 2.5 mm PE/PP offcut (or the car's own rim) | ≥ 1,000 N (2× 500) with no lip tear-out; also at a 60 °C soak |
| (b) wedge notch plus 2 rear T-nuts on a 2020 offcut | 1.5 kN forward on the notch, and 2.6 kN uplift on the T-nut pair (2× 1,300) |
| (c) stay | all aluminium, so no 60 °C test is needed. If any printed part stays in its path, run (c) at 60 °C |
| (d) mode-A seat fixing: deck on the real car seat, ratchet strap and crane scale at deck height | ≥ 1.4 kN forward, or mode A is limited to lower speeds / proof test only |
| proof test | 3 drives into a 50 mm step with 25 kg, at 0° and 30° |

## 5. Risks
- **The whole Q1 answer rests on the mode-B rim being the low body rim plus the seat-back thickness.** Both are placeholders. If a car's seat back is the body wall (the Jeep listing hints at this), mode B gains only the deck height.
- The dash and wheel positions are guessed, and the knee-to-wheel figures are within the ±30 mm noise.
- The T-nut uplift of 1.2–1.5 kN in the 2020 slot is untested. Coupon (b) decides it.
- R2-A adds +48 to +84 mm of seat rise at 30°. The tip check passed at +100 (1.47).

**BOM (ESTIMATE, ₪):** 2020 × 4 at about 400 mm ≈ 60; corner brackets × 8 ≈ 16; M6 slide-in T-nuts × 10 ≈ 10; 25 × 3 Al flat, 300 mm ≈ 15; Ø24 fender washers and M5/M6 bolts from stock ≈ 10; PETG about 1 kg (deck feet, jaw, 4 wedges) ≈ 80. **Total ≈ ₪190**, plus a crane scale for the coupons (≈ ₪40).
