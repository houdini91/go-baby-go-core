# Side pads (lateral trunk supports): Round 5c, mount X (built in Onshape, awaiting the independent reviews and the owner)

FeatureScript: `featurescript/gbg_sidepad_r5c.fs` (r5b kept as `gbg_sidepad_r5.fs`, v1.1 as `gbg_sidepad_v1.fs`). It is the
Feature Studio **"Feature Studio 1"** on Onshape branch **`sidepads-r5c-x`** (Main and `sidepads-v1` untouched). Nothing is merged.
Git branch `laterals-r5c-x`.

Onshape views (branch `sidepads-r5c-x`, tabs renamed by the 11-26 tab lane; see `viewer/review_r5c/cad/tabs_l37t/tabs_after.md`):
- **Chair – Part Studio** (was Part Studio 1): chair + both wing reprints + the review kit, 47 parts.
- **Chair – Assembly** (56 instances, one kit seated, one out) and **Chair – Assembly (kit off)** (16 instances).
- **Side pads – Feature Studio r5c** (was Feature Studio 1), **Side pads – Carriers left r5c / right r5c**.
- **Status (lane 51):** the current design fs47i is built and checked on the SCRATCH Part Studio only; Feature Studio r5c still
  holds fs47h until the FS push + full regen (cad/STATE.md "Next"). Final status in ACCEPTANCE.md.
- The kit feature's option **Check every setting... = Test coupon (F3)** builds the coupon (not yet exported from fs47i).

Evidence, line by line: `viewer/review_r5c/ACCEPTANCE.md`. CAD log: `viewer/review_r5c/cad/PROGRESS.md`. BOM:
`viewer/review_r5c/BOM_r5c.md`. Plan state: [ROUND5_PLAN.md](ROUND5_PLAN.md) "Round 5c". Print + assembly: [PRINT_GUIDE.md](PRINT_GUIDE.md).

## What it is (Round 5c, mount X, Concept A latch)
- **Wing reprint (GBG-SP-WG-{L,R}-r5c):** the wing stays whole. A closed stadium socket sits in the leading edge (17 x 90 plug
  + 0.35), with a teardrop roof so it prints upright. The extra thickness is a faired bulge on the parent side only; the
  child-side face is the original wing's. The old r5b tongue slot, latch groove, cheek swell and W2 clamp holes are gone or filled.
- **Carrier x 8 (GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c):** a prismatic 17 x 90 plug, a collar that follows the wing's leading-face
  outline and closes flush onto it (an even soft-V seam, about 0.4 mm seated; D-sp-021 / 022), the latch, two captive M3 nuts for
  the static pins, and the r5b 22 x 31 arm + 16 x 24 tenon (carbon pins).
- **Connect: a straight push** along the socket axis, with no turn and no cams. The bolt clicks home by itself. **Release:**
  press the button and pull the pad straight out.
- **Latch (Concept A, two parts, captive):** an **8 x 27 bolt** slides out of the plug into a pocket in the wing's **parent-side
  bulge**. The **button** is one ~15 x 32 oval flush in the collar skin (1.2 mm dish, no pod, no facet), printed in a contrasting
  PETG (default charcoal). The bolt's foot is captured in the button's tip block, so a bolt that is not fully home holds the
  button down.
- **Springs: 3 per carrier (1 bolt + 2 button), ONE stock type:** Lee Spring **CI 012EG 13 M** (0.30 wire x OD 5.54 x 44.45
  free, 0.061 N/mm). The 2-spring button is marginal on spring rate: **weigh 2 stock springs before printing** (PRINT_GUIDE).
  Dry PTFE on the sliding faces; the coupon measures the real forces (final values in ACCEPTANCE.md).
- **Tell:** an **orange strip in the button well** shows whenever the bolt is not fully home and is hidden when latched. The
  earlier collar-top tell flag (D-sp-003 / 017) was dropped in D-sp-022.
- **Static pins (optional):** 2 x **M3 x 20 DIN 7991** + M3 nuts (D-sp-015, was M5), from the parent side, heads flush;
  otherwise the flush caps GBG-SP-PC-r5c. **Stowage:** pockets in the depth piece's tenon-socket floor hold the unused caps under
  the tenon; spare pins have no pocket yet.
- **Depth piece, pad, clip ring, foam, cover:** as r5b (section below), renumbered -r5c. See ROUND5_PLAN 5c.12 for the D0 depth.
- **Use:** **fit the pads with the child out of the seat**, and keep hands clear of the collar-to-wing seam while pushing (the
  push moves the pad inboard).
- **Coupon** (kit option "Test coupon"): latch ladders, a PTFE pair and a spring fixture. Print it and pass its tests before
  printing a carrier set.

