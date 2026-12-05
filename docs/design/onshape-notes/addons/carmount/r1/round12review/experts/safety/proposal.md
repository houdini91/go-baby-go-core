# Round 12 review: child safety and parent use (safety expert)
Based on round 11 (NOTE, ASSEMBLY, BOM, proofs11.json, d11.py) and the closed decisions D-cm-043 to D-cm-048. All numbers are paper ESTIMATES unless they are quoted from proofs11. Sketch: `bolt_states.png`.

**Today's daily use:** cushion off, 4 × M6 (4 mm key) + 1 × M5 (3 mm key), slide forward, lift. That is 5 screws and 2 keys.
**Forgotten lock bolts today:** only the 0.4 mm click holds the chair against sliding forward. ESTIMATE 20–80 N in all, against the 1,400 N forward design load: about **0.01–0.06×**. A firm stop with an 18 kg child (~65 N) could already creep it. The teeth hold uplift (2.12×, proofs11) only while they are engaged. From +25 the chair is free after **25 mm** of forward slide; from 0 it is free after 50 mm (it passes +25 on the way, still held). This is the biggest hazard in the sketch.

## Ideas, ranked
**1. Lock bolts never leave the chair (captive "drop-pin" bolts).** In round-11 geometry a loose M6 × 30 that is still in its hole crosses the slide plane by ~12 mm (see sketch). It still blocks the slide in bearing: 1.23× in the chair, 1.71× in the runner, the same as the bare bolted values. Make that the daily state:
- Daily, only *unscrew*. To free the slide, lift each bolt ~20 mm into a printed park-snap lip at the top of the Ø21 counterbore. That is a feature of the chair, not a new part.
- A parked head stands 20 mm proud. With the cushion on it shows as a lump, so the cushion is the tell.
- Steps removed: "find the bolts" and "insert the bolts". "Forgot the bolt" becomes "forgot to tighten", which still holds the slide.
- Risk: the +25 front bolt over the open rail stays at 0.86×. Lock fix a + f (boss under the cushion, bolt under the head) becomes mandatory. The park snap may wear.
- Kill check: a printed coupon of the park lip (holds ≥ 5 N up, releases with a thumb push, 200 cycles). Shank bearing with no clamp ≥ 2× once fix a + f is in. If either fails, drop the park lip and keep "unscrew only, never remove".

**2. Delete the M5 back lock.** The key docks on the stack lanes by sliding back, and the M6 bolts stop the slide forward, so the key cannot undock while the bolts are in.
- Steps removed: 1 screw, the 3 mm key, and a screw driven from the child side close to the child's back. Daily use becomes **one 4 mm key, 4 screws**.
- Risk: back uplift and rebound now rest on the lane lips alone.
- Kill check: lane-lip shear and bending at 30°/+25 under the back load ≥ 2× (proofs11 style), with a red control (lanes 3 mm).

**3. "Slide back until it stops", not "count the clicks".** The stack is already the rear hard stop: with the 22 layer fitted the chair can't pass +25, and without it the chair goes to 0. Make that the instruction.
- Add a visible witness: the top of the key sits flush with the top of the stack when docked, with a printed groove on both.
- The click stays (closed) as feedback.
- Removes the "stopped at +25 on a car set up for 0" error, which leaves the back unsupported.
- Kill check: in the drop mesh, the key must hit the stack before the bolt holes line up 1 mm early.

**4. Make forbidden positions physically impossible.**
- Small-car runners at 15° and 30° fail at +25 (1.72×/1.73×). Print those runners without the y -58.4 lock hole and without the +25 dimples. Bolts then only go in at 0.
- Key and runners per tilt: give each angle a different dock-lane width, so a 15° key won't dock on a 30° set. Emboss the angle + L/R + a FRONT arrow on each part. Optionally print one colour per tilt set.
- No new parts. Kill check: the lane-width step must still pass the clash check at its own angle.

