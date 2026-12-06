# carmount: DESIGN → CAD handoff (updated 2026-12-03 for the HINGE joint)
Concept: Runner + Spine (D-cm-033/034) with a front HINGE + rear click-latch (D-cm-041, F1–F5). Owner additions: 3 stations, extras, access review.
Constants: round8/HANDOFF/constants.json (frozen; ranges = the proved envelope). Look: page11/index.html + img/.
Proofs: round9hinge/NOTE.md + work/hinge9.json; page11/work/access9.json; round8/PROOFS.md. Concept meshes: page11/work/kit9.py, mesh9/.
Deviations from D-cm-041 (all listed on page11):
- runner 20 tall (was 16);
- front spool moved to y −40;
- pin M6×80 (ears for the head and nyloc);
- latch inboard, with a seat window instead of the side tail;
- 3 pins fitted per runner.

## Build (in order)
1. Car-ready base: U-rail 20×7 (RAIL_U), lock slot 5.0, rear M6 counterbores +1, hook cheeks (HOOK_CHEEKS), skirts + centre fin (SKIRTS), latch housing + window (LATCH), hold-open hole.
2. Runner FS(theta, o_S0): profile + chin sized for o_S0+50; station rack (HINGE, STATIONS); relief valleys; lock nut slots from outboard; latch notches inboard; spools −40/96; tail flange extras.
3. Pawl + spring; spool FS; spine: key with a U tongue; layers with a zip slot; foot unchanged.

## Acceptance (re-run on the export, same tools and limits)
- Strength (hinge9.py conventions, hot PETG, 2×): lock ≥ 2.05× at 0°; pin, cheek bearing and tear-out ≥ 2×; cradle ≥ 2×; S2 chin 2× at o_S0+50.
- Swing: ≥ 24.5° (0° tilt) before the wheel/dash; U-rail key clear by 10°; hold-open at 30°; over centre ≥ 40°.
- Probe (5.5, band 5.5–12 AND ≥ 10 deep), kit-off chair and kit-off car: hook mouth, cheek slots 15.6, valleys ≤ 9, ear gap ≥ 12, cheek–skirt and cheek–fin ≥ 12 (fin is 12.0: widen to 13), lock bores with the nut fitted (7.6), hold-open Ø5.3, window 5, zips 3.
- Pinch: hinge scissor with the skirts; latch pawl. Clash at S0/S2 × 0/30°. Print check per part; R1.5 edge probe.
- Latch: clicks without help; holds ≥ 1× alone; red is visible only when unlatched; wrong station → no click.
- Access (page11 section 8): lock with a straight 100–150 mm hex; rear tack with the T20 L-key at 30°; hold-open by hand at the arm-rest corner.

## NOT decided / open
- 30° tilt in small cars (wheel off); 2nd hold-open hole at 45°.
- Roof bars UNDETERMINED.
- Tape drag coupon ≥ 30 N.
- S0 nose 50 mm ahead of the chair (leg zone).
- Long-tool hand envelope (the swing control was not red).
- Coupons from round 8.

## Feedback rule
A design problem goes back to gate 3, not into CAD retries.
