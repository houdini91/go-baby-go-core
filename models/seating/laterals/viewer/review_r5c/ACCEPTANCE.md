# Round 5c (mount X) acceptance checklist

This is the single list that the CAD build, the reviewers and the owner's review all check against. Every line needs evidence: a number with the command that produced it, a shot, or an Onshape link. "Done" means every line is PASS, or it is listed for the owner as DEVIATION/OPEN with the reason.

Sources: ROUND5_PLAN.md (AGREED items, §5 checks, §8 part list), the X design doc (viewer/exhaust/, artifact NCdDtrZswQGtgnN1QXhxiR), and owner decisions in chat on 2026-11-20…22.

## A. Mount X as agreed (owner, 2026-11-21/22)
- [ ] A1 Closed socket: the wing stays whole. The mouth is an oval/stadium on the leading edge (the "exhaust"); there is no cut-through of the shell and no visible piece missing from the front.
- [ ] A2 The internals start a few mm behind the mouth, so nothing mechanical is visible from the front or at a glance.
- [ ] A3 Bulge OUTBOARD only (parent side; up to ~15 mm), faired (one smooth surface, no creases, no V at its ends), so it stays sleek.
- [ ] A4 Connect is one motion: push in from the front, the cam bosses/grooves turn it the last 15°, an audible click, and the tell sleeve hides.
- [ ] A5 Release: press the r5b button, the return springs turn it back and nudge it 3 mm, pull it out. It never drops on its own.
- [ ] A6 Internal guides: the throat centres the plug and the cams steer it, so blind one-hand connect works.
- [ ] A7 Pull-out is carried plastic-on-plastic by the inverted ceiling tooth (replaces the beak; lead's decision 2026-11-22). The steel catch only stops the rotate-back.
- [ ] A8 Swept insertion check: the plug posed along its whole path (straight push + 15° cam turn) has 0 overlap with the wing at every pose.

## B. Strength (owner: "lets do your recommendation")
- [ ] B1 The arm stays 22 × 31. The tenon keeps its 4 × Ø2 × 29 carbon pins as the fuse. No prongs, no arm tube.
- [ ] B2 A reprintable kit part gives before the wing: wing dent ≥ 1.3× first-gives; tongue, ceiling tooth, ledge and catch each ≥ 2× the 348 N corner fuse.
- [ ] B3 Strength re-run on the AS-BUILT dimensions (xi_strength / sf_r5b method), with a table matching the strength history on the doc.
- [ ] B4 Arm-tube fallback (only if the load test needs it): optional, inserted post-print through a slot, crush-rib retained, can't escape, no open unfinished hole. Not modelled now; a note in the docs.

## C. Button, latch, springs, pins
- [ ] C1 The r5b button: 12 × 24 stadium, square push, thumb scoop, chair colour, orange ring only when NOT latched, flush = latched. On the collar pod (t' −27.5, z 244), parent side.
- [ ] C2 Press 8–12 N, insert ≤ 25 N (computed). Squeeze reaction surface opposite the thumb.
- [ ] C3 ONE spring type ×3 (OD 6 × 0.6, free 16): 1× catch, 2× return. No other spring sizes anywhere in the kit.
- [ ] C4 Two optional static pins: M5×20 DIN 7991, parent side, t' −9, z 222 / 266. Real nuts captive in the plug; tips end inside the nut; two flush caps when unused. Composition with the button looks deliberate.
- [ ] C5 Small parts are captive, and assembly can't go together wrong.

## D. Chair & child safety (standing rules)
- [ ] D1 R ≥ 1.5 on every edge; no sharp parts.
- [ ] D2 No pinch points: check the finger gap at the mouth lip during the 15° turn and at the button/pod while pressing.
- [ ] D3 Nothing on the child-side face that could affect seating, with or without the kit.
- [ ] D3b The inner (child-side) wing face is identical to the original wing, flowing as before: max deviation ≤ 0.05 mm (mesh distance check, command). The bulge goes outboard only (owner, 2026-11-22).
- [ ] D3b Inner (child-side) wing face identical to the original wing: max deviation of the built wing's inner face vs the original's (mesh distance, both sides) <= 0.05 mm, value + command recorded (owner 2026-11-22: all extra thickness outboard only).
- [ ] D3c Old W2 M5 clamp-bolt holes (z 227.8 and 260.7) and their child-side R7.5 counterbores filled solid; the child-side face there is a smooth continuation of the original inner face (no dimple, no seam step, no edge >= 10 deg on the patches); D3b holds everywhere outside the two patches (owner, 2026-11-22).
- [ ] D4 S1/S2, the teardrop, the hole column and the z186 hole are untouched; web to S1 ≥ 6 mm (measured).
- [ ] D5 Wing walls around the socket measured (≥ 6 target; any thinner spot named with its value).
- [ ] D6 Kit |x| ≤ 165 in every setting; thumb room to the car wall (x > 160) noted.
- [ ] D7 Pad top 25–50 mm below the armpit for H1–H6 (z 172–282, 22 mm steps, 2y P5 → 5y P95).
- [ ] D8 Kit-off look: the open mouth looks finished from every angle. There are no moving parts in the wing, so nothing pinches a finger.
- [ ] D9 Inner wing support plate (4.12): status recorded.

## E. Kit carried over from r5/r5b (must still work with X)
- [ ] E1 All 6 heights via 2 arm lengths × LOW/HIGH × 2 pad-screw positions. The carrier set per 5b.1 covers LOW and HIGH with the asymmetric X plug. Name every carrier part.
- [ ] E2 Depth pieces D0–D3 and tilt feet 0/8/15° unchanged and fitting; D0 at 15° margin ≥ 2.
- [ ] E3 Pad shell, ±11 pad-screw bosses, M5×10 pad screw from the child side into a pressed nut, dovetail snap stop (5b.4).
- [ ] E4 Clip ring with positive retention, sew-free cushion, cover-wrap groove.
- [ ] E5 Joint screw M5×12 countersunk + nut, lock only.
- [ ] E6 Old r5b tongue slot, latch groove, cheek swell and old-mount remnants are fully removed from the wing.

## F. Production readiness
- [ ] F1 Part numbers (§8 scheme, new r5c suffix) engraved on a hidden face where printable; the same numbers in the BOM, print guide, file names and review page.
- [ ] F2 Print orientation per part: wing upright, support-free inside the socket (45°/teardrop roofs, bridges ≤ 11, the tooth's underside chamfered); plug/arm on its side, never on the tongue's tip; small parts flat. Overhang check per part.
- [ ] F2b Print audit per part in its print orientation: every downward-facing surface ≥ 45° from horizontal or a teardrop/pointed roof (socket roof, side-teeth undersides, cam-boss undersides, catch-notch roof, pin holes, spring pockets, rod bore, button channel), bridges ≤ 11 mm, no internal support needed anywhere it can't be removed. Report the worst angle per part.
- [ ] F3 Test coupon part: a socket slice + plug end, with the catch, springs and tooth, to tune 0.25/0.35 and the click before the full wing. Include a clearance ladder (plug at 0.25 / 0.35 / 0.45 per side) and label each step.
- [ ] F3b Tolerance table: every sliding or press fit (plug/socket, lip, catch/pocket, button/bore, rod/bore, springs/pockets, nut pockets, crush ribs, cap fits) with its nominal clearance or interference, and the as-built value measured in CAD.
- [ ] F4 BOM: printed parts with material, springs (one listing), M5×20 ×2 + nuts, carbon pins, epoxy. Flag which items are bought (owner adds to the cart; we never do) and which are from stock (screws).
- [ ] F5 Rod cutting gauge updated for every carbon length; STL + PNG regenerated.
- [ ] F6 STLs of every part, exported per part number.
- [ ] F7 Docs: ROUND5_PLAN (5c section, items tagged AGREED/RECOMMENDED/OPEN), README, REVIEW, PRINT_GUIDE.
- [ ] F8 Clash check over the full settings matrix (§5.1: 2 arms × LOW/HIGH × 2 screw × 4 depths × 5 angles, both sides), kit vs kit and kit vs the real chair: 0 interference, except the deliberate crush ribs (listed).
- [ ] F9 Builds with no warnings; no silent fallbacks (every failed fillet reported); smooth single lofts.
- [ ] F10 Onshape version "r5c X" on branch sidepads-r5c-x only. Main and sidepads-v1 untouched (apart from the approved snapshot version).
- [ ] F11 Test plan carried forward: load test 600 N / 300 N at 60 °C, latch coupon (press, insert, pull-out ≥ 600 N, 200 cycles, wobble ≤ 0.5 at 60 mm), spring rate on a kitchen scale.

## G. Review
- [ ] G1 Independent designer, mechanical, strength and ergonomics reviews against this list; findings fixed or listed.
- [ ] G2 Shots compared against the X mock; close-ups of the mouth, bulge, button + pins, and the kit-off look.
- [ ] G3 A local review page at 127.0.0.1 with real Onshape meshes, kit on/off, and the connect/release animation, checked in the browser.
- [ ] G4 Nothing merged. The owner reviews first.
