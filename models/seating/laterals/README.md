# Side pads (lateral trunk supports) for GbG_chair_forth — r5c "mount X, Concept A"

> ⚠️ **STATUS: PRE-FIRST-PRINT. Work in progress.**
> Nothing here has been printed, load-tested or fitted on a child yet. All fits, forces and strength figures are CAD, mesh-check or
> hand estimates. Do not use with a child until the parts have been printed, have passed the coupon and load tests, and the fit has
> been checked by the child's PT/OT.

Two printed side pads that hold a child's trunk from the side. Each pad plugs into the chair's wing with a **straight push** and
latches by itself; a button on the collar releases it. Four carriers per side (short or long arm × LOW or HIGH) and two pad-screw
positions give six pad heights; depth pieces set how far in the pad sits.

![Side pads r5c on the chair (Onshape, branch sidepads-r5c-main, lane 61)](../../../assets/sidepads_r5c_on_chair_onshape.png)

| Button latched (no orange) | Kit out: the plug and the wing's mouth |
|---|---|
| ![Latched button in its trim ring](../../../assets/sidepads_r5c_button_latched_onshape.png) | ![Right kit 70 mm out of its socket](../../../assets/sidepads_r5c_kit_out_mouth_onshape.png) |

**Build pack (PDF, draft):** [release/GbG_SidePads_r5c_BuildPack.pdf](release/GbG_SidePads_r5c_BuildPack.pdf) + one-page
[checklist](release/GbG_SidePads_r5c_Checklist.pdf). **Print and assembly:** [PRINT_GUIDE.md](PRINT_GUIDE.md). **Parts:**
[BOM_r5c.md](viewer/review_r5c/BOM_r5c.md). **Evidence, line by line:** [ACCEPTANCE.md](viewer/review_r5c/ACCEPTANCE.md).

## How it works
- **Wing reprint (GBG-SP-WG-{L,R}-r5c, the "lean wing").** The chair's wing is reprinted whole. A closed stadium socket (the
  "mouth", for a 17 × 90 plug + 0.35) opens in its leading edge, with an 8° flare and an R1.5 lip; it prints upright (teardrop roof).
  The extra wall is a faired bulge on the **parent side only** (top about z 317-320); the child-side face is the original wing's.
  The bolt pocket sits in that bulge and runs through the socket's back end.
- **Carrier (GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c, 8 per kit).** One part: a prismatic plug, a collar that follows the wing's
  leading-face outline and closes **flush** onto it (one even soft seam, about 0.4 mm; flat rounded nose, flat top at z 320),
  the latch, two captive M3 nuts for the static pins, and the 22 × 31 arm with a hidden 16 × 24 tenon.
- **Connect: push straight in.** No turn, no cams. The bolt rides its 30° lead-in and clicks into the pocket.
  **Release:** press the button, pull the kit straight out.
- **Latch (Concept A, two parts that work as one).** An **8 × 27 bolt** slides out of the plug into the pocket in the wing's
  bulge. Its foot is held in the **button**, so the button follows the bolt both ways: a bolt that is not fully home holds the
  button down. The button (C2, D-sp-023) is an 11 × 27 stadium cap with a smooth **domed "pillow" top** (crown 1.3 mm above the
  ring), printed in a contrasting PETG (default charcoal). A flush **trim ring (GBG-SP-TR-r5c)** in the collar's colour snaps onto
  the carrier around it and holds it in (no snap arms).
