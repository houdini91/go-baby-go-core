# Side pads r5c X: bill of materials (ACCEPTANCE F4)

Source: Part Studio 1 (branch sidepads-r5c-x, mv 75521f19e72d9b44f80b79d5, lane 28: Concept A straight push; the turn mechanism's release shaft / arm / rear key plug / catch / 3 springs are gone) part names = the part numbers below; the 8 carriers

**Docs lane status (2026-11-29, D-sp-021 / D-sp-022, lane 47 build):** flush collar with an even soft seam; one 15 x 32 oval button
with 2 springs (3 springs per carrier, counts below); the TF tell flag row is removed (the collar-top tell flag is dropped, the orange
tell is the strip in the button well); concentric screw rings. **Docs lane status (2026-11-26):** counts made consistent per
carrier / per side / full kit (tenon nut and static-pin nuts are captive in every carrier; the static pins, tenon screw and pad screw
move with the fitted carrier / depth piece; the pad foot has 2 nut pockets); foam / cover flagged for the owner.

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
| GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c | Carrier (plug + flush collar + arm + tenon; lane 47: concentric screw rings at the static-pin holes) | PETG, chair colour | 1 | 1 | 8 (4 per side) |
| GBG-SP-BT-r5c | Button (lane 47, D-sp-021 / 022: one 15 x 32 oval cap flush in the collar's smooth face with a 1.2 mm thumb dish; skirt + 2 webs + tip block that captures the bolt's foot + 2 snap arms; a lug forward of the oval carries the tops of the 2 button springs; spring bores with an end-coil grip) | PETG, chair colour | 1 | 1 | 8 + 2 coupon (dry + PTFE) |
| GBG-SP-BL-r5c | Bolt (8 x 27, 30 deg lead-in, foot; lane 32: its top is the latched up-stop on the wing's pocket floor; spring bore with an end-coil grip) | PETG, chair colour | 1 | 1 | 8 + 2 coupon (dry + PTFE) |
| GBG-SP-TS-r5c | Tell strip (in the well's lower wall; the only orange tell, lane 47: the collar-top tell flag is gone; shows when the button / bolt is not home; lane 32: snaps in, a bump on each end) | **PETG, orange** (a second filament colour: about 1 g per strip) | 1 | 1 | 8 + 1 coupon |
| GBG-SP-PC-r5c | Pin cap (flush cap for a static-pin hole, fitted when the pin is not used) | PETG, chair colour | 0 or 2 | 0 or 2 | 0-16 |
| GBG-SP-DP-Dn-Tm-r5c | Depth piece D0-D3, tilt T0 / 8 / 15 (A/B) | PETG | - | 1 | 2 per depth and tilt used |
| GBG-SP-PD-r5c | Pad shell | PETG | - | 1 | 2 |
| GBG-SP-RG-r5c | Clip ring (barb snap) | PETG | - | 1 | 2 |
| GBG-SP-WG-{L,R}-r5c | Wing reprint with the X socket (the chair's wing) | PETG, chair colour | - | 1 | 2 |
| GBG-SP-CPN-r5c (tool) | Test coupon (28 parts): socket slice + plug end with button / bolt / tell / 3 springs; clearance ladders P / B (plug, bands) + LATCH ladders C (bolt channel 0.10 / 0.15 / 0.20), K (bolt pocket front 0.15 / 0.20 / 0.30), W (web slot 0.2 / 0.3 / 0.4), all engraved; a second button + bolt engraved PTFE (mu / lube run); spring-rate fixture (base + post, cap, stop sleeves L 16.5 bolt / L 14.3 button, lane 47). The coupon's button, bolt and tell are counted in their own rows | PETG (chair colour; the tell orange) | - | - | 1 set |
| GBG-SP-GA-r5 (tool) | Rod cutting gauge v2 (Ø2 lane SP-2 22) | PETG | - | - | 1 (shared with the headrest / pommel) |

## Bought and stock items

| Part no. | Item | Per carrier | Per side fitted | Full kit | Source |
|---|---|---|---|---|---|
| GBG-SP-SP-r5c | **Spring, an off-the-shelf catalogue part (lane 32): Lee Spring CI 012EG 13 M** (https://www.leespring.com/product/compression-spring-ci012eg13m-music-wire): music wire 0.30 (0.012"), OD 5.54, ID 4.93, free length 44.45, rate 0.061 N/mm (Lee +-10 %), solid 4.01, 12.14 total / 10.14 active coils, **ends closed (squared), not ground**, load at solid 2.49 N (the design never reaches 2.37 N). Replaces lane 26's 0.35 x 6 x 45, which was likely a custom part. The ONE spring type: **3 per carrier, 2 under the 15 x 32 oval button installed at 14.3 mm + 1 for the bolt installed at 16.5 mm** (lane 47, D-sp-022 S2 / S3). Forces of the lane 47 build (cad/l47/forces/built_TH0.log): press 8.7 N at the oval centre, 11.3 N worst at mu 0.2, 14.6 N worst at mu 0.3; return 3.97, re-latch 1.68, insertion 4.4. The layout passes only within about -1.5 / +2 % of the nominal rate: weigh 2 stock springs before printing (test plan, test 0). Alternatives with the same fit but NOT passing the press target (stiffer): Gutekunst D-042J-03 (federnshop.com, 0.4 x 6.0 x 30.2, 0.175 N/mm: press 12.5 N) and Lee LC 016C 14 M (0.41 x 6.10 x 31.75, 0.193 N/mm: press 14.8 N); Lee CI 012EG 12 M (38.1, 0.072 N/mm) passed only with lane 32's 1-spring button (not re-checked for the 2-spring oval) | 3 | 3 | 24 in the kit (3 x 8 carriers) + 10 for the coupon tests (coupon set 3, PTFE set 3, rate test 2, set test 2) = 34 to buy [CHECK after final CAD: the coupon count with the 2-spring button] | BOUGHT (stock part) |
| GBG-SP-CF2-r5c | Carbon rod Ø2, cut to 22 (13 in the tenon, 9 in the arm), cut in the gauge's Ø2 lane | 4 | 4 | 32 + 8 spare (about 1 m of Ø2 rod: 40 x 22 = 880 mm + kerf) | BOUGHT (Ø2 carbon rod) |
| GBG-SP-HW-M5x20K | Static pin M5 x 20 DIN 7991 countersunk (optional; else the flush caps). Fitted from the parent side into the fitted carrier's nuts, so the pins move with the carrier when it is swapped | 2 (when used) | 2 | 4 | STOCK |
| GBG-SP-HW-M5N | M5 nut, static pins (captive in every carrier's plug, crush ribs) | 2 | 2 | 16 | STOCK |
| GBG-SP-HW-M5x12C | Tenon screw M5 x 12 DIN 7991 countersunk (joint lock; moves with the depth piece) + M5 nut (captive in every carrier's tenon side slot) | nut 1 | 1 screw + 1 nut | 2 screws + 8 nuts | STOCK |
| GBG-SP-HW-M5x12C | Pad screw M5 x 12 DIN 7991 countersunk (owner rule; the same screw as the tenon screw; lane 17, was M5 x 10 ISO 7380) + 2 M5 nuts in the depth piece's foot pockets (PRINT_GUIDE step 9) | - | 1 screw + 2 nuts | 2 screws + 4 nuts (+ 2 nuts per extra depth piece) | STOCK (with the tenon screw: 2 M5 x 12 per side) |
| GBG-SP-EP-r5c | High-Tg epoxy (Tg > 80 C) for the Ø2 pins | as needed | - | 1 pack | BOUGHT (unless one is in stock) |
| GBG-SP-PT-r5c | Dry PTFE spray: OPTIONAL, only if the coupon's dry press is > 12 N (bolt sides, button skirt / webs) | a light coat | - | 1 can | BOUGHT only if needed |
| GBG-SP-FM-r5c | Foam (reference cushion) 20 mm standard (5 / 10 / 30 options): as the r5b cushion (README r5b: 20 = 2 x 10 EVA or 5 EVA + 15 HD top foam) | - | 1 | 2 | OWNER CONFIRM: BOUGHT or STOCK (README r5b says "foam from the listed stock": on the shopping list, or already at home?) |
| GBG-SP-CV-r5c | Neoprene 3 mm cover (no sew): as the r5b cushion (README r5b: 3 mm SBR neoprene, listed 4000031372319) | - | 1 | 2 | OWNER CONFIRM: BOUGHT or STOCK (README r5b: "listed 4000031372319": already bought, or still to buy?) |

Notes
- Per carrier the parts are captive: the bolt's foot slides into the button's pocket along z, the pair drops in and the button's 2 snap arms click under their ledges (PRINT_GUIDE assembly order).
- The springs are the same type everywhere (owner rule): 3 per carrier (lane 47: 2 under the oval button + 1 for the bolt); no second spring size in the kit.
- **Counts:** "Per carrier" parts are needed once in each of the 8 carriers (4 per side: S / L arm x LOW / HIGH), because the button,
  bolt, tell parts, springs and nuts are captive in the carrier. A family that prints only the one carrier per side their child's
  height needs prints the "Per side fitted" column twice.
- Screws and nuts are all M5 from stock; the screw tips end inside the nuts (C4).
- The coupon uses 10 springs (lane 47): the coupon set of 3, the PTFE set of 3, 2 for the rate test, 2 for the 1000-press set test (which wrecks its sample); no screws. The 2 springs weighed before printing (test 0) go back to the stock.
- **Spare fuse pins:** the carbon tenon pins are the designed weak point (they shear first in a hard side load). Keep 8 spare pins
  cut to 22 (one carrier's set of 4 per side) with the kit; a broken set is replaced by pushing the stubs out and bonding new pins.
- **Static pins + button:** with the two M5 static pins fitted, pressing the button still sinks it and shows orange, but the kit
  does NOT release (the pins hold the plug). Take the pins out first. This is on the label and in PRINT_GUIDE (release).
- **Pins and caps when not used** are small loose parts. Lane 33 (PRINT_GUIDE, release): spare caps park in the pockets in the
  depth piece's tenon socket floor, under the tenon; spare M5 x 20 pins + nuts have no pocket yet [CHECK after final CAD: lane 33
  stowage not built]: keep them in a closed bag away from the child.
- **Materials:** PETG in the chair colour (all printed parts but the tell) and **PETG orange** (the 8 tell strips + the coupon's).
