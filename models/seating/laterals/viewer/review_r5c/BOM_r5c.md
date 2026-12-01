# Side pads r5c X: bill of materials (ACCEPTANCE F4)

**Source: lane 61, FeatureScript at git 0a7d62e** (`models/seating/laterals/featurescript/gbg_sidepad_r5c.fs`, sha256 25284a51...;
D-sp-021 / D-sp-022 / D-sp-023 C2 button). Part names = the part numbers below. Checked against the lane 61 export `cad/stl_l61/`
(Onshape branch `sidepads-r5c-main`: Kit PS "Side pads – Kit r5c" f02d3ff7, 49 parts = 47 + 2 trim rings; Carriers PS
"Side pads – Carriers r5c" 1521b1bc, all 8 carriers). Rewritten 2026-11-30 by the l51 docs lane; C2 rows (trim ring, button,
tell, springs) updated 2026-12-01 by the merge-prep lane from ACCEPTANCE lane 61 and the l55d / l59b handoffs.

Quantities per CARRIER, per SIDE as fitted (one carrier + one depth piece + one pad), and for the FULL KIT (both sides, all 4
carriers per side: S/L arm x LOW/HIGH, which the 6 heights need).

**Bought / stock flags.** BOUGHT = the owner adds it to the cart (we never order, and this lane did not read the cart: check it
for items already there before adding). STOCK = from the home stock (screws and nuts are never put on a shopping list).

## What changed in C2 (lanes 55d-61, D-sp-023: trim ring + domed cap)
- **Trim ring GBG-SP-TR-r5c: NEW printed part**, 1 per carrier (the Kit PS builds 1 per side: 2). A flush ring, 1.8 thick, outer
  offset 9.5 around the button opening, printed in the collar colour. It snaps onto the carrier with 2 snap legs (one at each cap
  end; hook strain ESTIMATE 1.07 %) and **retains the button**: the button's plate and lugs are wider than the opening.
- **Button GBG-SP-BT-r5c:** a centred 11 x 27 stadium cap, tilted 5 deg along the wing edge, with a smooth **domed pillow top**
  (crown +1.3 above the ring, rim R1.5 roll-off; no dish, no inner oval), 0.5 gap to the ring. **The 2 snap arms are gone** (the
  ring holds the pair in when the kit is off).
- **Tell:** the orange strip now sits on the **lower (z-low) wall of the button opening**, under the cap: hidden when latched
  (0 rays), seen when pressed (lane 61: 20 rays).
- **Springs:** the 2 button springs moved forward under the ring to **t' -28.2** (lane 53: -24.3); their lug pockets rise as
  chimneys to the ring's underside. Same stock type, same 3 per carrier. Press about **13.2 N** worst at mu 0.2 (l59b).

## What changed in lane 47 / fs47i (D-sp-021 / D-sp-022)
- **Tell flag GBG-SP-TF-r5c: REMOVED** (FS `TF_ON = false`; no TF part in stl_l51). The orange tell strip in the button well is the only tell.
- **Springs: 3 per carrier** (1 bolt + 2 button, side by side), still ONE type (Lee CI 012EG 13 M). Kit 24.
- **Button GBG-SP-BT-r5c:** one ~15 x 32 oval flush in the collar skin (no pod, rim, pocket or 37 deg facet), a 1.2 mm dish,
  2 spring lugs under the collar skin, a fin that bears on a fixed rib. **Printed in a contrasting PETG, default charcoal**
  (orange is reserved for the tell; the owner may pick another colour). It is no longer the chair colour.
- **Carrier GBG-SP-AR-*:** the collar runs flush to the wing (seam 0.40, both edges R1.5); no pod, no facet.
- **Wing GBG-SP-WG-*:** mouth lip one constant R1.5; pin spot-face rings concentric as seen from the parent side.
- **Coupon spring fixture:** stop sleeves L 16.5 (bolt) and L 14.3 (button) (FS `SPR_STOPS`), was 19.4 / 14.5.

## Printed parts (PETG, Bambu P1S; orientations: PRINT_GUIDE.md)

