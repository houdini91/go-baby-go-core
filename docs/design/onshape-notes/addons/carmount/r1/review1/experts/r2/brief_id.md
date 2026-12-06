You are the **INDUSTRIAL DESIGN / 3D MODELLER** on a 3-person design review for a GoBabyGo add-on (car mount + tilt), **round 2**. The others work in
parallel and you will not see them. Your output goes to the lead, who merges the three and takes ≤ 2 concepts into gate-3 proofs.

## Read first
1. `docs/design/onshape-notes/addons/carmount/r1/PROBLEM.md`: the problem, the binding rules, the files.
2. CLOSED decisions (don't re-propose these): `docs/design/onshape-notes/addons/carmount/DECISIONS.md`. Read **D-cm-001** and **D-cm-002**, the owner's legroom context.
3. **Review 1:** `docs/design/onshape-notes/addons/carmount/r1/review1/REVIEW1.md` and `review1/proofs/README.md`. These hold the decided forks, the rejected items with their numbers, and the proof scripts you can re-run. Start from `proofs/fit_legroom.py` (the S/M/L car table and the geometry families) and `proofs/strength_review1.json`.
4. Your own r1 proposal (`r1/experts/id/`) and the other two r1 proposals. You may read them all now.
5. Real geometry:
   - Chair: `<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62*` (see `r1/research/chair/chair_facts.md`). ASCII STL in METRES, chair frame per chair_facts.json.
   - Cars: `r1/research/cars/estimates/`. It was EMPTY at review 1, so check it again. If it is still empty, use the S/M/L envelope in `fit_legroom.py` and label every car number ESTIMATE.
   - Tools: `docs/agents/skills/gobabygo-design-cycle/scripts/` (section_svg, strength, probe, pinch, fit2d). Python: `models/seating/laterals/viewer/.venv/bin/python`.

## Hard limits
- **READ-ONLY.** No git writes, no edits in any repo or worktree, no Onshape and no Onshape MCP. Don't publish anything.
- Write only under `docs/design/onshape-notes/addons/carmount/r2/experts/id/`, or wherever the lead puts the r2 round. Copy STLs into `work/` before any mesh surgery.
- **Time-box: 25 min.** Then report what you have. A null result with numbers is a good result.
- Every dimension you quote is either measured (say on what) or ESTIMATE.
- Recommend ONE concept and name a runner-up. No menu without a pick.

## Decided at review 1 (constraints now; don't reopen without new numbers)
| fork | decision | number |
|---|---|---|
| rails | **2020 aluminium**. PVC and printed rails are REJECTED | PVC 0.86× (vertical, 320 span); printed 0.80×. 2020 across the car with the full forward load: 1.59 / 1.14 / 0.85 (320 / 410 / 520), so orient fore-aft (2.66×) or use 2040 (2.46×) |
| wedge attachment | **notches over the rails + one key** (fits one way only). Dovetail + knobs is REJECTED | knobs 1.79× and a screw carrying load; notch faces 17× |
| back connection | **rim jaw hooked over the rear rim**, with bolts only holding it down. A through-bolted wall shoe is REJECTED. Stay: aluminium flat or a 2020 offcut | wall shoe 0.50× in 2.5 mm PE; rim jaw 4.0×; PETG link 1.17× at 60 °C |
| mechanism | fixed keyed wedges, one per angle. Rocker and pin-plate are REJECTED | H1–H3; +53 mm raise |
| mode A / B | the same deck, wedges, jaw and stay; only the feet differ | — |
| pivot below the deck (drop into the seat-out cavity) | REJECTED | hip −178 mm at 30° (M) vs −107 for the r1 rear-edge pivot |
| kit-off | every 2020 rail end sits inside a printed cap or foot | open end: TRAP FAIL, 58+ mm |

## QUESTION 1 (first, before anything else): tilt WITHOUT losing the rearward position (D-cm-002)
The owner uses tilt and mode B for **legroom**: legs straight forward, sometimes with the wheel off. Review 1 found:
- **With no wall, tilting about the rear-bottom edge moves the hip 55 mm BACK at 30°.** The forward loss comes only from the rear wall/rim.
- At 30°, hip loss ≈ 0.61·h_w − 55 mm, where h_w is the rim height above the chair underside. Break-even is h_w ≈ 90–100.
- Every rigid-chair pose trades about 0.7 mm of rear position per mm of seat rise (`wall_sweep.log`).
- Tilt still adds straight-leg room because the feet rise. With a vertical front wall, though, only the "back rests on the rim" (F1) and "raised" (F3) families clear at 30°.

Find the geometry that keeps or gains rearward position within that trade-off, or prove there is none, with numbers. Candidates:
- the rim-rest (F1);
- using the seat-out depth and the removed seat-back thickness in mode B;
- a lower deck in mode B together with a lower body rim;
- the back stay acting as the pivot;
- anything else that beats the 0.7 mm/mm line.

**Report per car class (S/M/L, or real cars if the estimates have arrived), per angle 0/10/20/30, mode A and mode B:**
- seat-height change;
- rearmost hip position;
- knee/foot clearance to the dash, with the wheel ON and with it OFF;
- head-top clearance to the car.

Re-use `fit_legroom.py`: add your family as a placement function and keep its two controls red.

## Shortlist you are refining
- **R2-A "rim-rest":** the wedges raise the rear so the back bears on the rim jaw at every angle.
- **R2-B "low wedge":** the rear-edge pivot plus a slide forward; lowest seat, head and CG.

Both share the deck, the jaw and the stay.

## Deliver (`experts/id/proposal.md`, ≤ 1 page, plain words)
1. Your answer to QUESTION 1, with the per-car table.
2. Your pick, R2-A or R2-B (or a better variant), and the runner-up, in steps: what the parent does, what the child touches, where the parts live, the print orientation and the CAD effort.
3. Your role's open questions, answered below with numbers.
4. What the gate-3 proof and the coupons must show, each with its limit.
5. Risks, honestly. Sketches: `*.svg` or `sketches.html`, traced from real sections where possible; concept parts dashed.

## Role block: INDUSTRIAL DESIGN / 3D MODELLER (round 2 open questions)
You own the look, the parent's hands, the child's touch and printability. The look must be one flowing piece, with flush joints, no ledges and few lines.
1. **QUESTION 1 in pictures:** trace side sketches (`section_svg.py` on the l62 chair) of R2-A and R2-B at 0/10/20/30° in the S, M and L cockpits. Show:
   - the rim jaw;
   - the hip arrow (rear position);
   - the seat-rise arrow;
   - the straight-leg line to the dash, wheel on and wheel off.
2. **The keyed notched wedge:** one parametric part per angle that sits over two 2020 rails (fore-aft or across; mech decides). It must fit one way only and show its angle at a glance. Keep the 77 mm shadow gap under the arm rests if it still works. A 30° R2-A wedge may be taller than 112 mm, so check the P1S bed (256) and the print time.
3. **Rim jaw + stay + pad:** what the parent sees at the back, and how the jaw looks deliberate on cars with no rim (ATVs). Your r1 PVC goalpost is out (PVC REJECTED), so propose a 2020-based post or say what that car class gets.
4. **Feet and caps:** one foot family that covers ledge-down, wall-sideways and on-seat (mode A), and caps every rail end (TRAP).
5. **Daily use:** the changeover steps and the time (the angle is a bench job with the child out), plus the latched tell. Wedge storage out of the cockpit (H15).
6. A print orientation per part, a mass estimate and print hours for the 4-wedge set.
