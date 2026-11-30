# l55d button clean-up: handoff to the CAD lane (design lane, local only, 2026-11-30)

**Pick: C, trim ring.** It is a flush printed ring, the same white as the collar. It sits around a centred 11 x 27 stadium cap, 0.5 gap (face), R1.5 aperture rim, cap +0.2 proud, 1.0 dish. The ring covers the lug pockets and the web slots, so nothing shows: no slots, tabs or notches. The stadium leans 5.0 deg so it is parallel to the wing's leading edge. That gives an even 1.2 land to the face edge.
Assembly: button + bolt pair drops in along -d' (as today) -> springs -> ring presses on along -d' (4 snap hooks, ESTIMATE). The button is then captive under the ring, because its plate is wider than the aperture. The ring is the up-stop, so the 2 snap arms can be deleted (CAD decision).

## Patch
`patches/l55d_C_constants.diff` against the lane-53 FS (constants only, NOT applied, NOT MCP-tested: this lane was local-only).
CAD still to write:
1. `tzStadium` + the cap / aperture rotate by STAD_TILT about the cap centre (face plane).
2. A new part `GBG-SP-TR-r5c trim ring`. Its outline is the aperture offset RING[0] on the face, clipped at the face edge. Thickness RING[1], and RING[2] over the webs. The collar is cut by the ring + RING[3]. The lug pockets open up to the ring underside.
3. The button plate = the old oval (PLATE_T) below the ring underside - 0.3. The cap is the new STAD, through the ring.
4. Rim R1.5 on the ring aperture and the cap edge. Ring outer seam: break edge 0.3.
5. Tell: re-place the orange strip so it shows in the 0.5 gap when the cap sits low. **UNDETERMINED here.**

## Proofs (proofs/)
| check | result | control |
|---|---|---|
| press mu .2 worst (springs -29.5, cap 11) | 12.51 N TH0 / 11.75 TH17.5 / 12.27 TH37.3 (today 13.16) | lane-25 JAM red; mu0 = VW |
| press mu .3 worst | 17.43 N TH0 (today 16.4, accepted dev.); 15.30 at TH37.3 | - |
| return mu .3 | >= 4.14 N | - |
| drop-in, rigid, whole-face skin + lug chimneys removed, real stl_l51 button | 0.000 mm3 | unmodified l51: 61.44 (red) |
| A bridge-clip (springs must stay inside the cap) | press 15.01 N: REJECTED | - |
| kit x | 161.6 <= 165 | - |
Force model = paper (forces_C.py = S2 + cap env), ESTIMATE. The drop-in proof removed the whole face. The ring covers the lugs (t' -32.6) and the webs only by layout. CAD re-runs `l53/dropin/sim.py`.

## CAD acceptance (re-run on the export)
- Drop-in sim 0.000 (button + bolt into the ring-less carrier); ring drop-in along -d' 0.000.
- Forces with the as-built springs.
- pinch_push / pinch_probe (cap gap unchanged in kind).
- Edge probe R1.5: aperture + cap.
- D3b 0; |x| <= 165; print audit (ring face-down).
- Strength: webs unchanged from l47 (roofed 1.2); plug unchanged.
