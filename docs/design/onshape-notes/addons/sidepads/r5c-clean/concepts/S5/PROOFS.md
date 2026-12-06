# S5: collar nose (problem 1) + #11 arm-root crease (problem 2). MCP scratch only (test_feature), base git 43bdcb1 (fs47h)

## Verdict
**WINNER (both problems, one change): no nose stations. The collar loft starts at a COL_BLEND station (LO t' -37, HI t' -35),
so its front is a flat start cap that the arm passes through. Then the existing order (union arm, arm root round, trims, skin cut,
collar rounds) leaves 0 sharp convex edges in LO-S, LO-L, HI-S, HI-L, and the #11 crease takes the arm root round at R6 (LO).**
Patch: `nose.patch` (git apply --check OK on 43bdcb1). Patched file for reference: `gbg_sidepad_r5c.s5.fs`.

## Final proof: MCP E (t5e_min.fs = fs_modules compose of the PATCHED FS: real colStations + colLoft, + stub of the buildCarrierX collar chain)
Edge check = every convex edge in the collar box (d' -40..30, t' -60..-13.6, z 165..340) with dihedral >= 10 after the rounds ("SHARP-LEFT").
| case | stations | root round | collar / seam / arm-side R (min) | SHARP-LEFT | vol collar / final mm3 | solids, crumbs |
|---|---|---|---|---|---|---|
| LO-S (drop 22) | 7 (from -37) | R6 on all 3 (incl. #11 edge -7.1/-23.6/211.4 L 87) | 2.5 / 1.5 / 2 | **0** | 91041 / 116665 | 1, none |
| LO-L (drop 44) | 7 | R6 (incl. #11 edge -7.2/-23.1/208.8 L 92) | 2.5 / 1.5 / 2 | **0** | 91041 / 126435 | 1, none |
| HI-S (drop 22) | 6 (from -35) | R2.5 (HI list) | 1.5 / 1.5 / 2 | **0** | 88254 / 115181 | 1, none |
| HI-L (drop 44) | 6 | R2.5 | 2.5 / 1.5 / 2 | **0** | 88254 / 121923 | 1, none |
| **CONTROL** LO-S with the fs47 nose stations (-42.4/-41) prepended = git today | 9 | **fails**: #11 edge (d -7.2 t -24.3 z 208.9 L 110.3, dihedral 116.7) no R1.5 | 0 | **7** (all at t' -42.4..-42.9, = lane 47's 7) | 93110 / 117377 | 1 |
The control reproduces lane 47's two defects exactly, so the instrument sees them; the patched build removes both.
No concave sharp edge with t' < -30 is left in the patched builds (the control has (-7.2/-21.8/223.3, 95 deg) = the #11 crease). The
concave list at t' -14..-15 and (-7.6/-21.1/325, 16 deg) is identical in every run incl. the control (plug/seam junction, unchanged).
No LOFT_INVALID anywhere in MCP E.

## Route (5 test_feature, API 1115 -> 1160 = 45 requests)
| MCP | technique | result |
|---|---|---|
| A (t5a_min.fs, mcp_A.json) | collar loft from an APEX VERTEX buried in the arm (armCentre u 30, t' ~-44), no cap; dome / no dome | LOFT_INVALID 8/8 (LO+HI) |
| B (t5b_min.fs) | v0 flat start cap at -37 (no nose); v1 apex -> -35; v2 apex -> -37 only (diag) | v0: LO-S/LO-L/HI-S 0 sharp, #11 R6; HI-L 4 cap slivers (t' -37, z 261-280) no R1.5. v1: LOFT_INVALID LO; HI builds but the root crease (116-140 mm) refuses R1.5 incl. CONIC, CURVATURE, allowEdgeOverflow false. v2 lofts (apex itself is legal) |
| C (t5c_min.fs) | cap edge pre-round on the collar alone before the union | pre-round fails at every R (cap corners R1.5) |
| D (t5d_min.fs) | HI-L: v4 reorder (cap edges right after the union, before the root round); v5 cap corners R4 + pre-round; v6 start at -35 | v4: HI-L still 4 sharp; v5: pre-round fails; **v6: HI-S + HI-L 0 sharp** |
| E (t5e_min.fs) | the patch itself (real colStations) + control | table above |

## Why it works (plain words)
- The old nose stations made a 4 mm fin standing on the arm: its end cap met the loft sides at 46-62 deg in slivers too narrow for R1.5.
- They also bent the loft's lower surface between -42.4 and -33 so the arm underside met the collar bottom almost tangent along 110 mm
  (#11: dihedral 101 -> 35 -> 91 along the edge). Starting the loft at -37 straightens that surface: the same edge is 87-92 mm at
  34-83 deg and takes R6. So #11 was a side effect of the nose stations, not of the R2.5 corner (lane 47's R6-corner try could not fix it).
- HI starts at -35 because the high arm crosses the -37 cap and leaves 4 slivers there; at -35 the cap is big enough.

## Open / deviations for the lead (gate: compare with the approved render before the owner sees it)
1. **Shape deviation:** the collar no longer runs forward as a fin to t' -42.4. Its front is a flat face with R1.5-3 rounds at t' -37 (LO)
   / -35 (HI), and the arm leaves through it with the root round (R6 LO, R2.5 HI). The collar loft is 2.1k mm3 smaller on LO (93110 -> 91041, measured against the control); HI 88254 (no HI control run, so the HI delta is not measured).
   Needs a render beside the approved one (wing visible) and the lead's / owner's OK. Not a silent fallback: colStations throws if
   COL_START_T is not a COL_BLEND station.
2. **Stub fidelity:** the stub is the collar chain of buildCarrierX (loft, arm, union, root round, SEAM prism + x trim, real plug, skin
   cut, collar / seam / arm-side / round-2 passes; round 2 only R1.5, no R1.0). It has no wing, no button well, pins, bands, tenon,
   and uses tCut -14.6 instead of the wing ray. Next step = scratch push of the patched FS + postPush + gbgSkipped, then the R1.5
   edge probe on the export (SKILL §5-6). The arm-rest clearance and print checks are unchanged in principle (material only removed
   in front of t' -37) but must be re-run on the export.
3. HI root round stays [ROOT_R 2.5, 2, 1.5] (its 3 edges took R2.5); LO uses ARM_ROOT_RS (R6 achieved).
