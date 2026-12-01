# l56d handoff to the CAD lane: collar nose + flat 320 top (one FS batch)

**Apply:** `patches/l56d_collar_nose_320.diff` (git apply --check OK on laterals-r5c-x 55f2871 FS). FS-kit + WING (BULGE) in one batch.
**Not compiled, not MCP-run** (MCP sign-in expired this lane, 0 calls). FIRST step = run `proofs/t_l56d.fs` with test_feature (1 call):
PASS rule in PROOFS.md. If it throws, fix the modelling (compile / loft / boolean) only; a design failure comes back here.

## What changed (why)
1. Collar front: no blend stations. The hold section runs straight forward from t' -46 and `colNoseCutter` cuts the front:
   - the face is at t' COL_FRONT_T -37 (LO and HI);
   - the top and bottom front corners are R12 cylinders about d', tangent 4 mm outside the outline;
   - every front edge meets at least 48 deg (old LO cap: 3 deg, so it took no round);
   - this kills the E fin and the D mark, and the rounds run all round in one pass.
2. (a) wavy top: the same section at every front station gives nothing to overshoot (emulated spread 0.01).
3. Top 320 (approved study):
   - COL_OUT top corners: 306.7/333.6/328.8 -> 304.0/320.0/317.1.
   - Wing: BULGE_Z[1] 338 -> 320 and the top fade 33 -> 15 (BULGE_FT). BULGE_ST top stations are 305/310/315/320/326.
   - The bulge stays full to z 305, so the collar's parent side still lands on it.
4. (c) V-notch: it came from the x-skin edge meeting the old blend roll. The skin edge is now one continuous edge, 58-90 deg from the nose to the seam.
5. (b) sliver: it is the oval aperture's front tip, a 52-deg wedge where the d' cut meets the 37-deg skin face. That is latch geometry; the l55e C2 trim ring covers it. Re-check it there.

## Acceptance on the built export (same tools, same limits)
- **R1.5 on the collar edges.** These must pass with 0 edges under R1.5:
  - the stub LEFT 0 for all 4 carriers;
  - `gbgSkipped` has no collar entry;
  - kit_sharp / edge_probe show 0 reachable edges under R1.5 in the collar box (t' -44..-13.6).
  - Negative control: KIT_CONTROL / `--rmin 3` must be red.
- **Top profile:** z max per t' within ±0.1 of 320 from t' -34 to the seam. Control: stl_l54 must show the 334.3 peak.
- **Other checks:** |x| ≤ 165, D3b 0, plug sweep, arm rest ≥ 7.5, strength wall over the plug roof ≥ 4.5 (now 6.5+), and the review assembly.
- **Shots** beside `img/*.png` and the approved render, with the wing visible.

## Open / watch
- **The l55e ring at 9.5** ends about 0.9 face-mm from the collar face's front edge. With the R3 nose round it may land on the round.
  - If the ring is approved at 9.5: set COL_FRONT_T to -38.0. That is one constant; the proofs do not depend on t'.
- **The HI front** is now a full-height face at -37. It was a narrower blend from -35. This is a visible change, so it goes to the owner in the shots.
- **Arm-root round:** the arm now leaves through a flat face. If R6 fails, ARM_ROOT_RS steps down (warned, not silent).