| Part no. | Part | Material / colour | Per carrier | Per side fitted | Full kit |
|---|---|---|---|---|---|
| GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c | Carrier (plug + collar + arm + tenon; button well with the fixed rib, 2 button-spring seats with guide pins, bolt channel, 2 M3 nut pockets with crush ribs) | PETG, chair colour | 1 | 1 | 8 (4 per side) |
| GBG-SP-BT-r5c | Button (C2: 11 x 27 stadium cap with a domed pillow top, a plate wider than the opening, skirt, 2 webs, tip block that captures the bolt's foot, 2 spring lugs with an end-coil grip, a fin on the fixed rib; no snap arms, no dish) | **PETG, contrasting colour, default charcoal** | 1 | 1 | 8 + 2 coupon (dry + PTFE) |
| GBG-SP-TR-r5c | Trim ring (C2: flush ring around the button opening, 1.8 thick, outer offset 9.5; 2 snap legs into the carrier; retains the button and is its kit-off stop) | PETG, chair colour (the collar's) | 1 | 1 | 8 + 1 coupon |
| GBG-SP-BL-r5c | Bolt (8 x 27, 30 deg lead-in, foot; its top is the latched up-stop on the wing's pocket floor; spring bore with an end-coil grip) | PETG, chair colour | 1 | 1 | 8 + 2 coupon (dry + PTFE) |
| GBG-SP-TS-r5c | Tell strip (C2: bent to the lower end of the button opening, in a pocket in its lower wall, snaps in with a bump on each end; shows when the button / bolt is not home) | **PETG, orange** (about 1 g per strip) | 1 | 1 | 8 + 1 coupon |
| GBG-SP-PC-r5c | Pin cap (flush cap for a static-pin hole, fitted when the pin is not used) | PETG, chair colour | 0 or 2 | 0 or 2 | 0-16 |
| GBG-SP-DP-Dn-Tm-r5c | Depth piece D0-D3, tilt T0 / 8 / 15 (A/B); 2 dovetail grooves, an M5 nut pocket (crush ribs) under each | PETG | - | 1 | 2 per depth and tilt used |
| GBG-SP-PD-r5c | Pad shell | PETG | - | 1 | 2 |
| GBG-SP-RG-r5c | Clip ring (barb snap) | PETG | - | 1 | 2 |
| GBG-SP-WG-{L,R}-r5c | Wing reprint with the X socket (the chair's wing) | PETG, chair colour | - | 1 | 2 |
| GBG-SP-CPN-r5c (tool) | Test coupon: socket slice + plug end with button / bolt / tell / trim ring / 3 springs; clearance ladders P / B + latch ladders C (bolt channel 0.10 / 0.15 / 0.20), K (bolt pocket front 0.15 / 0.20 / 0.30), W (web slot 0.2 / 0.3 / 0.4), all engraved; a second button + bolt engraved PTFE; spring-rate fixture (base + post, cap, **stop sleeves L 16.5 / L 14.3**). Its button, bolt, tell and trim ring are counted in their own rows. Not exported from the Kit PS yet | PETG (chair colour; button charcoal; tell orange) | - | - | 1 set |
| GBG-SP-GA-r5 (tool) | Rod cutting gauge v2 (Ø2 lane SP-2 22) | PETG | - | - | 1 (shared with the headrest / pommel) |

## Bought and stock items

| Part no. | Item | Per carrier | Per side fitted | Full kit | Source |
|---|---|---|---|---|---|
| GBG-SP-SP-r5c | **Spring, Lee Spring CI 012EG 13 M** (https://www.leespring.com/product/compression-spring-ci012eg13m-music-wire): music wire 0.30, OD 5.54, ID 4.93, free length 44.45, rate 0.061 N/mm (Lee +-10 %), solid 4.01, ends closed (squared), not ground. The ONE spring type: **1 bolt (installed 16.5) + 2 button (installed 14.3, at t' -28.2 under the trim ring)** per carrier | **3** | 3 | **24** + 10 coupon (see notes) | BOUGHT |
| GBG-SP-CF2-r5c | Carbon rod Ø2, cut to 22 (13 in the tenon, 9 in the arm), cut in the gauge's Ø2 lane | 4 | 4 | 32 + 8 spare (about 1 m of Ø2 rod) | BOUGHT |
| GBG-SP-HW-M3x20K | **Static pin M3 x 20 DIN 7991** countersunk (optional; else the flush caps) | 2 | 2 | 16 | STOCK (chair size) |
| GBG-SP-HW-M3N | **M3 nut** for the static pins, pressed into the plug's pockets (2 crush ribs each) | 2 | 2 | 16 | STOCK (chair size) |
| GBG-SP-HW-M5x12C | Tenon screw M5 x 12 DIN 7991 countersunk + M5 nut (joint lock; nut in the tenon's side slot) | - | 1 + 1 | 2 + 2 | STOCK |
| GBG-SP-HW-M5x12C | Pad screw M5 x 12 DIN 7991 countersunk (the same screw as the tenon screw) + **1 M5 nut** in the depth piece's pocket under the groove the pad rail uses | - | 1 + 1 | 2 + 2 | STOCK |
| GBG-SP-EP-r5c | High-Tg epoxy (Tg > 80 C) for the Ø2 pins | as needed | - | 1 pack | BOUGHT (unless one is in stock) |
| GBG-SP-PT-r5c | Dry PTFE spray: OPTIONAL, only if the coupon's dry press is > 12 N | a light coat | - | 1 can | BOUGHT only if needed |
| GBG-SP-FM-r5c | Foam (reference cushion) 20 mm standard (5 / 10 / 30 options) | - | 1 | 2 | BOUGHT (owner substitutes from stock if they have it) |
| GBG-SP-CV-r5c | Neoprene 3 mm cover (no sew) | - | 1 | 2 | BOUGHT (owner substitutes from stock if they have it) |

Screw and nut totals for the fitted kit: M3 x 20 DIN 7991 x 16 (optional), M3 nut x 16, M5 x 12 DIN 7991 x 4, M5 nut x 4.

Notes
- **Spring count, source:** the FS builds 3 springs per carrier (`nameSprings`: bolt, button 1, button 2; `BSP_Z` = two button
  springs) and stl_l51 holds 3 per side; 8 carriers x 3 = 24 (the lane 47 BOM header said "Full kit 24 + coupon"). Coupon: 3 in
  the coupon plug end + 3 for the PTFE run + 2 for the rate test + 2 for the 1000-press set test (which wrecks its sample) = 10
  (derived from the lane 32 coupon list with the third spring added; the PTFE run can reuse the dry set if the springs are not
  damaged). Total to buy: 34, plus extra to sort by weight (below): how many extra is the owner's call.
- **Weigh the button springs before assembly:** squeezed to 14.3 mm each should read **1.84 N (188 g)** on a kitchen scale
  (0.061 x (44.45 - 14.3) = 1.839 N; Lee +-10 % = 1.66..2.02 N). The button force window is marginal (S2: it passes only within
  -1.5 / +2 % of the catalogue rate): use the 2 closest to nominal for each button. The bolt spring at 16.5 reads 1.70 N (174 g).
- **Forces of the lane 47 build** (`cad/l47/forces/built_TH0.log`): press 8.7 N at the oval centre, 11.3 N worst at mu 0.2,
  14.6 N worst at mu 0.3; return 3.97, re-latch 1.68, insertion 4.4 N (all PASS). **Lane 53** moved the 2 button springs 4 mm
  rearward (t' -24.3) so the button drops in: press about 13.2 N worst at mu 0.2 (interpolated; owner-accepted band 12.3-13.3 N).
  **C2 (l59b, as built):** springs at t' -28.2 under the trim ring, press **13.20 N** worst at mu 0.2 axial (paper model, ESTIMATE;
  inside the accepted band), return >= 4.07 N, re-latch 1.68 N.
- Per carrier the parts are captive: the bolt's foot slides into the button's pocket along z, the pair drops in, and the trim ring
  presses on over the cap until its 2 snap legs click: the ring holds the button in (C2: no snap arms; PRINT_GUIDE assembly order).
- The springs are the same type everywhere (owner rule); no second spring size in the kit.
- Screws and nuts are M5 (tenon, pad) and M3 (static pins) from stock, both chair sizes; the screw tips end inside the nuts (C4).
- **Spare fuse pins:** the carbon tenon pins are the designed weak point (they shear first in a hard side load). Keep 8 spare pins
  cut to 22 with the kit; a broken set is replaced by pushing the stubs out and bonding new pins.
- **Static pins + button:** with the two M3 static pins fitted, pressing the button still sinks it and shows orange, but the kit
  does NOT release (the pins hold the plug). Take the pins out first. This is on the label and in PRINT_GUIDE (release).
- **Pins and caps when not used** are small loose parts: spare caps park in the depth piece's sleeve-floor pockets; spare M3 pins +
  nuts have no pocket yet (OPEN, ACCEPTANCE lane 33): keep them in a closed bag away from the child.
- **Materials:** PETG in the chair colour (all printed parts except the button and the tell; the trim ring too), **PETG charcoal** (or another
  contrasting colour: the 8 buttons + 2 coupon buttons) and **PETG orange** (the 8 tell strips + the coupon's).
- Carriers and depth pieces carry no engraved part number (lane 36): the number is in the STL file name; mark it after printing.
