# Side pads Round 5c (mount X): print guide (Bambu P1S, PETG)

**Source: lane 51, FeatureScript fs47i** (`featurescript/gbg_sidepad_r5c.fs`, sha256 84fe00ce...a421061e370; D-sp-021 /
D-sp-022). Parts and counts: `viewer/review_r5c/BOM_r5c.md`. Rewritten 2026-11-30 by the l51 docs lane (print_merge review #2 / #5 / #6).

STLs by part number. The lane 51 export is `viewer/review_r5c/cad/stl_l51/` (git-ignored except its README: regenerate from
Onshape). It comes from the SCRATCH Part Studio, not Part Studio 1 (FS1 is still fs47h), and has only the two L-LO carriers:
**no HI carriers and no coupon are exported from fs47i yet** (review_print_merge #1). The STLs are in **chair coordinates**: turn
each part to the orientation below in the slicer. Overhang audit: `cad/l29/print_audit.py` (l51 run: `cad/l51/review_print_merge/audit_pm.log`).

**Fit pads with the child out of the seat.** The collar closes flush onto the wing (a 0.4 mm seam), so the last millimetres of the
push close a gap a finger could be in. That is an adult fitting step only (D-sp-021): push the pad home with the seat empty, then
seat the child.

**Before printing anything, sort the springs** (l62d, lead 2026-12-01: AliExpress 304SS 0.3 x OD 5 x 45, listing 1005009278595597,
variant 45mm / 0.3mm-10Pcs / 5.0mm; buy 100). Their rate is not published, so every spring is rate-tested: print the spring fixture
(coupon, stop sleeves L 16.2 / 14.3), squeeze each spring to the 14.3 sleeve on a kitchen scale and keep only **167-184 g
(1.64-1.81 N = k 0.0533-0.0589 N/mm, +-5 % of 0.0561)**. Sort the keepers into bags by 5 g. If the batch centre is off (most springs
outside the band on the same side), stop and re-tune `BSPR[2]` from the measured k before printing (l62s README). The force rules
hold only inside this band: press 11.8-13.0 N (mu .2), re-latch 1.50-1.67 N, return >= 3.4 N (l62d/proofs/forces_ali_*).

**Print the coupon first** (ROUND5_PLAN 5c.17 and the coupon tests below): it sets the clearances, the press force and the click.

| Part | Orientation | Supports | Notes |
|---|---|---|---|
| WG wing reprint (L / R) | upright, as the chair's wing | slicer supports outside only: the bulge's outboard underside | inside the socket nothing needs support (teardrop roofs, bridges <= 11) |
| AR carrier (8) | **upright as fitted** (plug standing, collar down) | tree supports outside only: the plug floor arch, the collar underside, the arm, the tenon | the plug's d' faces and bearing bands print as walls; plug bending stays in the layer plane. **OPEN (review #3):** the l51 audit finds about 920 mm2 of support on the part inside the latch cavity (flat roofs 13.7-16 wide); the CAD fix is 45 deg / teardrop roofs |
| BT button (~15 x 32 oval, 1.2 dish, 2 spring lugs, fin, 2 snap arms) | **front (-t') face down** | none planned; brim advised | **charcoal PETG** (or another contrasting colour; not orange, not the chair colour). **OPEN (review #4):** in this orientation only the 2 lugs (13.5 mm2) touch the bed and the front face floats 3.0 mm above it, on a 28.7 mm tall part. Until the CAD makes the lug undersides flush with the -t' face, check it in the slicer and add support under the front face if needed |
| BL bolt (8 x 27, 30 deg lead-in, foot) | **z up** | none | spring bore teardrop + end-coil grip at its top |
| TS tell strip | flat, its d' face on the bed | none | **orange PETG**. It SNAPS into its recess in the well's lower wall (a bump on each end) |
| PC pin cap (0 or 2) | flat outer face on the bed (cone up) | none | only when the static pins are not used |
| DP depth piece | joint end down | as r5b, on the hidden side | the review setting is D1; do not print **D0** until ROUND5_PLAN 5c.12 is settled |
| PD pad shell | child side down | tree supports on the child side only | pad screw M5 x 12 DIN 7991 in a countersink |
| RG clip ring | on its bottom end | none | the barb lead-in is a 45 deg face at the bed (no support); 2 tool notches on the top face |
| PAD templates (tools) | flat, as generated: the 2 plates on the bed; the bevel guide bottom (wide) face down | none | `padding/foam_template_part_2mm.stl`, `padding/foam_bevel_guide.stl`, optional `padding/cover_template_part_2mm.stl` (about 70 g PETG) |
| CPN coupon parts | as the kit part they copy; gauges on their back face, engraved face up | as the kit part | see the coupon tests below |

There is **no tell flag** (TF) any more: the orange strip in the button well is the only tell.

**Slicer modifiers (internal strength, no extra parts):** 6 perimeters + 100 % infill in modifier volumes at the plug (whole plug,
throat to rear), the bolt pocket in the wing's bulge (socket wall t' -2..10, z 228-260), the arm root (first 15 mm), and the tenon
(the defined weak point: keep it as specified so it breaks where intended).

**Dry PTFE (BOM GBG-SP-PT-r5c):** optional, a light coat on the bolt's sides and the button's skirt / webs only if the coupon's dry
press is above 12 N (lane 47 model, `cad/l47/forces/built_TH0.log`, 2-spring oval button: press 8.7 N at the oval centre, 11.3 N
worst at mu 0.2, 14.6 N worst at mu 0.3; return 3.97 N, re-latch 1.68 N, insertion 4.4 N).

**Assembly order (one way only; the parts are captive once the pair is in):**
1. Cut 4 carbon Ø2 pins to 22 in the gauge's Ø2 lane (SP-2 22) and bond them into the tenon bores with Loctite EA 9394 AERO (room-temperature cure 5 days at 25 °C; Tg dry 78 °C; lap shear 20.7 MPa at 82 °C after the RT cure; no oven: PETG); butter the pin, cure 5 days at room temperature before loading. Not a 24 h hobby epoxy: the 4 pins carry the tenon root across the print layers through the bond (REVIEW.md: tenon root 'pins bond-limited', 410 N corner), so the bond must hold at 60 °C (load test 300 N at 60 °C).
   Cut 4 more as spares (the pins are the designed weak point).
2. Press the two **M3 nuts** into the plug's nut pockets from the plug's inner face (each pocket has 2 crush ribs, 0.15 mm: press
   them in once, they stay), and the tenon's M5 nut into its side slot (crush ribs).
3. PTFE as above (only if needed).
4. Push the orange tell strip into its recess in the lower wall of the button well until both end bumps click.
5. Springs (the ONE type, AliExpress 304SS 0.3 x OD 5 x 45, SORTED; 3 per carrier). Take all 3 from the same 5 g bag (167-184 g
   at 14.3 mm); the 2 button springs from the same bag. Push one spring's end into the BOLT's spring bore until the end coil
   grips. Push one button spring into each of the BUTTON's 2 lug bores the same way. Each spring now hangs from its part.
6. Slide the bolt's foot into the button's foot pocket ALONG z (from either end; the bolt is symmetric in z). Bolt + button are now
   one pair: the button follows the bolt both ways.
7. Drop the pair in from the parent side: the bolt's spring over its guide post, each button spring over its guide pin in its seat
   bore, the fin against the fixed rib, the webs into their slots, the oval into the well; push until the two snap arms click under
   their ledges.
8. Check: press the button (the bolt goes in, orange shows in the well), let go (orange hidden). Kit OFF, the cap stands a little
   proud of the skin: that is right (on the chair the bolt's top lands on the pocket floor and the cap sits flush; the snap arms
   then only keep the pair in when the kit is off).
9. Depth piece onto the tenon, M5 x 12 countersunk into the tenon's nut. Press **one M5 nut** into the pocket under the groove the
   pad will use (upper or lower position); slide the pad's rail into that groove until the snap bump clicks; M5 x 12 countersunk
   (DIN 7991, flush) from the child side into that nut.
10. Foam + cover: see **Padding** below; press the clip ring in until the barb clicks.

**Connecting (parent instructions):**
- **Fit the pads with the child out of the seat; keep hands clear of the collar-to-wing seam while pushing.** (The push moves the
  pad inboard about 15 mm and rearward about 19 mm; the collar closes onto the wing with a 0.4 mm seam, D-sp-021.)
- Push the plug straight into the mouth (no turn); the bolt rides its lead-in and clicks into the pocket. The orange tell in the
  button well shows while the bolt is held in and hides only when the bolt is fully out (latched). Look at the button well after
  every connect.
- Then either fit the two **M3 x 20 DIN 7991 static pins** from the parent side into the plug's M3 nuts, or press the two flush caps in.

**Release:** press the oval button fully (orange shows in the well), pull the kit straight out.
- **With the static pins fitted the kit does NOT release, even though the button sinks and shows orange.** Orange then means
  "the latch is open", not "the kit is free": take both pins out first. Never pull hard against the pins.
- Spare caps: park them in the pockets in the depth piece's tenon socket floor (cone first, press until the stem's rib grips)
  BEFORE fitting the depth piece onto the tenon; the tenon then covers them. Spare M3 x 20 pins + nuts: no pocket yet (ACCEPTANCE,
  lane 33 open item): keep them out of the child's reach. Never leave pins or caps loose near the child.

**Coupon tests:**
- C-PRESS: press force with the thumb at the oval's centre and at **both ends of the oval in t' AND in z** (dry, then PTFE); <= 12 N.
- C-RET / C-RELATCH: the button returns and the bolt re-latches by itself from every point of the stroke.
- C-HOOK: 500 connects at room temperature, then 24 h at 60 °C with the pair in, kit off (the hooks then carry the spring preload);
  inspect the hooks and the up-stop (the bolt top on the pocket floor): no whitening, no set, the cap still flush when connected.
- C-PULL: a full printed CARRIER (not the coupon plug end) in a printed wing, latched, static pins OUT (the empty pin bores are the
  worst case), pulled at a pad CORNER in the lateral direction to the 348 N fuse load: the carrier must not crack before the fuse.
  (The coupon plug end cannot prove the plug's strength.)
- C-SPR: the spring fixture (the rate tester), **stop sleeves L 16.2 (bolt) / L 14.3 (button)**: F = k (45.0 - L); accept only
  k 0.0533-0.0589 N/mm (+-5 %). At L 14.3 a spring reads 1.64-1.81 N (167-184 g; nominal 1.72 N), at L 16.2 1.53-1.70 N.
- The clearance ladders (P / B / C / K / W gauges): the tightest one that slides freely sets the value.

## Padding (foam + neoprene cover, no sewing)

Review page with the reasons, the section and the step sketches: `docs/sidepads/PAD_padding/index.html`; buying: `docs/sidepads/padding_shopping_list.md`.
Templates and printed tools: `padding/` (generated by `generator/sidepad_PAD_templates.py` from this FS's pad constants; it cross-checks the
pad-shell export and writes every number to `padding/padding_numbers.json`). Print `padding/sidepad_padding_A4.pdf` at **100 % / actual size**
and measure the 100 mm bar first.

**Decisions (lead, 2026-12-01; D-sp-025 update):** firm EVA at the back, soft EVA at the front, **stacked with no glue**; grey 3 mm neoprene,
darts glued with wetsuit cement. **Lead decision (lane 62): the cover's edge is GLUED to the clip ring** with neoprene contact cement
(Aquaseal NEO or the same polychloroprene wetsuit cement), so cover + ring are **one washable unit**: a toddler can't pinch the cover out of
the groove (the cover alone pulled out at about 3-16 N, ESTIMATE; glued, it holds as long as the ring, >= 40 N, ESTIMATE).

**Per pad:** 1 × 10 mm **firm EVA** (about Shore A 50, against the shell) + 1 × 10 mm **soft EVA** (Shore A 25–35, a **formamide-free / EN71**
play mat, toward the child) = 20 mm; 1 neoprene cover (3 mm, grey preferred, fabric side out). Kit = 2 pads. Same templates for both pads:
mark FRONT (the end that curls in) on every piece.

1. **Cut** both foam layers on the foam template (81.9 x 79.0), knife upright, 2-3 light passes.
2. **Bevel** the soft layer only: bevel guide on it (its bottom edge 5 mm in from the edge all round), blade flat on the 45 deg slope, one pass.
   5 mm legs keep the foam 0.2 mm inside the cover's R7.5 inner rim. The firm layer keeps a square edge.
3. **Stack, no glue**: firm layer on the shell, soft layer on top (bevel up), FRONT to the front. Nothing is glued: not the layers to each
   other, not the foam to the shell (the M5 pad screw is under it). The cover holds the stack; no solvent in the foam.
4. **Cover**: trace PDF page 2 (page 3 if the stack is 22 mm) on the neoprene's rubber side; cut the outline and the 8 darts. Glue each dart
   **edge to edge (butt, never overlap)** with **Aquaseal NEO** or a similar polychloroprene wetsuit cement: 2 thin coats on both cut faces,
   tacky, pinch, from the tip **up to the small step** in the dart's edge. The last 5 mm past the step stays **open** (a 1.5 mm gap in the
   groove), so no seam or glue bead ever sits under the ring. Wrap length 40.4 mm from the face line; the edge ends 2.0 mm down the groove.
5. **Wrap** upside down: cover fabric-side down, foam bevel-down in the blue face line, shell on top; pull the edge over the back and into the
   groove all round, opposite sides in turn.
6. **Clip (dry fit)**: press the ring in from a straight side until the barb clicks all round (its 45 deg lead-in guides it; about 3-10 N
   per spot, ESTIMATE). The ring sits flush; there is no edge to grip. Check the face is smooth, then mark the ring's edge line on the
   cover's back with a silver pen at 6-8 places and take ring + cover out together (step 8).
7. **Glue the cover to the ring** (once per cover; outdoors): with the ring lying in the cover's tail, put 2 thin coats of the contact
   cement on the ring's face that touches the cover and on the matching band of the cover's rubber side (inside the pen marks). Keep it
   **off the barb, its 45 deg lead-in and the 2 tool notches**, and off the fabric face. When both are tacky, lay the cover onto the ring
   from a straight side round to the marks, pressing as you go (contact cement grabs at once: no sliding). Cure 24 h before refitting,
   then refit the unit: foam on the shell, cover over it, ring pressed in until the barb clicks all round.
8. **Remove to wash** (an adult job, it needs a tool): put the tip of a small flat screwdriver (2.5-3 mm) in the ring's notch (top or
   bottom centre of the ring, on the back), twist it a quarter turn: the ring moves out 0.6 mm and the barb unhooks. Lift there and run the
   blade round the ring; the **ring + cover unit** comes off in one piece. **Hand-wash the unit at 30 C** with mild soap (the PETG ring is
   fine at 30 C; no machine, no dishwasher, no hot water); squeeze it in a towel, dry flat in the shade (no dryer / heater / sun). Wipe the
   foam with a damp cloth. Refit when fully dry (step 7, last sentence). If a glued spot lifts, re-glue it (step 7) before refitting.
9. **Air a new cover for several days in a ventilated room (the cement smell gone; 72 h minimum) before the child uses it. Glue outdoors.
10. **Heat**: never leave the pads on the dashboard or the rear shelf (glass, full sun): the PETG shell and ring soften at about 70 C.
   In the cabin they are fine (seats about 50 C on a 35 C day). Touch-test before seating the child.

Ring + groove (r5c-pad FS, `ring_fit` in the design notes): every groove / ring band is a true parallel offset of the outline, so the cover
is squeezed 3 -> 2.4 mm (20 %) all round (it was 2.85 at the corners, 5 %, no grip); barb 0.6 with a square retention face (self-locking;
pull-off >= 40 N for any grip >= 2 mm, ESTIMATE) and a 45 deg lead-in. A doubled cover (6 mm) would need 60-70 % squeeze: it does not fit;
the butt darts and the open dart ends keep it to one layer. Print the ring on its bottom end: the lead-in is a 45 deg face at the bed.

---

# Archive: Round 5b print guide


Use the STLs named by part number (`GBG-SP-<code>-<variant>-r5.stl`), exported from the Onshape Part Studio **"Side pads r5 - kit (print layout + coupon)"**, where every part is already in its print orientation. Measurement copies of the final parts are in `viewer/r5cad/` (local only, git-ignored): `fitted/` (Part Studio 1, chair coordinates, both sides with the wings), `print_layout/` (the left set as printed, plus the C7 coupon), `all_parts/` (every variant). They are Onshape tessellations at 0.02-0.05 mm for reviewers, not print files.

| Part | Orientation | Supports | Notes |
|---|---|---|---|
| AR carrier | on the nose's outer face (button pocket on the bed) | tree support under the arm bend only | the tongue's bending stresses run in the layer plane; the bar channel and tooth pocket open upward (no support) |
| BT button-catch | on its inner face (block, bar and tooth share the plane d' 13; the cap stands up) | none | the tooth's 6° face and 45° lead-in print as walls; the bar bends in the layer plane |
| TS tell sleeve | flat ring | none | orange PETG; the 1.0 split is printed open |
| DP depth piece | foot face down (tilted feet: the tilted face down) | none | dovetail flanks at 60° print clean; the nut pockets open on the bed side |
| PD pad shell | child side down | tree supports on the child side only | |
| RG clip ring | flat side down, or print flat and bend in | tree supports if printed curved | |
| CP blank cap | outer face down | none | crush ribs on the stub; nail notch under the rear edge |
| WG wing reprint | as the chair's wing; check the notch's bridged ceiling and the groove's roof in the slicer | slicer supports | the swell behind the cheek is solid: give it the same walls/infill as the cheek |

**Slicer modifiers (internal strength, no extra parts):** use 6 perimeters and 100 % infill in modifier volumes at
- the carrier's tongue (whole tongue, t' 1-25.5) and the arm root (first 15 mm),
- the button's bar and tooth,
- the wing's slot walls and the shoulder in front of the groove (outer wall t' 2-21, z 214-247),
- the tenon (the defined weak point, see REVIEW.md: keep it as specified so it breaks where intended).

