# r8 mech: overhang + back bridge (D-cm-031). Paper ESTIMATES

Numbers come from `work/hand.py` → `hand.log` / `hand.json`. They use the round-4/4b/5/5c/back conventions: margin ≥ 2 judged hot, PETG bending 13.33 MPa hot, PP skin punching 5 MPa, self-tapper 88 N pull. The governing case is the hard stop: 1.4 kN, 307 N·m at o = 0. `sketch_A.png` is a SCHEMATIC, not traced from CAD.
**o** = how far the chair's front edge (y −90) sits past the seat's support edge.

## Ruled out first
- **Today's bolting, chair straight onto the 4 spools.** The tipping pivot moves back to the seat edge, so the rear-bolt uplift grows as 1/(144.5 − o). The chair's own rear counterbore reaches 2.0× at **o = 13 mm**. At **o ≈ 17 mm** the front M6 lose their seat skin (a spool plate needs ≥ 40 mm inside the edge). So this works up to o ≈ 10 mm only.
- **Nose pad bearing on the OUTER skirt face.** It does take the tipping as a couple, but the same force comes back as a forward push on the spool bosses: **0.60× / 0.81×** (pad 60 / 90 mm below the edge, o = 50). Killed. The round-3 17× skirt bearing was for the forward load from the INSIDE. It stays valid for that, but it can't hold an overhang.
- **Longer under-plates.** They sit inside the seat shell, so they can't reach past the edge. They only help punching. Keep them as the fallback for short seats.
- **A flat strip (30×14) as a spine.** o ≤ 5 mm.
- **An aluminium 20×20×2 spine.** o ≤ 69 mm, but it means metal cutting plus an extra part (D-cm-025). Not needed.
- **2 rails in the chair (2 slotted wedges).** The chair's rod channels at x ±59.3 push the rails in to x ±30. That gives only a 60 mm roll lever, takes a second base cut (base section −13 % per rail; round 5 was 2.40× with one), and over-constrains the fit: 2 keys tape-tacked separately must stay parallel within the slot play.

