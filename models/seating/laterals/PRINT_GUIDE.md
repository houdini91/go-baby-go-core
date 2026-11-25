# Side pads Round 5c (mount X): print guide (Bambu P1S, PETG)

STLs by part number, exported from Onshape branch `sidepads-r5c-x` (Part Studio 1 mv 75521f19e72d9b44f80b79d5 = lane 28, Concept A straight push, metres; the
carriers from the two carrier tabs; the coupon from the kit option "Test coupon (F3)"). Local copies (git-ignored, regenerate from
Onshape): `viewer/review_r5c/cad/stl/` (review setting), `.../stl/carriers/` (8 carriers + pins), `.../stl/coupon/` (lane 29: 28 parts; lane 30: built and exported, all 28 present),
`.../stl/caps/` (2 pin caps). They are in **chair coordinates**: turn each part to the orientation below in the slicer.
Orientations and the overhang audit: ACCEPTANCE.md F2 / F2b (`cad/l14/print_audit*.log`, `cad/l15/release_roof_ca99.log`).

**Lane 30:** all 8 carriers export again (the L-HI pair was missing after lane 29); the HI carriers now carry the R8 facet crease like the LO ones.

**Print the coupon first** (ROUND5_PLAN 5c.17 / 5c tests): it sets the band clearance, the press force with PTFE and the click.

| Part | Orientation | Supports | Notes |
|---|---|---|---|
| WG wing reprint (L / R) | upright, as the chair's wing | slicer supports outside only: the bulge's outboard underside (~480 mm2, 31 deg) | inside the socket nothing needs support: teardrop roof at 46 deg, tooth undersides 45 deg, bridges <= 11. Residual 35-45 deg strips <= 3.5 wide at the roof's front ramp, rear guide-wedge taper and ridge blend |
| AR carrier (8) | **upright as fitted** (plug standing, collar down) | tree supports outside only: the plug floor arch, the collar underside, the arm, the tenon (750-1310 mm2) | the plug's d' faces and bearing bands print as walls; plug bending stays in the layer plane. Do NOT print it on the parent face (300 mm2 internal 37 deg overhangs) or on the plug's side (supports on the bearing face) |
| BT button (cap + plate + skirt + 3 webs + tip block with the foot pocket + 2 snap arms) | **z-HIGH face down** (lane 29: the long side WITH the shallow 0.75 jog in the cap outline on the bed; the other snap hook then points up) | none (lane 29 audit `cad/l29/print_audit_*.log`: 0 unsupported; the jog face and the arm print as bridges <= 9.9) | the z-high snap arm is inset 0.75 so its hook tip is flush with the bed face; spring-bore teardrop points up in this orientation; the snap arms flex in the layer plane |
| BL bolt (8 x 27, 30 deg lead-in, foot) | **z up** | none | lead-in and foot are in the profile; spring bore teardrop (lane 28 audit: 0 unsupported) |
| TS tell strip | flat, its d' face on the bed | none | orange PETG (lane 28 audit: 0 overhang) |
| PC pin cap (0 or 2) | flat outer face on the bed (cone up) | none | only when the static pins are not used |
| DP depth piece | joint end down (as r5b) | as r5b, on the hidden side (~390 mm2) | the review setting is D1; do not print **D0** until ROUND5_PLAN 5c.12 is settled |
| PD pad shell | child side down (as r5b) | tree supports on the child side only | back rim R1.5 (lane 17); pad screw M5 x 12 DIN 7991 in a countersink |
| RG clip ring | on its bottom end | none | |
| CPN-W coupon socket slice | upright, as the wing | as the wing | |
| CPN-P coupon plug end | upright, as the carrier | as the carrier | |
| CPN-G gauges (6) | on their back face, engraved face up | none | P0.25 / P0.35 / P0.45 plug, B0.10 / B0.15 / B0.25 band |
| CPN-G latch gauges (9, lane 29) | on their back face, engraved face up | none | C0.1 / C0.15 / C0.2 bolt in its CHANNEL (z + rear clearance per side; kit 0.15), K0.15 / K0.2 / K0.3 bolt top in the wing POCKET (front clearance; kit 0.20), W0.2 / W0.3 / W0.4 web in a web SLOT (per side; kit 0.3). The tightest one that slides freely sets the value |
| BT / BL coupon PTFE pair (lane 29) | as the kit button / bolt | none | the same parts, a second set for the lubricated run (mu ladder: dry vs PTFE); the bolt is engraved PTFE on its z-low face |
| CPN-SF spring fixture (lane 29: base + post, cap, stop sleeves L22 / L13.4) | flat, base / cap on their flat face, sleeves upright | none | C-SPR test: spring on the post, the base on a kitchen scale, press the cap down by hand and read the scale the moment the cap touches the sleeve top (L 22 = bolt, L 13.4 ~ button installed); accept k 0.070-0.095 N/mm |

**Slicer modifiers (internal strength, no extra parts):** 6 perimeters + 100 % infill in modifier volumes at the plug (whole plug,
throat to rear), the bolt pocket in the wing's bulge (socket wall t' -2..10, z 228-260), the arm root (first 15 mm),
and the tenon (the defined weak point: keep it as specified so it breaks where intended).

**Dry PTFE (dry-film spray, BOM GBG-SP-PT-r5c):** optional, a light coat on the bolt's sides and the button's skirt / webs only
if the coupon's press force is above 12 N dry (model: press 10.0 N at mu 0.2, 12.8 at mu 0.3; insertion 14.9 N at mu 0.3).

**Assembly order (one way only; the parts are captive once the shaft is in):**
1. Cut 4 carbon Ø2 pins to 22 in the gauge's Ø2 lane (SP-2 22) and bond them into the tenon bores with high-Tg epoxy; let it cure.
   Cut 4 more as spares (the pins are the designed weak point).
2. Press the two M5 nuts into the plug's nut pockets (crush ribs), and the tenon's M5 nut into its side slot.
3. PTFE as above.
4. Press the orange tell strip into its slot in the lower wall of the button well (it sits 0.8 back from the wall).
5. Bolt spring onto the guide post in the bolt channel; the button spring onto its boss in the well.
6. Slide the bolt's foot into the button's foot pocket ALONG z (from either end; the bolt is symmetric in z). Bolt + button are now
   one pair: the button follows the bolt both ways.
7. Drop the pair in from the parent side: the bolt into its channel (onto its spring), the webs between the ribs, the cap into the
   well; push until the two snap arms click under their ledges (cap flush). The pair is captive (the snap ledges hold the button,
   the button holds the bolt's foot; the channel keeps the foot from sliding out in z).
8. Check: press the button (bolt goes in, orange shows), let go (flush, orange hidden).
9. Depth piece onto the tenon, M5 x 12 countersunk. The two M5 nuts into the foot's pockets; slide the pad's rail into a groove
    until the snap bump clicks; M5 x 12 countersunk (DIN 7991, flush) from the child side. Foam + cover; press the clip ring in
    until the barb clicks.
10. On the chair: push the plug straight into the mouth (no turn); the bolt rides its lead-in and clicks into the pocket. The orange
    tell shows while the bolt is held in and hides only when the bolt is fully out (latched). Either fit
    the two M5 x 20 static pins from the parent side into the plug's nuts, or press the two flush caps in.
Connect with the child's hands clear of the wing's front face (the collar stops 5.5 in front of it: no closing gap, lane 28 pinch check).

**Release:** press the button fully (orange shows), pull the kit straight out. Static pins must be out first: with
the pins fitted the button still sinks and shows orange, but the kit does NOT release. Keep unused pins and caps in the kit bag.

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
