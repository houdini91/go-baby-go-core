# S4: re-proof of lane 47's three gate-6 stops (gate 3, paper + section models, ESTIMATE). Time box hit at 45 min.

## Summary (plain words)
| # | Problem | Verdict | What to do |
|---|---|---|---|
| 1 | 1.9 mm strip behind the oval, rim only R0.5 | **FAIL: no move or shortening of the oval passes the force rules.** Geometry needs the oval's rear edge >= 3.8 mm (on the face) from the seam edge; every way to get that pushes the press force over the limit. | Owner / lead decision (below). Do not rebuild in CAD. |
| 2 | Nose cap: 7 sharp edges | **Cause found, fix proposed (APPROXIMATE, sections only).** The fs47d nose is a 4 mm fin that sticks out ABOVE the arm (76 of 87 mm2 of the -42.4 station lies outside the arm). Fix: end the collar loft INSIDE the arm, so it has no front cap face. | New nose stations below; needs one MCP test. |
| 3 | #11 crease at the LO arm root | **UNDETERMINED (out of time).** Cause found: the arm's underside crosses the collar's bottom face right at the R2.5 child-bottom corner, so the edge wanders across 3 faces. | Two edits to try in one MCP run (below). |

## 1. The strip between the oval and the seam
**Geometry (exact for planes):**
- The parent skin is the plane x 161.4. On it, 1 mm of t' = 1.257 mm on the face.
- The seam face and the well wall are both parallel to d' (the collar plugs in along t', the button moves along -d'). So the strip is a slab with parallel sides, 1.59 thick (t' -15.79 to -14.2).
- Collar edge at the seam: 52.6 deg wedge, so R1.5 needs 1.5 / tan 26.3 = **3.04 mm** of face. Well rim: 127 deg wedge, so R1.5 needs **0.75**.
- Minimum strip for R1.5 on both edges (the rounds just touch): **3.79 on the face**, i.e. a slab 3.0 thick. A 3-4 mm flat band between them needs **6.8-7.8**. Today the strip is 1.9-2.0.
- A non-circular blend cannot do better: any curve with radius >= 1.5 turning the 127 deg needs at least the circle's setback. Tilting the collar's rear face is impossible: at 103 deg it would hit the wing face 0.5 mm below the skin.
- **So the visible oval's rear edge has to come forward by >= 1.47 t' (1.85 on the face).** That is the only geometric route.

**Forces** (forces_S4.py = S3's script; the only change is that the oval t' range and the thumb points come from the layout. Install 14.3, cap over the rib 2.4, LB 16.5, both controls red in every run. Limits: MU02 <= 12, MU03 <= 15.)
| layout | worst MU02 | worst MU03 | verdict |
|---|---|---|---|
| d0 = built fs47 (reproduces l47 built_TH37.3: 11.79 / 14.20) | 11.79 | 14.63 | PASS (KS 0.98 / 1.02 fail, as known) |
| whole oval forward 1.5 t' | 14.32 | 20.0 | FAIL |
| forward 2.0 / 3.0 / 3.9 / 4.7 | 15.6 / 19.8 / 28.7 / 54 | 23 / 35 / 72 / 999 | FAIL |
| shortened 1.5 at the rear | 12.74 | 16.09 | FAIL |
| forward 0.75 + shortened 0.75 | 13.44 | 17.76 | FAIL |
| visible oval shortened 1.6, button keeps a hidden rear tail under the strip (guide at -16.146) | 12.81 | 16.19 | FAIL |
| visible oval forward 1.6 + hidden tail | 14.56 | 20.54 | FAIL |
| shortened 1.6 + tail + rib moved -19 .. -25 | best rib -22: 12.62 | 15.65 | FAIL |
- What drives it: the thumb's centre moving forward, toward the springs. The hidden tail changes nothing (the rear guide is not the active contact).
- Moving the springs with the oval fails the fit: the skin over the lug drops 0.765 per 1 t' forward, so 1.5 t' costs about 1.1 against today's +0.29.

**Decision for the lead or owner (pick one):**
- (a) Accept R0.5 on the oval's rear long edge (z about 238-250, 20 mm) as a named exception.
- (b) Shorten the visible oval 1.6 t' (15 -> 13 mm on the face) and accept a press of about 12.8 / 16.2 N (over the 12 / 15 limit).
- (c) A new button force round: for example a stiffer spring setup or less friction at the guides. That is not a geometry fix.

