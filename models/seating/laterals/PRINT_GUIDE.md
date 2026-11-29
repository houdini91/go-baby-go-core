# Side pads Round 5c (mount X): print guide (Bambu P1S, PETG)

STLs by part number, exported from Onshape branch `sidepads-r5c-x` (Part Studio 1; the microversion is in ACCEPTANCE.md, lane 32
block: Concept A straight push, metres). The 8 carriers come from the two carrier tabs, the coupon from the kit option "Test coupon
(F3)". Local copies (git-ignored, regenerate from Onshape): `viewer/review_r5c/cad/stl/` (review setting), `.../stl/carriers/`
(8 carriers), `.../stl/coupon/`, `.../stl/caps/` (2 pin caps). They are in **chair coordinates**: turn each part to the
orientation below in the slicer. Overhang audit: `cad/l29/print_audit.py` (logs per lane in cad/l3x/).

**Print the coupon first** (ROUND5_PLAN 5c.17 and the coupon tests below): it sets the clearances, the press force and the click.
**Before printing anything, weigh 2 stock springs** at 14.3 mm (build pack test plan, test 0): the 2-spring oval button holds its
force rules only within about -1.5 / +2 % of the nominal spring rate (D-sp-022, S2).

| Part | Orientation | Supports | Notes |
|---|---|---|---|
| WG wing reprint (L / R) | upright, as the chair's wing | slicer supports outside only: the bulge's outboard underside | inside the socket nothing needs support (teardrop roofs, bridges <= 11) |
| AR carrier (8) | **upright as fitted** (plug standing, collar down) | tree supports outside only: the plug floor arch, the collar underside, the arm, the tenon | the plug's d' faces and bearing bands print as walls; plug bending stays in the layer plane. Not on the parent face, not on the plug's side |
| BT button (15 x 32 oval cap + skirt + 2 webs + tip block with the foot pocket + 2 snap arms + spring lug) | **z-HIGH face down** [CHECK after final CAD: the print face of the lane 47 oval button] | none | lane 47: one 15 x 32 oval with a 1.2 mm thumb dish; the lug forward of the oval holds the 2 button springs, each bore ends in a 1.2 mm GRIP that holds the spring's end coil |
| BL bolt (8 x 27, 30 deg lead-in, foot) | **z up** | none | spring bore teardrop + end-coil grip at its top |
| TS tell strip | flat, its d' face on the bed | none | **orange PETG**. Lane 32: it SNAPS into its recess (a bump on each end) |
| PC pin cap (0 or 2) | flat outer face on the bed (cone up) | none | only when the static pins are not used |
| DP depth piece | joint end down | as r5b, on the hidden side | the review setting is D1; do not print **D0** until ROUND5_PLAN 5c.12 is settled |
| PD pad shell | child side down | tree supports on the child side only | pad screw M5 x 12 DIN 7991 in a countersink |
| RG clip ring | on its bottom end | none | |
| CPN coupon parts | as the kit part they copy; gauges on their back face, engraved face up | as the kit part | see the coupon tests below |

**Slicer modifiers (internal strength, no extra parts):** 6 perimeters + 100 % infill in modifier volumes at the plug (whole plug,
throat to rear), the bolt pocket in the wing's bulge (socket wall t' -2..10, z 228-260), the arm root (first 15 mm), and the tenon
(the defined weak point: keep it as specified so it breaks where intended).

**Dry PTFE (BOM GBG-SP-PT-r5c):** optional, a light coat on the bolt's sides and the button's skirt / webs only if the coupon's dry
press is above 12 N (lane 47 model, 2-spring oval button: press 8.7 N at the oval centre, 11.3 N worst at mu 0.2, 14.6 N worst at mu 0.3;
insertion 4.4 N).

**Assembly order (one way only; the parts are captive once the pair is in).** Fit and remove the pads with the child OUT of the
seat: the collar closes flush onto the wing at the end of the push (D-sp-021), so this is an adult-only step.
1. Cut 4 carbon Ø2 pins to 22 in the gauge's Ø2 lane (SP-2 22) and bond them into the tenon bores with high-Tg epoxy; let it cure.
   Cut 4 more as spares (the pins are the designed weak point).
2. Press the two M5 nuts into the plug's nut pockets from the plug's inner face (crush ribs; lane 32: the pockets sit near the
   plug's rear end), and the tenon's M5 nut into its side slot.
3. PTFE as above (only if needed).
4. Push the orange tell strip into its recess in the lower wall of the button well until both end bumps click.
5. Springs (the ONE stock type, Lee CI 012EG 13 M; 3 per carrier, from the weighed batch): push one spring's end into the BOLT's
   spring bore until the end coil grips (installed length 16.5); push the other TWO into the two bores in the BUTTON's lug (forward
   of the oval) the same way (installed length 14.3). Each spring now hangs from its part (no loose spring at step 7).