- **Springs: 3 per carrier, ONE stock type** (Lee Spring **CI 012EG 13 M**, 0.30 × OD 5.54 × 44.45, 0.061 N/mm): 1 for the bolt
  (installed 16.5) and 2 under the button (installed 14.3, at t' -28.2 under the ring). Press about **13.2 N** at mu 0.2
  (owner-accepted band 12.3-13.3 N); **weigh 2 stock springs before printing** (PRINT_GUIDE).
- **Tell.** One **orange strip** on the lower wall of the button opening: it shows whenever the bolt is not fully home and is hidden
  when latched. No orange = latched.
- **Static pins (optional).** 2 × **M3 × 20 DIN 7991** from the parent side into the plug's captive M3 nuts lock the kit; otherwise
  two flush caps (GBG-SP-PC-r5c). With the pins in, the button still sinks and shows orange but the kit does **not** come out.
- **Designed weak point.** Four carbon pins **Ø2 × 22** (13 in the tenon, 9 in the arm) join the tenon to the arm and shear first
  in a hard side knock (348 N corner fuse); the plug, the wing and the carrier are sized to outlast them.
- **Depth piece, pad, clip ring, foam, cover.** As r5b: depth pieces D0-D3 with tilt feet 0 / 8 / 15° (A/B), a pad shell on a
  dovetail rail, a barbed clip ring and a no-sew 3 mm neoprene cover over 20 mm foam.
- **Fitting is an adult step.** Fit the pads with the **child out of the seat**: the collar closes flush onto the wing at the end of
  the push (D-sp-021).

## Parts and print data (PETG, Bambu P1S; per kit = both sides, all 8 carriers)
STL names are fixed in [`stl/README.md`](stl/README.md). **`stl/` is empty until the final CAD**: the files are exported from the
Onshape Kit and Carriers Part Studios after the "r5c X" version (the lane 61 meshes in `viewer/review_r5c/cad/stl_l61/` are check
meshes in chair coordinates, not print files). Slicer times and grams are not measured yet.

| Part | Part no. / file (`stl/`) | Per kit | Print orientation | Supports | Filament |
|---|---|---|---|---|---|
| Wing reprint L / R | `GBG-SP-WG-{L,R}-r5c.stl` | 2 | upright, as the chair's wing | outside only (bulge underside) | chair colour |
| Carrier | `GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c.stl` | 8 | upright as fitted (plug standing, collar down) | tree, outside + 9 hidden faces in the latch cavity | chair colour |
| Button (C2) | `GBG-SP-BT-r5c.stl` | 8 + 2 coupon | front (-t') face down, brim | 2 small hidden down-faces (lane 61) | **charcoal** |
| Trim ring (C2) | `GBG-SP-TR-r5c.stl` | 8 + 1 coupon | face down | none | chair colour |
| Bolt | `GBG-SP-BL-r5c.stl` | 8 + 2 coupon | z up | none | chair colour |
| Tell strip | `GBG-SP-TS-r5c.stl` | 8 + 1 coupon | flat | none | **orange** |
| Pin cap | `GBG-SP-PC-r5c.stl` | 0-16 | flat outer face down | none | chair colour |
| Depth piece D0-D3 × tilt | `GBG-SP-DP-{D0..D3}-{T0,T8A,T8B,T15A,T15B}-r5c.stl` | 2 per depth / tilt used | joint end down | hidden side | chair colour |
| Pad shell | `GBG-SP-PD-r5c.stl` | 2 | child side down | tree, child side only | chair colour |
| Clip ring | `GBG-SP-RG-r5c.stl` | 2 | on its bottom end | none | chair colour |
| Test coupon (**print first**) | `coupon/GBG-SP-CPN-*-r5c.stl` | 1 set | as the part it copies | as that part | as that part |
| Rod cutting gauge v2 (shared tool) | `../../headrest/stl/tools/rod_cutting_gauge_{base,lid}.stl` | 1 | flat | none | any PETG |

Why these orientations, the strength modifiers and the order: [`PRINT_GUIDE.md`](PRINT_GUIDE.md).

## Strength (mesh sweeps on the lane 61 export + hand models; ESTIMATES, untested)
| Item | Value | Bar | Source |
|---|---|---|---|
| Designed weak point | carbon tenon pins, 348 N lateral corner load at the pad | gives first | ACCEPTANCE B1 / B2 |
| Plug section, revolve sweep (all carriers) | 2.08 × the fuse load | ≥ 2.0 | `cad/l61/checks/plugsweep_l61.log` (negative control red) |
| Plug section, linear / HI carriers | 1.92 / 2.08 × | ≥ 2.0 (linear: deviation, inherent at the latch zone) | `plugsweep_LIN_l61.log`, `plugsweep_HI_l61.log` |
| Carbon pin skin | 1.50 mm | ≥ 1.5 | `carbonskin_l61.log` |
| Hot car (60 °C) | PETG margins fall about 3×, the carbon fuse does not: the plastic gives first | – | deviation 3 |

The load tests (5c.T1: 600 N, or 300 N at 60 °C; C-PULL: a full carrier to 348 N with the pins out) decide; see the test plan.

## Fits and tolerances (constants in `featurescript/gbg_sidepad_r5c.fs`; set from the coupon's ladders)
| Fit | Value | Check with |
|---|---|---|
| Plug in the socket | 17 × 90 plug + 0.35 | coupon ladder P / bands B |
| Bolt in its channel | 0.10 / 0.15 / 0.20 | coupon ladder C |
| Bolt pocket front (wobble) | 0.15 / 0.20 / 0.30 | coupon ladder K |
| Button webs in their slots | 0.2 / 0.3 / 0.4 | coupon ladder W |
| Trim ring on the carrier | seat clearance 0.15, 0.5 gap to the cap on the face, 2 snap legs (strain about 1.1 %, ESTIMATE) | coupon C-HOOK |
| M3 nuts in the plug, M5 nuts | pockets with 2 crush ribs (0.15): press once | first print |
| Springs | stop sleeves L 16.5 (bolt) / L 14.3 (button): k 0.055-0.067 N/mm | coupon spring fixture |

The tightest gauge that still slides freely sets each value; feed it back into the FS before printing a carrier set.

## Hardware (home stock + bought; full list and quantities in the BOM)
| Per carrier | Item | Where |
|---|---|---|
| 3 | **Spring Lee CI 012EG 13 M** (BOUGHT; 24 + 10 for the coupon) | 1 bolt + 2 button |
| 4 | **Carbon rod Ø2 cut to 22** (BOUGHT, about 1 m incl. 8 spares) | tenon ↔ arm, bonded with high-Tg epoxy (Tg > 80 °C) |
| 2 + 2 nuts | **M3 × 20 DIN 7991** + M3 nut (STOCK; optional static pins) | parent side, into the plug's captive nuts |
| per side 1 + 1 | **M5 × 12 DIN 7991** + M5 nut (STOCK) | tenon ↔ depth piece |
| per side 1 + 1 | **M5 × 12 DIN 7991** + M5 nut (STOCK) | pad ↔ depth piece, from the child side |
| – | Dry PTFE spray (only if the coupon's dry press is > 12 N), 20 mm foam, 3 mm neoprene (BOUGHT unless in stock) | – |

Cut the Ø2 pins in the **SP-2 22** lane of the shared rod cutting gauge v2 (`../headrest/generator/rod_cutting_gauge.py`,
constant `SIDEPAD_PIN2_L`). Wear an FFP3 mask, goggles and gloves when cutting carbon.

## Files
| Path | What |
|---|---|
| `featurescript/gbg_sidepad_r5c.fs` | The FeatureScript (source of truth): `gbgSidePadWingBase` / `gbgSidePadWingLite` (the wing reprint) and `gbgSidePadX` (the kit, its check modes and the test coupon). r5b kept as `gbg_sidepad_r5.fs`, v1.1 as `gbg_sidepad_v1.fs`. |
| `featurescript/mk_kitps.sh` + `gbg_sidepad_r5c_kitps.fs.tail` | Make the Onshape FS-kit text: the FS + a `ChairPS` import of the Wing Part Studio + the `gbgChairImport` feature. |
| `PRINT_GUIDE.md` | Print, assembly, coupon tests. |
| `viewer/review_r5c/BOM_r5c.md` | Bill of materials (per carrier / side / kit; BOUGHT / STOCK flags). |
| `viewer/review_r5c/ACCEPTANCE.md` | Every requirement with its evidence (lane by lane). |
| `viewer/review_r5c/cad/` | CAD lane records: `STATE.md` (current state), `LANES.md` (lane index + the standing check battery `l30/run_all.sh`, `l15/checks.sh`), lane folders with logs, check scripts and shots. |
| `release/` | Build pack + checklist PDFs and their sources (`release/build.py`, `--check` lists what is still open). |
| `review/` | Key images for the build pack. |
| `stl/` | Print files by part number (empty until the final CAD; names in `stl/README.md`). |
| `ROUND5_PLAN.md`, `REVIEW.md` | The round 5 plan and the review history (owner decisions D-sp-001..023 are cited in ACCEPTANCE / STATE). |

## CAD (Onshape)
Chair doc **GbG_chair_forth** (`3dffc9f60676d33d64824a88`), branch **`sidepads-r5c-main`** (made from Main V16, workspace
`172aae6225c9c035b9333e12`). It only **adds** side-pad tabs (Main's tabs are only renamed and filed in folders), so merging it
into Main leaves Main's chair Part Studio, its features and its assemblies untouched. The chain is one-way and pinned:
- **Wing r5c** Part Studio: a Derived of Main V16 Part Studio 1 (the 7 chair parts near the wings) + `gbgSidePadWingBase` +
  `gbgSidePadWingLite` = the wing reprints.
- **Side pads – FS kit r5c** (Feature Studio): the FS-kit text from `mk_kitps.sh`, importing the Wing PS at a pinned microversion.
- **Side pads – Kit r5c** (Part Studio): one side set of the kit on the chair (49 parts: L + R kits, 2 trim rings, pins, springs).
- **Side pads – Carriers r5c** (Part Studio): all 8 carriers + their carbon pins.
- **Side pads – Review r5c** (assembly): chair + wings + kit, left kit latched, right kit 70 mm out.
- The old branch `sidepads-r5c-x` is a frozen archive (its Part Studio 1 no longer loads) and is never merged.
- Version **"r5c X"**: not saved yet (after the lane 62 fixes; see `MERGE_CHECKLIST.md` in the merge-prep branch).

## r5c review (what was checked, on the lane 61 export; ACCEPTANCE "lane 61")
- Kit PS 0 errors, `gbgKitErr` empty; the only warning is the Finish report (named low-radius fallbacks).
- Drop-in: the button + bolt pair drops into the socket (worst 0.024 mm³, control red); latch pair drop-in 0.000.
- The tell: 0 rays latched, 20 pressed. The button follows the bolt both ways.
- Pinch: closing gaps outside the mouth 0 mm²; the trim ring gap never closes (min 0.40).
- |x| max 162.07 (≤ 165, the chair's arm rests). D3b: the child-side face equals the original wing (0.0000).
- Plug sweep 2.08 × the fuse (control red); carbon skin 1.50.
- Carrier and bolt in the lean wing: overlap 0.024 mm³ (carrier), 0 (bolt, nuts, springs).

## Before this can drop "pre-first-print"
- [ ] Lane 62: the 4 rib-front edges at R1 (t' -14.7, reachable kit-off) to R1.5 or an owner OK; the C2 button's 2 unsupported
      down-faces (coupon or tweak).
- [ ] Owner rulings: the 9.5 trim ring (vs 5.5) and no snap arms; the arm rest gap 7.5-7.8 on all 8 carriers.
- [ ] Save the Onshape version "r5c X", export the STLs into `stl/` (incl. the coupon), slice them, fill the build pack
      (`python3 release/build.py --check` must pass).
- [ ] Weigh 2 stock springs (test 0), then print the **coupon** and pass its tests (ladders, C-PRESS ≤ 12 N target, C-RET /
      C-RELATCH, C-HOOK 500 cycles + 24 h at 60 °C, C-SPR).
- [ ] Print one wing + one carrier set: C-PULL to 348 N with the pins out; load tests 5c.T1 / T2.
- [ ] PT/OT fitting on a real child: height (H1-H6), depth piece, foam.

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