## 2. Nose cap (LO; HI not done)
- **Arm model:** the exact sweep of the 22 x 31 stadium along armPath (FS l.420-445, centre grown 3 toward the bend), in the S frame.
  - The rrLoft through 8 sections is approximated by the sweep, so treat every number as APPROXIMATE (±0.5 mm, the grid step). geo/armcol.py, slices2.py, nose2.py.
  - Control: a point on the arm axis tests inside (+11.0) and a point 40 mm above it tests outside (-24.4).
- **Before (fs47d), nose_before_LO-S.png:** at t' -42.4 the station is d' -1.1..2.9, z 229-252. The arm there tops out at z 234.7 and reaches the skin line at d' 2.8.
  - So the collar's front end is a 4 mm thick fin standing on the arm's parent-top corner, cut flat by the skin. Its end cap meets the loft sides at 46-62 deg. That is the 7 sharp edges.
  - The hexagon, start-tangent and angle-matched tries all kept the end cap outside the arm, which is why they failed.
- **Fix: the collar loft ends inside the arm.** Its end cap is then buried, and only the collar's side surfaces meet the arm surface (a concave edge for the arm root round).
  - Station chain (keeps the 6-corner hold outline at every station, so the same topology that lofted OK in MCP F):
    - t' -43.0: sd 0.16, sz 0.065, centre (d' -14.0, z 210.0). This is **buried in the arm**: LO-S inset 6.8 mm. LO-L reads -0.23, but that is a sampling stripe of my sweep test (see the plot). Visually it is about 5 mm inside.
    - t' -41.0: sd 0.30, sz 0.14, centre (-3.5, 223.0).
    - t' -39.0: sd 0.36, sz 0.27, centre (1.5, 235.0).
    - Then the existing COL_BLEND -37 (0.45) and -35 (0.8) about (5, 245), then the hold stations.
  - The collar's front face now comes down onto the arm's top over t' -37..-43, instead of ending in a fin at -42.4.
- **Edits for the CAD lane (gbg_sidepad_r5c.fs, by line):**
  1. l.2679-2683: add `colBlendC2(sd, sz, c)` = colBlendC with separate scale factors in d' (sd) and z (sz): corner r = max(1.5, r * min(sd, sz)).
  2. l.2688: `COL_NOSE_LO = [[-43.0, 0.16, 0.065, -14.0, 210.0], [-41.0, 0.30, 0.14, -3.5, 223.0], [-39.0, 0.36, 0.27, 1.5, 235.0]]` (t, sd, sz, d centre, z centre).
  3. l.2845: build the nose stations with `colBlendC2(nz[1], nz[2], [nz[3], nz[4]])`.
  4. Nothing else changes. COL_BLEND stays at l.1837.
  5. MCP check: a single solid; no faces of the collar loft's start cap left on the outer body; arm-root edges take R1.5.
  6. If the loft gives LOFT_INVALID, drop the -39 station first. The centres move 15 mm in d' over 6 mm of t', so a twisting loft is the risk.
- **HI carriers:** not designed. The same method applies: find the arm interior at t' -43 for zs -1 and put the end station 1.5+ inside it.

## 3. #11 crease at the LO arm root (d' -6.2, t' -23.1, z 205.1)
- **Sections (crease.py):** at t' -23.1 and d' -6.2, the arm spans z 213-236 on LO-S and **195.5-236** on LO-L. The collar's bottom-child corner is at (d' -6.7, z 204.5) with R2.5.
- So on LO-L the arm's underside passes up through the collar's bottom face right beside that corner round.
- Along its 115 mm the intersection wanders across the bottom face, the R2.5 corner and the child face (the arm descends forward: at d' -7.3 its bottom is at z 196 at -23.1 and z 176 at -33). A rolling ball R1.5 hits the corner round's tangent lines, so the round fails at every size.
- **Not proven (time box).** Two edits to try in one MCP run, LO only:
  - (a) The hold outline's child-bottom corner R2.5 -> R6 (COL_OUT[0][2], l.1831). The arm then crosses one smooth face at a steadier angle. The seam outline changes at that corner, so re-check the seam R1.5 there.
  - (b) The arm root round before the corner exists. That is an order change: build the collar with a sharp child-bottom corner, union the arm, round the root, then round the corner. This is a larger edit.
- Verdict: **UNDETERMINED**.

## Files (this folder)
- forces_S4.py, layout_*.json, forces_*_TH*_KS*.log (P1). sweep/ (rib sweep).
- geo/armcol.py (FS replica of the arm path and the collar outlines), geo/slices*.py, geo/nose2.py, geo/cand*.json, geo/crease.py.
- nose_before_LO-S.png, nose_after_LO-S.png, nose_after_LO-L.png (sections; a 3D render was not done in the time box).
- Basis: the FS text (fs47d/e), not the STL. The l47 STLs were not used, because the analytic arm was faster. The wing was not needed.
