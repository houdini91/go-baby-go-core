# Side pads r5c X: bill of materials (ACCEPTANCE F4)

Source: Part Studio 1 (branch sidepads-r5c-x, mv 75521f19e72d9b44f80b79d5, lane 28: Concept A straight push; the turn mechanism's release shaft / arm / rear key plug / catch / 3 springs are gone) part names = the part numbers below; the 8 carriers

**Lane 47 status (2026-11-28, D-sp-021 / D-sp-022, fs47):** part-list changes:
- **Tell flag GBG-SP-TF-r5c: REMOVED** (#6 / #21). The orange tell strip in the button well is the only tell.
- **Springs: 3 per carrier** (was 2): 1 bolt + **2 button springs** side by side (S2: the same Lee CI 012EG 13 M, still ONE type). Button springs installed at **14.3** (lead decision), bolt spring at **16.5** (was 19.4). Full kit 24 + coupon.
- **Button GBG-SP-BT-r5c:** one 15 x 32 oval flush in the parent skin (no pod, no rim, no pocket), a 1.2 mm centred dish, 2 spring lugs under the collar skin, a fin that bears on a fixed rib. **Print colour: a contrasting PETG, default charcoal (orange is reserved for the tell; owner may pick another)** (#14). It is no longer the chair colour.
- **Carrier GBG-SP-AR-*:** the collar now runs flush to the wing (seam 0.40), its child half carries the wing outline forward to t' -33 (S3); no pod / facet.
- **Wing GBG-SP-WG-*:** mouth lip one constant R1.5; pin spot-face rings centred as seen from the parent side (bigger outer ring, see ACCEPTANCE lane 47).
- **Weigh the springs before assembly:** 2 stock springs squeezed to 14.3 mm should each read **1.84 N (188 g)** on a kitchen scale (0.061 N/mm x (44.45 - 14.3) = 1.839 N nominal; Lee +-10 % = 1.66..2.02 N). The button force window is marginal (S2: passes only within -1.5 / +2 % of the catalogue rate): pick the 2 closest to nominal.

**Lane 32 status (2026-11-26):** the spring is now a STOCK part (Lee CI 012EG 13 M); static pins moved to t' +5 (plug strength); the bolt's top is the up-stop; the cap plate is gone; tell strip snaps in; coupon / spring counts updated. Part list otherwise unchanged.

**Lane 30 status (2026-11-25):** no part-list change. Part Studio 1 mv 3dc8959bbd673230b5a2eb37 (FS1 mv e400c59ceabb771eb81f6801);
all 8 carriers build again (lane 29 lost the two L-HI carriers); the coupon (28 parts, row GBG-SP-CPN below) is built and exported.

from the carrier-set build (lane 13). Quantities per CARRIER, per SIDE as fitted (one carrier + one depth piece + one pad),
and for the FULL KIT (both sides, all 4 carriers per side: S/L arm x LOW/HIGH, which the 6 heights need).

**Bought / stock flags.** BOUGHT = the owner adds it to the cart (we never order, and this lane did not read the cart: check it
for items already there before adding). STOCK = from the home stock (screws and nuts are never put on a shopping list).

## Printed parts (PETG, Bambu P1S; print orientations: ACCEPTANCE.md F2 / F2b, cad/l14/print_audit_1062.log)

| Part no. | Part | Material / colour | Per carrier | Per side fitted | Full kit |
|---|---|---|---|---|---|
| GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c | Carrier (plug + collar + pod + arm + tenon) | PETG, chair colour | 1 | 1 | 8 (4 per side) |
| GBG-SP-BT-r5c | Button (cap in the 37 deg facet + skirt + 3 webs + tip block that captures the bolt's foot + 2 snap arms, z-high arm inset in a 0.75 jog, printed z-high face down; lane 32: no plate over the web slots (pinch under the wing lip), spring bore with an end-coil grip) | PETG, chair colour | 1 | 1 | 8 + 2 coupon (dry + PTFE) |
| GBG-SP-BL-r5c | Bolt (8 x 27, 30 deg lead-in, foot; lane 32: its top is the latched up-stop on the wing's pocket floor; spring bore with an end-coil grip) | PETG, chair colour | 1 | 1 | 8 + 2 coupon (dry + PTFE) |
| GBG-SP-TS-r5c | Tell strip (in the well's lower wall; shows when the button / bolt is not home; lane 32: snaps in, a bump on each end) | **PETG, orange** (a second filament colour: about 1 g per strip) | 1 | 1 | 8 + 1 coupon |
| GBG-SP-PC-r5c | Pin cap (flush cap for a static-pin hole, fitted when the pin is not used) | PETG, chair colour | 0 or 2 | 0 or 2 | 0-16 |
| GBG-SP-DP-Dn-Tm-r5c | Depth piece D0-D3, tilt T0 / 8 / 15 (A/B) | PETG | - | 1 | 2 per depth and tilt used |
| GBG-SP-PD-r5c | Pad shell | PETG | - | 1 | 2 |
| GBG-SP-RG-r5c | Clip ring (barb snap) | PETG | - | 1 | 2 |
| GBG-SP-WG-{L,R}-r5c | Wing reprint with the X socket (the chair's wing) | PETG, chair colour | - | 1 | 2 |
| GBG-SP-CPN-r5c (tool) | Test coupon (28 parts): socket slice + plug end with button / bolt / tell / 2 springs; clearance ladders P / B (plug, bands) + LATCH ladders C (bolt channel 0.10 / 0.15 / 0.20), K (bolt pocket front 0.15 / 0.20 / 0.30), W (web slot 0.2 / 0.3 / 0.4), all engraved; a second button + bolt engraved PTFE (mu / lube run); spring-rate fixture (base + post, cap, stop sleeves L 19.4 / L 14.5, lane 32). The coupon's button, bolt and tell are counted in their own rows | PETG (chair colour; the tell orange) | - | - | 1 set |
| GBG-SP-GA-r5 (tool) | Rod cutting gauge v2 (Ø2 lane SP-2 22) | PETG | - | - | 1 (shared with the headrest / pommel) |

## Bought and stock items

| Part no. | Item | Per carrier | Per side fitted | Full kit | Source |
|---|---|---|---|---|---|
| GBG-SP-SP-r5c | **STOCK spring (lane 32): Lee Spring CI 012EG 13 M** (https://www.leespring.com/product/compression-spring-ci012eg13m-music-wire): music wire 0.30 (0.012"), OD 5.54, ID 4.93, free length 44.45, rate 0.061 N/mm (Lee +-10 %), solid 4.01, 12.14 total / 10.14 active coils, **ends closed (squared), not ground**, load at solid 2.49 N (the design never reaches 2.37 N). Replaces lane 26's 0.35 x 6 x 45, which was likely a custom part. The ONE spring type: 1 bolt + 1 button per carrier. Forces with it (cad/l32/captured_CI012EG13M_LB19.4.log, bore drag included): press 7.8 / 10.0 N (mu 0.2 / 0.3), return 1.77, re-latch 1.99, insertion 11.6. Alternatives with the same fit but NOT passing the press target (stiffer): Gutekunst D-042J-03 (federnshop.com, 0.4 x 6.0 x 30.2, 0.175 N/mm: press 12.5 N) and Lee LC 016C 14 M (0.41 x 6.10 x 31.75, 0.193 N/mm: press 14.8 N); Lee CI 012EG 12 M (38.1, 0.072 N/mm) passes with less return margin (1.62) | 2 | 2 | 16 + 8 (coupon pair 2, PTFE pair 2, rate test 2, set test 2) | BOUGHT (stock part) |
| GBG-SP-CF2-r5c | Carbon rod Ø2, cut to 22 (13 in the tenon, 9 in the arm), cut in the gauge's Ø2 lane | 4 | 4 | 32 + 8 spare (about 1 m of Ø2 rod: 40 x 22 = 880 mm + kerf) | BOUGHT (Ø2 carbon rod) |
| GBG-SP-HW-M3x20K | Static pin M3 x 20 DIN 7991 countersunk (optional; else the flush caps). Lane 37: M5 -> M3 (the M5 head reached the plug tip; M3 leaves a 2.0 wall) | 2 | 2 | 16 | STOCK (chair size) |
| GBG-SP-HW-M3N | M3 nut (static pins; captive in the plug, crush ribs; lane 37) | 2 | 2 | 16 | STOCK (chair size) |
| GBG-SP-HW-M5x12C | Tenon screw M5 x 12 countersunk + M5 nut (joint lock) | - | 1 + 1 | 2 + 2 | STOCK |
| GBG-SP-HW-M5x12C | Pad screw M5 x 12 DIN 7991 countersunk (owner rule; the same screw as the tenon screw; lane 17, was M5 x 10 ISO 7380) + M5 nut | - | 1 + 1 | 2 + 2 | STOCK (confirm the count in stock: 2 per side now) |
| GBG-SP-EP-r5c | High-Tg epoxy (Tg > 80 C) for the Ø2 pins | as needed | - | 1 pack | BOUGHT (unless one is in stock) |
| GBG-SP-PT-r5c | Dry PTFE spray: OPTIONAL, only if the coupon's dry press is > 12 N (bolt sides, button skirt / webs) | a light coat | - | 1 can | BOUGHT only if needed |
| GBG-SP-FM-r5c | Foam (reference cushion) 20 mm standard (5 / 10 / 30 options) | - | 1 | 2 | as the r5b cushion |
| GBG-SP-CV-r5c | Neoprene 3 mm cover (no sew) | - | 1 | 2 | as the r5b cushion |

Notes
- Per carrier the parts are captive: the bolt's foot slides into the button's pocket along z, the pair drops in and the button's 2 snap arms click under their ledges (PRINT_GUIDE assembly order).
- The springs are the same type everywhere (owner rule): 2 per carrier (lane 26 two-part bolt + button; the turn mechanism's 3 go); no second spring size in the kit. (Phase 2 rewrites the rest of this BOM for the final parts.)
- Screws and nuts are M5 (tenon, pad) and M3 (static pins, lane 37) from stock, both chair sizes; the screw tips end inside the nuts (C4).
- The coupon uses 8 springs (lane 32): the coupon pair, the PTFE pair, 2 for the rate test, 2 for the 1000-press set test (which wrecks its sample); no screws.
- **Spare fuse pins:** the carbon tenon pins are the designed weak point (they shear first in a hard side load). Keep 8 spare pins
  cut to 22 (one carrier's set of 4 per side) with the kit; a broken set is replaced by pushing the stubs out and bonding new pins.
- **Static pins + button:** with the two M5 static pins fitted, pressing the button still sinks it and shows orange, but the kit
  does NOT release (the pins hold the plug). Take the pins out first. This is on the label and in PRINT_GUIDE (release).
- **Pins and caps when not used** are small loose parts. Lane 32: OPEN (no stowage pocket built yet, see ACCEPTANCE lane 32); until then keep them in a closed bag away from the child.
- **Materials:** PETG in the chair colour (all printed parts but the tell) and **PETG orange** (the 8 tell strips + the coupon's).
- Lane 36: no part-list change; carrier and depth-piece engravings removed (number in the file name / PRINT_GUIDE); button shown charcoal in CAD only.