**Assembly order:** bond the 4 Ø2 x 29 pins into the tenon bores with Loctite EA 9394 AERO, RT cure 5 days (they stop 2 mm short of the tenon tip). Press the M5 nut into the tenon's side slot (crush ribs). Drop the spring (OD 6, 8 coils, L0 16) into its slot and counterbore. Press the button-catch in and slide it down from the nose's top face into its channels until the flange clicks past the barb. Release it: the cap pops out into the lip. Snap the orange sleeve in under the lip (the split goes to the back). Press the two M5 nuts into the foot's pockets (crush ribs). Slide the pad's rail into a groove from the back until the snap bump clicks into its notch, then fit the M5 x 10 from the child side. Put the depth piece on the tenon and fit the M5 x 12. Fit the foam and the cover; press the clip ring in until the barb clicks.

**Taking the button out (service):** pry the sleeve out at its split with a pick, press the button, push the flange past the barb with the pick and lift the button out of the top.

**Fits to check on the coupon first:** sleeve snap (0.3/side), the latch click and the cam-in of the 45° lead-in, the barb, the crush ribs (0.3), the rail's snap bump, the nut crush ribs.

## Part numbers (lane 36, r5c)
- The carriers (all 8: AR-{L,R}-{L,S}-{LO,HI}) and the depth pieces (DP-*) carry **no engraved part number** (owner: a whole number on
  one clean hidden face, or none; no face fits a 3 mm number with a 1 mm margin). Keep the part number in the STL file name and write it
  on the part with a marker after printing. The pad shell keeps "PD r5c" (not yet checked by engrave_face.py).
- Lane 47 / fs47i: the button prints in a contrasting PETG, default charcoal (it is no longer the chair colour; orange stays the tell's).
