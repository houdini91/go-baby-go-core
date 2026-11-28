# Side pads Round 5c (mount X): print guide (Bambu P1S, PETG)

STLs by part number, exported from Onshape branch `sidepads-r5c-x` (Part Studio 1; the microversion is in ACCEPTANCE.md, lane 32
block: Concept A straight push, metres). The 8 carriers come from the two carrier tabs, the coupon from the kit option "Test coupon
(F3)". Local copies (git-ignored, regenerate from Onshape): `viewer/review_r5c/cad/stl/` (review setting), `.../stl/carriers/`
(8 carriers), `.../stl/coupon/`, `.../stl/caps/` (2 pin caps). They are in **chair coordinates**: turn each part to the
orientation below in the slicer. Overhang audit: `cad/l29/print_audit.py` (logs per lane in cad/l3x/).

## Lane 47 changes (D-sp-021 / D-sp-022)
- **Fit pads with the child out of the seat.** The collar now closes flush onto the wing (a 0.4 mm seam), so the last millimetres of the push close a gap a finger could be in. That is an adult fitting step only (D-sp-021): push the pad home with the seat empty, then seat the child.
- **No tell flag** (TF part removed). The orange tell strip in the button well is the only tell: orange visible next to the oval = not latched.
- **Button (BT):** one 15 x 32 oval with a 1.2 mm dish, 2 spring lugs at its front end and a fin under the cap. Print it in a **contrasting colour (default charcoal)**, front (-t') face down as before; check the lugs need no support in the slicer (UNDETERMINED until the print audit of the lane 47 export).
- **Springs:** 3 per carrier (1 bolt + 2 button), all Lee CI 012EG 13 M. Weigh the 2 button springs first: 1.84 N (188 g) each at 14.3 mm. Drop each into its seat bore (over the guide pin) before the button goes in.
- **Spring fixture stop sleeves:** L 16.5 (bolt) and L 14.3 (button), was 19.4 / 14.5.

**Print the coupon first** (ROUND5_PLAN 5c.17 and the coupon tests below): it sets the clearances, the press force and the click.

| Part | Orientation | Supports | Notes |
|---|---|---|---|
| WG wing reprint (L / R) | upright, as the chair's wing | slicer supports outside only: the bulge's outboard underside | inside the socket nothing needs support (teardrop roofs, bridges <= 11) |
| AR carrier (8) | **upright as fitted** (plug standing, collar down) | tree supports outside only: the plug floor arch, the collar underside, the arm, the tenon | the plug's d' faces and bearing bands print as walls; plug bending stays in the layer plane. Not on the parent face, not on the plug's side |
| BT button (lane 37: 12 x 24 STADIUM cap with a thumb scoop + skirt + 2 webs + tip block with the foot pocket + 2 snap arms) | **front (-t') face down** (the flat 12 x ~6 straight side of the stadium; no jog any more) | none (brim advised: 25 mm tall on a small foot) | lane 37: the stadium's end arcs start tangent to the bed (~1.8 mm of > 45 deg arc at each end, r 6): accepted as a small bridge-like start; the print audit models only the old z-face-down orientation (UNDETERMINED for the new one). Old lane-29/32 notes for the z-high face no longer apply. |
| BL bolt (8 x 27, 30 deg lead-in, foot) | **z up** | none | spring bore teardrop + end-coil grip at its top |
| TS tell strip | flat, its d' face on the bed | none | **orange PETG**. Lane 32: it SNAPS into its recess (a bump on each end) |
| TF tell flag (lane 33) | flat, its -t' face on the bed (stem + head lie flat) | none | **orange PETG**. The standing-view tell: its foot snaps into a socket in the button's z-high face (2 detent bumps) |
| PC pin cap (0 or 2) | flat outer face on the bed (cone up) | none | only when the static pins are not used |
| DP depth piece | joint end down | as r5b, on the hidden side | the review setting is D1; do not print **D0** until ROUND5_PLAN 5c.12 is settled |
| PD pad shell | child side down | tree supports on the child side only | pad screw M5 x 12 DIN 7991 in a countersink |
| RG clip ring | on its bottom end | none | |
| CPN coupon parts | as the kit part they copy; gauges on their back face, engraved face up | as the kit part | see the coupon tests below |

**Slicer modifiers (internal strength, no extra parts):** 6 perimeters + 100 % infill in modifier volumes at the plug (whole plug,
throat to rear), the bolt pocket in the wing's bulge (socket wall t' -2..10, z 228-260), the arm root (first 15 mm), and the tenon
(the defined weak point: keep it as specified so it breaks where intended).

**Dry PTFE (BOM GBG-SP-PT-r5c):** optional, a light coat on the bolt's sides and the button's skirt / webs only if the coupon's dry
press is above 12 N (lane 32 model with the stock spring and bore drag: press 7.8 N at mu 0.2, 10.0 at mu 0.3; insertion 11.6 N).

**Assembly order (one way only; the parts are captive once the pair is in):**
1. Cut 4 carbon Ø2 pins to 22 in the gauge's Ø2 lane (SP-2 22) and bond them into the tenon bores with high-Tg epoxy; let it cure.
   Cut 4 more as spares (the pins are the designed weak point).
2. Press the two M3 nuts (lane 37: static pins are M3 x 20 now) into the plug's nut pockets from the plug's inner face (crush ribs; lane 32: the pockets sit near the
   plug's rear end), and the tenon's M5 nut into its side slot.
3. PTFE as above (only if needed).
4. Push the orange tell strip into its recess in the lower wall of the button well until both end bumps click.
5. Springs (the ONE stock type, Lee CI 012EG 13 M): push one spring's end into the BOLT's spring bore until the end coil grips;
   push the other into the BUTTON's bore the same way. Each spring now hangs from its part (no loose spring at step 7).
6. Slide the bolt's foot into the button's foot pocket ALONG z (from either end; the bolt is symmetric in z). Bolt + button are now
   one pair: the button follows the bolt both ways.
7. Drop the pair in from the parent side: the bolt's spring over its guide post, the button's spring over its guide pin on the boss,
   the webs between the ribs, the cap into the well; push until the two snap arms click under their ledges.
7b. Lane 33, tell flag: press the button down about 3 mm and hold it; drop the orange flag in through the small window on the TOP
   of the collar, foot first, and push its foot into the socket in the button until it clicks (2 bumps). Let go: the flag slides
   under the collar top and the window shows no orange.
8. Check: press the button (bolt goes in, orange shows in the well AND in the collar-top window), let go (orange hidden in both). Kit OFF the cap stands about 0.5 proud of the
   facet: that is right (lane 32: on the chair the bolt's top lands on the pocket floor and the cap sits flush; the snap arms then
   only keep the pair in when the kit is off).
9. Depth piece onto the tenon, M5 x 12 countersunk. The two M5 nuts into the foot's pockets; slide the pad's rail into a groove
   until the snap bump clicks; M5 x 12 countersunk (DIN 7991, flush) from the child side.
10. Foam + cover; press the clip ring in until the barb clicks.

**Connecting (parent instructions):**
- **Fit the pads before seating the child; keep children's hands clear while connecting.** (The push moves the pad inboard about
  15 mm and rearward about 19 mm, and the collar closes from 12 mm to 5.5 mm in front of the wing: owner decision 2026-11-26.)
- Push the plug straight into the mouth (no turn); the bolt rides its lead-in and clicks into the pocket. The orange tell shows
  while the bolt is held in and hides only when the bolt is fully out (latched). Look at the button after every connect.
- Then either fit the two M3 x 20 static pins (lane 37, was M5) from the parent side into the plug's nuts, or press the two flush caps in.

**Release:** press the button fully (orange shows), pull the kit straight out.
- **With the static pins fitted the kit does NOT release, even though the button sinks and shows orange.** Orange then means
  "the latch is open", not "the kit is free": take both pins out first. Never pull hard against the pins.
- Spare caps (lane 33): park them in the pockets in the depth piece's tenon socket floor (cone first, press until the stem's
  rib grips) BEFORE fitting the depth piece onto the tenon; the tenon then covers them. Spare M3 x 20 pins + nuts: no pocket yet
  (see ACCEPTANCE, lane 33 open item): keep them out of the child's reach. Never leave pins or caps loose near the child.
