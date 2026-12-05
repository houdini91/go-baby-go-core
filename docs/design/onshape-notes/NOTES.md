# GoBabyGo: chair add-on project, working notes

Last updated: 2026-11-10

## Ground rules
- **The chair document is a REFERENCE. Never edit it.** Read it only. Build add-ons in a separate document or branch.
- Onshape FeatureScript MCP: the personal allocation is **2,500 requests/yr** with no overage. `test_featurescript`, `test_feature` and `create_geometry` run in a **server-side scratch Part Studio**, not in the chair document. They can't see chair geometry, so chair interface dimensions must be copied into the add-on code by hand (see below).
- I read the chair through the Onshape web API (GET only) with the user's browser session. That doesn't touch the MCP allocation.

## Target product: GbG_chair_forth
- URL: https://cad.onshape.com/documents/3dffc9f60676d33d64824a88/w/3d276fb6f4dce01d51b1413f/e/1c89007ad952836e45a389e2
- Elements: Part Studio 1 (9 parts, 230 features), Assembly 1 (**empty**), BOM.
- Versions: Start (2025-11-17), V1 to V8 (V8 is 2025-11-24). Last modified 2025-12-08. The document is public.
- Image: chair_iso.png

A 3D-printed, modular, bolt-together **adaptive child seat insert** that sits in the ride-on car. Overall size is about 339 W × 241 D × 394 H mm. Z is up, -Y is the front, and the seat is mirrored about X=0.

| Part | Size (X×Y×Z mm) | Role |
|---|---|---|
| base | 185×213×166 | Seat pan and lower back. Car-mount holes. |
| left/right_arm_rest | 109×226×198 | Side bolsters / armrests with angled lap-belt slots |
| mid_back | 184×32×136 | Back segment with a shoulder-strap slot |
| top_back | 185×32×122 | Top back segment with a shoulder-strap slot |
| left/right_wing | 101×80×219 | Head and trunk lateral wings with vertical slots |
| support_left/right_wing | 30×53×36 | Wing brackets |

**Fasteners:** M3 throughout. Holes are Ø3.3 with Ø6.5 counterbore, plus hex `Nut Pocket` features (a custom FS) and `printedHole` features. These match the core kit's M3 standard.

### Chair interfaces an add-on can attach to (measured from the B-rep; units mm, chair origin)
| Interface | Location | Spec |
|---|---|---|
| **Car mount, seat pan** | base, holes along Z | 4× Ø6.3 with Ø20 counterbore at (±45, 54) and (±45, −33), a rectangle 90 × 87. Plus 1× Ø6.3 at (0, 34). M6. |
| **Front-center M3 row** | base, seat-pan front, along Z | **3× M3 (Ø3.3) at x=0, y = −45 / −60 / −75 (15 mm pitch), with nut pockets.** No part currently uses it. |
| Base side holes | outer walls, along X | Ø5.3 (M5) at x=±169, y = −76 and 37, z ≈ 10 |
| Back M3 joints | mid_back/top_back/base along Y | M3 at x = −35/0/35, z = 158 and z = 279. Structural joints between back segments. |
| **Back M5 holes** | mid_back z=231 (x=±30); top_back z=296 (x=±30) and z=373 (x = −37/0/37) | Ø5.3 through the back, teardrop/keyhole shaped. Rear-accessory mount points. |
| Wing pivot | wings at (±125, ~78, 228/261) | Ø5.3 with Ø15 counterbore (M5) |
| Wing ↔ back column | x=±63, z = 47…366, 40 mm pitch | M3. Arm rests and wings bolt to the back here. |
| Belt slots | arm rests: 2 angled (~45°) per side, ~80 mm long | Lap belt. **This matches the kit's 8 cm belts and tri-glides.** |
| | back: 2 horizontal rounded slots, ~90 × 15 | Shoulder harness pass-through at 2 heights |
| | wings and arm rests: vertical slots | Chest/head straps |
(Slot sizes are estimated from screenshots; the hole data is exact.)

## Core kit (go-baby-go-core). Measurements are in stl_survey.txt.
Standards: **20 mm PVC**, M3 or zip ties, PETG, 8 cm belts. The repo has only STLs and no CAD source.
- belt/: screw mount and tri-glide (8 cm), low-profile snap-in mount and cap
- buttons/stabilized_round/: 65 mm stabilized button family, PVC 20 mm H/V connectors, PVC head mount at 17° and 22°
- core/: pedal-to-jack adaptor case (90×68×16) and its PCB
- mounts/: 3.5 mm jack mount, Logitech adaptive button mounts
- pvc/: 20 mm hinge, brace, 1- and 2-legged holders, vertical connector

Other repos: go-baby-go-remote and go-baby-go-research cover RF reverse engineering of weelye TX20 and RX23/57/75/7 remotes for parent-override dual control. That's electronics and isn't part of the CAD chain.

## How it all chains together
car ← (M6 4-hole) ← **chair base** ← arm rests / back / wings (M3) ← **belts** (core kit 8 cm, through slots)
child input: **button** (kit 65 mm or Logitech) → **mount** → **PVC 20 mm arm** → ??? → chair/car; and button → 3.5 mm jack → **pedal-to-jack adaptor** → car pedal harness.

**The gap:** nothing in the kit attaches to the chair. PVC arms, button mounts and head mounts have no chair-side anchor.

## Missing add-ons (candidates)
| # | Add-on | Chair interface | Effort |
|---|---|---|---|
| 1 | **Pommel / abduction block** (keeps hips apart, stops sliding forward) | front-center 3× M3 row, already there | **Lowest.** One part, 3 bolts, no mating with other kit parts |
| 2 | **Chair→PVC 20 mm adapter** that bolts to the back M5 holes or base side M5 holes | back M5 / base side M5 | Low. Makes the whole kit (head mounts, button arms, lap board) work with the chair |
| 3 | Armrest button/switch mount, for the 65 mm button or Logitech | needs a clamp or new holes on the armrest | Medium |
| 4 | Lap tray / lap board | armrest tops or PVC | Medium |
| 5 | Headrest pad / occipital support between wings | top_back M5 ×3 | Medium |
| 6 | Chest / lateral trunk pads | wing slots | Medium |
| 7 | Footrest / foot plate | base side M5 + PVC | Medium–high (depends on the car) |
| 8 | Car-specific seat adapter plate | base M6 4-hole | Per car model |

## Recommendation: first add-on = **Pommel / abduction block**
- The interface already exists in the chair (3 M3 holes with nut pockets, 15 mm pitch, centerline front) and nothing uses it yet.
- It's a single printed part, fully parametric in FeatureScript (width, height, length, rounding, hole pitch), and testable with `test_feature` and `create_geometry` without the chair geometry.
- Runner-up: the chair→PVC 20 mm adapter, which has the biggest payoff because it unlocks the whole kit.
- **Open questions for Mikey:** what are the front 3× M3 holes for, if not a pommel? Is a pommel wanted, and at what size range (child age or hip width)?

## Design rules (from Mikey, 2026-11-10)
Priority order: easy to print → not pointy → flowing → functional → pretty.
Concretely: flat bed face, no supports (overhang ≤45°, only small bridges), large fillets on all exposed edges, a 0.6 mm chamfer on the bed edge, no fastener heads or holes on child-contact surfaces, everything parametric.

## Add-on 1: Pommel, v0.1 (addons/pommel/gbg_pommel.fs)
- Shape: a loft from a 58×38 stadium at the bed to a 40×26 stadium at 50 mm height. The top leans 4 mm toward the rear. The top is domed with an R11.7 fillet, so there are no edges or points. The bed edge has a 0.6 mm chamfer.
- Mounting: 3 captive M3 nut pockets (5.7 AF, 2.8 deep) plus Ø3.3 blind holes 12 mm deep at 15 mm pitch, opening on the bed face. Bolts come up from under the seat pan, with the socket heads sitting in the chair's existing nut pockets. **The top surface is clean.**
- Printability: walls lean inward, so there's no overhang. The only downward faces are the 5.7 mm nut and 3.3 mm hole ceilings, which bridge fine.
- Guard checks in the feature: top must be smaller than base, holes must fit, and the bolt hole must not break into the dome.
- **Tested** with test_feature (lib 3112): 1 solid body, 37.9 × 57.8 × 50.0 mm, 65.6 cm³, 41 faces.
- Assumptions to confirm: (a) the front 3× M3 row is meant for something like this; (b) the seat pan under those holes is accessible from below and its thickness plus 12 mm suits a standard M3 bolt length (pan thickness not measured yet); (c) size suits the target child.

## Chair measurements at the pommel (ray-cast on the chair's tessellation, read-only)
- The seat pan is flat and solid, **20 mm thick** (z 0→20), flat for x ±110, then curving up into the armrests (z 23 at x=120, z 38 at x=140).
- Pan front edge: full height until y ≈ −80, then rounding down (16 mm at y=−90). → Pommel front kept at **chair y = −84**.
- The pommel holes at y −45/−60/−75 have **2.4 mm deep hex nut pockets on the pan underside** (Mikey confirmed the holes are for the pommel).
- Inner seat width at y=−60: **250 mm** at z=25, 282 at z=40, 293 at z=60, 295 at z=90. At y=−80 it's 263 at z=25, 307 at z=60.
- Backrest front surface at x=0: y≈81 (z=30) to y≈99 (z=100). **Seat depth is about 175 mm** (front edge to backrest).

## Pommel v0.2: age × leg-need presets (all tested in one run, each 1 solid body)
Age sets length and height. Need sets width and taper. Abduction is wider at the knee (front). Bolts: **3× M3×25 DIN 7984 low-head**, from under the pan into captive nuts in the pommel.
| Age \ Need | Anti-slide | Alignment | Abduction |
|---|---|---|---|
| 1–2 y | 30×60×30 mm, 36 cm³ | 40×60×40, 58 cm³ | 55×60×46, 88 cm³ |
| 3–4 y | 34×70×38, 60 cm³ | 46×70×50, 96 cm³ | 63×70×57, 144 cm³ |
| 5–6 y | 39×80×45, 92 cm³ | 52×80×60, 147 cm³ | 71×80×69, 223 cm³ |
(W × L × H above the seat. Volume is solid; actual filament use depends on infill.)
Space check: the widest (71 mm) leaves about 90 mm per leg at pan level in a 250 mm seat.
**These numbers are starting estimates and need validating with a PT/OT and real children before release.** There's also a "Custom size" mode.
FS lesson: the param IDs `need`/`length` broke parsing. Saved in the MCP notes doc "FeatureScript MCP Notes" (eb31ce877e5780dfa73c16dc).

