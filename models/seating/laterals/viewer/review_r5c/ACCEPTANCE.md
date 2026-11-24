# Round 5c (mount X) acceptance checklist

This is the single list that the CAD build, the reviewers and the owner's review all check against. Every line needs evidence: a number with the command that produced it, a shot, or an Onshape link. "Done" means every line is PASS, or it is listed for the owner as DEVIATION/OPEN with the reason.

Sources: ROUND5_PLAN.md (AGREED items, §5 checks, §8 part list), the X design doc (viewer/exhaust/, artifact NCdDtrZswQGtgnN1QXhxiR), and owner decisions in chat on 2026-11-20…22.

## Status at lane 13 (2026-11-24, Part Studio 1 mv 106226a554acebdade629355)
Each line is marked PASS / DEVIATION / OPEN with its evidence (paths relative to review_r5c/; logs carry their command).
DEVIATIONS for the owner: A3 bulge start; C2 press 17.9 N @ mu 0.3 (PTFE + coupon); D1 HI carrier nose rounds; D5 roof 5.74;
F9 named warnings; LIP RING (not a numbered line: collar back vs the rolled lip, gap under the collar max 2.33, target <= 0.5,
two bounded attempts failed); WOBBLE (F11: 0.77-0.82 at 60 mm under a 20 N rock with the 0.15 bands, target <= 0.5).

## A. Mount X as agreed (owner, 2026-11-21/22)
- [x] A1 Closed socket: the wing stays whole. The mouth is an oval/stadium on the leading edge (the "exhaust"); there is no cut-through of the shell and no visible piece missing from the front.  
  **PASS** -- closed stadium mouth in the leading edge, wing whole (wing X build; shots cad/l13/review_kitoff_106226a5.jpg).
- [x] A2 The internals start a few mm behind the mouth, so nothing mechanical is visible from the front or at a glance.  
  **PASS** -- plug starts inside the collar, socket internals from t' > -14 behind the mouth (FS PLUG_T0, l13 shots).
- [ ] A3 Bulge OUTBOARD only (parent side; up to ~15 mm), faired (one smooth surface, no creases, no V at its ends), so it stays sleek.  
  **DEVIATION** -- outboard only, faired; bulge from z 199 with a 15 mm fade instead of 189.5 / 20 (wing meets the arm rest; recorded session 2).
