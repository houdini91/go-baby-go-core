# Form language of the existing GbG kit (round 8 hand-over, read-only survey, 2026-12-03)

**Overall look.** One flowing piece per part. Swept / lofted sections square to the path, constant section width from neck to pad (headrest pod, side-pad arm 22 × 31 swept neck). No ledges or steps where parts meet: outer skins run on flush, only functional hairlines (dovetail clearance) show. Openings look deliberate, "like an exhaust tip": a radiused flared lip and a constant wall (memory: design principles, quality gate).

**Radii (from the FeatureScripts).**
- Leg / child-contact edges: R10 → 8 → 6.5 → 5 → 4 → 3, tried in that order (pommel `LEG_R`). The owner reads R1–2 as "pointy"; child edges want 8–10.
- Side-pad arm: R10.5 arm ends, R2.5 arm-root round, R8 crease blends, R6 at the #11 crease; general `ROUND_R` 2.5; foot R10. Minimum anywhere touchable R1.5 (sole accepted exception R0.5–1 at hidden rear corners, D-sp-020).
- Headrest shell T 5 with RR 2.2 rim rounds; mouths chamfer 0.8; bed edge = small chamfer, not a fillet.

**Joints.** Locate by shape, screws only lock. Tongue-in-groove / dovetail keys, tapered wedge (headrest triangle wedge, 0.2 per side + click dimples), crush ribs (r 0.5, 0.25–0.3 interference, short zones) for snug press fits. Real nuts in pockets, DIN 7991 countersunk flush or ISO 7380 button heads in counterbores (R 5.25 × 3); no printed threads; teardrop horizontal holes; slip-fit bores (PVC 20.8, carbon Ø8 → 8.5, Ø6 → 6.4).

**Walls.** 4–5 mm skins typical (headrest 5, side-pad catch-groove skin 4, blind bore back wall 4).

**Files.**
- FS: `models/seating/{pommel/…v07*, headrest/featurescript/gbg_headrest_v10.fs, laterals/featurescript/gbg_sidepad_r5.fs}`; `addons/pommel/gbg_pommel_v07.fs`.
- Meshes: `models/seating/headrest/stl/*.stl`, `…/pommel/stl/gbg_pommel_v07_S23A_todays_chair.stl`, `…/laterals/viewer/r5mesh/*.stl`; chair `<laptop-notes>/chair_mesh/*.stl`.
- Images: `addons/sidepads/r5c-clean/page/renders/*_after.png`, `addons/headrest/P2_pad/img/P2_hero_big.png`, `addons/pommel/v05_on_chair_*.png`.
- Contrast (what to leave behind): `carmount/r1/page10/img/q_key.png`, `x_a.png` (blocky, sharp 90° boxes).
