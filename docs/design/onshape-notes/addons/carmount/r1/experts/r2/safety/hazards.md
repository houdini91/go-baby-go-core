# Car mount r2: hazard map update (child-safety / ergonomics, round 2)

2026-12-02. This updates `r1/experts/safety/hazards.md` (H1–H22 still apply; the rows below are the ones the shortlist changes).
**Every car number is an ESTIMATE.** It comes from the 13 shells in `research/cars/estimates/`, which have about ±10–15 % scale error, and 10 of the 13 are class-analogy placeholders. The shells have no roll bars, no wheel and no seat-back thickness. The 2D chair/child model is review 1's `fit_legroom.py`, copied unchanged into `work/body_cars.py`.
To re-run: `models/seating/laterals/viewer/.venv/bin/python work/body_cars.py > work/body_cars.log`. The controls come back red: C1 = 146.6 mm intrusion, C2 = −465 mm leg margin. The 30° table is in `work/table30.md` and the low-rim case is in `work/dune_lowrim.log`.

## Mapping assumptions (ESTIMATE, argue with them)
- **Deck stack:** 25 mm (a 20 mm rail plus a 5 mm wedge base) above the seat line in mode A, or above the ledge in mode B.
- **h_w** (rim height above the chair underside) = the listed rear wall/back height − 25. Across the 13 cars that gives **127–285 mm**, and every car is above the 90–100 mm break-even.
- **Mode B rear gain:** +40 mm for the removed seat-back thickness. No car gives this number.
- **Wheel:** the rim bottom sits 150 mm behind the footwell front and 40 mm above the dash, as in review 1.
- **2y P5 leg:** hip to sole 392 mm (anthro_calc + Snyder, ESTIMATE).

## QUESTION 1 from the body's side
**Answer: no rigid-chair geometry beats the 0.7 line. Only two inputs move a car OFF it, and both are per-car facts, not concept choices.**
1. **The trade-off line holds on all 13 cars.** At 30° in mode A, R2-A gains 16–35 mm of hip over R2-B for 23–51 mm more seat rise. That is **0.69–0.70 mm/mm** on every car.
   - Lowering the deck into the seat-out opening (mode B, −60 mm) lands on the same line. Dune: hip −39 at seat +22, against −10 at +72.
   - "The stay as the pivot" is F1 again.
   - Why it can't be beaten: every point of the back below the rim height must stay in front of the wall. Tilting the back by θ adds about h_w·tan θ of forward offset, so the only free variables are h_w and how far the rear wall sits back.
2. **Off-line gain 1: the seat-back thickness in mode B.** The whole hip-versus-angle curve shifts back by that thickness (+40 here, an assumption) at every angle.
3. **Off-line gain 2: hooking the jaw on a LOWER rim in mode B.** On the Dune Racer the seat-back loop is 9.4 in but the solid body top is only 4.83 in (estimates.json).
   - With the jaw on the body (h_w 98), mode B gives a hip of **+47 (R2-A) / +35 (R2-B) at 30°, i.e. further back than at 0°**, against −10 / −36 on the loop.
   - This is the only real "keep or gain rear position" result found. Its rule: **in mode B, the jaw hooks the lowest solid rim the car has.** Never use a seat loop or a roll bar.

