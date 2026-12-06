# ID proposal: r5c-flush-oval (industrial design / 3D modeller)
Sketches (traced from cad/stl, frame r5c_S; today's parts solid, concept dashed): sk1.svg (A, z 280 plan), sk2.svg (C, t' -21 front section), sk3.svg (B, z 244 plan). Specs: s1-3.json.

## Idea: the 5.5 neck is a deliberate groove, not a gap
You can't close the neck (PINCH-5), so **show it as a groove**, the way the pommel's recess has a soft rim. Today the 5.5 gap has two
square, flat faces (collar rear, wing leading face) and a plug floor 2-5 mm down. That reads as a stand-off with a shadow slot.
Round both sides of the gap into each other so it becomes one **round-bottomed groove** that runs all around the plug, at constant width.
Fillets only remove material, so the closest-point clearance stays >= 5.5 (5.7 today). The rule still holds; check it again after the change.

## A. Cove spec (what gets what)
| Edge | Today | Proposal |
|---|---|---|
| Collar rear perimeter (outer edge, full loop) | square, flat ring 4.5 wide | **R4 tangent roll** (COL_W 4.5 leaves ~0.5 land; use R3.5 if the land < 0.3). No flat rear face is visible. |
| Collar rear face -> plug top (inside corner) | sharp | **R2 cove** (groove bottom, left side) |
| Wing leading-face rim (parent + top + bottom; child side same R for symmetry) | ~R3 (d' 23.2 at t' -14.2 -> 26.1 at -12) | **R4 tangent**, constant all round the face. Silhouette unchanged (it only rounds the corner) |
| Wing mouth lip (into the exhaust) | R1.5 (lane 35 open) | **R2 trumpet**, groove bottom, right side |
| Collar outline (front view) | ears: +6 top, +5 bottom vs plug | **Concentric with the wing face outline** so the groove is the same width on all 4 sides (an evenly spaced shut line, like a fuel-filler door) |
| Collar parent surface vs wing parent surface (world x) | collar proud 0.8-0.9 | **0 to 0.5 shy, never proud**: the collar continues the wing's tangent plane across the groove |
| Arm -> collar | step | **R >= 15 tangent flare**: the collar reads as the arm swelling to meet the wing (trumpet), not as a ring |

Section result (sk1): two R4 rolls facing each other over a 5.7 floor, so the groove is ~13 wide at the surface, 2-5 deep, and soft-edged.
What the parent sees: **side**: one silhouette from pad arm to wing tip, cut by a single soft groove line (a gradient, not a black slit).
**Front**: an evenly spaced stadium groove around the plug, with no ears. **Standing 3/4**: the collar crest (C) and the tell window, with the groove
as a thin shaded ring. **Kit-off**: the wing tip has a softly rolled R4 face and a trumpet-lipped port. It looks like a designed exhaust, with no sharp
rim and nothing to trap a finger (the port is unchanged). Child side: same radii, so the child touches nothing sharp, kit on or off.
Cost: the collar rear roll cuts ~4 mm of the visible ring, so check the bolt and the tell flag clearances (CAD lane). No print change:
the rolls are on the collar perimeter and the wing face; collar prints as today (its rear R4 is a <= 45 deg overhang if printed nose-down, else on top).

## B. Button: 12 x 24 stadium on the 37 deg facet
- Outline: long axis along z, centred z 244 (matches the bolt foot z 230.5-257.5). Across the facet: centred on the facet's mid-width, and
  **ends >= 2.0 before the R4 roll's tangent line** (the button must not cut the groove). If the facet can't fit 12 + 2 + 2, take the roll to R3 over z 228-260 only.
- Scoop: shallow ellipsoid, **1.2 deep at the centre**, offset 1.5 toward the rear (the thumb pushes in -d'), 0.6 land at the perimeter,
  edge R1.5 to the bezel, bezel gap 0.35. Chair colour; orange only when NOT latched (C1). Flush with the facet when latched (+0/-0.2).
- **No dark slots:** replace the 3 webs with **ONE central web, 8 wide (z 240-248)**, in one slot 8.6 wide. The web's parent-facing top
  **is the neck floor** when latched (flush, same surface and fillets). So, latched, the parent sees a 0.3 hairline each side inside the
  groove bottom and no notches. The slot opens only while a thumb is pressing over it. Mech expert to confirm the single web carries
  the press / return (8 wide >= 3 x 4 today in z) and stays centred (no rocking with end presses: the stadium ends are 12 from the web centre).
- Blind, one-handed: the thumb finds the scoop on the facet (the only concave spot), presses square, pulls. Latched = the button is flush and there is no orange, plus the flag on top.

## C. The two bumps
- **Collar top ear (z 305.9 vs plug 299.9): functional (it houses the D-sp-003 tell window 8 x 3.2), so keep it but stop it looking like an ear.**
  Front view (sk2): replace the ear and the bottom lip with **one R11 crest arc over the full collar width**, rising to the same 305.9 so
  the window fits, tangent to the collar sides. Side view: from the crest, fall forward to the arm top with an **R >= 20 tangent** and roll it into the groove at the back with the R4.
  Window: a recess with an R1.5 rim, its long side along t', on the crest's flat top 3 mm. Bottom lip (205.3 vs 210): blend it into the plug with **R6**.
- **Wing bolt bulge (d' 27 -> 31.9 over t' -10..+20, z 224-262): functional (it holds the bolt pocket, CLOSED D-sp-008), so keep it and fair it.**
  Today it starts 4.3 behind the face, a 4.9 rise in ~4 mm (sk3). That is the lump. **Start the ramp at the face rim** (t' -14.3, d' 27 -> 31.9 by t' -6,
  <= 30 deg, G2), and **fade it vertically over 15 mm** (z 209-224 and 262-277, <= 15 deg), with a rear fade of >= 30 mm. Then match the collar facet's
  outer edge to the bulge rim at button height, so the button sits on a local "pod" that spans the groove. The bulge then reads as the reason the
  button is there. Check D3b = 0 and the wing outline in the side view (the bulge is parent side only, within the agreed ~15 mm).

## Open / for others
Mech: single-web press/return/re-latch, and the web as a flush floor filler. Safety: re-run PINCH-5 closest point after the rolls. It should rise, not fall.
CAD: whether COL_W 4.5 takes R4 (else R3.5); the wing rim R4 vs the mouth wall thickness (7 parent / 9 child).