6. Slide the bolt's foot into the button's foot pocket ALONG z (from either end; the bolt is symmetric in z). Bolt + button are now
   one pair: the button follows the bolt both ways.
7. Drop the pair in from the parent side: the bolt's spring over its guide post, the button's two springs over their two guide pins,
   the webs into their slots, the button's notch over the rib, the oval cap into the well; push until the two snap arms click under
   their ledges.
8. Check: press the button (bolt goes in, orange shows in the well), let go (orange hidden). Kit OFF the oval cap stands about
   0.5 proud of the collar's face: that is right (lane 32: on the chair the bolt's top lands on the pocket floor and the cap sits flush; the snap arms then
   only keep the pair in when the kit is off).
9. Depth piece onto the tenon, M5 x 12 countersunk. The two M5 nuts into the foot's pockets; slide the pad's rail into a groove
   until the snap bump clicks; M5 x 12 countersunk (DIN 7991, flush) from the child side.
10. Foam + cover; press the clip ring in until the barb clicks.

**Connecting (parent instructions):**
- **Fit the pads with the child out of the seat; keep children's hands clear while connecting.** (The push moves the pad inboard
  about 15 mm and rearward about 19 mm, and the collar closes flush onto the wing with one even soft seam: owner decisions D-sp-021 /
  D-sp-022, 2026-11-28. The 5 mm pinch rule no longer applies to this seam: it is an adult-only fitting step.)
- Push the plug straight into the mouth (no turn); the bolt rides its lead-in and clicks into the pocket. The orange tell shows
  while the bolt is held in and hides only when the bolt is fully out (latched). Look at the button after every connect.
- Then either fit the two M5 x 20 static pins from the parent side into the plug's nuts, or press the two flush caps in.

**Release:** press the button fully (orange shows), pull the kit straight out.
- **With the static pins fitted the kit does NOT release, even though the button sinks and shows orange.** Orange then means
  "the latch is open", not "the kit is free": take both pins out first. Never pull hard against the pins.
- Spare caps (lane 33): park them in the pockets in the depth piece's tenon socket floor (cone first, press until the stem's
  rib grips) BEFORE fitting the depth piece onto the tenon; the tenon then covers them. Spare M5 x 20 pins + nuts: no pocket yet
  (see ACCEPTANCE, lane 33 open item): keep them out of the child's reach. Never leave pins or caps loose near the child.

**Coupon tests (lane 32 additions in bold):**
- C-PRESS: press force with the thumb at the cap's centre and at **both ends of the cap in t' AND in z** (dry, then PTFE); <= 12 N.
- C-RET / C-RELATCH: the button returns and the bolt re-latches by itself from every point of the stroke.
- **C-HOOK: 500 connects at room temperature, then 24 h at 60 °C with the pair in, kit off (the hooks then carry the spring preload);
  inspect the hooks and the up-stop (the bolt top on the pocket floor): no whitening, no set, the cap still flush when connected.**
- **C-PULL: a full printed CARRIER (not the coupon plug end) in a printed wing, latched, static pins OUT (the empty pin bores are the
  worst case), pulled at a pad CORNER in the lateral direction to the 348 N fuse load: the carrier must not crack before the fuse.**
  (The coupon plug end cannot prove the plug's strength.)
- C-SPR: the spring fixture (stop sleeves L 16.5 bolt / L 14.3 button): F = k (44.45 - L); accept k 0.055-0.067 N/mm (Lee +-10 %).
- The clearance ladders (P / B / C / K / W gauges): the tightest one that slides freely sets the value.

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

**Assembly order:** bond the 4 Ø2 x 29 pins into the tenon bores with high-Tg epoxy (they stop 2 mm short of the tenon tip). Press the M5 nut into the tenon's side slot (crush ribs). Drop the spring (OD 6, 8 coils, L0 16) into its slot and counterbore. Press the button-catch in and slide it down from the nose's top face into its channels until the flange clicks past the barb. Release it: the cap pops out into the lip. Snap the orange sleeve in under the lip (the split goes to the back). Press the two M5 nuts into the foot's pockets (crush ribs). Slide the pad's rail into a groove from the back until the snap bump clicks into its notch, then fit the M5 x 10 from the child side. Put the depth piece on the tenon and fit the M5 x 12. Fit the foam and the cover; press the clip ring in until the barb clicks.

**Taking the button out (service):** pry the sleeve out at its split with a pick, press the button, push the flange past the barb with the pick and lift the button out of the top.

**Fits to check on the coupon first:** sleeve snap (0.3/side), the latch click and the cam-in of the 45° lead-in, the barb, the crush ribs (0.3), the rail's snap bump, the nut crush ribs.