**5. Position marks on the runner flank.** Emboss "DROP", "25" and "0" lines on the outboard flank. The chair's side edge lines up with them, and the flank can be seen beside the chair. This shows the drop point (+50) and the final position without counting clicks. Cost: emboss only. Kill check: the flank must be visible with the arm rest in place in the Jeep and the small car (render).

**6. Kit-off trap in the runner lock holes (chair off, child playing in the car).** The Ø6.6 holes under rail head A (y -33.4, -8.4) are **12 mm deep** to the nut top. That is inside the trap band (5.5–12 wide, ≥ 10 deep), so ESTIMATE FAIL; it was not probed. The -58.4 hole is 6 mm deep, so it passes.
- Fix: a Ø13 × 3 flare at the top of each hole (6.6 portion 9 mm), or raise the nut 3 mm. The flare also helps idea 1 (the bolt finds the hole).
- Kill check: run probe.py on the runner. This is a must-run in any case.

**7. Pinch in drop-and-slide.** The child is never in the chair while it moves. Gaps that close:
- (a) the pan bottom onto the runner at the drop (80 → 0);
- (b) the chair back onto the key/stack during the slide (50 → 0 at 0; → 3.0–3.4 at +25, which is inside the 5 mm rule);
- (c) the tooth faces entering the rail heads, inside the channel, not reachable.

Fixes:
- Print "hold here" grip marks on the arm rests and write the rule into the steps.
- Close the +25 back gap with the 3 mm rubber already in the cart (0.5–0.9 mm, no new part) rather than a shim part.
- Kill check: the pinch check on both hand zones with the round-12 mesh.

**8. Daily cushion.** Both lock bolts sit in the front half of the pan (y -33.4 / -8.4). Fix the no-sew cushion only at the back, so it folds back daily and is never fully removed.
- Steps removed: "cushion off/on" becomes "fold". The cushion now covers the Ø13 access holes and the bolts by default.
- Kill check: the folded cushion must clear the counterbores with the 4 mm key.

**9. Tools for first install (not daily):**
- Spanners: hex pockets that hold the nuts in the spool and runner slots, so the 10 mm and 8 mm spanners go away.
- M5 stack screw: make it ISO 7380 or DIN 7991 with a 3 mm key. If idea 2 lands, use M6 ISO 7380 for the stack screw too, so a single 4 mm key covers everything.
- The install-only list is then: 4 mm key, long T20/PH2 driver, drill + hole saw.

## Rewritten daily sequence (ideas 1, 2, 3, 5, 8)
**OFF** (child out):
1. Fold the cushion back.
2. 4 mm key: unscrew the 4 bolts (~5 turns each) and pull each up until it snaps into park.
3. Hold the arm rests and slide forward until the chair edge is on DROP.
4. Lift straight up.

**ON** (child out, bolts parked):
1. Hold the arm rests and lower the chair with its edge on DROP.
2. Push back until it stops: click, and the key is flush with the stack.
3. Check that the edge is on "0" (or "25").
4. Push the 4 heads down. They drop in only at a true position; a head that won't go down means you stopped between positions.
5. Tighten until flush.
6. Fold the cushion down. No lumps means all bolts are down.
7. Tug the chair forward by the arm rests: nothing moves.

This is 1 tool, 4 screws and no loose parts, against 2 tools, 5 screws and 5 loose parts today.

## What I would NOT change
- Drop-and-slide, 2 M6 per side down from inside the seat, the dovetail with the click.
- The Ø13 access holes: the trap check passes, 1.0 mm deep, and the owner wants relief holes. Restoring the round-8 windows (D-cm-048) is fine for trap safety only if each window is < 5.5 wide or ≥ 12, or < 10 deep. Probe them.
- Spools, layers 11/22/44, tilt 0/15/30, nothing ahead of the chair front (passes 2.0–4.3 mm), the tooth layout.
- No front screw, no new key or latch part. Ideas 1–9 add no separate part except an optional colour choice.

**Still unchecked (from round 11):** pinch, print check, edge audit (the square ends of the rail heads, kit-off), clearance to the car body.