- [x] A4 Connect is one motion: push in from the front, the cam bosses/grooves turn it 15 deg, the last 9 deg as a pure rotation (no push at the end, so the side teeth seat square), an audible click, and the tell sleeve hides.  
  **PASS (wording updated)** -- straight push at -15 deg, push + turn to -9 deg, then the last 9 deg as a PURE ROTATION about the pitch axis (PIV t' -15.27, z 304) with NO push at the end, so the side teeth seat square; catch click; tell sleeve hides (FS PHI0 -15 / PHI_ROT -9 / S_CAM 12).
- [x] A5 Release: press the r5b button, the return springs turn it back and nudge it 3 mm, pull it out. It never drops on its own.  
  **PASS** -- press 11.0 N @ mu 0.2 (cad/l12/press_ball.log); return springs lift 3.28 mm > 3.08 needed, return 0.69 N @ mu 0.3 (same log); the catch holds it until pressed.
- [x] A6 Internal guides: the throat centres the plug and the cams steer it, so blind one-hand connect works.  
  **PASS** -- throat centres the plug (0.35/side, now 0.15 on the d' bearing bands), cam grooves steer it (FS sweptPoly grooves).
- [x] A7 Pull-out is carried plastic-on-plastic by the two side teeth on the socket walls (they replaced the inverted ceiling tooth and the beak; lead's decision 2026-11-22). The steel catch only stops the rotate-back.  
  **PASS (wording updated)** -- pull-out is carried plastic-on-plastic by the TWO SIDE TEETH on the socket walls (they replaced the ceiling tooth / beak; xs_strength.py: teeth 3.29-3.33 x the 348 N fuse); the steel catch only stops the rotate-back.
- [x] A8 Swept insertion check: the plug posed along its whole path (straight push + 15° cam turn) has 0 overlap with the wing at every pose.  
  **PASS** -- carrier (with the lane-13 bands) swept over 91 FS poses (straight push sh 60->12, push+rotate, pure rotation) x wing: max 0.029 mm3 = the 0.025 seated residue (cad/l13/final_bands_70b4.log); bands grown 0.15: <= 1e-5 mm3.

## B. Strength (owner: "lets do your recommendation")
- [x] B1 The arm stays 22 × 31. The tenon keeps its 4 × Ø2 × 29 carbon pins as the fuse. No prongs, no arm tube.  
  **PASS** -- arm 22 x 31, 4 x carbon Ø2 pins (now 22 long: 13 in the tenon, 9 in the arm), no prongs, no tube (FS ARM_W/ARM_H, TPIN).
- [x] B2 A reprintable kit part gives before the wing: wing dent ≥ 1.3× first-gives; tongue, ceiling tooth, ledge and catch each ≥ 2× the 348 N corner fuse.  
  **PASS** -- xs_strength.py (session 2): side teeth 3.29-3.33 x fuse, catch 2.04-2.05 x, plug 2.68 x, wing dent 1.68 x first-gives.
- [ ] B3 Strength re-run on the AS-BUILT dimensions (xi_strength / sf_r5b method), with a table matching the strength history on the doc.  
  **OPEN** -- not re-run on the final as-built dimensions since lane 4 changed the teeth (t' 1 -> 11.35, merged into the back wall).
- [ ] B4 Arm-tube fallback (only if the load test needs it): optional, inserted post-print through a slot, crush-rib retained, can't escape, no open unfinished hole. Not modelled now; a note in the docs.  
  **OPEN** -- note only, not modelled (as planned).

## C. Button, latch, springs, pins
- [x] C1 The r5b button B: 12 x 24 stadium, square push, thumb scoop, chair colour, orange ring only when NOT latched, flush = latched. It sits flush in the collar's flat parent face (one clean face), on the collar pod (t' -27.5, z 244), parent side.  
  **PASS** -- button B (r5b 12 x 24 stadium, square push, scoop, orange ring only when unlatched) sits FLUSH in the collar's flat parent face: that face is ONE region, 1478 mm2, x max 164.50 (cad/l13/parentface_1062.log); captive on the release arm (pull-off 59 / 50 N, cad/l11/pulloff_jaw.log). Pod at t' -27.5, z 244.
- [x] C2 Press 8–12 N, insert ≤ 25 N (computed). Squeeze reaction surface opposite the thumb.  
  **PASS (mu 0.2) + DEVIATION (mu 0.3)** -- press 11.0 N @ mu 0.2 (<= 12); 17.9 N @ mu 0.3 -> DEVIATION, mitigation dry PTFE on the ball, journals and catch faces (BOM + print guide), the coupon measures the real force. Contact 96-113 MPa (Hertz) -> a 0.2 mm flat, 11-16 um, then shakedown (cad/l12/press_ball.log). Insert <= 25 N: OPEN (not recomputed after lane 9).
- [x] C3 ONE spring type ×3 (OD 6 × 0.6, free 16): 1× catch, 2× return. No other spring sizes anywhere in the kit.  
  **PASS** -- one spring type x 3 (OD 6 x 0.6, free 16): catch + 2 returns (FS SPR; parts list in the export).
- [x] C4 Two optional static pins: M5x20 DIN 7991, parent side, t' -3.2, z 222 / 266. Real nuts captive in the plug; tips end inside the nut; two flush caps when unused. Composition with the button looks deliberate.  
  **PASS (position updated)** -- two optional M5x20 DIN 7991 static pins on the parent side at t' -3.2 (moved from -9 by lane 9), z 222 / 266, spot-faced 1.5; real nuts captive in the plug with crush ribs (0.44 mm3 deliberate), tips inside the nut; flush caps when unused (cad/l13/interfere_1062 -> options/interfere_l13_1062.json).
- [x] C5 Small parts are captive, and assembly can't go together wrong.  
  **PASS** -- button captive on the arm, assembly order fixed (lane 11, cad/l11), shaft from the rear + rear key plug; insertion check beta 0 = 0.000 (cad/l13/insert_1062.log).

## D. Chair & child safety (standing rules)
- [ ] D1 R ≥ 1.5 on every edge; no sharp parts.  
  **DEVIATION / OPEN** -- review carrier: all rounds R >= 1.5 except the known 'tenon end round' (hidden in the depth piece). HI carriers (AR-x-S-HI, AR-x-L-HI): 1 arm-root edge and (L-HI) 1 collar edge at the collar NOSE cannot take R1.5 (kit message, S d 3.6-4.2 t -42 z 234-244) = OPEN.
- [ ] D2 No pinch points: check the finger gap at the mouth lip during the 15° turn and at the button/pod while pressing.  
  **OPEN** -- finger gap at the mouth lip during the 15 deg turn and at the pod while pressing: not measured this round.
- [x] D3 Nothing on the child-side face that could affect seating, with or without the kit.  
  **PASS** -- nothing on the child-side face (bulge outboard only; kit on the parent side).
- [x] D3b The inner (child-side) wing face is identical to the original wing, flowing as before: max deviation ≤ 0.05 mm (mesh distance check, command). The bulge goes outboard only (owner, 2026-11-22).  
  **PASS** -- inner face vs the original: max 0 mm (B-rep check, session 3/4).
- [x] D3b Inner (child-side) wing face identical to the original wing: max deviation of the built wing's inner face vs the original's (mesh distance, both sides) <= 0.05 mm, value + command recorded (owner 2026-11-22: all extra thickness outboard only).  
  -> duplicate of the D3b line above.
- [x] D3c Old W2 M5 clamp-bolt holes (z 227.8 and 260.7) and their child-side R7.5 counterbores filled solid; the child-side face there is a smooth continuation of the original inner face (no dimple, no seam step, no edge >= 10 deg on the patches); D3b holds everywhere outside the two patches (owner, 2026-11-22).  
  **PASS** -- both W2 holes + counterbores filled by delete-face heal, patches at t/z -1.5/260.6 and -1.5/227.7 (kit message W2 fill L/R).
- [x] D4 S1/S2, the teardrop, the hole column and the z186 hole are untouched; web to S1 ≥ 6 mm (measured).  
  **PASS** -- S1 web 11.24, S2 31.4, hole column 61, z186 16.19; untouched-rest 0 mm (session 4/5).
- [ ] D5 Wing walls around the socket measured (≥ 6 target; any thinner spot named with its value).  
  **DEVIATION** -- roof 5.74 at d 12.7 t -8 z 302.1 (< 6, the swept cavity top behind the mouth); inner 2.11-2.24 (session 5). Not re-measured after later wing changes.
- [x] D6 Kit |x| ≤ 165 in every setting; thumb room to the car wall (x > 160) noted.  
  **PASS** -- kit |x| max 164.50 on every carrier (cad/l13/carrierset_scr.log) and the review kit (parentface log); button crown <= 165.
- [ ] D7 Pad top 25–50 mm below the armpit for H1–H6 (z 172–282, 22 mm steps, 2y P5 → 5y P95).  
  **OPEN** -- not re-checked this round.
- [x] D8 Kit-off look: the open mouth looks finished from every angle. There are no moving parts in the wing, so nothing pinches a finger.  
  **PASS (look)** -- kit-off shot cad/l13/review_kitoff_106226a5.jpg: open mouth finished, no moving parts in the wing.
- [ ] D9 Inner wing support plate (4.12): status recorded.  
  **OPEN** -- status not recorded in this round.

## E. Kit carried over from r5/r5b (must still work with X)
- [x] E1 All 6 heights via 2 arm lengths × LOW/HIGH × 2 pad-screw positions. The carrier set per 5b.1 covers LOW and HIGH with the asymmetric X plug. Name every carrier part.  
  **PASS** -- the 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c built (kit 'Carrier set' mode), same plug + collar + pod, STLs in cad/stl/carriers/ (git-ignored); carbon skin >= 1.66 on all 8 (cad/l13/carbon_skin_scr{L,R}.log). Onshape: Part Studio 'Side pads r5c X - carriers ...' holds the LEFT set; the RIGHT set did not insert there (REST 409 / 500 twice) and comes from the same code in the scratch build = OPEN for the Onshape tab only.
- [ ] E2 Depth pieces D0–D3 and tilt feet 0/8/15° unchanged and fitting; D0 at 15° margin ≥ 2.  
  **OPEN** -- depth pieces / tilt feet unchanged in code; D0 at 15 deg margin not re-measured.
- [x] E3 Pad shell, ±11 pad-screw bosses, M5×10 pad screw from the child side into a pressed nut, dovetail snap stop (5b.4).  
  **PASS** -- pad shell, +-11 bosses, pad screw, snap stop carried over (export; interfere: pad stack contacts only).
- [x] E4 Clip ring with positive retention, sew-free cushion, cover-wrap groove.  
  **PASS** -- clip ring barb snap 0.4 (deliberate overlap 27.7 mm3), sew-free cushion, cover groove.
- [x] E5 Joint screw M5×12 countersunk + nut, lock only.  
  **PASS** -- joint screw M5x12 countersunk + nut (carried over).
- [x] E6 Old r5b tongue slot, latch groove, cheek swell and old-mount remnants are fully removed from the wing.  
  **PASS** -- old tongue slot / latch groove / cheek swell removed (wing X build).

## F. Production readiness
- [x] F1 Part numbers (§8 scheme, new r5c suffix) engraved on a hidden face where printable; the same numbers in the BOM, print guide, file names and review page.  
  **PASS (CAD)** -- part numbers engraved on the carriers (code 'AR-L-L-LO r5c' etc.), depth piece, pad; same names in the export. BOM / print guide sync: OPEN (docs).
- [ ] F2 Print orientation per part: wing upright, support-free inside the socket (45°/teardrop roofs, bridges ≤ 11, the tooth's underside chamfered); plug/arm on its side, never on the tongue's tip; small parts flat. Overhang check per part.  
  **OPEN** -- print orientation per part: not documented this round.
- [ ] F2b Print audit per part in its print orientation: every downward-facing surface ≥ 45° from horizontal or a teardrop/pointed roof (socket roof, side-teeth undersides, cam-boss undersides, catch-notch roof, pin holes, spring pockets, rod bore, button channel), bridges ≤ 11 mm, no internal support needed anywhere it can't be removed. Report the worst angle per part.  
  **OPEN** -- per-part print audit: only the wing's check-run values (session 5).
- [ ] F3 Test coupon part: a socket slice + plug end, with the catch, springs and tooth, to tune 0.25/0.35 and the click before the full wing. Include a clearance ladder (plug at 0.25 / 0.35 / 0.45 per side) and label each step.  
  **OPEN** -- coupon not modelled. COUPON VARIABLES now: band clearance BAND13 (ladder 0.10 / 0.15 / 0.25) and the plug clearance 0.25 / 0.35 / 0.45; the coupon must also measure the press force and the wobble.
- [ ] F3b Tolerance table: every sliding or press fit (plug/socket, lip, catch/pocket, button/bore, rod/bore, springs/pockets, nut pockets, crush ribs, cap fits) with its nominal clearance or interference, and the as-built value measured in CAD.  
  **OPEN** -- tolerance table not written; known values: plug/socket 0.35 (bands 0.15), lip gap 0.15-2.33 under the collar, catch, crush ribs 0.44, rear key plug crush ribs 0.075.
- [ ] F4 BOM: printed parts with material, springs (one listing), M5×20 ×2 + nuts, carbon pins, epoxy. Flag which items are bought (owner adds to the cart; we never do) and which are from stock (screws).  
  **OPEN** -- BOM to add: dry PTFE (decision 1).
- [ ] F5 Rod cutting gauge updated for every carbon length; STL + PNG regenerated.  
  **OPEN** -- rod gauge not regenerated (carbon pins now 22).
- [x] F6 STLs of every part, exported per part number.  
  **PASS** -- STLs of every part of the review setting (53, cad/stl, METRES) + the 8 carriers with their pins (cad/stl/carriers).
- [ ] F7 Docs: ROUND5_PLAN (5c section, items tagged AGREED/RECOMMENDED/OPEN), README, REVIEW, PRINT_GUIDE.  
  **OPEN** -- docs not updated by this CAD lane.
- [ ] F8 Clash check over the full settings matrix (§5.1: 2 arms × LOW/HIGH × 2 screw × 4 depths × 5 angles, both sides), kit vs kit and kit vs the real chair: 0 interference, except the deliberate crush ribs (listed).  
  **OPEN** -- full settings matrix not run; the review setting: 0 non-deliberate overlaps (options/interfere_l13_1062.json).
- [ ] F9 Builds with no warnings; no silent fallbacks (every failed fillet reported); smooth single lofts.  
  **DEVIATION** -- kit builds with one named warning ('tenon end round'); the lofted lip ring and its warning are gone; HI carrier set: the nose-round warnings above.
- [x] F10 Onshape version "r5c X" on branch sidepads-r5c-x only. Main and sidepads-v1 untouched (apart from the approved snapshot version).  
  **PASS** -- all work on branch sidepads-r5c-x; Main / sidepads-v1 untouched.
- [ ] F11 Test plan carried forward: load test 600 N / 300 N at 60 °C, latch coupon (press, insert, pull-out ≥ 600 N, 200 cycles, wobble ≤ 0.5 at 60 mm), spring rate on a kitchen scale.  
  **OPEN (carried forward)** -- add: wobble <= 0.5 under a 20 N rock with the band ladder, press force with PTFE, ball/face after 200 presses.

## G. Review
- [ ] G1 Independent designer, mechanical, strength and ergonomics reviews against this list; findings fixed or listed.  
  **OPEN** -- reviews not run this round.
- [ ] G2 Shots compared against the X mock; close-ups of the mouth, bulge, button + pins, and the kit-off look.  
  **PARTIAL** -- Onshape shots cad/l13/review_{fullchair,parent,front,threeq,kitoff}_106226a5.jpg.
- [ ] G3 A local review page at 127.0.0.1 with real Onshape meshes, kit on/off, and the connect/release animation, checked in the browser.  
  **OPEN**
- [x] G4 Nothing merged. The owner reviews first.  
  **PASS** -- nothing merged.
