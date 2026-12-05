# Item 6: kit_sharp: "47 reachable features < R1.45, 2764 mm" (incl. the cap jog R1, button-opening rim 5 of 8 at R1)
**The 47 / 2764 headline is a reporting artefact.** It counts the top-12 printed lines per file. `carriers/` holds symlinks to the 2 LO carriers, so they
are counted twice, and both sides are counted. With `--reachonly` the same tool gives 571 features (stl_l51, `ks_reach.log`). The R≥1.5 rule is not met either way.
**A better measure** (`evidence_B/ks3.py`, LEFT kit, kit on, scene = stl_l51 top level). It uses kit_sharp's flag gate and reach test,
adds a latch_reach-style 30 mm swept-out reach, then sorts each cluster by the normal spread within 0.35 / 1.5 mm of its longest edge:
- **SHALLOW:** under 12° in 1.5 mm, a tessellation crease;
- **ROUND-OK:** R_est ≥ 1.2 and not concentrated, i.e. a real R1.5 round that the `th ≥ 20°` gate flags because of coarse facets. The pad shell's 22° / R_est 1.47 lines are this;
- **LOW-R:** everything else.
| part (left) | swept-reach mm | ROUND-OK | SHALLOW | LOW-R |
|---|---|---|---|---|
| carrier | 1132 | 651 | 16 | **465** |
| button | 117 | 78 | 0 | **39** |
| depth piece / pad shell / clip ring | 132 / 495 / 23 | 31 / 451 / 2 | 40 / 0 / 0 | **61 / 45 / 21** |
Control: kit_sharp `--rmin 3` (l51 CTL) flags more. My spread metric reads the known R0.5 rear rim as R 0.50 (`spread.py`).
**Real LOW-R clusters, with their cause** (S frame, left carrier unless stated):
1. **Oval rear rim and seam V, t' -15.4..-17.5, d' 22-23, z 221-284, about 120-240 mm per side, R 0.5-1.0 (the 108 mm cluster at z 284 has a 0.3 mm bbox: a fan of short mesh edges, so its length is overstated).**
   - Cause: :2475 rim pass 2 with RIM_REAR_RS [1.5, 1.0, 0.75, 0.5] (:2052), and the collar seam edge SEAM_EDGE_R [1.5] (:1845, :2993). The seam edge must have taken R1.5 on the B-rep, so the 1.5-mm-spaced rim fallbacks own most of this.
   - The named exception (D-sp-022 S4) covers 20 mm at z 238-250. The mesh shows sub-R1.5 over about 4x that length (z 229-258 on the rim, plus the seam down to z 221 / up to 284).
   - → **OWNER** (Q-B2).
2. **Collar front, child side, t' -35..-37, d' -2..-5, z 277-307, 128 mm.**
   - The normal spread is 112-180° within 0.35 mm: a knife or feather edge on the open front face, 21 mm outside the wing (`fin.py`).
   - This is NEW: it is not in any warning, and it sits where S5 starts the collar loft (t' -37 LO).
   - Cause line: **UNDETERMINED** locally. The candidates are the loft start station against the arm, and collar round 3 :3037 taking R0.5. Reading gbgLowR (patch below) pins it.
   - → CAD-READY instrument, then a fix.
3. Button cap rear edge (t' -18.5, R 0.81, 21 mm) and 4 short cap spots of 2-6 mm. Cause: :2608 cap edge [1.5, 1.0] → R1.0.
4. Oval front rim (t' -29, z 231/257, R 0.8-0.95, 17 mm) and the well-mouth edges t' -19..-26 z 227/260 (R 0.9-1.1, about 40 mm). Cause: rim pass 1/2 fallbacks R1.0.
5. Depth piece 61 mm, pad shell edges at t' 4.6-6 (71°, R 0.5, 38 mm), clip ring 21 mm (56°). These sit under the foam and cover or on the pad's rear. Their swept reach passes the cover only where the cover is a reference mesh: **ESTIMATE**, needs the foam-on probe.
**Cap jog R1:** gone. JOG = 0 since lane 37 (:2080). Within 0.35 mm of the target the normal spread is 0°, and the 4 "edges" (8.7° max) are the facets of a round → a stale target (item 12).
**Button-opening rim "5 of 8 could not take R1":** a false alarm. Pass 1 [1.5, 1.0] fails, then pass 2 (RIM_REAR_RS) rounds the same edges at R0.5, and the mesh reads R 0.50 at t' -15.5 z 244.
**FS patch (B.diff):**
- (i) Pass 1 failures no longer go to gbgSkipped; pass 2 reports what is left.
- (ii) gbgLowR is reset at kit start, and every round that fell back below its first radius is appended to the kit's "Finish skipped" warning with its place. This follows the no-silent-fallback rule.
- Geometry unchanged. fs_modules verify BYTE-IDENTICAL; the control (an extra `{`) → exit 2.
- Needs one MCP compile in the CAD lane.
**Status:** instrument **CAD-READY**; clusters 1, 3, 4 → **OWNER** (Q-B2); cluster 2 → CAD lane reads gbgLowR, then design fix (gate 6).
**Q-B2:** "Around the oval's rear edge and the seam V, about 12-24 cm of edge per side is R0.5-1.0, not R1.5. The 20 mm exception you saw
covers only part of it. Accept R ≥ 0.5 on the oval rim and seam (Recommended: an even V needs it, and each oval move breaks the press force), or
spend a design round (oval 1-2 mm forward plus a spring re-proof)?" Default: accept, listed as a deviation.
