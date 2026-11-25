# Side pads Round 5c (mount X): print guide (Bambu P1S, PETG)

STLs by part number, exported from Onshape branch `sidepads-r5c-x` (Part Studio 1 mv 8cb501647222d595275fdd10 = lane 17, metres; the
carriers from the two carrier tabs; the coupon from the kit option "Test coupon (F3)"). Local copies (git-ignored, regenerate from
Onshape): `viewer/review_r5c/cad/stl/` (review setting), `.../stl/carriers/` (8 carriers + pins), `.../stl/coupon/` (17 parts),
`.../stl/caps/` (2 pin caps). They are in **chair coordinates**: turn each part to the orientation below in the slicer.
Orientations and the overhang audit: ACCEPTANCE.md F2 / F2b (`cad/l14/print_audit*.log`, `cad/l15/release_roof_ca99.log`).

**Print the coupon first** (ROUND5_PLAN 5c.17 / 5c tests): it sets the band clearance, the press force with PTFE and the click.

| Part | Orientation | Supports | Notes |
|---|---|---|---|
| WG wing reprint (L / R) | upright, as the chair's wing | slicer supports outside only: the bulge's outboard underside (~480 mm2, 31 deg) | inside the socket nothing needs support: teardrop roof at 46 deg, tooth undersides 45 deg, bridges <= 11. Residual 35-45 deg strips <= 3.5 wide at the roof's front ramp, rear guide-wedge taper and ridge blend |
| AR carrier (8) | **upright as fitted** (plug standing, collar down) | tree supports outside only: the plug floor arch, the collar underside, the arm, the tenon (750-1310 mm2) | the plug's d' faces and bearing bands print as walls; plug bending stays in the layer plane. Do NOT print it on the parent face (300 mm2 internal 37 deg overhangs) or on the plug's side (supports on the bearing face) |
| BT button | on its stadium side (24 along the bed) | none | jaws open downward as printed |
| CT catch | on its child-side face | none | its bearing faces print as walls; 'CT r5c' engraved in the pocket side |
| RD release shaft | on its paddle flat | none | |
| RA release arm | flat, on its front face | none | tip sphere prints as is |
| RK rear key plug | flat, on its front face | none | crush ribs |
| TS tell sleeve | flat ring | none | orange PETG |
| PC pin cap (0 or 2) | flat outer face on the bed (cone up) | none | only when the static pins are not used |
| DP depth piece | joint end down (as r5b) | as r5b, on the hidden side (~390 mm2) | the review setting is D1; do not print **D0** until ROUND5_PLAN 5c.12 is settled |
| PD pad shell | child side down (as r5b) | tree supports on the child side only | back rim R1.5 (lane 17); pad screw M5 x 12 DIN 7991 in a countersink |
| RG clip ring | on its bottom end | none | |
| CPN-W coupon socket slice | upright, as the wing | as the wing | |
| CPN-P coupon plug end | upright, as the carrier | as the carrier | |
| CPN-G gauges (6) | on their back face, engraved face up | none | P0.25 / P0.35 / P0.45 plug, B0.10 / B0.15 / B0.25 band |

**Slicer modifiers (internal strength, no extra parts):** 6 perimeters + 100 % infill in modifier volumes at the plug (whole plug,
throat to rear), the side teeth and the catch notch in the wing (socket walls t' -14..10, z 205-290), the arm root (first 15 mm),
and the tenon (the defined weak point: keep it as specified so it breaks where intended).

**Dry PTFE (dry-film spray, BOM GBG-SP-PT-r5c):** a light coat on the release arm's tip sphere and the button's jaws (the release
ball) and the release shaft's journals ONLY. NOT on the catch, its pocket or the notch: the catch must hold by its shape, and
PTFE on its bearing face lowers the friction that today helps keep it down (mech review 2026-11-25, finding 1). Let it dry.
Without it the press force rises to ~18 N (mu 0.3); with it the target is 8-12 N (the coupon measures it).

**Assembly order (one way only; the parts are captive once the shaft is in):**
1. Cut 4 carbon Ø2 pins to 22 in the gauge's Ø2 lane (SP-2 22) and bond them into the tenon bores with high-Tg epoxy; let it cure.
   Cut 4 more as spares (the pins are the designed weak point).
2. Press the two M5 nuts into the plug's nut pockets (crush ribs), and the tenon's M5 nut into its side slot.
3. PTFE as above.
4. Squeeze the orange tell sleeve into the collar bore from outside.
5. Hook the release arm's tip sphere up into the button's jaws (they open only at the bottom; the arm hangs below the button,
   hub toward the child side).
6. Push button + arm in through the sleeve until the arm's lug meets the stop wall (button flush).
7. Catch + catch spring into the carrier from below; hold the catch at its rest height (lane 17, design review: this was step 4,
   with the catch held in a pocket open at the bottom through three steps; now it goes in last before the shaft).
8. Straight away: release shaft from the rear: the paddle into the catch's C-slot (this holds the catch), the front through the
   hub's double-D.
9. Press the rear key plug in (crush ribs). The button can no longer come out (pull-off >= 40 N).
10. The two return springs onto their pegs in the plug's rear pockets.
11. Depth piece onto the tenon, M5 x 12 countersunk. The two M5 nuts into the foot's pockets; slide the pad's rail into a groove
    until the snap bump clicks; M5 x 12 countersunk (DIN 7991, flush) from the child side. Foam + cover; press the clip ring in
    until the barb clicks.
12. On the chair: push the plug into the mouth at -15 deg and let the cams turn it home (click; the orange ring hides). Either fit
    the two M5 x 20 static pins from the parent side into the plug's nuts, or press the two flush caps in.
Connect with the child's hands clear of the wing's front face (the collar closes on it in the last few degrees; ROUND5_PLAN 5c.13).

**Release:** press the button; the return springs turn the kit back about 3 mm; pull it out. Static pins must be out first: with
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