Print, assembly and coupon tests: [PRINT_GUIDE.md](PRINT_GUIDE.md). Evidence and final numbers:
[ACCEPTANCE.md](viewer/review_r5c/ACCEPTANCE.md). Build pack for printing: [release/GbG_SidePads_r5c_BuildPack.pdf](release/GbG_SidePads_r5c_BuildPack.pdf)
(+ [checklist](release/GbG_SidePads_r5c_Checklist.pdf)).

## Open for the owner / the lead (details in ACCEPTANCE.md and cad/STATE.md)
Owner deviations: the L-LO arm rest gap (accepted 9.1; fs47i measures 7.7), the A3 bulge start, the 60 C strength case, the
12.8 N press at the oval's front end (D-sp-016). Rulings needed (lane 51): D3b on the mouth-lip line, carbon / channel skin 1.0,
the named R1.5 exceptions. Open: the fs47i FS push + regen in the Chair – Part Studio, the HI carriers and coupon export, spare-pin
stowage, and the first coupon print.
---

# Archive: Round 5b


FeatureScript: `featurescript/gbg_sidepad_r5.fs` (v1.1 kept as `gbg_sidepad_v1.fs` for history). It is uploaded into the Feature Studio **"GbG Side Pads v1"** on branch `sidepads-v1` (same exported feature names, so Part Studio 1 picked it up). Nothing is merged to Main.

Onshape views (branch `sidepads-v1`):
- **Part Studio 1**: chair + kit, left long LOW lower pad, right short HIGH upper pad, 20 mm foam.
- **Side pads r5 - kit (print layout + coupon)**: the left set in print orientation and the C7 latch coupon.
- **Side pads r5 - all parts**: every part and variant in a grid, named by part number.
- **Side pads r5** (assembly): Part Studio 1 inserted and fixed.
- "Side pads v1" (old kit-only studio) now shows an error: the r5 kit needs the chair and the wing feature.

Progress log and screenshots: `viewer/review_r5/cad/PROGRESS.md`, `viewer/review_r5/cad/shots/`.