**Per-car 30° table (mode A / B).** Columns: hip (+ = back), seat rise, knee to wheel, head to rear deck, 2y P5 pedal short (+ = can't reach). The full 0/10/20/30 data is in `work/body_cars.log`; the extract is in `work/table30.md`. Summary over the 13 cars:

| deg | family | worst hip (A) | seat rise | min knee to wheel (A) | min head to deck | min tip margin |
|---|---|---|---|---|---|---|
| 10 | R2-A | −33 | +18…+23 | **−50** | +237 | 2.02 |
| 10 | R2-B | −35 | +14 | **−48** | +229 | 2.04 |
| 20 | R2-A | −61 | +37…+51 | **−46** | +235 | 1.89 |
| 20 | R2-B | −73 | +26 | **−51** | +210 | 1.97 |
| 30 | R2-A | −85 | +56…+84 | +9 | +225 | 1.79 |
| 30 | R2-B | −120 | +34 | −12 | +174 | 1.93 |

- **Straight legs, wheel off:** 0° falls short in every car (−17 to −211 mm). From 20° in R2-A, and from 20–30° in R2-B, the feet clear the dash in all 13 shells (the margin is capped at +300). Tilt gives the legroom the owner described (D-cm-002) in both families.
- **H8, knee to wheel with the wheel ON, is the binding check, and it is worst at 10–20°, not at 30°.**
  - The bent knee rises into the rim before the leg passes over it. 10 of the 13 cars go negative at 10° or 20° in both families.
  - At 30°, R2-B touches or hits in Veneno, CLA45, McQueen and Silverado (−12 to +2). R2-A clears them only by +9 to +16.
  - The wheel position is a guess, so this is a "measure per car" result, not a verdict.
- **H6, head to the rear deck:** ≥ +174 everywhere. That is not a constraint. **Roll bars and canopies are UNDETERMINED** (not in the shells: Jeep, Gator, RZR, Jumbo, TY327424).
- **H9, 2y P5 pedal:** at 0° the pedal is out of reach in 12 of the 13 cars, by +51 to +241. This is a car / pedal-extender problem the mount doesn't cause. Tilt cuts the shortfall by 20–60 (R2-B more, because it slides forward).
- **Tip** (15° sideways, car mass ignored): the worst is **1.79** (CLA45, R2-A 30°). PASS ≥ 1.0. It is better than review 1's 1.47 because the real seat lines sit lower than the S/M/L guess.

### Proposed 30° admission rule (Q3, still a proposal)
A car may use angle θ only if, at **every angle up to and including θ**:
- the knee is ≥ 25 mm from the wheel rim, **or the wheel is off**;
- the head is ≥ 50 mm from any car part, roll bar included;
- the jaw rim (mode B: the lowest solid rim) is measured and the build guide's per-car table is filled in.

Measure 3 numbers per car: rim height, wall-to-wheel-rim distance and wheel-rim height. Admitting a car at 30° only (with 10–20° skipped) is NOT allowed, because the knee passes through the 10–20° poses whenever someone swaps the wedges.

## R2-A: the back on the rim jaw (pinch / probe)
- **With the child seated there is no motion.** The wedges are fixed and the chair is bolted 4 × M6, so the back-to-jaw contact can't open and close. Rule: a gap that stays at 0 is not a pinch.
- **The real hazard is a TOLERANCE gap.** If, in some car or at some angle, the back stops 5–12 mm short of the pad, braking or bumps (1.4 kN forward / rebound) open and close a finger-sized gap behind the chair. **Condition:** a per-car shim, so the gap is **≤ 2 mm at every angle** (paper plus a feeler at install). Otherwise it must be ≥ 12 with nothing to close.
- **Who can reach it.** The jaw sits 106–264 mm below the backrest top (391 − h_w), behind the back.
  - The child can't reach it over the shoulder at those depths.
  - The SIDE gap between the chair and the car wall is 35–125 mm each side (cockpit 400–580 against a 330 chair), so a sibling's hand or the child's own hand fits down the side to the jaw ends.
  - **Condition:** the jaw pad stays inside the chair-back width minus 15 mm each side, with R ≥ 1.5 on every pad edge and R 8 on the jaw ends that face the cockpit.
- **The angle change itself** (child out, chair lifted, wedge swapped, chair lowered): the back slides down and back onto the pad, and the parent's fingers are on the rim.
  - Check: `pinch.py <dir> --moving chair --fixed jaw,rim_proxy --push 0,0.26,-0.97 --travel 60` on the lowering path, keep = the pad face. 0 mm² is the target.
  - If it fails, the build guide says "hands on the arm rests while lowering", like the pads' H22 rule.
  - The control is the standard over-travel and must come back red.
- **Stay:** it is rigid, so it doesn't change any of this. Its bolt ends must not point into the cockpit (H12).

## H17 keying: what must be true
1. **One single-piece wedge per angle**, never a pair, so left and right can't be mixed. A paper check on the BOM.
2. **The key is asymmetric fore-aft.** The wedge turned 180° about z (which would give forward tilt) must collide with the key by **≥ 5 mm** before it seats.
   - Positive run: `assembly.py <dir> --moving wedge_θ --fixed rails,key --dir 0,0,1`, which must PASS 0.000.
   - Negative run: the same with the wedge rotated 180° about z as an extra STL. It **must FAIL with overlap ≥ 5 mm**. The built-in control (`--ctl-offset 0,0,0.6`) must also come back red.
3. **The wedge can't sit upside down:** the notches are only on the bottom face (paper).
4. **The angle is printed big** on the wedge's rear face, visible with the chair on. The stay has only one bolt position per wedge (a unique hole spacing), so a wrong stay hole can't be bolted (paper).
5. **No wedge gives a top slope that faces forward** in any orientation it can physically seat in. That is item 2 run for all 4 wedges (8 runs).

## Kit-off
| opening | probe | `--into` | box | control | limit |
|---|---|---|---|---|---|
| 2020 rail end in a printed cap or foot | `probe.py trap --fixed cap,rail` | **axial, 1,0,0** | the rail end ±30 | open end (58.5 FAIL, must stay red) | the end trap must be closed. Review 1 read 57.0 because it measured the side groove along its length. **Re-run with the box limited to 0–12 mm inside the cap face**, and run a second box across the side groove with `--into 0,0,-1` or `0,1,0`, < 10 deep. The fix if it fails: the cap covers the side slots for ≥ 12 mm, or a slot cover strip. |
| empty wedge-notch landing (rails with no wedge) | `probe.py trap --fixed rails,key` | 0,0,−1 | over the key and notch seats | a 7.5 slot cut at `--ctl-at` | a key-to-rail gap < 5.5 or ≥ 12; depth < 10 |
| jaw left on the car, chair out | `probe.py trap --fixed jaw,rim_proxy` | 0,0,−1 and 0,1,0 (into the hook throat) | the jaw throat + bolt bosses | 7.5 slot | throat depth < 10, or the jaw comes off with the chair (the stay is the handle) |
| chair M6 holes (H13, existing chair) | unchanged, FAIL 17.0 | — | — | — | owner Q2 |

## H20: mode B on an under-seat-battery car (Costway TY327424 in this set; also PW KFX)
- The mount must provide a **closed printed cover over the battery bay**, spanning the opening between the rails. No 2020 rail, M6 nut or tool may rest above the terminals.
- The rail feet sit on the ledge, outside the opening.
- The battery stays reachable for charging. Otherwise the build guide says "chair out to charge".
- The mount adds no drilling inside the bay.
- In mode B, the B_low (−60) deck variant is **NOT allowed** on this car: the rails would sit in the bay.