## A (recommended): keyed sled with a chin + one rail, wide-foot back stack
**Bottom.** One sled strip per side at x ±45. It is the 0° member of the tilt-strip family (D-cm-012). The tilt strips already are sleds.
- **Chair to sled.**
  - The chair's 4 M6 go into the sled at a **22 mm index** (87.9 / 4, so both rows land at every step).
  - Double-ended keys (26×10, 3.5 into the chair's existing sockets and 3.5 into the sled) set the position.
  - Each M6 nut + Ø20 washer sits in a side-loaded slot with ≥ 6 mm PETG over it: shear-out 2.13×.
  - The sled supports the chair right to y −90, so this joint is **identical to round 4**: counterbore 2.2×, sockets 2.01×, 3.80× with the shanks. It does not depend on o.
- **Sled to seat.**
  - The sled has its own 4 spools at fixed seat positions: front at edge + 40, rear at **L ≥ 130** behind the edge.
  - Uplift is **1,315 N per anchor**: punching **2.28×**, plate **2.65×**. Bosses forward **2.86×**.
  - It does not depend on o: the chair slides along the sled, and the sled never moves.
  - One hole set per car, for every chair position (and the D-cm-005 positioning becomes easier).
- **Chin.** Over air, the moment on each strip is **1.19 kN × o**. It is zero at the chair front and largest at the seat edge, so the strip gets a triangular chin that hangs below the seat-top line, in front of the skirt. It stays out of the legs' zone, which is forward of y −90. The chair height does not change.

| strip section at the seat edge (b × total depth) | 30×34 | **30×44** | 30×54 | 40×54 |
|---|---|---|---|---|
| o max at 2.0× (10 mm already taken off for the nose radius) | 22 | **44** | 72 | 99 |

- The sled must be ≤ 250 mm long (bed 256), so **o ≤ 95** at L 130.
- The tip deflection under the hard stop is 0.16 mm.
- The tilted strips are deeper at the front, so 0° governs. **Pick: chin 30×54 → o ≤ 66 (three 22 mm steps) at ≥ 2.2×.**

**Back.**
- Keep the **5c central key** in the one rail. No new chair cut.
- The width goes at the car end instead: a **wide foot** 90 tall, with pads at x ±60 and **4 self-tappers**.
- Between the key and the foot sits a stack of "lego" layers, **11 / 22 / 44 mm**. These match the 22 mm sled index: each step forward adds one 22.
- Every layer has the rail's T-profile: a vertical T-tongue on the front and a T-slot on the back, with no 90° edges (45° dovetail).
- One **M5 + captive nut** per joint ties the layers. Install with the chair off, from the front, through Ø10 access holes in the layers.

| back item | 1 key | 2 rails (x ±30) | **key + wide foot** |
|---|---|---|---|
| roll lever / stiffness | 25 mm / ×1 | 60 / ×5.8 | **120 / ×23** |
| uneven seat back | foam only | 2 keys must align | 2 pads + foam |
| car screws / chair cuts | 3 / 1 | 6 / 2 | **4 / 1** |

- **Back load.** The worst share is **85 N** (back/loads.json). Because the chair pitches about its front edge, the key mostly LIFTS: 76 N vertical, 38 N pull. The lateral load is 70 N.
- **The stack depth D turns that lift into screw pull-out**, so the depth cap comes from the car screws, not from the layers:
  - with the 90 mm foot, D ≤ **74** mm. On the conservative reading (the full 85 N up AND out at once), D ≤ 44;
  - a 120 mm, 6-screw foot raises that to 118+.
- **Per layer.** The M5 tie holds **56 N·m**, 13× at D 50. The T-lips alone give 1.1×, so the lips locate and the M5 carries the load.
- **Lateral.** 70 N comes to ≥ 4.3× at D 70.
- **Hard stop.** The back stays a fuse: the 4 car screws (352 N) give before the stack tie (1,885 N). The bottom alone carries ≥ 2.28×.
- **Gap coverage.**
  - The 5c per-angle wedges cover the tilt taper.
  - The layers cover o + the cut-back gap: 0 / 11 / 22 / 33 / 44 / 55 / 66 with ≤ 2 layers.
  - **Max 66** with the 90 foot.
  - The car data gives no measurement of the cut-back gap. The 11 mm layer is my guess for it (0–15 mm ESTIMATE), to confirm from the owner's photos.

**Fasteners (D-cm-014).**
- **M6:** chair ↔ sled ↔ spools, 8 bolts with nuts.
- **M5:** the front lock and the layer ties. Use 2 lengths only: M5×20 for the lock, M5×16 + nut for the ties.
- **One 4.5 mm self-tapper / wood screw** for the foot into the seat back. Add 2 optional Ø5 ears per sled end for extra screws or zip ties, not counted in the margins.

**Padding layer (owner add-on, optional).** **Pick: 3 mm SBR/EPDM sheet, ~60 Shore A (E ≈ 4 MPa, ESTIMATE).** It goes under the sled strips (A) or under the printed corner pads (B). It adds to the printed pads and does not replace them: the pads/strips stay the stiff, keyed load path, and the rubber only bridges the curves.
- **Hard stop.** Each spool boss passes through a hole in the sheet. Its shoulder is 2.5 mm proud, so the bolt clamps PETG on PETG, and the rubber is squeezed a fixed ~0.5 mm (15–20 %).
  - The preload therefore never rides on the rubber, so creep can't loosen the M6.
  - Without the stop, 3 mm rubber relaxes about 10–20 % in the first weeks (ESTIMATE). Then the bolts need re-torquing.
- **Rocking.** Service 850 N over two 30×220 strips is 0.06 MPa, which compresses the rubber ~0.05 mm. The hard stop's front-edge 2,379 N on ~3,600 mm² is 0.66 MPa: ~0.5 mm, and it then bottoms on the bosses. So the wobble stays well under the round-4 3 mm.
- **Soft 10 mm EVA (E ≈ 0.5–1 MPa): rejected.** At the hard stop the strain is above 65 %, so it compresses ~5–7 mm and the chair rocks visibly. The boss shoulder would have to be 9 mm proud, which leaves only ~6 mm of boss in the seat hole.
- 3 mm neoprene or high-density EVA is an acceptable substitute only at ≥ 50 Shore A.
- The rubber's friction (μ ~0.6) is a bonus. It is not counted in any margin.

## B (runner-up): direct spools + a stack, no sled
For o ≤ 10 mm only: 2.05× counterbore. It is fewer parts for the common "at the seat back" case. Once the owner wants o > 10, it is A.

## What the proof must show (each with a red control)
1. **Strength: sled.** For o 0/22/44/66 at 0°, 10° and 30°, chin section ≥ 2× (control: the flat strip at o 44 goes red). Rear anchor punching ≥ 2× at L 130, in the shortest seat (190 mm). The chair-sled nut shear-out ≥ 2×.
2. **Fit.**
   - The chin clears the skirt, the seat nose curl (it "curves up"), the child's legs (y < −90) and the pommel (x ±40).
   - The sled is ≤ 250 long.
   - The spool plates stay ≥ 40 from the edge and clear the seat-back junction.
3. **Back.** Screw pull with the vertical-lift load direction up to D 66 with the 90 foot (control: a 60 tall foot at D 66 goes red). The layer T + M5 tie ≥ 2× fuse.
4. **Assembly / access.** The layer M5 ties and the foot screws can be reached from the front, through the access holes, with the chair off. The 22 mm keys index without forcing.
5. **Coupon (UNDETERMINED until tested).**
   - Self-tapper pull-out in the real seat-back PP. The 88 N it all rests on is an ESTIMATE.
   - Spool punching on the real seat skin.

## Risks
- Every car value is an ESTIMATE, and the seat nose radius is a guess.
- The back loads come from a stiffness split; the vertical-lift reading is new and needs the proof.
- The chin adds about 40–60 g a side (ESTIMATE).