## End-to-end demo (2026-11-11)
- Onshape doc (PUBLIC, approved by Mikey): "GbG Pommel add-on (for GbG_chair_forth)"
  https://cad.onshape.com/documents/344bce461e4ccbed87302a1e/w/62132d6ef4b9aa9577c61579
  - Feature Studio "GbG Pommel (FeatureScript)" (eid 77f80739dbc29231d29aff55): v0.4 code, put_featurescript reported no errors
  - Part Studio 1: "GbG Pommel 1" = 34A, Place on chair = on
  - Assembly 1: pommel_34A plus GbG_chair_forth **V8** (read-only version reference). V8 is 89 changes behind the workspace I measured and has only the left-side parts. The chair doc was NOT edited and NO version was created in it.
- Gallery of all 6 sizes: MCP create_geometry scratch workspace (doc 49780d04fd1aecd3945f9c70, "FeatureScript MCP Wo...", created by the MCP server, public). Renders saved in addons/pommel/mcp-onshape-blob-*.png.
- Fit vs the CURRENT chair workspace (browser raycast on Onshape tessellation): 0 collisions over 2,537 interior samples. The pommel bottom sits at z = 20 (pan top). For 34A, 20 cm² of the 67.8 cm² base rests on the pan (29%) and the rest reaches over the front edge toward the knees (y −88 to −158), by design. Cantilevered on 3× M3, so test knee side-load on the first print.
- Browser-side printability for 34A: the only >45° downward faces are the 0.6 mm text-deboss ceilings (43 mm²).
- 12A local check (print/stl/gbg_pommel_12A.stl, from Onshape tessellation at 0.05 mm chord): watertight, 1 body, 54.8×83.8×64.5 mm, 131 cm³, overhangs only text bridges (≤5.8 mm span at z 0.6). Sharp edges are only at z ≤ 10 (bed chamfer, text, counterbore floor hidden under the bolt head); every child-contact surface is smooth.
- 12A slice on P1S, PETG, no supports, 3 walls, 15% infill: **0.28 mm → 1.18 h, 47 g**; 0.20 mm → 1.37 h, 47 g.
- Chrome blocked the remaining 5 STL downloads ("multiple downloads" site permission). Pending user Allow.
- Tooling gotchas: browser-session POSTs to /api return 401 (use UI or MCP); STL export redirects cross-origin (build STL from /tessellatedfaces instead); Chrome screenshots time out when the window is hidden.

## v0.5 (2026-11-11), after Mikey's review: "why so big", "structurally nothing holds it"
- v0.4 was wrong: it copied stationary-seating pommels (Etac/R82), used my own "80% buttock-knee reach" rule, and covered ages up to 6, so it cantilevered 40–137 mm past the seat on 3× M3 bolts.
- v0.5: ages 2–3 / 4–5 only. 4 presets 23A/23B/45A/45B (40–58 W × 58–66 L × 44–51 H mm, 46–92 cm³). Front at chair y −86, the measured last flat point of the pan (flat to −86, 19.87 at −87, 16 at −90). Near-vertical front face keeps the front counterbore wall.
- Checked 23A in Onshape against the CURRENT chair workspace: 0 collisions (2,652 samples), **100% of the base on the pan**, y −86..−28. Hidden behind the armrest in side view.
- Structural rule (Mikey): anything that must reach past the pan needs a support pipe into the chair skeleton (through-back/seat pipe channels; one channel is visible in the pan at y≈−20, z 8–13), not a cantilever.
- Open: the "modular stationary chair product" Mikey mentioned isn't in any README or repo I can see. Ask for its name; it's the sizing reference for future add-ons.

## Panel review of v0.5 (2026-11-11): see research/pommel_panel_review.md
v0.5 fits the CAD but sits on the proximal thigh, near the groin. The knees are 58–177 mm past the pan edge. Next: v0.6 = forward knee wedge on a 20 mm steel tube under the pan, adjustable and quick-release. Awaiting Mikey's go-ahead on direction and hardware.

## v0.6 knee pommel on PVC (2026-11-11)
- Onshape: Feature Studio "GbG Knee Pommel PVC v0.6" (eid c65b57ceba767769751890d1). In Part Studio 1, feature "GbG Knee Pommel (PVC)" is at K23A, step 0, pipes shown. The v0.5 feature is SUPPRESSED, not deleted. Version "v0.5 on-pan pommel (pre panel review)" was saved first.
- Assembly 1: the v0.6 parts were inserted at the origin. The old pommel_23A instance is suppressed.
- Source: addons/pommel/gbg_knee_pommel.fs. The v0.5 source is kept as gbg_pommel_v05.fs.
- Self-test: all 8 combinations (K23A/K23B/K45A/K45B × step −2/+2) build. Every part is 1 body.
  - Blocks are 80–121 W × 70 L × 115–128 H mm (incl. the foot), 478–887 cm³ solid.
  - Carrier is 140×154×30 mm, 528 cm³ solid.
  - PVC pipes: 2× 312 mm (2–3 y) / 357 mm (4–5 y).
- Chair skeleton check: the current chair has NO 20 mm pipe holes. Only 10 mm cross holes at the armrest front (y −85, z 15, along X and vertical at x ±160), 15 mm holes in the wings, and Ø10 counterbores in the back. Mikey's "skeleton pipes" aren't in this model.
- Screenshots: addons/pommel/v06_knee_pvc_side.png, v06_knee_pvc_iso.png

## Concepts after the "too chunky / chair tilts" review (2026-11-11)
Mikey: v0.6 is too chunky and too long. The chair sometimes TILTS, so the underside holds a tilt mechanism: nothing under the chair, no seat raise. Screws are OK. Mikey suggested a 10 mm carbon rod, with only the pommel re-printed per size.
Concept page: https://claude.ai/artifact/VGywFrJ6o8AcPU8HjSvdiN (source addons/pommel/concepts/index.html, generator tools/concepts_page.py)
- A: carbon spine (1× 10 mm rod) on a front-lip clamp (4 mm plate, 3× M3, plus 2–4 screws into the pan front face)
- B: 2× 10 mm carbon rods across the front, on side straps using the existing M5 side bolts (x ±169, y −76 / +37)
- C: soft knee spacer
- D: v0.6 for comparison (rejected)
Note: the Ø10 cylinders on the armrests (y −85) are probably edge fillets, not rod holes. Unverified.

## v0.7 direction (2026-11-11): Mikey picked concept A, with the rod going INTO the chair
Sketches: https://claude.ai/artifact/6gwZjcStkvBNL2n51P3NiX (addons/pommel/concepts_v07/index.html, tools/concepts2_page.py)
- Rod: 10 mm SOLID pultruded carbon. Short ~130 (60 in the pan + 70 out), long ~215 (60 + 155).
- Socket options:
  1. One centre bore, pinned by the 3 M3 bolts (drilled rod).
  2. Two bores at x ±15 beside the bolt row (my pick).
  3. No-drill lip clamp.
