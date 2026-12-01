# Side pads r5c X: bill of materials (ACCEPTANCE F4)

**Source: lane 51, FeatureScript fs47i** (`models/seating/laterals/featurescript/gbg_sidepad_r5c.fs`, sha256 84fe00ce...a421061e370;
D-sp-021 / D-sp-022). Part names = the part numbers below. Checked against the lane 51 export `cad/stl_l51/` (millimetre request
from the SCRATCH Part Studio, see `cad/stl_l51/README.md`; Part Studio 1 / FS1 are still fs47h, and the HI carriers were not
exported: review_print_merge #1). Rewritten 2026-11-30 by the l51 docs lane (print_merge review #2 / #5 / #6).

Quantities per CARRIER, per SIDE as fitted (one carrier + one depth piece + one pad), and for the FULL KIT (both sides, all 4
carriers per side: S/L arm x LOW/HIGH, which the 6 heights need).

**Bought / stock flags.** BOUGHT = the owner adds it to the cart (we never order, and this lane did not read the cart: check it
for items already there before adding). STOCK = from the home stock (screws and nuts are never put on a shopping list).

## What changed in lane 47 / fs47i (D-sp-021 / D-sp-022)
- **Tell flag GBG-SP-TF-r5c: REMOVED** (FS `TF_ON = false`; no TF part in stl_l51). The orange tell strip in the button well is the only tell.
- **Springs: 3 per carrier** (1 bolt + 2 button, side by side), still ONE type (l62d: AliExpress 304SS 0.3 x OD5 x 45, sorted +-5 %; was Lee CI 012EG 13 M). Kit 24.
- **Button GBG-SP-BT-r5c:** one ~15 x 32 oval flush in the collar skin (no pod, rim, pocket or 37 deg facet), a 1.2 mm dish,
  2 spring lugs under the collar skin, a fin that bears on a fixed rib. **Printed in a contrasting PETG, default charcoal**
  (orange is reserved for the tell; the owner may pick another colour). It is no longer the chair colour.
- **Carrier GBG-SP-AR-*:** the collar runs flush to the wing (seam 0.40, both edges R1.5); no pod, no facet.
- **Wing GBG-SP-WG-*:** mouth lip one constant R1.5; pin spot-face rings concentric as seen from the parent side.
- **Coupon spring fixture:** stop sleeves L 16.2 (bolt) and L 14.3 (button) (FS `SPR_STOPS`, l62d), was 16.5 / 14.3.

## Printed parts (PETG, Bambu P1S; orientations: PRINT_GUIDE.md)

| Part no. | Part | Material / colour | Per carrier | Per side fitted | Full kit |
|---|---|---|---|---|---|
| GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c | Carrier (plug + collar + arm + tenon; button well with the fixed rib, 2 button-spring seats with guide pins, bolt channel, 2 M3 nut pockets with crush ribs) | PETG, chair colour | 1 | 1 | 8 (4 per side) |
| GBG-SP-BT-r5c | Button (~15 x 32 oval cap with a 1.2 dish, skirt, 2 webs, tip block that captures the bolt's foot, 2 snap arms, 2 spring lugs with an end-coil grip, a fin on the fixed rib) | **PETG, contrasting colour, default charcoal** | 1 | 1 | 8 + 2 coupon (dry + PTFE) |
| GBG-SP-BL-r5c | Bolt (8 x 27, 30 deg lead-in, foot; its top is the latched up-stop on the wing's pocket floor; spring bore with an end-coil grip) | PETG, chair colour | 1 | 1 | 8 + 2 coupon (dry + PTFE) |
| GBG-SP-TS-r5c | Tell strip (in the well's lower wall, snaps in with a bump on each end; shows when the button / bolt is not home) | **PETG, orange** (about 1 g per strip) | 1 | 1 | 8 + 1 coupon |
| GBG-SP-PC-r5c | Pin cap (flush cap for a static-pin hole, fitted when the pin is not used) | PETG, chair colour | 0 or 2 | 0 or 2 | 0-16 |
| GBG-SP-DP-Dn-Tm-r5c | Depth piece D0-D3, tilt T0 / 8 / 15 (A/B); 2 dovetail grooves, an M5 nut pocket (crush ribs) under each | PETG | - | 1 | 2 per depth and tilt used |
| GBG-SP-PD-r5c | Pad shell | PETG | - | 1 | 2 |
| GBG-SP-RG-r5c | Clip ring (barb snap) | PETG | - | 1 | 2 |
| GBG-SP-WG-{L,R}-r5c | Wing reprint with the X socket (the chair's wing) | PETG, chair colour | - | 1 | 2 |
| GBG-SP-CPN-r5c (tool) | Test coupon: socket slice + plug end with button / bolt / tell / 3 springs; clearance ladders P / B + latch ladders C (bolt channel 0.10 / 0.15 / 0.20), K (bolt pocket front 0.15 / 0.20 / 0.30), W (web slot 0.2 / 0.3 / 0.4), all engraved; a second button + bolt engraved PTFE; spring-rate fixture (base + post, cap, **stop sleeves L 16.5 / L 14.3**). Its button, bolt and tell are counted in their own rows. Not exported from fs47i yet | PETG (chair colour; button charcoal; tell orange) | - | - | 1 set |
| GBG-SP-GA-r5 (tool) | Rod cutting gauge v2 (Ø2 lane SP-2 22) | PETG | - | - | 1 (shared with the headrest / pommel) |

## Bought and stock items

| Part no. | Item | Per carrier | Per side fitted | Full kit | Source |
|---|---|---|---|---|---|
| GBG-SP-SP-r5c | **Spring, 304 stainless 0.30 x OD 5.0 x L0 45, closed ends; AliExpress 1005009278595597, variant "45mm / 0.3mm-10Pcs / 5.0mm"** (lead decision 2026-12-01, l62d; replaces Lee CI 012EG 13 M). Rate NOT published: design k 0.0561 N/mm (n 12 active ESTIMATE, G 69 GPa), solid <= 4.4. **Buy 100 (10 packs) and SORT to +-5 %:** keep only k 0.0533-0.0589 N/mm = **1.64-1.81 N (167-184 g) at L 14.3** in the printed rate tester (weigh step, PRINT_GUIDE). The ONE spring type: **1 bolt (installed 16.2) + 2 button (installed 14.3)** per carrier. Forces with the sorted band (l62d/proofs/forces_ali_*): press mu .2 11.76 / 12.38 / 13.00 N, return 3.45-3.81, re-latch 1.50-1.67 (-5 / 0 / +5 %) | **3** | 3 | **24** + 10 coupon, from 100 bought | TO BUY |
| GBG-SP-CF2-r5c | Carbon rod Ø2, cut to 22 (13 in the tenon, 9 in the arm), cut in the gauge's Ø2 lane | 4 | 4 | 32 + 8 spare (about 1 m of Ø2 rod) | BOUGHT |
| GBG-SP-HW-M3x20K | **Static pin M3 x 20 DIN 7991** countersunk (optional; else the flush caps) | 2 | 2 | 16 | STOCK (chair size) |
| GBG-SP-HW-M3N | **M3 nut** for the static pins, pressed into the plug's pockets (2 crush ribs each) | 2 | 2 | 16 | STOCK (chair size) |
| GBG-SP-HW-M5x12C | Tenon screw M5 x 12 DIN 7991 countersunk + M5 nut (joint lock; nut in the tenon's side slot) | - | 1 + 1 | 2 + 2 | STOCK |
| GBG-SP-HW-M5x12C | Pad screw M5 x 12 DIN 7991 countersunk (the same screw as the tenon screw) + **1 M5 nut** in the depth piece's pocket under the groove the pad rail uses | - | 1 + 1 | 2 + 2 | STOCK |
| GBG-SP-EP-r5c | RT-cure structural epoxy with Tg >= 70 C for the Ø2 pins: **Loctite EA 9394 AERO** (cure 5 days at 25 C, no oven: PETG; Tg dry 78 C; 20.7 MPa lap shear at 82 C after the RT cure). The pins carry the tenon root through the bond (REVIEW.md: root "pins bond-limited"), so the bond must hold at 60 C | as needed | - | 1 pack | BOUGHT (unless one is in stock) |
| GBG-SP-PT-r5c | Dry PTFE spray: OPTIONAL, only if the coupon's dry press is > 12 N | a light coat | - | 1 can | BOUGHT only if needed |
| GBG-SP-FM-r5c | Foam 20 mm = 10 mm firm EVA ~Shore A 50 (shell side) + 10 mm soft EVA Shore A 25-35, formamide-free EN71 (child side, 45 deg 5 mm bevel), stacked, NOT glued; cut on `padding/` templates (PRINT_GUIDE, Padding) | - | 1 + 1 | 2 + 2 | EVA in the cart; soft foam BOUGHT (or a home play mat) |
| GBG-SP-CV-r5c | Neoprene 3 mm cover, grey (fabric side out), 8 butt darts glued with wetsuit cement (ends open in the groove), edge locked in the groove by the ring (no sew); edge glued to the clip ring with neoprene contact cement (one washable ring + cover unit, hand wash 30 °C) | - | 1 | 2 (+2 spare) | BOUGHT (30 x 45 cm sheet = 4 covers) |
| GBG-SP-CC-r5c | Wetsuit cement, polychloroprene (Aquaseal NEO or similar), cover darts only | - | ~2 ml | ~5 ml | BUY locally (unless in stock) |

Screw and nut totals for the fitted kit: M3 x 20 DIN 7991 x 16 (optional), M3 nut x 16, M5 x 12 DIN 7991 x 4, M5 nut x 4.

Notes
- **Spring count, source:** the FS builds 3 springs per carrier (`nameSprings`: bolt, button 1, button 2; `BSP_Z` = two button
  springs) and stl_l51 holds 3 per side; 8 carriers x 3 = 24 (the lane 47 BOM header said "Full kit 24 + coupon"). Coupon: 3 in
  the coupon plug end + 3 for the PTFE run + 2 for the rate test + 2 for the 1000-press set test (which wrecks its sample) = 10
  (derived from the lane 32 coupon list with the third spring added; the PTFE run can reuse the dry set if the springs are not
  damaged). Total to buy: 34, plus extra to sort by weight (below): how many extra is the owner's call.
- **Sort the springs before assembly (l62d):** squeezed to 14.3 mm each must read **167-184 g (1.64-1.81 N)** on a kitchen scale in
  the printed rate tester (k 0.0533-0.0589 N/mm = 0.0561 +-5 %, F = k (45.0 - 14.3)). Reject the rest. The press / re-latch window is
  mechanism-limited to about +-5 % (l62s README), so unsorted springs are NOT usable. Take the 3 springs of one carrier from one 5 g bag.
- **Forces of the lane 47 build** (`cad/l47/forces/built_TH0.log`): press 8.7 N at the oval centre, 11.3 N worst at mu 0.2,
  14.6 N worst at mu 0.3; return 3.97, re-latch 1.68, insertion 4.4 N (all PASS).
- Per carrier the parts are captive: the bolt's foot slides into the button's pocket along z, the pair drops in and the button's
  2 snap arms click under their ledges (PRINT_GUIDE assembly order).
- The springs are the same type everywhere (owner rule); no second spring size in the kit.
- Screws and nuts are M5 (tenon, pad) and M3 (static pins) from stock, both chair sizes; the screw tips end inside the nuts (C4).
- **Spare fuse pins:** the carbon tenon pins are the designed weak point (they shear first in a hard side load). Keep 8 spare pins
  cut to 22 with the kit; a broken set is replaced by pushing the stubs out and bonding new pins.
- **Static pins + button:** with the two M3 static pins fitted, pressing the button still sinks it and shows orange, but the kit
  does NOT release (the pins hold the plug). Take the pins out first. This is on the label and in PRINT_GUIDE (release).
- **Pins and caps when not used** are small loose parts: spare caps park in the depth piece's sleeve-floor pockets; spare M3 pins +
  nuts have no pocket yet (OPEN, ACCEPTANCE lane 33): keep them in a closed bag away from the child.
- **Materials:** PETG in the chair colour (all printed parts except the button and the tell), **PETG charcoal** (or another
  contrasting colour: the 8 buttons + 2 coupon buttons) and **PETG orange** (the 8 tell strips + the coupon's).
- Carriers and depth pieces carry no engraved part number (lane 36): the number is in the STL file name; mark it after printing.
