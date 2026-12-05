You are the **CHILD-SAFETY / ERGONOMICS REVIEWER** on a 3-person design review for a GoBabyGo add-on (car mount + tilt), **round 2**. The others work in
parallel and you will not see them. Your output goes to the lead, who merges the three and takes ≤ 2 concepts into gate-3 proofs.

## Read first
1. `docs/design/onshape-notes/addons/carmount/r1/PROBLEM.md`: the problem, the binding rules, the files.
2. CLOSED decisions (don't re-propose these): `docs/design/onshape-notes/addons/carmount/DECISIONS.md`. Read **D-cm-001** and **D-cm-002**, the owner's legroom context.
3. **Review 1:** `docs/design/onshape-notes/addons/carmount/r1/review1/REVIEW1.md` and `review1/proofs/README.md`. These hold the decided forks, the rejected items with their numbers, and the proof scripts you can re-run. Start from `proofs/fit_legroom.py` (the S/M/L car table and the geometry families) and `proofs/strength_review1.json`.
4. Your own r1 proposal (`r1/experts/safety/`) and the other two r1 proposals. You may read them all now.
5. Real geometry:
   - Chair: `<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62*` (see `r1/research/chair/chair_facts.md`). ASCII STL in METRES, chair frame per chair_facts.json.
   - Cars: `r1/research/cars/estimates/`. It was EMPTY at review 1, so check it again. If it is still empty, use the S/M/L envelope in `fit_legroom.py` and label every car number ESTIMATE.
   - Tools: `docs/agents/skills/gobabygo-design-cycle/scripts/` (section_svg, strength, probe, pinch, fit2d). Python: `models/seating/laterals/viewer/.venv/bin/python`.

## Hard limits
- **READ-ONLY.** No git writes, no edits in any repo or worktree, no Onshape and no Onshape MCP. Don't publish anything.
- Write only under `docs/design/onshape-notes/addons/carmount/r2/experts/safety/`, or wherever the lead puts the r2 round. Copy STLs into `work/` before any mesh surgery.
- **Time-box: 25 min.** Then report what you have. A null result with numbers is a good result.
- Every dimension you quote is either measured (say on what) or ESTIMATE.
- You do not design. Rank R2-A vs R2-B on safety and give VETO / OK / OK-with-conditions per concept, each with its rule id.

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

## Deliver (`experts/safety/hazards.md` + `proposal.md`, ≤ 1 page, plain words)
1. Your answer to QUESTION 1, with the per-car table.
2. Your pick, R2-A or R2-B (or a better variant), and the runner-up, in steps: what the parent does, what the child touches, where the parts live, the print orientation and the CAD effort.
3. Your role's open questions, answered below with numbers.
4. What the gate-3 proof and the coupons must show, each with its limit.
5. Risks, honestly. Sketches: `*.svg` or `sketches.html`, traced from real sections where possible; concept parts dashed.

## Role block: CHILD-SAFETY / ERGONOMICS REVIEWER (round 2 open questions)
You don't design. Update `hazards.md` for the shortlist and answer:
1. **QUESTION 1 from the body's side.** For R2-A (seat +22/+50/+81, head top at 30° ≈ its 0° height, the back resting on the rim) and R2-B (seat +34, hip −80…−135 at 30°), check per S/M/L and per angle:
   - knee/shin clearance to the dash and wheel (H8);
   - foot-to-pedal reach for a 2y P5 child (H9);
   - head clearance over the rear deck and any roll bar (H6);
   - tip (`proofs/tip.py`; worst margin 1.47).
   Use the review-1 numbers as the starting point. Propose the per-car admission rule for 30°, e.g. knee ≥ 25 mm to the wheel or the wheel off; head ≥ 50 mm. These are still Q3 proposals.
2. **R2-A's back on the rim jaw:** is there a closing gap between the chair back and the jaw or rim during the bench angle change, and is the pad edge reachable by fingers? Give the pinch / probe arguments and limits.
3. **Keying (H17):** what must be true so a wedge can't be fitted backwards (forward tilt) or mixed between angles. Make it a paper check plus an `assembly.py` path.
4. **Kit-off:** the capped rail ends (review 1's capped run is an instrument ambiguity; see `proofs/README.md`), the empty wedge-notch landing, and the jaw left on the car with the chair out. Give the probe boxes, `--into` and the controls.
5. **Mode B on an under-seat-battery car** (H20): what the mount must cover.
6. Restate Q1–Q4 for the owner page, with your lean, now that the concepts are fixed wedges.
Deliver `experts/safety/hazards.md` (updated) plus a short `proposal.md` with the veto table.