- Product: an always-fitted thin base (≤4 mm on the pan, flowing into a nose collar at the lip), then either a short pommel (S) docked to the nose, or extension sleeve + knee pommel (K23/K45). One pin each.
- Open: is the pan solid/high-infill at the front? Can sockets be added to the chair model (needs Mikey's OK)?

## v0.7 design sketch (2026-11-11): awaiting Mikey's approval
https://claude.ai/artifact/CzfBjcZDi8T8BAnku9mGxe (addons/pommel/design_v07/index.html, tools/design_v07_page.py)
Mikey: the chair is OUR model, we can edit it (supersedes "read-only"). Plan: do it on an Onshape branch of the chair doc.
- Chair: slot 24 W × 10 H × 60 D in the pan front (z 5–15, 5 mm walls), plus 2× Ø6.2 × 60 rod bores at x ±22, z 10. Countersink the 3 M3 holes on top; fill the old nut pockets underneath.
- Pommels: tongue 23.4 × 9.4 × 58 with 3 M3 nut pockets, held by 3× M3×12 countersunk from the top.
  - Short S23A/B: one printed part, no rod.
  - Long K23A/B and K45A/B: 56 W neck below the seat line, plus 2× Ø6 solid carbon rods (155 / 200 mm) trapped between the chair bores and the blind channels.
- Rejected: M8 bolts ("huge, heavy, overkill"); a 14 mm slot (3 mm walls too weak).

## v0.7b (2026-11-11): saddle + 90° hook + triangle bracing (replaces the slot/tongue)
Mikey feared the plain-plastic tongue would snap (agreed: SF ~1.3 at an adult push, layers fail in twist). Mikey liked the on-top-of-the-chair wedge and suggested triangles.
Sketch: https://claude.ai/artifact/Lmma4qF9vjk3QpGUG139D7 (addons/pommel/design_v07b/index.html, tools/design_v07b_page.py)
- Saddle: a plan triangle, 30 W at the rear bolt (u 36) to 80 W at the lip. Flush (3–4 mm) at the rear, ~10 mm at the lip. It hooks 90° down the pan front face to z 0. Held by the 3 existing M3 (longer, M3×20–25) into the EXISTING nut pockets.
- Short: one part. A brace triangle from the hook foot to the pommel front puts downward pushes in compression.
- Long: same saddle, plus 2× Ø6 carbon rods at x ±12, z 8, going 57 mm into the pan front, with a neck about 36 W.
- Optional chair change (branch): 3 mm triangle recess on the top and front face, plus 2× Ø6.2 × 57 bores.
- Long pommel retention (Mikey: "can't be loose on the pipe"):
  - One print, about 215 mm (fits the P1S).
  - Rod channels have 3 crush ribs each (press fit).
  - A horizontal slit runs through both rod centres (z 8), with one vertical M3 pinch bolt at x 0 that clamps both rods.
  - The rods slip-fit into the chair bores and are trapped once the 3 seat bolts are in.
  - Neck section is 36 W × 23 H.
  - The side view is now drawn as one continuous part.

## v0.7 implemented (2026-11-11)
- Chair doc: version "V9 before pommel mount" (13bcfa9c0e053f1c98841afb) on Main. Branch workspace "pommel-mount" (w 8699111799d770e622df601a).
  - Feature Studio "GbG Pommel Mount" (e 88d71b80df1e814042ba7434).
  - Feature "GbG Pommel Mount (chair) 1" added at the end of Part Studio 1 on the branch.
  - Main is untouched.
- Pommel doc: Feature Studio "GbG Pommel v0.7" (e 5c73e80b2192fa2bd62c3090). Part Studio 1 has the feature "GbG Pommel v0.7 1" (S23A, recess on). The v0.6 feature is suppressed.
- Change after Mikey's "thin ledge looks weak":
  - The recess is now 6 mm deep (floor z 14). The saddle is 7.5 mm thick at the rear bolt (1.5 proud of the seat) and about 16 at the edge.
  - Rods at z 7.
  - Hook inner corner is square into the recess (removes a 1.5 mm interference).
- Self-test (before the 6 mm change): all 6 sizes, recess and plain, each 1 body. 326–806 cm³ solid.
- Print orientation: upright on the z 0 bed face. The only overhang is the saddle underside (z 14, 57 mm long), which needs a support. Layers are horizontal, so the neck bends along its layers. TODO: move the size code off the supported face.
- Mikey has 6 mm rods at home. Material unknown. Channels are Ø6.4 with 3 × r0.5 ribs (0.3 mm interference). Chair holes Ø6.2. Print a fit coupon first.

## v0.7 finalized for first print (2026-11-12)
- Fits:
  - Chair rod holes Ø6.4, ending at y −33 (3 mm length slack), with lead-in.
  - Pommel channels Ø6.4. Crush ribs give 0.25 mm interference, in two 20 mm zones, ribs at −90/30/150°, with lead-in.
  - Constants CHAIR_BORE_D / ROD_CH_D / RIB_I / RIB_ZONE / BORE_END.
- Size code is now debossed on the bed face (y HF−6..−11).
- New "Print set" option: 6 sizes at x = 140·(i−2.5), plus the rod_fit_test bar at x 0, y 0..15.
- Feature info notice logs size, volume, area and bolt-top z.
- Uploaded:
  - pommel studio 5c73e80b… (put OK);
  - chair branch studio 88d71b80… (put OK). Branch Part Studio: the mount feature is OK. The 5 pre-existing errors (Sweep 3, Fillet 13/14/15/18) are also present in V9, so they are not caused by the mount.
- test_feature results (recess on):

  | Part | Size mm | Volume cm³ | Area cm² | Rods |
  |---|---|---|---|---|
  | S23A | 80×135×81 | 336 | 339 | — |
  | S23B | 105×135×81 | 467 | 405 | — |
  | K23A | 80×170×87 | 427 | 461 | 155 mm |
  | K23B | 105×170×87 | 587 | 543 | 155 mm |
  | K45A | 80×215×100 | 571 | 574 | 200 mm |
  | K45B | 125×215×100 | 816 | 689 | 200 mm |

  - All are 1 body. The fillet falls back to 1.5 mm.
  - Bolt head tops are at z 21.9 / 22.9 / 25.0.
- Print guide: print/PRINT_GUIDE_pommel_v07.md. PETG, 4 walls, gyroid 15%, tree supports on build plate only. Estimated 129–280 g, 4.5–10 h.
- Open:
  - Real slice: needs STL export, so the user exports.
  - Parts are heavy because they are solid to the bed under the neck. Lightening pockets are possible after the fit test.
  - The Onshape browser session expired on 2026-11-12, so the pommel Part Studio regen wasn't re-checked in the browser. test_feature passed.

## v0.7 round 2 (2026-11-12): comfort + printability
Mikey's asks: legs pushing on sharp sides, clean print with minimal support (an integral support is OK), teardrop holes.

- **Rounding.** Every convex edge the legs can touch now gets a 10 mm fillet, applied as one set. K45A only reaches 6.5 mm, whatever its width (tested 66–84 mm); the plain-chair S23A reaches 8 mm. Hidden recess faces get 1.5 mm. The bed edge gets a 1–2 mm chamfer at 45°, and the chamfer runs before the hidden fillets (in the other order it failed on K45A).
- **Groove fix.** The 10 mm rim fillet ate into the saddle walls below seat level. A filler now rebuilds the saddle footprint from z F to z 20 (seat level) after rounding, so the recess wall meets a flush seat surface.
- **Tried and reverted:** making the plan outline tangent at the pad corners. It made the rounding worse (4–10 mm) and every bed chamfer failed.
- **Teardrop holes.** `teardropY()` (45° peak pointing +Z) is used for:
  - the pommel rod channels;
  - the chair rod bores (this assumes the seat pan prints z-up);
  - the fit-test holes.
- **Integral support.** `withSupport`, print set only: 13 ribs (0.8 mm thick, 6.5 mm pitch) plus 3 cross ribs under the saddle tail. Top gap is 0.25 mm and the gap to the hook face is 0.8 mm. Each is a separate body named `pommel_<code>_support`, about 6.8 cm³ (about 8.6 g PETG).
- **Print set** is laid out at y −320 so it stays clear of the on-chair pommel. The fit test is at y −600.
- **Onshape.**
  - The pommel Part Studio has feature 1 set to K23A with rods, recess on (on-chair), and feature 2 "GbG Pommel v0.7 2" with print set on and recess on: 14 parts.
  - Chair branch: version "V10 pommel-mount: 6mm recess + teardrop rod holes".
  - Assembly 1: the old V8 and v0.6 instances are suppressed. Inserted and fixed: K23A plus 2 rods from Part Studio 1, and the chair Part Studio at V10 (whole).
- **test_feature results** (print set, recess on): every pommel builds as 1 body.

  | Part | Volume cm³ | Leg / hidden fillet / bed chamfer (mm) |
  |---|---|---|
  | S23A | 328 | 10 / 1.5 / 2 |
  | S23B | 460 | 10 / 1.5 / 1.5 |
  | K23A | 419 | 10 / 1.5 / 2 |
  | K23B | 579 | 10 / 1.5 / 1 |
  | K45A | 566 | 6.5 / 1 / 1.5 |
  | K45B | 805 | 10 / 1.5 / 1 |
- Body/measurement explainer (2026-11-12): tools/pommel_body_page.py -> addons/pommel/body_v07/index.html, artifact https://claude.ai/artifact/DYfr42ZHXEjDm94Hnmj3jo (side + top, 2y P5 with S23A, 5y P95 with K45A; groin keep-low rationale).
- go-baby-go-core branch feature/pommel-v0.7-pre-first-print (commit 10775c2, pushed 2026-11-12): models/seating/pommel + docs/pommel, marked PRE-FIRST-PRINT.
- Merged to go-baby-go-core main via PR #3 (merge 83eb435), 2026-11-12. Still PRE-FIRST-PRINT.

## v0.7 finish (2026-11-12)
- Chair: pommel-mount branch merged into Main (Mikey's OK). Version "V11 Main + pommel mount (pre-first-print)". Mount feature OK; the 5 pre-existing errors are unchanged.
- Pommel:
  - Built-in support is now optional (`integralSupport`, default off); use slicer tree supports instead.
  - Long sizes get a neck base 56 mm wide below seat level (`NECK_BASE_HW` 28, trapezoid up to z 12). Honest gain: about 10–15% strength, channel side wall 2.8 → ~8 mm. A neck infill modifier is recommended for the real strength gain.
  - Onshape version "v0.7 pre-first-print".
- STLs:
  - Chrome blocks Onshape downloads. Workaround: the page builds the STL from `/tessellatedfaces` and POSTs it to a localhost receiver (scratchpad recv.py on port 8766).
  - Files are in `print/stl/v07/`.
- Real slices (tools/slice_v07.sh, P1S PETG, 4 walls, gyroid 15%, tree supports on build plate only):
  - fit test: 12.9 g, 0.46 h;
  - S23A (today's chair): 113.7 g, 3.67 h with supports; 106.3 g, 2.99 h without.
- go-baby-go-core: PR #4 merged (STLs, guide, code).

- v0.7.1 (2026-11-12): neck base removed after Mikey: it didn't flow into the part and left a pointy edge at the bottom. Junction fillets only reached 2 mm or failed (K45A). Strength comes from a near-solid neck print instead. Onshape version "v0.7.1 pre-first-print (clean neck, no base)". go-baby-go-core PR #5 merged.

- v0.7.2 (2026-11-12): Mikey said the neck still looked skinny. Neck is now 46 mm wide (NECK_HW 23), with its top at z 30 (NECK_TOP), level with the hook lip and with no dip. Volumes: K23A 431, K23B 595, K45A 599, K45B 845 cm3. All are 1 body; leg rounding is 10 mm on all sizes (K45A included). Rough strength: about 2x. Onshape version "v0.7.2 pre-first-print (fuller neck 46x10)". go-baby-go-core PR #6 merged.

## Headrest scoping v0.1 (2026-11-12)
- Mikey's requirements:
  - Stability and reproducibility come first.
  - The head is heavy: design for ~150 N on the pad and ~20–25 Nm at the mount.
  - The pad must reach heads that don't touch the backrest (0–60 mm depth).
  - Provide 20 mm PVC sockets for the kit's head-button mount (pvc_head_mount 17/22°).
  - Chair changes only if really needed.
  - Anything goes (PVC, screws, magnets, cushions, TPU).
- Data:
  - NIST AnthroKids individuals.csv (scratchpad dl/). Sub-occipital pad centre is at chair z 391 (2y P5) to 533 (5y P95), i.e. 371–513 mm above the seat. Shoulders z 327–453. Head breadth 125–147.
  - Chair backrest top z 390 (370 above the seat).
  - Existing backrest holes: Ø10 at x ±30, z 231 and 296; Ø12 at the centre, z 279. What they hold is still to be checked.
  - The base has vertical Ø20 sockets at (±45, 54) and (45, −33).
- Research agent report: Stealth Niño / Etac pad sizes; sub-occipital cupping; no forehead straps; flip-down hardware for transfers; TPU gyroid cushions 95A ~5%; no GoBabyGo headrest builds found.
- Concepts A–J were scored. Top: B, E, J tied at 63, then D at 62 and A at 56. C and G fail stability.
- Refined: R1 rail + pinned carriage (recommended), R2 twin PVC posts, R3 fixed shells.
- Page: tools/headrest_concepts_page.py → addons/headrest/concepts_v01/index.html, artifact https://claude.ai/artifact/UQMvhmtmvwJo91P9nseUcN
- Headrest prior-art check (2026-11-12): Mikey remembers a nice printable headrest on Printables or MakerWorld; it isn't the TMT.
  - Not found: MakerWorld search for "wheelchair headrest", web searches for Printables / MakerWorld / bike-seat headrests, his repos and his past messages.
  - Printables blocks with a bot check.
  - Useful references: MakeGood 3D Toddler Mobility Trainer (MakerWorld 2066081, CC0/public domain) has a REV B headrest + headrest screw and foaming-TPU cushions (2 walls, 8% infill); remix "3DTMT Headrest with M8 Hardware"; Thomashilfen/Axkid Reha seats use 8–9-position one-hand headrest height adjustment.
  - Day-1 add-on list: the top backrest has 3 M5 holes meant for kit mounts.
- FOUND the headrest Mikey remembered: Testa Seat "Shell Adjustable Headrest Set" (testa-seat.com, Alexander Geht, Israel; 3D-printed floor/booster shell, 1,771 NIS; headrest from 259 NIS).
  - Construction: a long flat printed spine, anchored low with a knob at the shell base and a buckle strap to the shell back, plus a wrap-around printed cradle pad with foam lining. Height adjusts by knob in a slot; tilt by a second knob.
  - It is commercial, not open: take ideas, not geometry.
  - Added a prior-art section (with screenshots) to the headrest page (artifact v2).
- R1b added to the headrest page (artifact v3): the R1 rail design updated with the Testa ideas (long low spine bolted at both hole rows, wrap-around foam cradle, pinned tilt, 0/30/60 depth spacer, PVC sockets), keeping the pin height lock. Recommended.
- Headrest v0.1 page, artifact v4:
  - 3D mock-ups from tools/mock3d.py + tools/headrest_mocks.py, using real chair STLs fetched via /tessellatedfaces → localhost receiver into scratchpad chairmesh/. Options shown: R1b, R2, R3, SOFT sling.
  - Added a mechanism study; the rule is no friction-only joint in the load path.
  - R1b updated: spine 44×25 mm (300 N bump 200 mm above the bolts ≈ 13 MPa, SF ~3); spring index plunger (AliExpress ~$2–4) for height; printed serrated rosette joint + M6 knob for tilt.
  - R2 (PVC posts) demoted after Mikey's point: drilling PVC isn't repeatable and weakens it.
  - Extras (head strap, push-button mount) come after the mechanism.
- Headrest round 2 (artifact v5). Options:
  - A: two-part printed spine (anchor plate + rail, 50×30 mm) with a sliding sleeve holder (80 mm) and an index plunger.
  - B: car-headrest style, posts 26×20 mm in sleeves on a bracket.
  - C: fixed piece per size band.
  - D: soft sling on A.
- Forward reach: the printed top (cradle + neck) comes in 0/30/60 mm neck lengths (Mikey's idea), replacing the rosette tilt joint.
- Force path for A, big kid, 300 N knock (tools/headrest_mocks2.py renders):
  - tipping ~38 Nm, taken by the sleeve (~470 N end bearing); twist ~19 Nm;
  - the plunger takes vertical only (~100 N);
  - upper bolt row ~79 Nm. The spine bottom presses on the backrest (couple 136 mm), so ~290 N per bolt with 25 mm washers.
  - Spine 50×30 ≈ 11 MPa. Two parts because 465 mm doesn't fit the P1S bed.
  - B posts 16×14 would see 47 MPa, so 26×20 (14 MPa).
- Headrest option E chosen by Mikey (2026-11-12): one bolted piece, knobs, hole ladder. Concept pitch v0.1: https://claude.ai/artifact/VpUZKVsHfon9Gd34XqBJFu
  - Tools (venv in the session scratchpad: manifold3d, trimesh, numba, rtree):
    - tools/headrest_E_geom.py: solid geometry, chair coords
    - tools/headrest_E_render.py: renders + STLs
    - tools/zrender.py: numba z-buffer renderer
    - tools/headrest_E_drawings.py
    - tools/headrest_E_page.py
    - tools/slice_E.sh
  - Parts:
    - Rail: dovetail, 16.7° flanks, 0.25 gap, 4× M6 via the existing holes z 231/296 x ±30, 2 captive nylocks at u 70/120.
    - Bar: 276 mm, foot 32→26, body 22, 28 deep, 17-hole ladder at 12.5 pitch, 2× Ø6 carbon rods.
    - Neck: N0/N30/N60, clevis + arm 40×20.
    - Cradle: R86 shell 4 mm + 12 mm rims, ±70°, 4 windows, strap slots ±66°, button ears with 20 mm PVC sockets at R120.
  - Heights: 13 positions, pad centre 400–550 above the seat. N0 can't use holes 12–13; otherwise collision-free vs the chair mesh.
  - Slices (0.28 mm, no supports):
    - rail 1.0 h / 40 g
    - bar 2.9 h / 94 g
    - neck30 0.9 h / 34 g
    - cradle 3.5 h / 121 g
    - total ≈ 8.3 h / 288 g
    - fit test 1.0 h / 27 g
  - STLs in print/stl/headrest_E_v01/.
  - Open checks:
    - what the backrest Ø10 holes hold today;
    - space behind the chair;
    - whether the kit button holder fits a 20 mm stub;
    - cradle wings (~16 MPa at 100 N) to watch in the load test.
- Headrest E v0.2 "stack" (artifact v2, same link). Replaces the v0.1 rail+bar after Mikey's feedback:
  - The chair back sits against the car wall up to about 2/3 of its height.
  - Use the designed mounts.
  - Print extenders, not a long bar.
  - Lego joints.
  - Snap-on button clip.
  - No diagonal prints.
- Corrections to my notes:
  - The rear holes are M5 (Ø5.3), not Ø10.
  - The designated top row is z 373, x −37/0/37.
  - The backrest top is 20.5 mm thick (y 123.5–144).
- Parts (tools/headrest_E2_geom.py, _render.py, _drawings.py, _page.py; STLs in print/stl/headrest_E_v02/):
  - Cap: over the top edge, 3× M5 at z 373 clamped front/back. Pedestal 42 × 22 behind the backrest, z 325–396.
  - Extender: H 25–150.
  - Neck: N0/30/60, with a vertical dovetail slot.
  - Cradle: rail drops into the slot, M4 lock; strap slots at ±54°.
  - Clip: either wing, 20 mm PVC socket.
- Joint: tenon 32×12×18, gap 0.3. 2× Ø8 carbon rods continuous through the stack. M5 star knob into a nut trapped in the tenon.
- Heights: pad centre 405–555 above the seat in 25 mm steps. Rod length = 81 + H.
- Collisions: clean, except N0 with H0.
- Slices (0.28 mm, no supports):
  - cap 1.8 h
  - ext 0.6–2.2 h
  - neck 0.7–1.1 h
  - cradle 2.0 h
  - clip 1.1 h
  - typical full set ≈ 5.8 h
- Alternatives priced: carbon tube 20×18 (~$11/500 mm, compatible with the kit's 20 mm PVC), Al square 20×20×2, Al flat 40×8.
- Headrest E v0.2.1 / v0.2.2:
  - Cap front lip cut to a 12 mm hook; large washers + acorn nuts on the seat side spread the bolt load.
  - Push button: integral dovetail slot on each wing (63°) + slide-in mount with 1 M4 (0.7 h).
  - Option B (socket printed into top_back):
    - top_back is printed upright (teardrop holes point +z), so the socket grows in the same layers.
    - 30° gusset; foot ±23 keeps the z 296 holes free; covers only the centre z 373 hole.
    - Slices: top_back 4.55 h / 146 g → 5.46 h / 172 g with the socket (cap was 1.6 h).
    - STLs: print/stl/headrest_E_v02/chair_top_back_{original,with_socket}.stl.
  - The shared limit for A and B is top_back's joint to mid_back (3× M3, z 279): ~90 Nm at a 300 N knock with H150. Check it in the load test.
- Headrest E v0.3 (tools/headrest_E3_*.py; STLs in print/stl/headrest_E_v03/):
  - Socket inside the backrest top (solid 20.5 mm there): 12×12×12 tenon + 2× Ø8 rods at x ±13, y 133.75, 60 mm deep; M5 knob from behind. Nothing behind the chair but the knobs.
  - Column 40 × 20.5.
  - Neck flares into a curved yoke (±38°) with a groove. The oval cradle (ELL 1.28) has a curved tongue + 3× M3 into nuts under the foam.
  - Occipital lip 8 mm. Rims 18, shell 5. Wing ~10/16 MPa at 150/250 N.
  - Tilt block 0/8/15° (reversible). Button mount: pad + groove + 2× M3, rod 0/20/40°, splay 10°.
  - Slices:
    - top_back with socket 4.84 h (orig 4.55)
    - ext 0.5–2.1 h
    - neck 1.0–2.4 h
    - cradle 3.2 h
    - tilt 0.65 h
    - mount 0.68 h
  - The bolt-on cap was dropped: swap top_back on existing chairs.
- Headrest E v0.3.1 (artifact v6):
  - Column 60 × 28.5: two posts (x ±10..30) + rungs + end plates, printed on its side. ~10 MPa plastic-only at 54 Nm.
  - Joints:
    - printed key 12×12×24;
    - heel 14→4 mm, 36 long, seats on the part below or on a flat pad built into the backrest (x ±32, z 350–390);
    - M5 knob through the heel into a captive nut in the part below, 18 mm below the joint;
    - fit clearances 0.2.
  - Button mount:
    - cold-shoe T-slot boss on each wing + 1 M3 lock;
    - base with a 36-tooth Hirth ring (10°, 20% backlash) and an M5 knob from below;
    - head holds a horizontal 20 mm rod in a blind socket with 2 wood-screw pilots (kit style);
    - yaw −20..+10.
  - Foam: 6 strap slots 22×3.5 + 6 zip-tie hole pairs.
  - Rules: N0 needs ≥ Ext-25; tilting back needs ≥ Ext-25.
  - Slices:
    - top_back + socket 5.1 h
    - ext25/75/150: 0.95/1.6/2.7 h
    - neck0/30/60: 1.7/2.4/3.1 h
    - cradle 3.4 h
    - key 0.2 h
    - button base + head 1.3 h
    - typical full set ≈ 7 h
  - Mikey's design rules from this round: every joint locates by shape (slides/fits snugly) and screws only tighten; standard screws only (M5 knobs, M3, kit wood screws); plastic must carry the load, rods are backup.
- Headrest E v0.4 (simplified after Mikey's review; tools/headrest_E4_*.py; STLs in print/stl/headrest_E_v04/):
  - Receiver in top_back: 45 mm socket, 6 mm walls, gusset down the back; 2× M5 through-bolts clamp the mast.
  - One mast per child (column 56×26 + yoke), printed on its back, following the 4.6° recline.
    - Pad on the backrest line at reach 0. Reach −15/0/+20/+40; heights H0–H125 (pad 436–560 above the seat).
    - 3 Ø8 rods in a triangle as backup. Everything rounded (rrbox, rounded yoke ends).
  - Cradle sits on top of the mast (yoke on its lower half, rim pocket in the web).
  - Hand numbers: plastic ~9–14 MPa at 57 Nm (~3×); socket bearing ~2.3 MPa.
  - Slices:
    - mast 1.8–3.4 h
    - cradle 3.4 h
    - top_back + receiver 5.2 h
  - Mikey's rules: everything rounded (no points); bulky, strong, screwed-tight joints; plastic carries the load.
  - Open: the top/mid backrest M3 joint in the load test.
- Headrest E v0.4.1 (artifact v8):
  - Saddle foot ±56 on the flat top edge (the edge is flat at z 390 to ±64; wings start at x 60) + rounded A-frame gussets + bigger yoke braces.
  - A 250 N side bash at H125 gives ~48 Nm → ~480 N pressing down on the backrest top.
  - Rods run the full column. The front pair go 53 mm into the solid backrest below the socket (z 292); the rear rod stops at the socket floor.
  - Rod sets per mast: H0 108/108/65 … H125 233/233/190.
  - Button mount T-slot sunk into the wing; the mount hugs the wing, ~15 mm closer. Angles −10/−5/0.
  - Reach set −15/0/+15/+30/+45; default for most children 0..+15 (estimate; to be measured).
  - Slices:
    - mast H0/H75/H125: 2.1/3.5/4.3 h
    - cradle 3.4 h
    - mount 0.8 h
- Headrest E v0.4.2 (design pass, artifact v9):
  - The mast is a single lofted shape: stem → saddle foot → hull flare → column → hull web → yoke.
  - The yoke fills the cradle back between the rims (YK_Z −39.5..34).
  - Relief: stadium slots up the column at x ±8, ovals in the flare.
  - Button slot has a soft mouth/entry; slot_plug blanks it when no button is fitted.
  - Rendered in chair colour.
  - Slices:
    - mast H0/H75/H125: 2.9/4.2/5.0 h (heavier; lighten after the load test)
    - cradle 3.4 h
    - top_back + receiver 5.5 h
  - STLs: all masts H0–H125 × reach −15/0/15/30/45, cradle, button mounts R/L −10/−5/0, slot_plug, top_back_with_receiver.
- Headrest E v0.5 / v0.5.1 (artifact v11; tools/headrest_E5_*.py; STLs in print/stl/headrest_E_v05/):
  - Glove joint: 44×20 socket, 45 deep, moulded into the cradle back, open at the bottom. The mast arm slides up into it; 2× M4 cross-bolts. Replaces the yoke, tongue/groove and 3 M3.
  - Reach comes from a crank in the mast arm. Cradle wing tips rounded (R16 band mask). Profile rounding must stay below half the 5 mm wall (2.5 erased the wall).
  - Button joint: shallow wedge pocket (top 19 / bottom 11 wide, 30 tall, no undercut, rounded mouth) + matching wedge on the mount + 2× M3 into hidden nuts. Blanking wedge when no button is fitted.
  - Numbers:
    - wing 15/25 MPa at 150/250 N (centre support only → widen the glove blend or deepen the rims in Onshape)
    - arm 5 MPa
  - Slices:
    - mast H0/H75/H125: 1.9/3.3/4.0 h
    - cradle 3.9 h
  - Recommendation given: do the final surfacing/fillets in Onshape (Python boolean/hull tooling has hit its limit for seamless blends).
- Headrest E v0.6 (artifact v12; tools/headrest_E6_*.py; STLs in print/stl/headrest_E_v06/):
  - Back to the v0.4.2 architecture (Mikey preferred it); the goal is to read as one organic piece once assembled.
    - Cradle back gets a pocket between the rims + flush surround to ±50°.
    - Yoke outer face = rim radius (YOKE_T 12.7), tucks under the top rim (cut by the cradle keepout); the web flows into it.
    - Wing ~16 MPa at 250 N.
  - Button joint: triangle pocket (point down), 5.8 deep, click detents. 2× M3 from INSIDE the cradle (countersunk, under the foam) at (±12.5, −7), out into nut side slots in the mount, below the PVC. Blanking triangle clicks in.
  - Heights capped at H100: H125 is 281 mm lying flat and doesn't fit the P1S.
  - Slices:
    - mast 3.5 h (H0) to ~5 h
    - cradle 3.9 h
    - mount 0.9 h
  - Next: Onshape for the final fillets.
- 2026-11-12: Mikey didn't like the flow direction (v0.4.2–v0.6), so the design was ROLLED BACK to v0.4.1 as the baseline.
  - Restored:
    - tools/headrest_E3_geom.py (sunk T-slot button joint)
    - tools/headrest_E4_geom.py (v0.4.1 mast: rounded column + windows + yoke on the lower half + side braces + saddle foot + A-frame gussets, rods into the backrest)
    - the page, and the STLs in print/stl/headrest_E_v04/.
  - Verified identical: renders match, volumes and rod lengths match.
  - The later work is kept in tools/archive_v042_to_v06/ (lofted mast, glove joint, flush pocket, wedge/triangle button joint with head-side screws, blanking plug) in case parts are wanted later.
  - Artifact v13 = v0.4.1 baseline.
- Headrest E step 1 (sketch for review, NOT merged; tools/headrest_E7_joint.py + headrest_E7_render.py; page addons/headrest/E_v07_joint, artifact https://claude.ai/artifact/G7xWLdWey7iq5wopnRuEJp):
  - On the v0.4.1 baseline, only the mast-to-cradle joint changes. The yoke becomes a curved tenon (±32°, 9 thick, 45 mm into the sleeve, 0.25 fit, shoulder 14 mm below the cradle).
  - The cradle gets a sleeve on its lower back: open at the bottom, skin flush with the rims (R+18), top ramps into the shell.
  - 3× M3×16 countersunk from inside the cradle (under the foam) into nuts dropped into slots in the tenon top.
  - Lower-centre foam slot moved to ±48°; ±22° zip pairs moved to ±60° z −26.
  - Checks: all clashes 0. Cradle 237 → 290 cm³. Mast H0R0 106 → 114, H125R45 387 → 358 cm³.
  - Open questions to Mikey: screw direction, tenon width.
  - Step 1b (Mikey: "why thicker? it should get thinner"): the closed sleeve put a skin behind the tenon, giving 18 mm behind the head vs 15.3 for v0.4.1.
    - Replaced with an open channel. The tenon's back face is the outer surface, flush; 2° side lips hook tenon flanges (LIPT 3.5); top cap carries head weight.
    - Result: 14.3 mm behind the head; cradle 252 cm³; mast+cradle 368/432/611 (v0.4.1 343/408/624). All clashes 0.
    - Sleeve version kept at tools/archive_v042_to_v06/headrest_E7_joint_sleeve.py.
- Head pad shape study P1 (2026-11-14; review only, not in the assembly; tools/headrest_P1_pad.py + _render.py; artifact https://claude.ai/artifact/3tkaymEetB7i3SwXD5RodA):
  - Research: commercial supports come in levels: circle pad → comfort → contour (occipital/suboccipital shaping) → lateral pads (Spex/Medifab, Whitmyer). Our ±70° cup was extended-lateral level for every child.
  - Mikey: standard = "more support", sometimes "most".
  - Standard pad: ±50° oval (ELL 1.28, R 86), 98 tall, suboccipital roll 14 mm, top leans back 7 mm, R3.2 rolled beads, side T-slots ±44° (button mount OR lateral), 12 mm EVA, shell 156 cm³.
  - Laterals: add-on L/R, 40–82°, ear relief below z +30 (from 66°), temple pad above, own T-slot at 70° for the button mount, 30 cm³ each.
  - Fit: 5 y head about 1 mm gap; 2 y head about 7 mm gap → thicker foam or a narrow lateral.
  - Open: wrap, roll size, lateral widths/strength; tenon channel to add after shape sign-off.
- Head pad P2 (2026-11-14; Mikey: P1 "very odd looking", wants one flowing piece with sides built in, 80/20):
  - tools/headrest_P2_pad.py: a flat rounded plate (minkowski sphere R2.2) bent onto the oval with warp_batch (note: u→−u keeps the mesh outward-facing).
  - Outline by z: neck ±36–48°, behind-ear band ±58°, temple wings ±74° (z 32–47), rounded top.
  - Roll 14 mm fading out by ±55°; top lean 7 mm (centre only). 5 mm shell 110 cm³ + 12 mm foam 217 cm³.
  - Button slot ±48°. Foam gaps: 5 y 1.6 mm, 2 y 2.0 mm (min).
  - Same artifact (v2).
- 2026-11-14, button-mount joint options (tools/headrest_P3_button.py; artifact https://claude.ai/artifact/QBEEaaLL2APLPPiXn8A9yw):
  - A: hinge hook on a moulded bar + snap. B: triangle pocket click. C: rim saddle over the top edge + 45° ledge click. Each with 1 M3 from inside.
  - My lean: C (strongest, pad clean) or B (simplest).
- P2 pad: added dedicated forehead-strap slots, 22.5×4.5 vertical at ±57°, z 23–45.5 (20 mm strap); removed the old ±64° foam slots.
- Mikey (2026-11-14): pad needs 2–5 y sizes with the same mounting, and worries P2 is too narrow/closed. Wants an "open" option and a "curved back + straight padded sides" option. Research other products before sketching.
  - Product research: commercial pediatric pads come in S/M/L.
    - Etac sculpted: 9.5"/11" wide.
    - Freedom curved pad from 11" wide.
    - 3-piece hinged pads (curved back + flat side pads): Freedom, Whitmyer 3-pad, Etac adjustable 4-lateral, Stealth Tri.
- 2026-11-14, Mikey chose button mount B (triangle pocket). It replaces the T-slot on P2 (`BUTTON = "B"` in headrest_P2_pad.py; T-slot kept as the "T" fallback).
  - Pocket at ±46°, triangle z −14..16 (BTN_DZ −20), below the strap slot. 4 mm deep in a 3 mm boss standing OUT from the shell (no bump into the foam).
  - Mount = P3 B_mount shifted +3 y, mirrored per side so the rod points forward. M3 at z −2. Mount 16.5 cm³.
  - Clashes: mount∩pad, screw∩pad, mount∩foam, boss∩foam all 0. Pad 109 cm³.
  - Renders P2_btn_*; artifact 3tkaymEetB7i3SwXD5RodA republished (version 1794681797-74b1).
- 2026-11-14, mast→pad connection options J (tools/headrest_J_options.py + _render.py; artifact https://claude.ai/artifact/6iDi2rH3rYpuimeeU1bLe4). Built on the P2 pad, pad-local frame, recline left out; column at y 103–129 as in E7 for n=0.
  - A: step-1b curved tenon in an open channel. The channel body is cut by a bent "headside" solid so it follows the shell. Screw line moved to z −10. Pad 179 cm³, depth behind the pad 12 mm.
  - B: hook on a Ø12 bar (122, −34) between cheeks; M6 lock bolt at (116, −52) in an arc slot. Tilt −5..+15 clash-free; the hook-on path along (0, −36, +36) is clear. Pad 134 cm³, depth 18 mm.
  - C: flat tapered dovetail (neck 44→30, flange +3), back flush at y 128; 1× M4 across at z −34. Pad 171 cm³, depth 12 mm.
  - All clashes 0, connected and apart. My lean: C; B only if tilt is wanted.
- 2026-11-14, Mikey picked the A look (seamless curved tenon) but the bottom must end flush. He wants "screws lock it, hinge carries the load". Carbon spine: 2 rods in the neck must take the bending.
  - tools/headrest_K_options.py + _render.py; artifact https://claude.ai/artifact/K7KDSwQKzzpeVQGHmY2dCY
  - Common to all: back body down to BOT −52 (one line with the tenon). Column rises 16 mm into a pad pocket (top −36). Column back trimmed to the oval r TO so it stays flush.
  - Spine: 2× Ø8 carbon rods at (±16, 118) pad frame = world y 146.8, up to z −20, in Ø14 bosses on the tenon front with pad sockets. Replaces the 3-rod triangle; receiver bores need updating later.
  - K1: slide + lips + 3 M3 from inside.
  - K2: slide + 3°/side taper (angle warp) + 2 M3×20 flush in the body end faces.
  - K3 (recommended): Ø8×40 knuckle at PV (121.5, 4) hidden in the cap; hang at 25°, swing in. Ledges and wings are concentric to the hinge (RW). 2 M3×16 from below at x ±42. Pad cut by the swept mast, 1.5° steps.
  - Checks: all clashes 0 (slide, swing, hang/lower); rods fully enclosed; head∩pad 0.
- 2026-11-14, Mikey chose K2 (with nuts). New complaint: a hard line/step above the joint reads as two parts; he wants an "Apple-like" flow and better outline corners. Padding may block screws, so exposed screws are fine.
  - tools/headrest_F_flow.py + _render.py; artifact https://claude.ai/artifact/SKGvT13eeqGNp8Z5dEZCy7
  - The pad is now ONE bent plate with a smooth THICKNESS FIELD D = max(0, TO − r_face − T)·S(a, z), applied as w' = w(T+D)/T in the bend. Thick where the joint needs it (back flush on oval TO); fades to the 5 mm shell. No added blocks.
  - Outlines are Chaikin-smoothed control cages (OUTLINES dict). Chin to z −52.5 under the joint.
  - F1: today's outline smoothed + S_sculpt (spine ±39° fading 13°, top fade z 6→34, plus a button island). F2 (recommended): new flowing outline + S_sculpt. F3: F2 outline + S_shield (full back at button height).
  - Lock: K2 taper/lips + 2× M3×30 from under the chin, 35° up, at ±24°, into captive M3 nuts slid in from the tenon side edges. Driver path is clear of the foam.
  - Button pocket: no boss, BTN_SHIFT 7.6 (clash-found). Mount screw from the head side through a Ø9 hole in the foam.
  - All clashes 0. Pads 257/270/271 cm³ (K2 194). refine_to_length 1.0 removed jaggies.
  - Known: F3 pocket top rim is thin at the fade.
- 2026-11-14, Mikey chose F3 and likes the thin top; asked whether the strap is strong enough. F3 is now the base.
  - Shield top fade (z−8)/38, fixing the pocket rim.
  - STRAP_PLUS 2 mm field round the strap slots (5→7 mm, outside only).
  - Ligament slot→wing edge 13.5–23 mm, 8 mm above the slot. Pad 284 cm³.
  - Strength estimate: 150 N per strap end → ~3 MPa in the bar ahead of the slot. Real risk = layer lines + slot ends. Plan: hang-weight pull test (15 kg) on a printed wing before use.
  - Artifact SKGvT13eeqGNp8Z5dEZCy7 republished (1794689543-23a3).
- 2026-11-14, push-button angles + integrated mount on F3. Files: tools/headrest_SW_angles.py, _mount.py, _render.py; artifact https://claude.ai/artifact/G2Pejs38HVqgEC2fwQHMAr
  - Kit parts: pvc_head_mount 17/22 = saddle clamp on a PVC rod with an angled stub socket. Vertical connector = switch face parallel to the rod, rod axis ~17 mm behind the switch back. 65 mm button stack ≈ 35 mm.
  - Rod axis must run ~67 mm from the skin (15 gap + 35 stack + 17.5) → rod goes OUTWARD 12–30°. Old socket was 37°.
  - Yaws 12/20/28° (default 20), pitch −3°, exit at 60°/z 8 under the temple wing. All cases (2 y/5 y × 10/25/40 mm in front of the ear) within 2–9 mm. Rods 70–125 mm.
  - Switch face ~30° off → use the kit 22° head mount near the rod end.
  - W1 pod (pad unchanged, 26–31 cm³; recommended). W2 lane (short recess, pod 19–23 cm³, 3.4 cm³ blank).
  - Both anchor in the triangle pocket + 1 M3. Back skin-matched (bent band, then − pad). All clashes 0.
  - Suggested: deepen the pocket to 8 mm on F3 for the 20–25 Nm target.
- 2026-11-15, Mikey: "lock this all in" for the headrest, then move to the mast. LOCKED: F3 pad + K2 taper/nuts (2× M3×30 under the chin) + 2× Ø8 spine at (±16, 118) + W1 button pod at 12/20/28° (default 20), pitch −3, with blank. Still to apply at integration: the triangle pocket deepened from 4 to 8 mm.
- 2026-11-15, mast options M (tools/headrest_M_mast.py, _render.py, _strength.py; artifact https://claude.ai/artifact/QNZMtNcLnbR5qujju8F1U3, UUID bd44c03f-8543-4261-b6c1-92abf913f7c0).
  - Local chair frame (un-reclined): backrest top z 391.3, front y 123.5. Pad frame → local = +[0, cy 28.8−n, zc 451+H]. Chin = 399+H.
  - Head above BOT = the locked F3 mast part. Below it: convex lofts (hull of neighbouring sections). Chin flare hw 44 (wider = thin fins).
  - Common: restyled receiver = lens shell fading into the back face (z 292→391), socket 56×26×45. 2× M5 from BEHIND at x 0, z 360/379, into nuts slid into the plug (old cross bolts at y 150.5 would hit the rods at y 146.8).
  - M1 stem (foot saddle ±58, waist, chin flare) 111–249 cm³. M2 twin 16×12 carbon tubes at x ±17, y 143: foot 48 + head 89 cm³ for all H; tubes 112/162 mm at H50/H100; needs H ≥ ~35 (else short M1). M3 high back (shoulders ±58 → waist 34 → chin 44) 115–340 cm³.
  - All clashes 0 (pad, foam, chair, lock screws, driver path, pad slide-on).
  - Strength (sections every 2 mm, carbon EI added, PETG 1.9 GPa/40 MPa): H100 knock 300 N gives SF M1 4.4 / M2 13.7 / M3 4.4. 150 N push flex 1.18 / 0.57 / 0.55 mm. M1 and M3 share the weak spot (the 56×26 plug at the socket exit). Carbon backup SF ≥ 3.
  - Recommended: M2 (+ short M1 for H0/H25).
  - Mikey: ledges under the foot "in the air" looked bad. Fixed: one common foot footprint FOOT (hw 58, y 126–165, p 3.4), and the receiver lens grows up the back to end exactly on it (0 mm² unsupported, checked by slice). Added long-neck H100 renders (rear34/side/with 5 y head) and underneath views. Artifact republished 1794730301-b3da.
- 2026-11-15, Mikey picked M1 and asked why the base is so wide; also "one piece sticking out of the other". Answers/fixes:
  - FOOT narrowed to (hw 42, y 126–166, p 3.0): the plug in the 45 mm socket + 2 M5 carry the load, the wide foot was styling.
  - The socket broke through the back of the receiver lens. The receiver is now full size round the whole socket (≥3 mm wall, checked) and fades below (z 270→339).
- M1 base options (tools/headrest_MB_base.py, _render.py, _strength.py; artifact https://claude.ai/artifact/Lv2rMmoN1Chj3hxrzU4DSQ, UUID a14531f0-25ad-407d-9307-0ffc40c1eaf9):
  - B1 Spine (recommended): lens receiver down the back.
  - B2 Roll: wide roll top edge; shows a shelf round the foot.
  - B3 Tongue: no reprint; bolts through the chair's own rear M5 holes. Holes in local coords: x 0/±37 z 373.8 and x ±30 z 296.5. They are teardrop holes, with front recesses at y 118–130 that take the bolt heads.
  - Relief window: a stadium through the stem between the rods (half-width 8), only when the stem is ≥ 26 mm clear (≈H75+). It costs ~10% SF at H100 and saves 16 cm³.
  - H100 knock SF: B1/B2 4.4 (4.0 with window), B3 3.0 (top bolt row; no rod backup at the base). Flex 1.2 / 1.2 / 1.85 mm. All clashes 0.
- 2026-11-15, Mikey LOCKED B1 + relief window. B3 tongue parked: cute, but no flat face to print on (the stem sits in front of the tongue plane). Asked for a slimmer receiver (less depth, less running down the back); "don't rubber stamp".
  - BUG FIXED: mast − top_back_local() was also trimming the plug inside the backrest (only y 144–158 was left). Now the mast is cut by the chair AS BUILT (receiver_chair / chair(b)). Real plug SF ≈ 6 at H100; the weakest spot is the stem at the window (SF 4.0 H100, 6.4 H50). The earlier "plug is the weak spot" claim was wrong.
  - receiver_chair now fills the old front recess / centre hole round the socket.
  - Variants MAST_R env (headrest_M_mast.py _RV; tools/headrest_MR_check.py, _render.py; artifact https://claude.ai/artifact/K3rkFrDhk828EeNh9zngXu):
    - R0 22 mm proud, to z 269
    - R1 20 mm, to z 303, ±36
    - R2 (recommended; default now) socket 4 mm forward (plug y 128–154), 16 mm, z 303, ±38
    - R3 rods to pad y 112 (changes the locked pad's sockets), 10 mm, plug SF 4.7
  - Depth budget: rods +11 (fixed by the pad), back wall 6 needed (2.5 MPa bearing), the old fade was styling only.
  - OPEN: mast print orientation (upright = bending across layers; on its back = curved back needs supports). Reach n≠0 with straight rods (pad y vs plug y differ) is not solved yet.
- 2026-11-15, Mikey LOCKED R2 (now the default in headrest_M_mast.py). Next: headrest padding: material, cutting, attachment, clean look.
  - tools/headrest_PAD_foam.py + _render.py; artifact https://claude.ai/artifact/KwfrPYSQCMimrmpN4ky6Sd. Files: addons/headrest/PAD_foam/foam_template_A4.pdf (1:1, developed from the foam mid-surface, 237×108) and foam_stencil_2mm.stl.
  - Research: Whitmyer = loop on the foam + hook on the panel, Lycra or Dartex cover. Plastazote / P-Cell are the orthotic standard. TPU gyroid (~5%) is the research-stage option.
  - Proposed F3 change (NEEDS Mikey's OK): drop the 5 foam-strap slits, add 7 blind hook recesses 1.5 mm deep on the inside (PATCHES). Shell 284 → 279 cm³.
  - Foam = foam_cs (outline shrunk 3, clipped z ≥ −47, strap slots 7×25.5, Ø9 driver holes), 1 mm off the shell on hook-and-loop.
  - Gaps to the head models (5 y / 2 y min): 6 mm 6.9/7.5, 8 mm 4.8/5.5, 10 mm 2.6/3.3, 12 mm 0.4/0.7. Thickness = fit tuning.
  - POC pick: 10 mm high-density EVA (~85 kg/m³), knife-cut from the template, heat-gun the edges, cold-bend (warm only the roll; don't press hot foam onto PETG), hook-and-loop.
- 2026-11-15, padding shopping page with AliExpress links (searched 2026-11-15; listings change), process and end-result renders for 5 options: https://claude.ai/artifact/1SjKZBQx8PLWPqGeAFGT4b (addons/headrest/PAD_buy, tools/headrest_PAD_options.py). POC = 10 mm EVA sheet + shared kit (25 mm adhesive hook-and-loop, 2.5–10 mm punch set, 18 mm SK5 blades, variable heat gun). No trustworthy AliExpress Plastazote found; XPE listings need a density check. The F3 slit→recess change is still waiting on Mikey's OK.
- 2026-11-15, Mikey: likes foam options 1 + 2; asked what "hook patches" are, and wants a printed TEMPLATE PART.
  - Attachment is now Ø25 Velcro DOTS (pre-cut peel-and-stick pairs), ATTACH="dots" in headrest_PAD_foam.py. DOTS = 8 at (±16,36), (±42,32), (±26,4), (±22,−28), round pockets Ø26×1.5 on the shell inside. Checks: dots∩shell 0, foam∩shell 0, gaps 2.6/3.3 mm with 10 mm foam.
  - Template part: tools/headrest_PAD_stencil.py → addons/headrest/PAD_buy/foam_template_part.stl (also copied over PAD_foam/foam_stencil_2mm.stl). 2.4 mm, 237×108; Bambu slice 1.25 h, 43.6 g PETG.
    - Features: outline; strap slots to trace; Ø9.7 punch guides; Ø4 dot-centre marks with engraved Ø25 rings; centre notches; top arrow.
  - Pre-glued 10 mm EVA: not found on AliExpress (adhesive sheets are 1–6 mm), and it would be permanent → not used.
  - Shopping page updated (version 1794735903-900b). The F3 change (remove slits + 8 dot pockets) is modelled as pad("V"); Mikey hasn't explicitly OK'd editing the locked F3.
- 2026-11-15, Mikey: self-adhesive EVA is a material to support (not primary). Added it to the shopping page (1794736062-72f0). Only search-page links: no reliable 10 mm item found; adhesive EVA is common at 1–6 mm. Best use = fit/spot layer on top of foam 1/2. Alt: cut liner circles at the dot marks and stick the loop dots there; or stick it straight into the shell (permanent). Connection alternatives reviewed: dots (rec), tuck lip (later add-on), magnets rejected (swallowing hazard), pegs rejected.
- 2026-11-15, Mikey: buy materials that heat-form well; test dots vs strips vs sticker mat; keep all links with the design; MAGNETS SCRAPPED.
  - tools/headrest_PAD_kit.py → addons/headrest/PAD_kit/:
    - shell_F3_{dots,strips,plain}.stl: pad frame, upright, ~4 h / 128 g each.
    - coupon_F3_attach_test.stl: right wing, angle 36–80°; 2 dot pockets (42,32) + (48,−28), strip recess (55,4,14×30), real strap slot + button pocket. 1.9 h / 30 g.
    - Template part + PDF.
  - Fixed: the wing strip PATCHES were (±60,−4,22×30) and ran off the shell edge; now (±55,4,14×30).
  - Kit page (all links, heat-form rating per material, test plan): https://claude.ai/artifact/V4WHvC1xvuDwSxuCCfKTUo

## Headrest v1.0 FINAL + Onshape + SCM (2026-11-15)
- Locked: F3 slit-free with 8 Ø26×1.5 dot pockets (official), triangle pocket 8 mm (≥3 mm wall left), M3 nut traps 5.8 AF, M5 nut slots 8.3 AF (were 5.6 / 8.0 = too tight), pod M3 nut now has a drop-in channel to the outside (it was buried). Python reference: tools/headrest_FINAL.py (+ _export, FS_export). All clashes 0.
- Print orientation from real slices: mast ON ITS SIDE (+x down; bending in-layer), pod bore up, blank wedge down, pad upright. 6 walls 40 % for the mast. Data in addons/headrest/FINAL/slices.jsonl.
- Strength (B1 + window, solid): knock SF H0 10.5, H25 7.4, H50 5.7, H75 4.6, H100 3.9; carbon backup ≥3.1.
- FeatureScript: addons/headrest/featurescript/gbg_headrest_v10.fs (native: pad = 2 bspline surfaces + wall + opEnclose; pod hull = section data). Volumes match Python (H0 134.1/134.3, H50 202.3/202, H100 238.3/238, pod 29.8/30.0, pad 278/276).
- Onshape: chair doc branch `headrest-v1` (w bb632c48580de53b6762004f, from V11), Feature Studio "GbG Headrest v1.0" (e e4527f5694e00b6c359455c3), Part Studio 1 + "GbG Headrest Receiver (chair) 1" (OK; top_back 336.3 → 340.8 cm3), Part Studio "Headrest v1.0" (e 567e5f28c2c8d4a0743adc07: on-chair H50 + print layout), Assembly 1 = chair + headrest. Version "headrest-v1: v1.0 pre-first-print" (fb8435e0aacc3e4c6cbc2de2). NOT merged to Main.
  - Gotcha: getProperty (part names) is not allowed inside a feature regen → find top_back by qContainsPoint.
  - Browser REST writes need the X-XSRF-TOKEN header (from the XSRF-TOKEN cookie). Feature Studio code is loaded from a localhost CORS file server (scratchpad serve_fs.py, port 8768).
- go-baby-go-core: branch feature/headrest-v1.0-pre-first-print (31e0339), draft PR #7: models/seating/headrest (+ docs/headrest, assets/headrest_v10_on_chair_onshape.png).
- Still open: the chair export to models/seating/chair; S/L pads; reach n≠0; first prints and load tests.

## Headrest v1.1 (2026-11-15/16): detailed shape review + fixes (Onshape branch headrest-v1)
- Mast stem was a STEPPED loft in Onshape (full loft failed -> 18-22 ruled pieces). Fixed: one periodic B-spline surface through the
  section formula every ~2 mm (pre-filtered), cut by a box -> 3 faces, smooth. Formula polished: waist 1-(2u-1)^2 (was |x| crease), back
  blended in (was a hard switch at tf 0.5). Python reference updated the same way; volumes match <0.5 %.
- Pod rebuilt: v1.0 data hull had ripples (ray-resampled 32-pt sections, 1 decimal) and the nut channel broke out at the back.
  v1.1 = exact hull of collar + footprint (pocket r21, exit r14, 2 screw seats r8), sections arc-length resampled 64 pts from a fixed
  start, 2 decimals (tools/headrest_POD11.py, write_fsdata). Smooth in Onshape.
- Fixing: pod = 2 M3 from OUTSIDE on flat spot-faces into nuts trapped on the pad head side (no foam hole needed); blank = 1 M3 from
  outside (recessed 2 mm); PVC clamped by 2 M3x30 THROUGH-BOLTS with nuts (replaces the kit wood screws). Hardware = 3 kinds, all
  DIN 7991 countersunk (like the pommel): M3x30 x4, M3x16 x3, M5x30 x2 (receiver, flush). Every screw ends in a nut.
- Teardrops on every horizontal hole, aimed at each part's print-up; hex traps corner-up (= hex teardrop).
- Print orientation by SURFACE CLASS (A visible / B hidden / M mating), tools/headrest_SURF.py + real slices (headrest_ORIENT.py):
  pad UPSIDE DOWN (A 818 mm2, M 0; was upright A 2277, M 1628; support 16 -> 10 g); mast ON ITS SIDE (strongest + least support 10.8 g;
  marks on the stem underside); pod LYING ON ITS PAD-SIDE UNDERSIDE (A 92 mm2; support on hidden faces); blank wedge down.
  Triangle pocket orientation already matches (prints point-up in the upside-down pad).
- Review (Onshape geometry vs Python, all 14 variants): every variant 1 body (Onshape part count); all solids valid (manifold);
  pad/pod/blank clash 0; functional probes: every hole/slot/bore/nut trap open end-to-end on all masts, pods, pad. Genus H0 6 / H75 7
  vs reference 8 = fewer incidental hole-to-hole breakthroughs (teardrop/hex differences), not a missing feature.
- Onshape: 429 "Too many requests" on the translations API after fast polling (per-account rate limit, not login). Final STLs come
  from Onshape tessellation (valid closed solids), rotated to print orientation (tools/headrest_STL_FROM_ONSHAPE.py).
- 2026-11-16: go-baby-go-core PR #7 MERGED to main (1eac5a4): models/seating/headrest v1.1 + docs/headrest (+ shopping_list.md).
  Shopping (AliExpress, ship IL, all Choice, 3 sellers): ScrewMax Supply Store (DIN7991 1005011845662097: M3x30/M3x16 50pcs,
  M5x30 20pcs; DIN934 nuts 1005011858105441: M3 50, M5 30), Super2 Store (solid carbon rod 1005006541980356 8x500 x2; EVA
  1005005603490236 10mm 35x50), Nuomi Handcraft (dots 32881873870 Black 25mm 40 pairs). Punch set no longer needed.
  Onshape branch headrest-v1 -> Main merge pending (Chrome session signed out).
- 2026-11-16: Onshape branch headrest-v1 (v1.1) MERGED into chair Main via UI ("Merge into current workspace", all 5 tabs
  "Replace with headrest-v1"). Main checks: receiver OK, headrest features OK, gallery OK, PS1 13 pre-existing warnings
  (unchanged), assembly 15 instances OK. Main version "V12 Main + headrest v1.1 (pre-first-print)" (f2907b1eb71bedf10de0c893).
  go-baby-go-core PR #8 (README: Onshape merged) merged. HEADREST PART DONE (POC-ready; next = printing/tests, or the next add-on).
- 2026-11-16: Rods decided: carbon Ø8, FULL length 85+H (bore 87+H), cut by hand; steel alternatives on hold (rod_options.html,
  artifact VL8B5vF8kVe9uu4FA6QRDt). Full vs min-length rods: same SF at socket exit, full slightly stiffer (H75). No rods: SF ~halves.
  Rod cutting gauge (go-baby-go-core models/seating/headrest/generator/rod_cutting_gauge.py, stl/tools/): V-groove, stop,
  clamp lid 2x M3x30+nuts, slots near-edge at 85/110/135/160/185; 2.16h/70g + 0.24h/7g. PRs #9-#13 merged.
  Cutting: FFP3, goggles, diamond/reinforced disc 30-40 mm, damp cloth, no blower, CA-seal ends. Pommel: 6x500 rod per long pommel.

## Headrest v1.2c (2026-11-17): pod always built (UI regen fix)
- Symptom on Main (FS = final2, 1fe0cb0): a fresh browser load of "Headrest v1.0" showed both headrest features RED ("2 feature(s)
  failed to regenerate"), Parts (5), on-chair pod `headrest_pod_right_yaw20` missing, print layout empty; Assembly 1 drew nothing
  for the pod. Yet REST /features said WARNING, /parts listed 10 parts (pod R9DD) for the SAME microversion, and the FS console showed
  the feature ran to the end and built the pod (1 body, 33.04 cm3). Every pod lift step (4/4) and 3/7 tenon chamfer edges failed.
- Cause: ops that FAIL inside `try silent` still leave failure status behind; std defineFeature aborts (rolls back) a feature that
  ends with an error, and the browser regen treated these features as failed. A caught finish failure is not harmless.
- Fix (gbg_headrest_v10.fs v1.2c): every optional finish runs through attempt() = startFeature(sub-id) ... endFeature, or
  abortFeature + clearFeatureStatus on failure (a failed finish rolls back completely, can never delete/split/merge a body);
  reportSkipped clears a leftover top-level error and reports skipped finishes as INFO; buildPod asserts the pod is ONE body.
  Pod lift rebuilt so it actually works: dense ellipse slab outline (46 x 42 mm, 4 mm grid; was a 4-point rectangle = 4-control-point
  periodic wall), keep walls LIFT_G0 = 0.15 clear of the band wall (step 1 was -0.02 = near-coincident), each step checks 1 body and
  volume. Tenon back chamfer: 0.5, else per edge 0.5 / 0.3 chamfer / r0.3 round; 3 of 7 edges still left sharp (INFO).
- LESSON: REST /features, /parts and shadedviews can disagree with the browser regen. Verify in the UI: reload the Part Studio
  from scratch, wait for the regen to finish (heavy studios take minutes; "Recover Part Studio" dialog = press Cancel and wait),
  check the Parts count, feature colours and the FeatureScript notices panel.
- STATUS 2026-11-17 13:15: v1.2c committed on go-baby-go-core branch headrest-pod-always (8548756, NOT pushed) and loaded in Onshape
  test workspace "podfix-test" (f3533b8ba0504438fe7d8bfb, from V15). Headrest v1.0 there: UI Parts (10), features not red, pod R9DD
  (same id as Main), INFO only. PS1 identical to Main. Review gallery: would not finish loading in the UI (> 5 min, "Recover Part
  Studio" / 503) with v1.2c AND with the original final2 in the same workspace -> unresolved (pre-existing slowness or server backlog).
  Main NOT updated yet; no V16, no PR.
- 2026-11-17: review gallery re-test is PENDING (run when the Onshape server is quiet). Upload of v1.2c to Main was blocked by the
  permission system (needs Mikey's explicit OK); Main still on final2.
- 2026-11-17 13:25: v1.2c APPLIED TO MAIN (Mikey OK via coordinator). Browser UI fresh load: Headrest v1.0 Parts (10), no red,
  pod visible; pod id still R9DD; PS1 unchanged; Assembly 1 = 18 instances, pod drawn (no re-insert needed).
  Version "V16 Main: headrest v1.2c (pod always built)" = 2dca4850900312a773df1c17. go-baby-go-core PR #18 merged (48ff73e);
  main's gbg_headrest_v10.fs is byte-identical to Main's Feature Studio. Gallery re-test still PENDING.
- 2026-11-17: v1.3 (rods 10 mm into chair seats, go-baby-go-core headrest-rod-extension 2b71988) Onshape load BLOCKED: Chrome is
  signed out of Onshape (doc opens view-only "shared via a link", no XSRF-TOKEN cookie; the other Onshape tab is on /signin).
  No branch workspace created, nothing written to Onshape; gallery re-test, top_back STL export and seat screenshot NOT done.
  Needs Mikey to sign in to Onshape in Chrome, then re-run.

## Pommel hole audit (2026-11-17), go-baby-go-core branch pommel-hole-audit, draft PR #19
- Chair B-rep/mesh (chair_mesh/, Main V16): seat-pan front face is plane **y -90** with an r4 top edge, NOT -96 (PAN_FRONT).
  Nut pockets are **5.5 AF x 2.4** (bare nut; README's 5.7 was wrong), centred x -0.1, flats +-y.
- Fixed in cutMount (both FS copies): pockets re-cut to 5.8 AF x 2.8; rod-hole lead-ins moved to the real face (CHAIR_FACE_Y -90;
  they were at -93 = in air -> sharp mouths). Verified by test_featurescript on a stand-in pan (1 solid, AF 5.8, roof 2.8).
- NOT fixed (owner decision, moves the hook): hook inner face 3 mm (recess) / 6 mm (plain) off the real face; hook chamfer
  overlaps the r4 lip by up to 0.58 / 0.65 mm. Proposal: PAN_FRONT -90, no face cut, chamfer from z >= 17.7, SEAT_EDGE stays -96.
- Renders: decisions/pommel_audit/. Onshape branch NOT created: browser session was signed out (sign-in page).
  - Re-try after Mikey's "signed in": a fresh tab in the MCP Chrome group is STILL signed out (doc view-only, "Sign in" button,
    no XSRF-TOKEN cookie, /api/users/sessioninfo 204 empty). The sign-in probably happened in another Chrome window/profile than
    the one the claude-in-chrome extension drives. Still nothing written to Onshape.
- 2026-11-18 HOOK FIX (Mikey: "2. yes fix it. e2e."), commit 3b14031 on pommel-hole-audit (PR #19 draft, description updated):
  hook inner face Y0 = CHAIR_FACE_Y - HOOK_CL = -90.2 on both chairs; inner 45 deg chamfer from HOOK_CH_Z 17.75 to the saddle floor
  (clears the r4 lip, centre (-86,16), by 0.20 on both chairs; needs >= 17.7). PAN_FRONT/FACE_CUT removed; mount face cut removed;
  recess outline front kept as RECESS_YF -93 (unchanged). SEAT_EDGE -96 (pads), saddle top lip point (-91 recess / -94 plain), rod
  lengths unchanged. Check vs chair mesh: gap 0.20, overlap 0, min clearance 0.20 (before: 3/6 mm gap, 0.48/1.17 mm2 overlap).
  test_feature gallery (6 sizes x recess/plain): no errors. Render decisions/pommel_audit/hook_fix_before_after.png.
- Onshape branch "pommel-hole-audit": NOT created. Chrome (only connected browser, "Browser 1") still had no Onshape session at
  2026-11-18 (sessioninfo 204, no XSRF cookie, doc opened read-only with a "Sign in" button). Main untouched. STLs not re-exported
  (they come from Onshape tessellation).
