# Side pads r5c X: bill of materials (ACCEPTANCE F4)

Source: Part Studio 1 (branch sidepads-r5c-x, mv 75521f19e72d9b44f80b79d5, lane 28: Concept A straight push; the turn mechanism's release shaft / arm / rear key plug / catch / 3 springs are gone) part names = the part numbers below; the 8 carriers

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
| GBG-SP-BT-r5c | Button (lane 28: cap in the 37 deg facet + skirt + 3 webs + tip block that captures the bolt's foot + 2 snap arms; lane 29: the cap runs on as a 2 mm plate over the slot mouths to the wing edge, z-high arm inset in a 0.75 jog, printed z-high face down) | PETG, chair colour | 1 | 1 | 8 (+ 2 coupon) |
| GBG-SP-BL-r5c | Bolt (8 x 27, 30 deg lead-in, foot) | PETG | 1 | 1 | 8 |
| GBG-SP-TS-r5c | Tell strip (in the well's lower wall; shows when the button / bolt is not home) | PETG, orange | 1 | 1 | 8 |
| GBG-SP-PC-r5c | Pin cap (flush cap for a static-pin hole, fitted when the pin is not used) | PETG, chair colour | 0 or 2 | 0 or 2 | 0-16 |
| GBG-SP-DP-Dn-Tm-r5c | Depth piece D0-D3, tilt T0 / 8 / 15 (A/B) | PETG | - | 1 | 2 per depth and tilt used |
| GBG-SP-PD-r5c | Pad shell | PETG | - | 1 | 2 |
| GBG-SP-RG-r5c | Clip ring (barb snap) | PETG | - | 1 | 2 |
| GBG-SP-WG-{L,R}-r5c | Wing reprint with the X socket (the chair's wing) | PETG, chair colour | - | 1 | 2 |
| GBG-SP-CPN-r5c (tool) | Test coupon (lane 29: 28 parts): socket slice + plug end with button / bolt / tell / 2 springs; clearance ladders P / B (plug, bands) + lane 26's LATCH ladders C (bolt channel 0.10 / 0.15 / 0.20), K (bolt pocket front 0.15 / 0.20 / 0.30), W (web slot 0.2 / 0.3 / 0.4), all engraved; a second button + bolt engraved PTFE (mu / lube run); spring-rate fixture (base + post, cap, stop sleeves L22 / L13.4) | PETG | - | - | 1 set |
| GBG-SP-GA-r5 (tool) | Rod cutting gauge v2 (Ø2 lane SP-2 22) | PETG | - | - | 1 (shared with the headrest / pommel) |

## Bought and stock items

| Part no. | Item | Per carrier | Per side fitted | Full kit | Source |
|---|---|---|---|---|---|
| GBG-SP-SP-r5c | **NEW TYPE (lane 26, owner to buy; replaces the OD 6 x 0.6 x 16)**: compression spring OD 6.0 x wire 0.35 x free length 45, **music wire**, 10 active coils, closed (ground optional) ends, solid ~4.2; **rate k 0.082 N/mm by formula** (G d^4 / 8 D^3 n, G 79 GPa); the design passes with the rate anywhere in 0.070-0.095 N/mm (k x 0.85-1.15) and free length 44-46 (cad/l26/final.log). NOT stainless (0.35 SS takes a set at ~1200 MPa). Pre-set (scragged) if offered. The ONE spring type: 1 bolt + 1 button per carrier. Measure the rate and the free length after 1000 presses on the coupon before fitting (coupon test C-SPR) | 2 | 2 | 16 + 4 coupon/spare | BOUGHT (NEW) |
| GBG-SP-CF2-r5c | Carbon rod Ø2, cut to 22 (13 in the tenon, 9 in the arm), cut in the gauge's Ø2 lane | 4 | 4 | 32 + 8 spare (about 1 m of Ø2 rod: 40 x 22 = 880 mm + kerf) | BOUGHT (Ø2 carbon rod) |
| GBG-SP-HW-M5x20K | Static pin M5 x 20 DIN 7991 countersunk (optional; else the flush caps) | 2 | 2 | 16 | STOCK |
| GBG-SP-HW-M5N | M5 nut (static pins; captive in the plug, crush ribs) | 2 | 2 | 16 | STOCK |
| GBG-SP-HW-M5x12C | Tenon screw M5 x 12 countersunk + M5 nut (joint lock) | - | 1 + 1 | 2 + 2 | STOCK |
| GBG-SP-HW-M5x12C | Pad screw M5 x 12 DIN 7991 countersunk (owner rule; the same screw as the tenon screw; lane 17, was M5 x 10 ISO 7380) + M5 nut | - | 1 + 1 | 2 + 2 | STOCK (confirm the count in stock: 2 per side now) |
| GBG-SP-EP-r5c | High-Tg epoxy (Tg > 80 C) for the Ø2 pins | as needed | - | 1 pack | BOUGHT (unless one is in stock) |
| GBG-SP-PT-r5c | Dry PTFE spray: OPTIONAL, only if the coupon's dry press is > 12 N (bolt sides, button skirt / webs) | a light coat | - | 1 can | BOUGHT only if needed |
| GBG-SP-FM-r5c | Foam (reference cushion) 20 mm standard (5 / 10 / 30 options) | - | 1 | 2 | as the r5b cushion |
| GBG-SP-CV-r5c | Neoprene 3 mm cover (no sew) | - | 1 | 2 | as the r5b cushion |

Notes
- Per carrier the parts are captive: the bolt's foot slides into the button's pocket along z, the pair drops in and the button's 2 snap arms click under their ledges (PRINT_GUIDE assembly order).
- The springs are the same type everywhere (owner rule): 2 per carrier (lane 26 two-part bolt + button; the turn mechanism's 3 go); no second spring size in the kit. (Phase 2 rewrites the rest of this BOM for the final parts.)
- Screws and nuts are all M5 from stock; the screw tips end inside the nuts (C4).
- The coupon uses 2 more springs (+ 2 for the rate / set test) and no screws.
- **Spare fuse pins:** the carbon tenon pins are the designed weak point (they shear first in a hard side load). Keep 8 spare pins
  cut to 22 (one carrier's set of 4 per side) with the kit; a broken set is replaced by pushing the stubs out and bonding new pins.
- **Static pins + button:** with the two M5 static pins fitted, pressing the button still sinks it and shows orange, but the kit
  does NOT release (the pins hold the plug). Take the pins out first. This is on the label and in PRINT_GUIDE (release).
- **Pins and caps when not used** are small loose parts: keep them in the kit bag, not loose near the child.
