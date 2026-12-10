# Car mount + tilt (carmount): decision log

## D-cm-001 (2026-12-01) Owner brief. CLOSED, these are requirements.
Owner, quoted in part: "mount the chair to the car with the original car seat in … sometimes we attach the chair on top of the original seat … with screws and nuts or wood screws and spacers … sometimes we remove the seat to gain more room … we need a mounting system that's easy to mount on the current seat (like the holes I did in the bottom for screws, like our bike chair setup) … in addition to the straight mount we need a tilt option … tilt to specific angles (let's pick 4) … the chair must be fastened not only to the bottom of the car, with the seat or without it, but also to the back, making sure the back part is stable, so on a tilt that angle needs to be managed … we should not use the built-in car screw holes … solution needs to be generic (to sides of the car or to ledge anywhere, preferably both options) … fine with multiple parts setup rather than a dynamic one … clean solution … 20mm pvc, carbon and other options … off the shelf material and products can be researched … model how cars look with and without seating for at least 20 models … age 2-5 … 12 V max, never the 24 sizes or types."

Requirements:
- Mount modes: (A) on top of the original seat; (B) seat removed, mounted to the seat ledge or rim and/or the side walls.
- No factory car holes. Generic across models.
- Tilt: 4 discrete angles. Fixed parts or indexed parts, not a dynamic mechanism.
- Bottom AND back fastening. Back stability is managed at every tilt.
- Mounting and connection process: simple, clean.
- Materials: PETG, 20 mm PVC, carbon rod, stock M3/M5 screws, wood screws, spacers, and off-the-shelf parts (AliExpress Choice preferred).
- Cars: 12 V maximum, ages 2–5. Model about 20 cars, with and without the seat, for review.

## D-cm-002 (2026-12-01) Owner context on legroom, tilt and height. CLOSED, these are requirements and context.
Owner, quoted: "sometimes we take off the steering wheel; the clearance is one of the things tilt helps: it allows taller legs to sit straight. That's also why we sometimes remove the seat, to push the chair even further back. With a mounting system I imagine having that extra height can either help or hurt depending on the design."
- One purpose of tilt is legroom: legs straight forward over the footwell, sometimes with the steering wheel removed.
- One purpose of mode B (seat removed) is to move the chair FURTHER BACK.
- Mount height is a trade-off. Higher can clear the dash for straight legs; it also raises the CG and the head, and can push into the rear wall. Every concept must report its seat-height change and rearmost position per car.
- Implication: the r1 finding "tilt forces the chair forward 9–19 cm" conflicts with this purpose. Round 2 must solve tilting WITHOUT losing the rearward position: a low or rear pivot below the deck, a pivot behind the wall line, or using the seat-out depth.

## D-cm-003 (2026-12-01) Review 1 rejections. REJECTED by evidence (r1/review1/REVIEW1.md, proofs/)
- 20 mm PVC rails: 0.86× under the vertical load alone at a 320 mm span. Printed rails: 0.80×.
- Dovetail + knobs for the wedge: 1.79×, and the screws carry load.
- Wall shoe bolted through the car wall: 0.50× in thin car plastic.
- Pivot below the deck: moves the hip 178 mm forward, against D-cm-002.
- R1 mech B (rocker + ball pin) and ID B (pin-plate cradle): safety hazards and the owner's preference for fixed parts.
Kept for round 2: 2020 aluminium deck (direction to be chosen), keyed wedge per angle with notches, rear-rim jaw + metal stay to the z296 M5 pair. Modes A and B share all parts but the feet. 30° is per car, from its rim height.

## D-cm-004 (2026-12-02) Owner pushback on R2-A: simplify. OPEN; round 3 brainstorm.
Owner, quoted: "what is the car rim, is not a thin sheet at the back in cars its just the car body not sure how the jaw is going to clamp in. also i think its over engineering, normally we just screw in the back seat in place touching the back in whatever tilt it is and add a ziptie if needed while drilling a hole through the original seat or the car body. i was thinking a simple wedge mount that can adopt the angle from the car body or the back seat can create a generic solution to mount and to it the chair can hook in with a clamp and release kind of mechanic or screw in place even better. you can brainstorm it but the metal stay and all that is complex IMHO. same goes for the rails. why do we need the metal rails is the wedge not enough if we can mount it in place where ever we want (that the key) and then screw in the chair with ready made connection (3d print) and screw to lock it all together similar to how we connect other pieces (there many possibilities to how we want the mount to happen bottom and back part so we need to describe that in the sketch. rethink this see if simplification is needed or possible and dont rubber stamp my idea its just my thoughts".
- The rim jaw is questioned: the car's back is the body itself, not a thin edge the jaw can clamp onto.
- Metal rails and the stay are questioned as too complex.
- Owner idea, to evaluate critically and not rubber-stamp:
  - a simple printed wedge mount fixed wherever it fits (screwed through the original seat or the car body);
  - the wedge takes the angle from the car body or seat back;
  - the chair connects to the wedge with a printed connector plus a screw lock, or a hook with clamp-and-release;
  - the back is screwed or zip-tied through the seat back or body at whatever tilt.
- The sketches must show the bottom and back connection options clearly.

## D-cm-005 (2026-12-02) Owner: install and positioning workflow. OPEN; input for round 3.
Owner, quoted: "there also needs to be a clean way to position the chair while assembled and lock things in place so the assembly logic needs to be thought through. it be hard to position the mount exactly where you want the chair to end up if you need to first mount the brackets directly without chair. i was thinking … while the full tilt and brackets are on the chair, position it, lock place with a single screw or marker, then remove chair and mount things in place and then mount the chair on the mounts. take it with a grain of salt, there are many ways to go about it."
- Requirement: a "position with the chair, then fix" install. The parent places the fully assembled chair (wedge and brackets on) where they want it, marks or tacks the position, removes the chair, fixes the mounts, then re-mounts the chair. Mounts must be locatable from the chair, e.g. a drill guide, a marking template, a single tack screw, or the chair-connector itself used as a jig.

