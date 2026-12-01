# Button clean-up: handoff to the CAD lane (C2 = trim ring + domed cap; l55e design lane, local only, 2026-12-01)

**Owner (D-sp-023):** "ring yes, domed cap (pillow), no inner oval". Quote: "I think it's nicer if it's a bulge, not one with an odd oval in the non-centre of it."

**C2:** a flush printed trim ring (same white as the collar) around a centred 11 x 27 stadium cap, tilted 5.0 deg so it runs parallel to the wing edge, with a 0.5 gap on the face.
- The cap face is a smooth pillow, with no dish, scoop or inset:
  - the rim stands +0.2 above the ring and rolls off with R1.5 into the walls;
  - the pillow rises 1.1 = 1.1 x (1-(u/5.5)^2)(1-(v/13.5)^2) on the tilted cap axes;
  - **crown +1.30 above the ring**, at the cap centre in the face view (crown y,z 77.36 / 244.0 = cap centre).
- Profile across: -1.3 / 0.77 / 1.08 / 1.24 / **1.30** / 1.27 / 1.16 / 0.98 / 0.75 / 0.35 / -1.3. The ends are at 0.6 to 0.9.
- **Changed vs l55d C (needs the owner's OK; the ring look changes):**
  - The ring is 1.8 thick (was 2.0). That brings the axial press to 12.26 N.
  - The ring's outer offset is **9.5** (was 5.5). The spring-lug pockets at BSP_T -29.5 reach 8.51 face-mm past the aperture, and the 5.5 ring did NOT cover them. That was an l55d error: it would have left an open slot or blocked the drop-in.
  - The 9.5 ring ends 0.9 mm from the collar face's front edge.
  - Alternative that keeps the approved 5.5 ring: springs at -26.4 and press 13.65 N axial (over the 12.5 target). Render: img/C2r55*.png.
- Assembly order: button + bolt drop in along -d' -> springs -> ring presses on along -d' (snap hooks, ESTIMATE). The plate is wider than the aperture, so the button is captive. The ring is the up-stop.

## Patch
Use `patches/l55e_C2_constants.diff` against the lane-53 FS. It contains constants only: NOT applied, NOT MCP-tested. `git apply --check` is OK.
- It replaces `l55d_C_constants.diff`, which commented out BTN_Z, BSP_Z.. and LUG_ROOF.. by accident. **Don't use that one.**
- New constants: BTN_T/BTN_CLR, PLATE_T, STAD, STAD_TILT, RING [9.5, 1.8, 1.2, 0.15, 0.5], DOME [0.2, 1.1, 1.5], BSP_T -29.5, LUG_T, TELL2.

CAD still to write:
1. `tzStadium`, the cap and the aperture rotate by STAD_TILT.
2. The cap column and the aperture are **extrusions along d'**. A cap face that is a heightfield along x, or a face-aligned rim on the cap column, collides with the ring by 3.87 mm3 (the l55d mock-up did). The aperture's R1.5 rim is measured on the face.
3. Delete the DISH block. The DOME top is a lofted/boundary surface through the formula, high point at the cap centre, then the rim round.
4. The ring is a new part, `GBG-SP-TR-r5c trim ring`:
   - outline = the aperture offset RING[0], clipped at the face edge;
   - the lug pockets open up to the ring underside.
5. The plate's z-low end is cut flush with the cap, so the TELL wall sits right under the aperture.
6. The tell: TELL2 strip bent to the aperture's z-low end arc, set back 0.8, with its window at depth 5.5..8.5 along d'. The old TELL code goes.

## Proofs (proofs/l55e, APPROXIMATE meshes on stl_l53; forces = paper model, ESTIMATE)
| check | result | control |
|---|---|---|
| press mu .2, **axial (TH0)** | **12.26 N** worst thumb (centre 8.88); TH17.5 11.29, TH37.3 11.55 (f_C2_*.log) | lane-25 JAM red; mu0 = VW |
| press mu .3 | 16.89 axial / 13.97 at TH37.3 | - |
| return mu .3 | >= 4.07 latched, 4.14 along the stroke; re-latch 1.68 | - |
| crown |x| | 162.70 <= 165 (carrier 161.40) | - |
| ring drop-in after the button (cap latched and at release) | **0.000 / 0.000 mm3** | ring with x-walls 4.70 (red) |
| button drop-in into the ring-less carrier | unchanged from l55d (0.000; the dome is outside the carrier) | l51 61.44 |
| pinch at the ring gap | min gap 0.40 latched, rises to 4.00 at release: never closes; PINCH-5 0 | path 10 deg off d' closes 0.40 -> 0.26 (red) |
| tell | latched 0-0.7 % of the strip seen (1 of 150 samples, cap-independent); unlatched 7-39 % at 20-70 deg pitch | s0 3.5: 1-4 % latched (red) |
| cap print (button z-high end down) | dome faces <= ~17 deg; 6.4 mm2 > 45 deg = the R1.5 rim at the bed end (same kind as today) | - |
| ring print | face down; flat top on the bed, rim R1.5 at the bed edge | - |

## CAD acceptance (re-run on the export)
- Drop-in sim 0.000 for the button + bolt (l53/dropin/sim.py), and for the ring along -d'.
- Forces with the as-built springs.
- pinch_push / pinch_probe.
- Edge probe R1.5 on the aperture, the cap rim and the ring seam.
- The tell by rays: 0 latched, visible unlatched.
- D3b 0; |x| <= 165; print audit; strength unchanged from l47.

**Open:** the owner must OK the ring 9.5 vs 5.5 (above). The ring snap hooks are ESTIMATE. The tell's 1-sample leak needs a re-check in CAD.