- **Collar-top window (lane 33):** a standing parent can check the latch from above: any orange in the small window on the top
  of the collar means the bolt is NOT home. A window that shows no orange even with the button pressed means the flag is missing.

**Coupon tests (lane 32 additions in bold):**
- C-PRESS: press force with the thumb at the cap's centre and at **both ends of the cap in t' AND in z** (dry, then PTFE); <= 12 N.
- C-RET / C-RELATCH: the button returns and the bolt re-latches by itself from every point of the stroke.
- **C-HOOK: 500 connects at room temperature, then 24 h at 60 °C with the pair in, kit off (the hooks then carry the spring preload);
  inspect the hooks and the up-stop (the bolt top on the pocket floor): no whitening, no set, the cap still flush when connected.**
- **C-PULL: a full printed CARRIER (not the coupon plug end) in a printed wing, latched, static pins OUT (the empty pin bores are the
  worst case), pulled at a pad CORNER in the lateral direction to the 348 N fuse load: the carrier must not crack before the fuse.**
  (The coupon plug end cannot prove the plug's strength.)
- C-SPR: the spring fixture (stop sleeves L 19.4 bolt / L 14.5 button): F = k (44.45 - L); accept k 0.055-0.067 N/mm (Lee +-10 %).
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

## Part numbers (lane 36)
- The carriers (all 8: AR-{L,R}-{L,S}-{LO,HI}) and the depth pieces (DP-*) carry **no engraved part number** (owner: a whole number on
  one clean hidden face, or none; no face fits a 3 mm number with a 1 mm margin). Keep the part number in the STL file name and write it
  on the part with a marker after printing. The pad shell keeps "PD r5c" (not yet checked by engrave_face.py).
- The button prints in the chair colour; the charcoal in the CAD views is display only.
