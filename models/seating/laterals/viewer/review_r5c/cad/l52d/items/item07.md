# Item 7: latch_reach, 108 edges reachable when latched (kit on, 263.3 mm)

**Real? Yes.**

- Control: the l51 CTL (contact only) is not red for the latched state (108 = 108). The CTL is red only for the pressed states.
  That means the sweep filters nothing when latched, which is consistent with every listed edge being in the open face.
- Tested hypothesis, FALSIFIED: "the unsigned-distance sweep passes through solid (artefact)".
  - A re-run (scratchpad l52dA/lr_signed.py, SIGNED=1) adds a ray test along the sweep: still 108.
  - Probe distances along the sweep of the longest edge (btn d' 13.9 t' -27.8 L 23.9; l52dA/lr_dbg.py) grow monotonically from 2.67 to 18.8 mm. The probe is in free air.
  - That edge is the cap's FRONT perimeter, on the flush face: the face is the world-x plane, so its S-frame d' falls toward the front (13.9 at t' -27.8, about 19.5 at the oval centre).
- Every reachable edge, dumped with its place (l52dA/lr_dump.py → lr_rows.json) and grouped:

| group | edges | mm |
|---|---|---|
| carrier: oval REAR rim t' -16..-14 (named exception RIM_REAR_RS, R <= 1.0) | 37 | 68.0 |
| carrier: oval low-end / front rim on the face (z 227-231, t' -17..-29) | 17 | 57.8 |
| carrier: other rim | 12 | 26.4 |
| button: cap top perimeter (incl. the front edge) | 42 | 111.1 |

- All of them are convex facet edges with a break of 4-20 deg and R_est < 1.45, i.e. rounds smaller than R1.45 on the visible oval opening and the cap rim. None are deep internal edges.

**Cause (fs47i):**
- Carrier opening rim:
  - `gbg_sidepad_r5c.fs:2461`: batch [1.5, 1.0]. The l51 gbgSkipped reports "5 of 8 edges could not take R1".
  - `:2475`: pass 2 uses RIM_REAR_RS [1.5, 1.0, 0.75, 0.5] (`:2052`). This is the named exception: the rear rim is 1.9 mm from the seam.
- Button cap perimeter: `:2608`, `roundEdgesR(.., "button cap edge", 1, [1.5, 1.0])`.
  - The mesh shows R_est < 1.45 along it, so it took the R1.0 fallback on at least some edges (the FS reports no cap-edge skip; UNDETERMINED which edges).
  - The 0.45 oval gap is narrower than 2 x R1.5 per side, which is the likely cause.

**Fix:** the same geometry as item 6 (kit_sharp: "button-opening rim 5 of 8 couldn't take R1") and item 12. Fork B owns the R1.5 fixes. The latch_reach count goes down only when the rim and cap rounds reach >= R1.45. This item adds no FS hunk of its own: no change in A.diff.

**Status: OWNER via item 6.**
- The 37 rear-rim edges (68 mm) are the D-sp-022 S4 named exception. They are already the owner's to accept, in the review of the build.
- Everything else (195 mm) closes with item 6's rim and cap fix.
- Re-run latch_reach on the fs52d export. Its latched CTL is not a negative control; the real control is lane 28's ps1b (8 sharp edges must read reachable). Use it.

**Tool note:** latch_reach's latched-state CTL can never be red when the edges are on the open face. Add a real negative control for the latched state, e.g. a mesh with the cap rim rounded R2 → the count must drop.