## D-cm-006 (2026-12-02) Owner: connection style, heights, uneven seat. OPEN; input for round 3.
Owner, quoted: "I like a click in place kind of mechanic with a quick release but it may be over complicated. A 3D printed type of connection like we have all over the original and new pieces of the chair are key, and screws can lock it in place; that is probably the best, we already use screws. … height: the chair may need a couple of options for height, so if we model a lego style set of connection we can achieve that (you can measure and come up with 2 heights we support; we already have one when mounting on the original chair). Also note that we can't assume the original chair surface is straight; it is NOT, it's mostly bumpy and curves up at the ends. We need to account for that in our wedge design and how it will mount nicely on top of the chair, with one of the options to have almost no height added that is not needed by the wedge."
(Here "original chair" means the car's original seat.)
- Chair-to-wedge connection: a printed keyed interface (like the chair's existing tenons and sockets) locked with screws. This is preferred over a click and quick-release.
- Height: a "lego-style" stackable spacer system with 2 supported heights. One is a minimal-height option for mounting on the car's original seat.
- The car's original seat surface is NOT flat: it's bumpy and curves up at the ends. The wedge or base must conform. Options include a contoured foot, compliant pads, a 3-point or 4-point rest, a shimmed or scribed base, or a base sized to bridge between the high points. The minimal-height option adds almost nothing beyond the wedge itself.

## D-cm-007 (2026-12-02) Owner: seat back uneven; the back tie is anti-wobble. OPEN; input for round 3.
Owner, quoted: "same goes for the back of the seat, we can't assume it's a straight surface. It's straight enough to screw and zip tie things to, and get it to support the back part of the chair so its placement is supported (not that our back support needs supporting, but the wedge effect sometimes wobbles if you don't pin things down tightly)."
- The back connection fixes position and stops the wedge's wobble. It is not primary structure.
- It must seat on an uneven seat back or body surface, fixed with screws and/or zip ties.

## D-cm-008 (2026-12-02) Owner: no-tilt is the default and most common configuration. OPEN; input for round 3.
Owner, quoted: "chair already has zip tie and screw but that was a demo, we can decide how to go about it ourselves. but leave generic options as well (like the ones we have). with no tilt probably the most common configuration is not using any extra mounts, just screwing things in. lets consider that and maybe the chair itself needs to adopt other kinds of built in mounting or minimalistic mount option or even small parts to mount it (no tilt option) maybe that fits the family and connection points … asking design to consider the no tilt option (default 90 degree chair on the car seat and without)."
- The no-tilt config is first class: the default chair angle, seat in and seat out, with minimal parts (screws and ties through the existing holes, plus optional small printed family parts).
- Built-in chair mounting features may be proposed; there is no chair change without approval.
- The tilt system shares the same interface, making one family.

## D-cm-009 (2026-12-02) Owner review of the round-3 3D page. REJECTS the back fin, the bridge base and the big riser/wedge. OPEN; round 4.
Owner, quoted: "the back of the car seat is not accessible, it connects to the car back frame in some way and you can't assume clearance. clamp probably needs to sit in between the chair and the seat. the fin not sure we need it, we have carbon tubes in the chair frame to keep it stable, and the seat is going to support the lower part of it. rethink that back mount entirely, i dont like it at all. 2. bridge base is way too big a piece, i was thinking small extenders from the sides to hold the chair in place. maybe a beam of pvc to mount on to (cut to length of the car frame when seat is not set up) (20 mm). i dont like the need to print such a big support piece, it needs to be modular and minimal, 3d prints already are a lot of material, can we simplify? 3. riser seems way too aggressive to me. 45 angle is good but pushing it that much mostly does really go over the edge of the original seat if it's on top of the seat, we still need a stable mount. and the wedge also can be minimal, not all across, that crazy a lot of 3d material i think we can avoid."
- Back: the rear of the car seat back is INACCESSIBLE (no nuts and no clearance behind it). Any back connection sits BETWEEN the chair back and the car seat back. The fin and slot pad are REJECTED. The chair frame's carbon tubes plus the car seat give stability, so the back may need only a light locator or anti-slide, or nothing.
- Seat-out: the bridge base is REJECTED as too big. Instead: small printed side extenders plus a 20 mm PVC beam (or beams), cut to the car's width, that the chair mounts onto. Modular, minimal print.
- Tilt: the riser and setback are too aggressive. On top of the seat they push the chair over the seat's front edge. The mount must stay stable on the seat. The wedge must be MINIMAL, not a full-width block. ("45° angle is good": the 45° printable faces are fine.)
- Overall: minimise printed material and make it modular.

## D-cm-010 (2026-12-02) Round 4 result (r1/round4/ROUND4.md). Pending the owner.
- Back: none. The chair rests on the car seat back. Four corner pads under the base keep the headrest wobble at 3 mm or less (2.5 mm with no tilt, 3.0 mm tilted). The carbon tubes stiffen the chair but don't stop the base rocking.
- Seat-out beams: 20 mm PVC FAILS the hard-stop tipping load at 0.16× (2× needed). 20×20×2 steel square tube gives 2.41×. The round-3 bridge base also fails this check (0.62×). This needs the owner's OK to swap PVC for steel.
- Tilt: 2 narrow strips per angle (129–186 g a pair), no riser. On the seat, the chair stays within the seat in 8/6/6 of 13 cars at 10/20/30°, but the hip moves 11–133 mm forward. Seat-out fits 13/13 up to 20° and 7/13 at 30°. Recommend tilting with the seat out.
- Printed mass: 96–335 g per configuration, down from 0.6–4.5 kg in round 3.

## D-cm-011 (2026-12-02) Owner: seat-out beams run side to side into the side walls; 2–3 PVC pipes. OPEN; check it.
Owner, quoted: "imho it makes more sense to have beams connect to the side of the car and mount into the side (with extension support to bridge the gap to the side plastic supporting the original chair), but optional if possible. 2-3 pvc pipes should carry the weight."
- Beams run side to side, ending in brackets on the car side walls. Extension supports down to the seat ledge are optional. Use 2–3 × 20 mm PVC pipes.

## D-cm-012 (2026-12-02) Owner: likes the round-4 tilt wedge ("2 narrow strips per angle, no riser"). CLOSED (direction; details may evolve).
Owner, quoted: "i like the wedge design more or less."

## D-cm-013 (2026-12-02) Owner: the back must ALWAYS be fastened. CLOSED (requirement). Replaces the round-4 "back: nothing".
Owner, quoted: "something on the back must always be fastened, the car is moving and we need everything to be mounted well."
- Combine with D-cm-009: the rear of the car seat back is inaccessible, so fastening is done from the chair side, through the gap between the chair back and the seat back.

## D-cm-014 (2026-12-02) Owner: back = an extra OPTIONAL mount that must be modelled; fastener hierarchy. CLOSED (requirement).
Owner, quoted: "call it extra optional mount for the back but it must be modeled in so we have the option. zipties is fine FYI where possible but screws and nuts are better; between our parts, to lock their 3d modeled hinge together is best, and to the car we can go with screw and nut and probably wood screws where it is hard to get a nut in the car plastic, like between the seat and the car."
- The back mount is an optional add-on part, but it is always modelled and supplied.
- Fastener hierarchy:
  - between our printed parts: a 3D-modelled keyed or hinged interface, locked with screws + nuts;
  - to the car: screw + nut where a nut can be reached; wood screws or self-tapping screws where it can't (e.g. between the car seat and the car body);
  - zip ties are acceptable where convenient.

## D-cm-015 (2026-12-02) Owner: seat-out beams run SIDE TO SIDE. CLOSED (requirement).
Owner, quoted: "i really rather it go pipes side to side its easier to mount IMHO on the variation of cars."
- Side-to-side beams are required. The material and frame (ladder, saddles, tie-down) are chosen to pass 2× (r1/round4c). Front-to-back tubes are dropped.

## D-cm-016 (2026-12-02) Round 4c side-to-side check (r1/round4c/NOTE.md). Evidence.
- Plain 20 mm PVC fails in every side-to-side layout; even fully tied down, the 850 N case needs 3–9 pipes. 20×20×2 steel peaks at 1.05×.
- Passes:
  - steel ladder: 2 × 40×20×2 rectangular tube + rear bridge + printed links. 2.02× in the widest car, up to 4.39× in the narrowest. 1.9–2.5 kg;
  - 30×30×3 steel: 2.18–3.54×;
  - PVC + carbon with floor tie-downs: 3.37×, if the floor can take them. Unknown.
- Fixings: self-tapping screws alone fail. Use a split: a ledge shoe for down loads, 2 × M5 + nut + bar for uplift, and a Ø40 printed boss in a hole-saw hole for forward loads.
- Aluminium options under check.

## D-cm-017 (2026-12-02) Seat-out side-to-side pick: aluminium ladder, 6061-T6 30×30×2 square tube. RECOMMENDED; pending the owner.
- Layout B ladder: 2 side-to-side beams plus a rear bridge plus 2 printed links. Hard stop 2.21–5.17× across 401–584 mm cars. Tube mass 0.64–0.86 kg (steel was 1.9–2.5 kg). Sag 0.5 mm under 850 N.
- The tube must be 6061-T6: every 6063-T5 option fails (best 1.33×). Layout C (no bridge) fails with aluminium.
- Fixings: a split fixing. Ledge shoe for down loads, M5 + nut + bar for uplift, Ø40 printed boss in a hole-saw hole for forward loads.

## D-cm-018 (2026-12-02) Owner: put the mount features INTO the chair. Chair parts may be modified ("module the chair parts"). OPEN; round 5.
Owner, quoted (answering the page-7 question): "why the backplate and not have it all integrated in the chair itself? we can module the chair parts as well to adopt to our design you know".
- Replaces the D-cm-008 "proposal only" limit on chair changes: chair modifications are now in scope.
- Aim: drop the separate back plate, and where possible the links and saddles, by building those interfaces into the chair.

## D-cm-019 (2026-12-02) Owner on the page-8 T-slot back key: a fixed key limits chair height; needs clean positioning; lock from the front. OPEN; round 5b.
Owner, quoted: "back key having the slot is cool but in most cases you probably won't want that to limit the placement of the height of the chair vs the car so maybe simplify. also there needs to be a clean way to place the chair and mark or screw in the key in the correct place so the chair slides in nicely, and there needs to be a way from the front to lock in the chair into the key right?"
- Lead's direction (to check): drop the slide-on T-slot. Make a vertical slot or hole row in the chair's lower back, with a spacer pad per angle between the chair and the seat back. Screws go in from the child side (front): through the chair back slot, through the pad, into the car seat back (self-tappers, or well nuts). Height can be adjusted along the slot. You position the chair, then drive the screws (drill a pilot through the slot), so no marking is needed. The heads are covered by the back cushion.

## D-cm-020 (2026-12-02) Round 5b result (r1/round5b/NOTE.md, page9). Pending the owner.
- T-slot dropped. A pad hangs on the top of the car seat back, so its thickness always matches the gap. 2 screws go in from the child side, through vertical slots in the chair back and the pad, into the seat back.
- The slots need the base AND the mid_back changed (2 chair parts); the base alone covers only 2/8 seat-in and 10/13 seat-out cases.
- Holding: 2 screws 2.08× (thin margin); 4 screws 4.16× where they fit (2/7 cars at 30°). Chair back 2.56×.
- Access: a stubby screwdriver is needed; a 200 mm one hits the pommel and side-pad foam.
- Zip-tie slots: not added (0.53×, can't loop behind; the pad needs no tack; the chair already has tie holes).

## D-cm-021 (2026-12-02) Owner correction: keep the T-slot rail + back key (wedge); only CUT the key's 90° top lip. Round 5b's slots-and-screws back is REJECTED (the lead misread D-cm-019).
Owner, quoted: "where did the slot and wedge go. all i said is that the top part of the wedge that is 90 degrees can be cut. can you explain the changes?"
- Restore the page-8 design: the T-slot rail in the car-ready base, and a per-angle back key (wedge) in it.
- Remove the key's top lip (the 90° hook over the seat-back top), so the key is free to sit at any height along the rail. The chair height is not set by the seat-back top.
- Still needed (D-cm-019):
  - a clean positioning method: the key rides in the chair's rail during positioning; tape-tack it to the seat back, lift the chair off, screw the key from the front, drop the chair back on;
  - a front lock between the chair and the key: a screw from the child side through the rail into the key.
- Mid_back stays unchanged; only the base changes.

## D-cm-022 (2026-12-02) Owner: the seat-out tilt (10° and 30°) setup is messy. Needs a cleaner design. OPEN; round 5d.
Owner, quoted: "seat out 10 degrees is messy, same as seat out 30 degrees, messy setup. needs a cleaner design."
- Page-8 seat-out tilt stack: beam → clip → pad → strip → chair, with a rear bridge, about 12 bolts of 5 kinds (M6×30/55/65/70, M5×25/65). Too many layers and fasteners.

## D-cm-023 (2026-12-02) Round 5c result (r1/round5c/NOTE.md, page10). Pending the owner.
- T-slot rail + back key restored with the lip cut, so height is free.
- Front lock: an M5 countersunk screw from the child side, in a short slot in the rail floor, meeting the key at any height. 3.15×.
- Key holding without the lip: 2.46×.
- Clash: 0 hits at 0° and 30°.
- Access: a hex key or stubby driver, at 0–30°.
- Lift-off: 78–136 mm in the Jeep.
- Open: tall seat backs at a tilt need a much thicker wedge (up to 93 mm); 2 cases are uncovered.

## D-cm-024 (2026-12-02) Round 5d result: clean seat-out (r1/round5d/NOTE.md), merged into page10. Pending the owner.
- One printed saddle per side and angle drops over both 30×30×2 6061-T6 beams; the chair M6 go straight into it. The rear bridge hangs under the rear beam.
- Bolts: 6 × M6 (4×35, 2×80); was 12 in 5 lengths. 2 printed parts between chair and beams (was 10).
- Strength: front 2.32×, rear 2.13×. No clash. Prints without supports.
- Mass: 366/462/632 g at 0/10/30° (page 8: 264/388/446).
- The front grip relies on the chair base's stiffness (check in CAD). Page 8's tilt front beam was only 1.38–1.48×.
- Rejected: (b) tilt by beam height (needs angled parts anyway); (c) bridge-saddle (too wide for the 256 mm bed).

## D-cm-025 (2026-12-03) Owner discussion, PVC vs metal: slow cars, seat belts, field experience. OPEN; leaning PVC.
Owner, quoted: "if we buy metal rails we need a means of cutting them as well. why is pvc not good enough... we can also consider the larger 40 mm pvc... PVC + plastic + carbon. let's discuss in chat before touching the sketch". "the cars are slow and there are seat belts." "we bolted similar chairs with bike chairs i think and they were fine as long as there was a lot of frame support."
- Lead re-ran the 4c model with bigger PVC (scratchpad pvc40). At a 5.5 g hard stop:
  - PVC 40×3 alone: 0.59×;
  - + 2 carbon rods: 1.0×;
  - + hardwood dowel: 1.36×;
  - PVC 50 + dowel: 2.8× (2.6 kg);
  - PVC 40 with floor ties + toe-stop: passes 13/13, but floor capacity is unknown.
- The hard-stop load scales with speed². 1.4 kN ≈ 8 km/h into a wall with ~5 cm crush. At ~4 km/h (low gear or speed limit) it is ~1.5 g, so PVC 40 ≈ 2.2× (rough, to re-run). PVC 32 ≈ 1.2×; PVC 20 ≈ 0.15×.
- Seat belts keep the child in the chair, but don't reduce the mount load.
- Field evidence: similar chairs bolted with bike-seat style mounts held, given a lot of frame support. This agrees with the model: short spans and supports close to the bolts are what matter.

## D-cm-026 (2026-12-03) Round 6pvc result (r1/round6pvc/NOTE.md). Pending the owner.
- 12 V speeds: Power Wheels 4/8 km/h with a lockout; Gator 3.6/7.2 km/h; remote-control cars 3–5 km/h. Stop distance 4.6 cm assumed (not measured).
- 8 km/h: no PVC pipe layout passes. The cut-down original seat shell passes (spools ≥ 2.2×; fixed to the car by an M5 bar 2.04×, or 11 screws).
- 5–6 km/h: seat shell + 3–5 screws, or PVC 40×3 on screwed sleds (floor UNDETERMINED).
- 4 km/h (lockout): PVC 40×3 or 40×2.4 on plain feet passes 13/13 (2.59 / 2.17×). The bridge can be printed or PVC. Wall ends need an M5 bar or 3 screws.
- Lead recommendation: seat-out = the owner's field method (cut-down seat shell as the platform + spools + PVC spacers/levelling). PVC-on-feet for lockout cars. Aluminium only as the fallback.

## D-cm-027 (2026-12-03) Owner: the cut-down seat base is always an option. Wants 20 mm PVC compatibility. Side walls are often DOORS. OPEN.
Owner, quoted: "ok cut the bottom is always an option in our current design, but i want one that fits the 20 mm pvc if possible as well, at least mounts and a mount system that help put these in place. in some sense the tilt can be achieved by pushing a pvc from side to side to leverage the front part up. maybe a wedge system can only be for the back. maybe that's not possible because mostly the doors cannot be attached to and expect to not open if we connect side to side. ok scratch this."
- New fact: car side walls are often doors. Nothing may fix to them, so the wall-mounted ladder end shoes / Ø40 wall bosses are invalid in those cars.
- The owner scratched the "side-to-side PVC tilt lever" idea.
- Still wanted: the kit accepts 20 mm PVC where possible (printed mounts or sockets that locate PVC pieces).

## D-cm-028 (2026-12-03) Round 7 truss and home-cut beams (r1/round7truss/NOTE.md). Evidence; pending the owner.
- 20 mm PVC + printed nodes + 8 mm carbon diagonals truss:
  - passes 13/13 cars at 4 and 6 km/h;
  - at 8 km/h the joints sit at 1.97–2.01×: UNDETERMINED until a carbon-in-PETG epoxy pull-out test. The RZR doesn't fit at 8 km/h;
  - needs a carbon X-brace at every speed;
  - 1.6–2.35 kg, ~40–50 carbon pieces, 18–26 nodes and 34–76 bolts per car.
- Home-cut single beams (wood allowable 17 MPa, wet and hot), worst car, free span at 8/6/4 km/h:
  - hardwood 40×40: 1.03/1.69/3.15;
  - ply 2×18 (36×80): 2.80/4.70/9.11 (+50 mm lift);
  - Al 25×25×2: 1.78/2.93/5.46;
  - Al 30×30×2: 2.66/4.39/8.19;
  - GRP 30×30×3: 2.48/4.09/7.62;
  - carbon tube 30×27: 2.37/3.85/6.93 (0.2 kg);
  - EMT: 0.68/1.11/1.99.

## D-cm-029 (2026-12-03) Owner: BASELINE = seat-in + cut-down seat base. Seat-out beams are BANKED until real car photos. CLOSED (direction).
Owner, quoted: "let's bank it until i take pictures of the car i have in storage, see if we need aluminium or pvc can be enough. anyway the design with seat cut and on the seat IMHO is the most logical at this point to have as the baseline, and the off-seat capabilities we have to review with images of a real car."
- Baseline for CAD:
  - seat-in (spools, tilt strips, back key with no lip + front lock, car-ready base);
  - the cut-down original seat base, using the same kit.
- Banked: seat-out beams (aluminium / PVC / truss / wood: rounds 4c, 5d, 6pvc, 7truss). Reopen with photos and measurements of the owner's stored car.

## D-cm-030 (2026-12-03) Owner: sketch the BASELINE cleanly. Well formed, minimal but powerful. OPEN; round 8 (page11).
Owner, quoted: "let's sketch the baseline as the main part of the design cleanly. i want to improve our system to be better formed, well designed, minimalistic in some sense but also powerful. lock in place, and a back support mount to bridge the gap. connection points for zip ties and screws that are extra (a bit, and where logical) to allow a bit more options. click or wedge type 3d connection and screws locking in place. clean look, no sharp corners, no 90 degrees and such, and no sharp corners overall. cool sleek design. look at the designs we did to get inspiration, and parts we already modeled."
- Scope: the seat-in / cut-down seat base baseline only (D-cm-029).
- The form language must match the existing kit (side pads r5c, headrest, pommel): flowing, filleted, no 90° edges.
- Extra zip-tie + screw points only where logical (this reverses round 5b's "no zip-tie slots" for the baseline as optional extras).
- Click/wedge keyed connections + locking screws.

## D-cm-031 (2026-12-03) Owner: forward placement with overhang; back gap bridging with lego-style extensions. OPEN; round 8 restarted with an expert diverge.
Owner, quoted: "We should be able to also consider moving the chair a bit forward from the base seat (cut back or not), so the mount is not only for the tilted version, to attach the chair strongly when some of it is over air. if you measure real chairs you see they're about the same size without cutting off the back. and when you do cut the back off there is sometimes a small gap at the back left. consider that when the tilt of the chair is pushed forward there is a bigger gap to the back part of the seat or the car back, so the edge needs an extension capability like lego to bridge the gap (with 2-3 options of length). maybe we need 2 slotted wedges on the back rather than one slotted one. just thinking aloud. it's a lot so go slow, review it, consider agents that are experts, and get a simple, elegant and good design."
- Requirements:
  - the chair may sit forward on the car seat or the cut-down base, with part of its base over AIR (overhang), at any tilt including 0°. The bottom mount must hold strongly with the overhang;
  - the back gap (chair back to car seat back / car rear wall) varies: small after cutting the back off, bigger when the chair is pushed forward or tilted. The back support needs stackable, lego-style extension with 2–3 lengths;
  - consider 2 slotted wedges at the back instead of one (owner's idea, to evaluate);
  - slow, expert-reviewed, simple and elegant.

## D-cm-032 (2026-12-03) Owner: ONE central back key (not 2 slotted wedges). CLOSED.
Owner, quoted: "one central key is fine".
- Mechanical expert (experts/r8/mech): a central key + wide foot gives ~23× the roll stiffness of 2 wedges, 4 car screws instead of 6, and no second chair cut. Stacking layers 11/22/44 mm, foot 90 mm.
- Same expert: a 0° sled strip per side with its own spools, plus a 30×54 chin, allows up to 66 mm forward overhang at 2×. Padding: 3 mm 60 Shore A rubber, squeeze limited to 0.5 mm by the spool boss, added on top of the printed pads.

## D-cm-033 (2026-12-03) Lead converge, round 8 (gate 4 pending): "Runner + Spine".
- Runner (sled) per side, the full chair depth. Its own spools go into the seat; the chair M6 go into the runner. A chin / ski-tip nose allows up to 66 mm forward overhang at 2×. Per-angle runners: 0° flat (12 tall, arched belly), 10/20/30 wedge.
- One key shape kit-wide: a pill 26×10 with a 20° wedge and a click dimple. Screw heads are spot-faced flush. Radii R6, and R10 on the nose/chin. Supportless print.
- Back: one central key in the rail; stack layers 11/22/44 (mech sizes); a two-lobe 90 mm foot with spot-faced self-tappers and pill zip slots.
- Safety rules adopted:
  - front-lock slot ≤ 5.0 mm wide, with a captive washer;
  - M6 heads flush;
  - gaps < 5.5 or ≥ 12 mm;
  - the stack is shaped to prevent over-stacking;
  - back gap ≤ 2 mm;
  - an overhang > 40 mm needs a hot creep check.
- Optional: 3 mm 60 Shore A rubber sheet under the runners and pads. The spool boss limits squeeze to 0.5 mm.

## D-cm-034 (2026-12-03) Owner: concept A "Runner + Spine" is fine (early preview page). CLOSED (direction). Detail review on page11.
Owner, quoted: "pick A is fine."

## D-cm-035 (2026-12-03) Owner: define the chair-to-runner joint, the fastener list, and an exact (not eyeballed) positioning method. OPEN; added to round 8.
Owner, quoted: "what about the mount between the chair and the angled mounts, is it slotted or some other 3d hinge? did we consider all kinds? what screws and nuts will we need? how will the angled mount be connected to the seat, and how do you mount the chair on top (assembly and positioning needs to be clean). back plate position if you can't get a marker or tool to lock it in place while the chair is assembled? i mean it's an exact thing and we can't eyeball it."
- Lead's proposed method (to prove): the whole kit rides on the chair during placement.
  - Runners: keyed to the chair (no M6 yet). The key + stack + foot sit in the chair rail. Tack pads (VHB) on the runner bellies and the foot.
  - Place the chair and press; lift it straight up. The keys release upward and the rail is open at the bottom, so runners and foot stay taped exactly in place.
  - The runners act as DRILL GUIDES for the seat holes (spools). Transfer pips on the foot back mark the screw spots.
  - Fix the runners and foot from the front or top, with the chair off. Lower the chair onto the keys; the M6 drop in from the chair seat side; drive the front lock.

## D-cm-036 (2026-12-03) Owner: "yes to all, stop asking". CLOSED.
- Every pending recommendation takes its recommended default:
  - the rubber sheet link (to be found);
  - the safety expert's owner questions (stacking pinch, bare seat with the kit left in), which take the safety expert's recommended conservative reading;
  - the joint pick by the builder;
  - the tack-screw positioning.
- The lead proceeds without asking. The page is a review and record, not a question. After page11 passes its proofs, go to the gate-5 CAD handoff.

## D-cm-037 (2026-12-03) Cart: rubber sheet added (owner: "review my cart and add to it the best option").
- Added: 2 × "1pc Black Square Smooth Finish Rubber Sheet 152*152*3mm" (Funssor lu store, Choice, item 1005006347613245), US$4.75 each at qty 2. Ships in the same "Shipped by AliExpress" package (shipping still US$1.99, one parcel).
- Cutting plan: each sheet gives 3 strips of 50×152. 4 go under the runners (2 per runner, laid end to end); 2 go to the back foot and spares. Hardness is not stated by the seller.
- Rejected:
  - NBR 15×100 cm 3 mm (Choice; ~70 Shore A per the AI overview), US$25.33;
  - an EPDM 400×400 trader listing (not Choice, US$7.53 shipping).
- The cart was checked for duplicates of our items: none. Total now ~US$135 for 10 Choice items.

## D-cm-038 (2026-12-03) Round 8 done: page11 published; HANDOFF written (round8/HANDOFF/constants.json, STATE.md). The baseline is pinned "more or less"; exact work happens in CAD.
- Proved, paper and concept meshes:
  - overhang 2× up to 66 mm (64 at 10°);
  - joints ≥ 2.06×;
  - back stack 2× to 44 mm with 4 foot screws, and 55–66 mm with 6;
  - no clash at 0/30;
  - gap rule met; heads flush.
- Changes vs D-cm-033: runner 16 mm tall; thin key 12 mm; chair counterbores +1 mm; dovetail rail; layers slide down onto each other.
- OPEN for CAD (lead fix direction):
  - SAFETY FAIL: the rail's dovetail lips leave a 13 mm-deep finger trap with the chair off the car. Fix: make the rail ≤ 5 mm deep at the lips, or add a snap-in rail cover/blank for kit-off use, or flare the lips open (≥ 12 mm).
  - Short seats (~200 mm) at 20–30°: the front spool lands on the seat's raised front edge. Use the chin or a shifted spool station.
  - Print overhang on small features; edge-radius audit.
  - Not run: lock slot with the slider fitted, kit-left-in traps, pinch.

## D-cm-039 (2026-12-03) Owner: positioning needs ACCESS HOLES through the chair to tack-screw the mounts in place. CLOSED (requirement); round 8b.
Owner, quoted: "i fail to see how the user will place and mount the mounts in the correct location. he needs access through the chair. if he takes off the chair he'll have a hard time finding the correct placement overall. there need to be holes through the chair to the mount, to kind of screw it in place and allow the chair to be removed and mount it completely with all screws."
- Car-ready base: dedicated tool-access holes above each runner's TACK points (2 per runner), plus the existing lock slot for the back spine.
- Flow:
  1. Runners and the spine ride on the chair.
  2. Place the chair; drive tack screws through the access holes, through the runner/foot, into the car seat.
  3. Remove the chair's M6 from the top; lift the chair off. The mounts stay exactly placed.
  4. Fit the spools and all screws with the chair off.
  5. Refit the chair.
- The holes sit under the seat cushion. Each must be a through hole (not a blind pocket) and pass the kit-off trap rule (not 5.5–12 wide AND ≥ 10 deep).

## D-cm-040 (2026-12-03) Joint options discussed in chat. Lead recommends B: a front HINGE + rear lock. Being checked (r1/round9hinge).
- Owner, quoted: "are there other types of connection between chair and its mounts we can model that can fit our needs? i'm not sure how i feel with tiny screw holes and pins. shouldn't it be a better hinge we can model? what are the options, discuss in chat"; "review thoroughly".
- Options:
  - A keys + bolts (current);
  - B front hinge + rear lock;
  - C slide rail;
  - D snap only;
  - E quick-release lever;
  - F bayonet.
- Pick: B. Runner-up: C.
- B positioning: place; unlock the rear and swing the chair up on the front hinge, so the runner rear is exposed while the hinge holds position; screw the rear; pull the pin, finish the front; hook on, swing down, lock.
- Evidence: round 8b found no room for a rear tack point in option A (13 mm short). Supports moving away from access holes.

## D-cm-041 (2026-12-03) Joint = B, front HINGE + rear lock, with fixes F1–F5 (r1/round9hinge/NOTE.md). CLOSED (owner direction plus "default yes").
- Hinge: an M6×70 pin + nyloc in the runner nose (tongue 30 wide). The chair base has 2 × 15 mm down-facing HOOK cheeks with an R11 cradle (F1), so the nose load bears in contact.
- Rear: a spring auto-latch that clicks, with a red tail visible when unlatched (F3), plus an M6 lock (2.05× at 0°).
- F2: a lipless U-rail, 20×7, replaces the dovetail (it bound; it was also the 13 mm trap).
- F4: an M5 hold-open pin at 30°.
- F5: side skirts against the hinge scissor.
- No access holes; no front tack. Tape on the rubber strips holds position during the swing.
- 30° tilt in 5 small cars: steering wheel off for the first install. Roof bars to measure.
- Daily on/off: 2 × M6 and one 4 mm hex.

## D-cm-042 (2026-12-03) Page11 v2 (hinge) published; HANDOFF updated.
- Added:
  - 3 hinge stations (0/+25/+50) with matched rear catches;
  - extra zip slots and screw holes;
  - a full access review (tool × point × car).
- The access review changed the design: the latch releases, and shows red, through a seat-pan window, because the arm rest hid the outboard side. The hole saw and foot screws moved to chair-off. The rear tacks use a T20 L-key.
- Open:
  - the red flag isn't visible in the renders through the 5 mm window (make the window or flag bigger in CAD);
  - the long-tool access at 0° tilt is UNDETERMINED (control not red).

## D-cm-043 (2026-12-03) Owner REJECTS the hinge page (page11 v2); back to the round-8 sketch (page11 v1, Runner + Spine, keys + bolts) with access holes. CLOSED (direction). REOPENS D-cm-039; SUPERSEDES D-cm-040/041/042.
Owner, quoted: "i dont like mount need to extend ahead of chair and i dont like there is no releaf holes, honestly the previous version sketch where better".
- Base = round 8 geometry (round8/work/kit8.py, build11.py, render11.py), NOT the hinge (page11/work/kit9.py).
- New hard rule: no mount part sticks out ahead of the chair's front edge (in plan view), at any tilt or station. Forward overhang (D-cm-031) stays, carried under the chair.
- Access ("relief") holes through the chair to tack-screw the runners and the spine in place with the chair on (D-cm-039). The round 8b rear-tack room problem (13 mm short) must be solved, e.g. tack through the rear spool-station bore with a centring bush, or re-lay out the rear.
- Kept from round 9, because they don't depend on the hinge: lipless U-rail 20x7 (kills the 13 mm trap; the dovetail bound); extra zip slots / screw holes; full assembly order; access review per car.
- Forward positions: offer 2-3 by extra bolt-hole rows in the runner if they fit; otherwise the chin / runner shift (log which).
- Round 10 folder: r1/round10. HANDOFF/constants.json + STATE.md get rewritten from v1 (the hinge copies move to round9hinge/HANDOFF_hinge/).

## D-cm-044 (2026-12-03) Owner: "restart the effort and tread slowly through showing me the options and the default one and i can choose, point by point build a review and select html and then we align". OPEN.
- Round-10 builder stopped before producing anything. Selection page r1/page12 published (https://claude.ai/artifact/GBoaPKftnoQBXZNorgyj17): 13 points, each with options and a default. Nothing gets built until the owner's choices come back.

## D-cm-045 (2026-12-03) Owner's round-10 picks (page12). CLOSED for 2,3,5,6,9,10,11,12,13; OPEN for joint (4), rear tack / simplification (7), rail profile (1+8).
Owner's pasted choices, quoted:
- 1: "A. Earlier sketch + C. Page 10: T-slot rail and key / keep: I like dovetail slot the slot it helps click in place but i not attached to it. otherwise i prefer default"
- 2 A nothing ahead of the chair. 3 A chin under the chair. 5 A access holes through the chair. 6 A round Ø13 under the cushion. 9 A layers 11/22/44. 10 A 2 bolt-hole rows 25 mm. 11 A extras where they make sense. 12 A rubber optional.
- 4: "C. Slide-on rail + 1 lock screw / note: in first option i dont like the fact i need another key part. in click one same. and in the slide and rail i dont like the front screw and the fact there is no dynamic option in placement of the chair in a couple configuration on the rail system. so this seems not to use the rail value"
- 7: "A (tack through spool hole) / note: i dont like any of them why do we need this extra small pieces no simplified design?"
- 8: "B. T-slot with the top lip cut (page 10)". 13: "B. Fewer angles: 0 / 15 / 30°".
Lead reading:
- Joint wanted = slide rail built into runner + chair (no separate key parts), several positions along the rail, no front screw.
- Fewer small parts overall; rear-tack bush rejected in spirit.
- Next: page13, open points only, same format.
- Page13 (open points: on, lock, profile, tack, seat fixing) published: https://claude.ai/artifact/GJjDK1LPh6vuvjwoPvxv8H . Findings: slide-from-back needs ~200 mm inside the seat back; tack-through-bolt-holes fails (head Ø8 > chair hole Ø6.6); drop-and-slide gaps clash with +25 position; lock holes land on the seat-pan curve (y 80).

## D-cm-046 (2026-12-03) Owner's round-11 picks (page13). CLOSED.
Owner's pasted choices, quoted: "1. A. Drop and slide; 2. A. 2 M6 down from inside the seat; 3. A. Dovetail with a click bump; 4. A. Ø13 access holes in the seat; 5. A. Spools (today) (CHANGED)".
- Converged concept: Runner + Spine. Runner top = dovetail rail with a click bump. Drop-and-slide entry. 2 M6 per side from the seat at the chosen position. Ø13 access holes. Spools to the car seat. Back = page-10 T-slot (top lip cut) + layers 11/22/44 + foot. Nothing ahead of the chair; chin under the chair; tilt 0/15/30; 2 positions 25 mm apart; extras where logical; rubber optional.
- To solve in round 11 build: rail gaps vs positions (hold at 0 AND +25); lock hole spot (y 80 is on the pan curve); rear access-hole spot with the rail and spools; rail breaks over the spool bolts.

## D-cm-047 (2026-12-04) Round 11 build done (r1/round11: NOTE, ASSEMBLY, BOM, proofs11.json; HANDOFF rewritten, gate 5 OPEN). Page14 main sketch updated with the results: https://claude.ai/artifact/9eM33bbGWqw8gzQV3t8b58
- PASS: teeth held at both positions; rail clear of spool bolts; ligaments ≥ 4; nothing ahead (2.0–4.3 mm behind); no clash 0/15/30 × both positions; drop path (62 mm behind, Jeep); Ø13 trap; uplift with both teeth 2.12×.
- FAIL (paper): rear tooth alone 1.06×; bare M6 lock (chair 1.23×, runner 1.71×, +25 front bolt over the open rail 0.86×); small car at +25 15/30° rear-spool punching 1.72×; back key clashes with the T-slot (still dovetail shape: redraw as T).
- Back gap at +25 3.0–3.4 mm (rule ≤ 2).
- The round-8/page-13 extrusion helper produced inside-out meshes; fixed in d11.py, and every check was re-run. Earlier concept clash results from that helper are suspect.
- Fix candidates are on page14 for the owner to pick. Not run yet: pinch, print check, edge audit, clearance to the car body.

## D-cm-048 (2026-12-04) Owner asks "why less releaf holes". OPEN → folded into the next build.
- Cause: round 11's concept meshes (work/d11.py) are plain blocks. They were made to check the rail, teeth and bolts, and they dropped the round-8 relief windows in the tilt runners, the arched belly and the teardrop bolt wells. No check rejected them.
- The pan holes are deliberately Ø13 ×2 per side, one over each tack point. The pan ligament is already at its 4.0 mm minimum.
- Next build: put the round-8 windows back. Check the ligaments against the rail, the dovetail, the lock holes and the tack hole (≥ 4 mm), and check the runner strength with the windows in.

## D-cm-049 (2026-12-04) Simplify / improve review (3 experts, read-only). OPEN: awaiting owner picks on page15.
- Page15: https://claude.ai/artifact/Cycfxt3cdHa2Ym1hdCi3th (r1/page15). Expert proposals: r1/round12review/experts/{mech,id,safety}/proposal.md.
- Found:
  - rear tack bore 42/65 mm at 15/30°, so the 4×35 tack doesn't reach the seat (BOM bug);
  - the small-car 1.72× FAIL was a modelling error in proofs11 (spool moved with the chair); re-done 2.08/2.10×, with a new check for the chair overhang at +25;
  - a forgotten bolt leaves ~0.01–0.06× (click only).
- My picks:
  - snug washer/nut pockets (2.52/2.95/2.09×);
  - parked bolts;
  - allow +25 and run the overhang check;
  - count the bolts for the rear tooth (3.4×);
  - tack through the spare lock hole with a short-screw well;
  - print on the side with 45° rail flanks;
  - windows back;
  - M6 + one 4 mm key with hidden nuts;
  - remove the M5 back lock if the stack lips pass;
  - layers 11/25/44 (reopens the closed 11/22/44 pick; the owner decides);
  - T key with a tapered tongue;
  - push-to-stop plus marks;
  - labels and a tilt-coded key;
  - flare, hold-here marks, cushion fold.

## D-cm-050 (2026-12-04) Owner picks on page15: all my picks. CLOSED.
Owner pasted, quoted: "1 A Snug pockets; 2 A Bolts never leave the chair; 3 A Allow +25, run the overhang check; 4 A Count the bolts; 5 A Tack through the unused lock hole + short-screw well; 6 A On the side, 45° rail sides; 7 A Full set; 8 A M6 + one 4 mm key, nuts hidden; 9 A Remove it, if the check passes; 10 B Layers 11/25/44; 11 A T + tapered tongue; 12 A Push back until it stops + marks; 13 A Labels + tilt-coded key; 14 A All three".
- 10 B SUPERSEDES the 11/22/44 pick (D-cm-045/046): layers are now 11/25/44.
- Page14 (main sketch) not pasted separately. Page15 supersedes its cards tooth, lock, small and back; its look, ahead, drop and tack cards are taken as my picks (A).
- Next: round 12 build, fold everything in, re-prove, run pinch / print / edge / car-body, new page for review.

## D-cm-052 (2026-12-04) Owner GREENLIGHTS the Onshape modelling session, on a branch. CLOSED.
Owner, quoted: "ok issue the modeling session iwth onshape , greenlight. (in branch and all)".
- Scope: branch carmount-v1 from Main V17, following r1/cadprep/PLAN.md. No Main merge without a separate OK.
- Order: round-12 results and the cadprep FS/setup land, then gate 5 (constants frozen; any round-12 FAIL gets a fix inside the proved envelope, otherwise it is reported), then the MCP inner loop, then integration, then export and checks, then reviewers.

## D-cm-051 (2026-12-05) Round 12 build done (r1/round12: NOTE, ASSEMBLY, BOM, proofs12.json, img/; HANDOFF constants.json + STATE.md rewritten). Gate 5 OPEN.
- Folded in all of D-cm-050, plus the lane fixes (each checked with a control):
  - Ø18 washers everywhere (Ø20 left 3.6 to the spool well);
  - click bump 0.7 (round 11's 0.4 gave 0 interference);
  - the 25 layer is 25·cos(tilt) thick (25 / 24.1 / 21.7): mesh stop = 0.0 mm at every tilt, at 0 and +25;
  - +x = child's LEFT;
  - key front gap 0.4;
  - head B 31–84;
  - windows: 12 mm from the real slanted nose cut, a post under −33.4, R7;
  - spool bore stays chair-vertical (a car-vertical bore exits through rail head A or B); the spool's bore follows it.
- PASS (red controls):
  - lock 2.37 / 2.95 / 2.09;
  - rear tooth moment 2.64;
  - small-car punching 2.08–2.72 (the proofs11 1.72 was the model error);
  - teeth hold; ligaments (apart from the bore);
  - tilt code (wrong key ≥ 1 mm short);
  - M5 back lock REMOVED;
  - ahead; clash (the T key now fits);
  - window band 3.1; window and Ø13 traps;
  - lock bores with the nuts in; spool print.
- FAIL:
  - **BLOCKER: x-axis bore Ø6.16 at y −17.77** (setup lane; mesh-confirmed). The channel roof is 0.93 mm under it at any layout, and the −8.4 pocket breaks into it. 0 two-bolt layouts clear it (lockscan12). Owner decision: re-route the pommel bore / lower rail / one bolt / accept.
  - Chair lips 45° on 12/18/6: 1.07× teeth-only, and the straight top is an unsupported print ledge. The 45°-full variant (24 top) gives 2.20× and its coupon prints (recommended).
  - Loose +25 front bolt: 1.54×.
  - Pan over the nose at +25: 1.31× (real STL; today's chair 1.7×).
  - Small-car chin root at 0°: 0.21× (the round-8 chin model assumed full depth at the seat edge); 15°: 1.75×.
  - Tacks: small car at every tilt and Jeep/Dune 30° rear (no floor after the nose cut).
  - Inner-face nut pockets: a trap even with the nuts in.
  - Pinch: drop 8,794 / 9,406, slide 2,827 / 2,594, stack 228 mm².
  - Car body (ESTIMATE): small car and Dune 15/30°, the chair back enters the rear wall by 6–10 mm.
  - Print: runner ledge + spool-well roof 17.6, key patches, chair channel roof 18.8.
- UNDETERMINED:
  - edge audit (control not red on marching-cube meshes);
  - parked head under the cushion (cushion thickness not on file).
- Open (not re-checked): d12 dropped the runner's spool socket while the spool keeps its pill key: restore the socket.

## D-cm-053-pre (2026-12-05) Lead: round 12 results; gate 5 still OPEN; round 13 fix pass dispatched.
- Round 12 (r1/round12/NOTE.md, D-cm-051): it fails on the lips, chin root, pan overhang, small-car tacks, pinch, print and nut-pocket traps; the edge audit is UNDETERMINED.
- Blocker: the x-axis Ø6.16 bore at y −17.77. It is NOT the pommel rod (those run along y at x ±12/±22, NOTES lines 166–204). Provisional decision: fill it in the car-ready base. Fallback: one lock bolt per side. The owner is asked what the bore is for.
- Lead decisions:
  - 45° full rail with a 24 mm top;
  - the loose-bolt misuse at 1.54× is an accepted deviation if ≥ 1.5×;
  - the car-body clash becomes a per-car fit-table rule;
  - pinch rule: designed-contact faces are ignored only where the gap is < 5.5 mm or enclosed.
- The Onshape session (D-cm-052) waits for gate 5 READY.

## D-cm-054 (2026-12-06) Owner closes U3: fill the x-axis Ø6.16 bore at y −17.77 in the car-ready base. CLOSED.
Question (D-cm-051 blocker, D-cm-053-pre provisional default): what is the Ø6.16 x-axis bore at y −17.77, z 7.33–14.8 in the seat pan for, and may the car-ready base fill it?
Owner (Mikey, 6 Dec 2026), quoted: "fill it its fine".

The bore's numbers differ between the two sources; both are kept:
- **D-cm-051 / round12/NOTE.md** (setup lane, measured on the l62 mesh): Ø6.16, y −17.77, z 7.33–14.8.
- **research/chair/chair_facts.json** (`holes_side.cross_channel`): Ø6.15, y −17.8, z 10.4 (axis height). It also says "unused in CAD".

Lead reading:
- The car-ready base fills the bore. The rail channel roof and the −8.4 lock pocket no longer have to clear it, so the two-bolt lock layout (−33.4 / −8.4 / −58.4 stations) stands as built in round 12/13.
- The one-bolt-per-side fallback (option c) stays documented only; it is not built (proofs13 `fallback_c`: 1.05–1.48× one-bolt bearing, below 2×).
- Rules out: re-routing the bore, lowering the rail, the one-bolt lock, a sub-4 mm skin over the bore.

Status: the fill is NOT modelled and NOT proved. The ligament, channel-roof and pocket checks against the filled base are pending the chair STLs (`stl_l62`, laptop-only).
- Update (2026-12-06, lane A fifth pass): the fill is now modelled and proved. In `d13.BORE_FILL = 'bands'` it is filled only inside the runner bands, x ±(41.5 ∓ 18); a band of ±16 left the stub 3.72 mm from the channel side, so it was widened to ±18. Results (proofs13_l `borefill`, repo chair STLs):
  - channel-roof skin to the bore level: 7.0 mm (was 0.95);
  - remaining bore to every lock feature: 5.68 mm;
  - control (no fill): 0.95 / 0.0. PASS.

## D-cm-055 (2026-12-06) Gate 5 verdict for car mount r1, round 13. **Update 8 Dec (D-cm-056): READY pending CAD conditions (a)–(c) on #26.** The owner accepted DEV-1/2/3/5 and the fit table as recommended; the three UNDETERMINED checks (a–c) are deferred to the CAD export. (Original 6 Dec text below: NOT READY, four deviations needed the owner.)
Source: carmount/r13-gate5-l (PR #23, issue #24), r1/round13/NOTE.md "Fifth pass" and "Sixth pass", proofs13_l.json (`p13`, `baseref`, `carsdiff`, `borefill`, `pinch_l` and the third/fourth-pass checks). Chair meshes: r1/meshes/stl_l62 (d560ed5); baseref PASS against measured.json. Every gate run used REQUIRE_CHAIR_STL=1. Three checks are UNDETERMINED: their control did not come back red, or they could not run (conditions a–c). Onshape calls: 0.

What PASSes:
- baseref; car shells;
- the bore fill (D-cm-054);
- layout and ligaments; stop gap at 0/+25; tilt code; ahead, clash and drop (re-run 8 Dec WITH the chair click bumps: drop and clash carry a bounded click allowance, see NOTE "Ninth pass");
- the rail wall at the lock stations (cap15 1.60); the spool socket; foot anti-spin and membrane;
- (8 Dec) the click, now modelled: chair bump on the tooth face, mesh 0.298 into the flank sliding / 0.0 seated (proofs13_l `click`, control red); the spool-key bumps (0.184 engagement);
- the tent wall: AT LIMIT 1.50, pre-existing;
- the stack and layer traps; the chair Ø13 and window traps; the −33.4 / −8.4 lock bores with the nuts in (−58.4 nut-in: condition a);
- tacks on every allowed car and tilt;
- print of the spool, keys, layers and foot.

Fit table (D-cm-053-pre rule, ESTIMATE shells): S [0°], M [0, 15, 30°], L [0°]. At S 15/30 and L 15/30 the chair enters the body shell.

Deviations proposed, each needing a yes (numbers in NOTE.md):
- **DEV-1 (owner): finger traps with the hardware out.**
  - The M6 stack-screw hole through layers 11/25/44, as deep as the layer is thick.
  - The empty runner lock bores at −33.4/−8.4: 15–18 mm with the chair off and no nut.
  - Both pass with the hardware in.
  - Recommendation: accept "hardware always in whenever the part is reachable" (captive bolts, nuts pressed in at assembly, stack screw in at install).
  - Alternative: sacrificial plugs.
- **DEV-2 (lead/owner): small car S0 chin root.**
  - 1.41× at position 0 and 0.67× at +25 on the conservative model; the pivot model gives 10.7× / 5.1×.
  - Recommendation: small car at position 0 only (a fit-table rule), and accept 1.41× on the conservative model.
- **DEV-3 (owner): pan over the runner nose at +25.**
  - Section unchanged; load case new.
  - pan() applies the hard-stop load at the front edge over the runner nose at +25. That is a load case the car mount introduces.
  - It reads the same on today's base only because the section there is unchanged. That does not show the strength existed before.
  - Numbers: 1.64× conservative / 12.4× pivot.
  - Owner decision.
- **DEV-4 (print):**
  - The car-ready base channel roof is a 24.8 mm bridge (limit 11). Recommendation: a bridge coupon; tree supports if it sags.
  - Runner overhang 118–471 mm²: the CAD-export path (#26).
  - Today's base already fails the 50 mm² overhang rule (187 mm²).

- **DEV-5 (pinch while mounting; pinch13 re-run 6 Dec, sixth pass in NOTE):**
  - Area closing to below 5 mm:
    - drop 0°: 3,805 mm² with the click bumps (8 Dec re-run; 3,834 before the bumps; round 12: 8,794);
    - drop 30°: UNDETERMINED, the host ran out of memory (to the CAD export, #26);
    - slide, chair moving: 521 at 0° and at 30° with the click bumps (8 Dec re-run; 516 before);
    - slide, key moving: 2,454 at 0°, 2,206 at 30°;
    - stack: 200.
  - All are designed landing/stop faces that the D-cm-053-pre rule counts.
  - The overtravel controls come back red, but they are weak: each is the designed value again (for example drop 0°: control 3,862 vs measured 3,805, 8 Dec re-run). They only show the instrument sees the same closing area.
  - Recommendation: a procedure deviation. The child is out, the adult holds the arm-rest "hold here" marks, and the layers are stacked before the chair goes on.
  - Alternative: an owner-approved skirt study in round 14.

Lead decisions (lead, 6 Dec, reversible):
- **DEV-4 ACCEPTED as written**:
  - the 25 × 60 channel-roof bridge coupon, added to cadprep/setup/OWNER_ACTIONS.md as C5;
  - tree supports as the fallback;
  - the runner overhang goes to the CAD export (#26).
- DEV-3: the lead's acceptance (15:16) is WITHDRAWN after the #23 review at 3d617e1 (not like-for-like: new load case). Now with the owner.

Going to the owner (Mikey), not decided here:
- DEV-1, which includes the M6 stack-hole question;
- DEV-2;
- DEV-3;
- DEV-5;
- the fit-table outcome: tilt only in the M car; S and L at 0° only.
No constants change for these.

READY conditions (each signed off on the CAD export #26, or still open):
- **(a)** the −58.4 lock bore with its nut in, at 0° and 15°: UNDETERMINED (the probe's slot control did not come back red). Kit-off it passes at 9.0.
- **(b)** the pinch drop at 30°: UNDETERMINED (out of memory on this host at n 40k / 20k and with decimated runners).
- **(c)** the borefill 0.97 rays: a coplanar seam at the channel-roof plane (hits 5.43 / 6.4 / 20, the same in every fill mode). Confirm on CAD.

**Gate 5 is READY when DEV-1/2/3/5 are decided by the owner and conditions (a)–(c) are signed off on the CAD export (#26).**

Constants: round8/HANDOFF/constants.json is written as a CANDIDATE FREEZE, with gate5 = NOT READY and freeze_blocked_by = DEV-1, DEV-2, DEV-3, DEV-5 and conditions (a)–(c). DEV-4 is lead-accepted. It includes the review carry-overs:
- BORE_CAP 3.85, BORE_CAP_Z −1.5, FLARE_CAP 6.6;
- the explicit foot membrane;
- the bore-fill bands ±18;
- the fit table.

If DEV-1/2/3/5 are accepted as written, no constant changes.
Status (6 Dec): DRAFT (builder@). Lead to confirm; owner for DEV-1/2/3/5; CAD (#26) for (a)–(c).
**Status (8 Dec): the owner decided DEV-1/2/3/5 and the fit table (D-cm-056). Gate 5 = READY pending CAD conditions (a)–(c) on #26.** constants.json is FROZEN: freeze_blocked_by = [], deferred_to_cad = (a), (b), (c).

## D-cm-056 (2026-12-08) Owner takes the recommended option on everything open for gate 5. Status: CONFIRMED, PENDING RE-CONFIRM (asked in the group 8 Dec, after the pictures).
Owner (Mikey, group, 7 Dec), quote: **"Go ahead with recommend"**. Relayed by lead@ 8 Dec.
Where each option came from: the lead's mail to Mikey of 6 Dec, one batch. DEV-1 = item 2, DEV-2 = item 4, DEV-5 = item 5, the fit table = item 6, DEV-3 = item 7, exactly: "A (recommended): accept on the pivot model (12.4×), plus a print + load check of the base edge in the coupon/load tests." Each "A" below is the option marked recommended in that mail.
Timing, as it happened:
- 6 Dec: the options mail (items 2, 4–7).
- Before the answer: homebase posted the DEV-1 picture in the group.
- 7 Dec: Mikey: "Go ahead with recommend".
- 8 Dec: the DEV-2, DEV-3, DEV-5 and fit-table pictures were posted (AFTER the answer). The lead asked Mikey in the group to re-confirm "recommend" now that he has seen them. Until he does, these items are confirmed on the text options only; his answer goes here.
The items:
- **DEV-1 A:** the hardware is always in whenever the part is reachable (the M6 stack screw, the lock bolts, the pocket nuts). The assembly sheet gets "store unused layers away from children" (r1/round13/ASSEMBLY.md, "Safety rules").
- **DEV-2 A:** the small car at position 0 only (1.41× conservative / 10.7× pivot). In the assembly sheet.
- **DEV-3 A:** accepted on the pivot model (12.4×; strict 1.64×). A print + load test of the base front edge is added to the coupons: C6 in cadprep/setup/OWNER_ACTIONS.md.
- **DEV-5 A:** a mounting procedure: the child out of the chair, hands on the "hold here" marks, the stack built first. In the assembly sheet.
- **Fit table A:** S [0°], M [0, 15, 30°], L [0°]. Tilt is a Jeep feature for now.
Lead decision (lead, 8 Dec, reversible): the **spool-key click bumps sit on the DRAFTED flank** (0.4 proud, as designed). kit8.pill_key seated them on the undrafted width (1.49 proud). Fixed in d13 (`spool_key13`, KEY_BUMPS 'drafted') and in the FS (lane B). proofs13_l `key_bumps`: proud 0.38, socket interference 0.07 mm³ PASS; control 'kit8' 1.46 / 6.7 mm³ FAIL (red). `spool_socket` re-run: PASS (control red).
Result: gate 5 READY pending CAD conditions (a)–(c) on #26; constants.json frozen (above).

## D-cm-057 (2026-12-10) DEV-6, small-car chin in the leg band: C, a soft sleeve over each runner front. Status: DECIDED (owner poll).
Owner (Mikey, group poll, 9/10 Dec), chosen option, quoted: **"C: soft sleeve over it (recommended)"**. Relayed by lead@ 10 Dec.
Picture first, this time: `pictures/s0_chin.png` (side + top view of the small-car runner front; each leg-reachable edge labelled CAD today / 3D model / best possible against the rule of 8; options A / B / C with one cost line each) was posted with the options before the vote.
What it was about: the owner rule asks R8–10 on edges a child's legs touch. On the small car (S0) the runner front (chin and nose) sits in the leg band ahead of the car seat edge. The CAD builds R4 on every outer edge there (one radius for the tangent loop; R6 / R5.5 failed in Onshape), with the side-view nose corner at R3.5, the 3D model reaches 5.7 / 6.0 / 6.4 (chin tip / chin front / nose), and the inner (print-bed) edge is a 1 mm chamfer in both. R8 would need a longer chin bottom (~17 mm), a deeper nose (~18 mm) and a new CAD construction, and would still leave the bed edge chamfered (lane B #27, `cadprep/fs/chin_round_probe.py`).
The options were: A accept as built; B reshape the chin; C cover it with a soft sleeve or pad (no CAD, one shopping item). C was recommended because it is the only option that covers every edge a leg can touch, including the bed edge.
Applied:
- ASSEMBLY.md safety rules: "small car: fit the soft sleeve over each runner front before the child sits".
- BOM.md: a soft sleeve / pad for the small-car runner front, 2 per car; proposed spec, marked "spec to confirm on the C7 coupon print". It covers the nose, chin front, chin bottom and sides back to y −62 only. The chin back face (3 mm from the seat edge) and the underside over the seat corner (2.5 mm chin relief) stay bare, so the sleeve can't lift the runner off its spools (review 10 Dec).
- OWNER_ACTIONS.md: coupon C7 (the sleeve on a printed S0 runner front).
- The CAD stays as built (R4); lane B fsequiv DEV-6 rows read "DEV-6 C (sleeve), D-cm-057".