## What it is (Round 5b, after the designer / mech / strength reviews)
- **Wing reprint (WG):** the v1.1 tip block is gone. A 40 mm notch in the wing's front edge (z 207-247) takes the kit's nose. Behind it: a 16.2 x 32.3 slot (tongue + 0.2 everywhere), mouth chamfer 3.3 x 45° on the inner side, floor and ceiling and 0.5 x 45° on the outer side, and a catch groove in the slot's outer wall at t' 17-21 (6° locking face, 2.6 deep, 4.0 skin) behind a 15 mm solid shoulder. Everything that was only there for the old mount is rebuilt from the wing's own sections: the old tongue pocket, the slit and recess behind the cheek, the dead M5 pockets and screw seats, the open pocket above the nose. **Swell (old mount envelope):** the cheek's own section continues straight back to t' 26.5 and fairs into the blade at t' 36 (z 202-283, the cheek's own end chamfers carried back). It gives the slot ≥ 5.8 of wall all round. Strap slits S1/S2, the teardrop channel, the hole column and the z 186 hole are untouched (the swell stays ≥ 3.4 from S1).
- **Blank cap (CP):** the cut-out piece of wing plus a stub tongue with 2 + 2 crush ribs (r 0.5, 0.3 interference) and a hidden nail notch under the nose's rear edge (8 x 1.2 x 1.0) to pull it.
- **Carrier (AR):** the nose (the wing's own front section, 0.3 hairlines, 3 stop pads Ø3 x 0.3 on its back face), a **solid tongue 15.8 x 32.1** (d' 2.0-17.8, engaged 24.5 deep, back edge 6.25 from S1), and one smooth **22 x 31 → 22 x 30** loft arm (short S drop 22, long L drop 44) with an R2.5 root and a hidden **16 x 24** tenon. Tongue details: R3 root (R0.5 on the outer side, inside the 0.5 mouth chamfer), 0.2 clearance per side, bearing pads top and bottom, crush ribs r 0.5 (2 top, 2 bottom, 2 per side face).
- **Latch A "deep catch" (BT + TS):** one sliding button-catch. 12 x 24 stadium cap with a 0.8 convex crown, block in the nose, a 4.4 x 4.5 bar along the tongue's top, and a tooth (29.5 tall, 2.4 reach) in a pocket at the tongue's rear. Travel 4.0 to a hard stop (the flange on the channel floor). The tooth's 6° face hooks the groove; its 45° back cams it in on entry. Pull-out goes tongue pocket rear wall (0.1) → tooth → groove face → 15 mm wing shoulder; the block (0.4) and the flange (0.5/side) take none of it. Spring OD 6, wire 0.55, 8 coils, L0 16, seated in a Ø6.5 x 1 counterbore. The button drops in from the nose top past a one-way barb (it cannot fall out); the split orange tell sleeve snaps in under the 1.6 lip (opening 12.6 x 24.6) and holds the flange; a pick in its split takes it out again. Release: press and pull forward, as before.
- **Carbon:** only the 4 x Ø2 x 29 tenon pins (13 in the tenon, 16 in the arm). **The Ø6 rod is gone** (owner decision): no bore, no rod, nothing in the gauge.
- **Depth piece (DP):** one depth, D0 (pad back x 104); the width comes from the foam. The tilt is in the foot: T0, 8° and 15° as A/B mirror pairs. Foot 27 x 48 R10 (outer groove lip ≥ 4). The tenon sleeve ends at the tenon tip (the hidden step). Two dovetail grooves (pad positions ±11), closed at the front, each with an M5 nut pocket (AF 8.0 + 2 crush ribs 0.15: press the nut in once) and a snap notch at the back for the rail's bump. Joint screw M5 x 12 countersunk into the tenon's side-entry nut at x_e − 9.5 (crush ribs too).
- **Pad (PD), ring (RG), foam (FM), cover (CV):** the plain curved shell with one dovetail rail, a 0.4 snap bump on the rail (+y plastic stop: the M5 x 10 button head from the child side only locks) and the pad-screw counterbore on the child side. Shell and ring are z-symmetric, so one part serves both sides. Reference foam 5/10/20/30 under a 3 mm neoprene cover.

## Why the flip became 4 carriers per arm length
The wing tip leans (+3.2° in d, +3.95° in t). A z-mirrored nose would sit 2.3 / 2.8 mm off the wing at the notch ends, so one carrier cannot serve LOW and HIGH. Each carrier is built for its side and LOW/HIGH: AR-{L,R}-{S,L}-{LO,HI} = 8 STLs. A child set still needs 2 carriers.

## Part list (numbers per ROUND5_PLAN §8, scheme awaiting owner OK; engraved 0.4 deep on a hidden face)
| Part no. | Part | Qty per side | Engraving |
|---|---|---|---|
| GBG-SP-WG-L/R-r5 | Wing reprint (chair part; Onshape keeps the name left_wing/right_wing) | 1 | notch ceiling |
| GBG-SP-CP-L/R-r5 | Blank cap | 1 (kit off) | cap bottom |
| GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5 | Carrier | 1 | nose bottom face |
| GBG-SP-BT-L/R-r5 | Button-catch (same part for LOW and HIGH) | 1 | block inner face |
| GBG-SP-TS-r5 | Orange tell sleeve | 1 | none (0.6 wall, too thin) |
| GBG-SP-DP-D0-{T0, T8A, T8B, T15A, T15B}-r5 | Depth piece (A = left top-in = right top-out) | 1 | foot face between the grooves |
| GBG-SP-PD-r5 | Pad shell (both sides) | 1 | child face |
| GBG-SP-RG-r5 | Clip ring (both sides) | 1 | none yet (band too small) |
| GBG-SP-FM-{5,10,20,30}-r5 | Foam | 1 | - |
| GBG-SP-CV-r5 | Neoprene cover 3 mm, no-sew | 1 | - |
| GBG-SP-CF2-r5 | Carbon pin Ø2 x **29.0** (the only carbon) | 4 | - |
| GBG-SP-SP-r5 | Spring SS304, wire 0.55, OD 6, L0 14, 6 + 2 coils (≈0.81 N/mm: 3.2 N latched, 7.2 N pressed, solid 4.4) | 1 | - |
| GBG-SP-DW-r5 | Steel dowel tooth: **optional, not used**. The printed catch meets the target alone (see REVIEW) | 0 | - |

## Fasteners (home stock)
| Joint | Fastener |
|---|---|
| Tenon ↔ depth piece | M5 x 12 countersunk (DIN 7991) from the back face + M5 nut in the tenon |
| Depth piece ↔ pad | M5 x 10 button head (ISO 7380) from the child side (counterbore under the foam) through the rail + M5 nut dropped into the foot's pocket. It clamps the rail and only locks the slide; the dovetail takes the loads |

## Carbon, foam, cover
- Carbon: only 4 x Ø2 pins x 29.0 per carrier (no Ø6 rod in r5b). Cut them in the Ø2 lane of the rod cutting gauge v2 (`models/seating/headrest/generator/rod_cutting_gauge.py`, constant `SIDEPAD_PIN2_L`, slot SP-2 29). Bond with high-Tg epoxy (Tg > 80 °C).
- Foam from the listed stock: 5 = one 5 mm Super2 EVA sheet, 10 = one 10 mm sheet, 20 (standard) = 2 x 10 EVA or 5 EVA + 15 HD top foam, 30 = 5 EVA + 25 HD. Cover: 3 mm SBR neoprene (listed 4000031372319), one layer down the groove's outer wall, squeezed to 2.4 by the clip ring.

See [PRINT_GUIDE.md](PRINT_GUIDE.md) and [REVIEW.md](REVIEW.md) (Round 5 section) for numbers, checks and open items.

---

# Archive: v1.1

# Side pads (lateral trunk supports) v1.1: remodelled, pre-first-print

FeatureScript: `featurescript/gbg_sidepad_v1.fs`. Onshape branch `sidepads-v1` of GbG_chair_forth:
- **Part Studio 1:** the chair with the reshaped wings and the kit fitted on both sides.
- **Side pads v1:** the kit on its own.

Two features:
- **GbG Side Pad Wing (chair):** the wing reprint.
  - Each wing tip gets a vertical slot with one **rail** per height position on its inner wall.
  - The outer wall gets a **catch groove** per position, plus lead-ins at the mouth.
  - Removes the modelled print-support plates (`support_*_wing`).
- **GbG Side Pad v1:** the kit, built in place.
  - Options: side, LOW/HIGH, height position 1–3, depth piece D0–D3, release parts, and a REFERENCE cushion.
  - A "check all 24 settings" switch reports every clash, kit against kit and kit against the real chair, and the kit's max x.

## What changed from v1.0 (owner review, 18–19 Nov)
The v1.0 arm could not be built as one smooth part: its hook needed a 5 mm bend for an 18 mm arm, and that fold was the "layer lines". v1.1 is a remodel to the owner's brief: **assembled, it reads as one flowing piece.**
- **Arm:**
  - The tongue tapers 50 → 32 tall *inside* the slot.
  - It leaves the mouth 16 wide, then becomes one 18 × 28 pill-section arm (grown toward the inside of the bend only).
  - It follows a circular plan arc (R ≈ 26.6) plus a two-arc vertical S, ending level and heading inboard.
  - One loft through sections square to the path. Fold margin about 1.3; max x 163 (arm rests at 165).
- **Release:** a flush pill button (7 × 9) on the side of the arm. Its cap is the arm's own surface. It drives the printed shuttle catch (coupons C1–C5) with your own spring.
  - Rod travel 3.5, cap floor = stop at 3.9, shuttle retracts 4.5.
  - Spring: OD ≤ 6, free length 11–12, **solid length ≤ 5.2**, as stiff as fits.
- **Height:** 3 fixed tongue positions (z 227 / 259.5 / 292) × LOW/HIGH flip (±47.5) = 6 pad heights.
  - Each position has a rail in the wing, and the tongue's groove rides on it (rail lever about 36 mm; the old rib-in-notch had 5.5).
  - The comb can come back later.
  - Flip = rotate the carrier 180° about the front–back axis and use it on the other side.
- **Joint:** a hidden tenon (13 × 20 × 13, pinned by 4 × Ø2 carbon rods across its root) on the arm end slides into the depth piece's sleeve. The 18 × 28 skin is continuous, so only a hairline shows.
  - One M5×12 countersunk screw from the back face (toward the chair back) into a nut inside the tenon.
- **Depth piece:** one loft from the hairline into an 18 mm trumpet that flares into a pill foot. The foot follows the pad back; a 20 × 3.5 key sits in a groove.
  - Pad screw: M5×10 **button head** inside the depth piece's hollow (long 3 mm key from the joint end). It goes into a nut in a boss (R 7) on the shell back, put in from the child side before the foam.
  - No screws or nuts are visible.
  - Depth set D0–D3: pad back at x 104 / 92 / 80 / 68 (with 17 / 30 / 43 mm foam).
- **Pad:** a plain curved plate.
  - The cover wraps its edge and is trapped by a **flush** clip ring in a groove in the back face.
  - The REFERENCE cushion body shows the assembled look and is not printed.
- **Carbon:** Ø4 × 62 and Ø3 × 59 rods, slid in from the tongue's rear face and bonded. They run across the wing mouth into the arm root.
- **Deferred** (they brought back clutter or gaps): tilt shims, the ±6.25 fine seat adjustment, and the comb.

| Joint | Fastener (from stock) |
|---|---|
| Carrier tenon ↔ depth piece | M5×12 countersunk + M5 nut (DIN 934 or ISO 4032; pockets 5.1 deep) |
| Depth piece ↔ pad shell | M5×10 button head (ISO 7380) + M5 nut, from inside the depth piece |

See [REVIEW.md](REVIEW.md) for the review rounds (design, mechanical, strength) and the open items.

**Test first:** the C6 latch coupon (feature "GbG Side Pad latch coupon" in "Side pads v1"), then one carrier with a 300 N / 150 N load test. Do not print production parts before both pass.

Carbon to buy (one line, same listing as your 6/8 mm rods): Ø4 × 250 (one rod per side) and Ø3 × 250 (one per side) and Ø2 × 250 (the 4 tenon pins, 21 mm each, per side).
