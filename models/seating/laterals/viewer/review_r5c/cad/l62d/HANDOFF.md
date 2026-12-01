# l62d HANDOFF: one CAD push (FS-kit only; the wing does NOT change)

Base: laterals-r5c-x eacb231 merged into r5c-button; patch = the l62d commit on r5c-button (`git diff eacb231 -- models/seating/laterals/featurescript/gbg_sidepad_r5c.fs`).
API: MCP 1160 -> 1142 (2 test_feature, the brief's cap). No REST, nothing pushed to Onshape.

## What is in the FS patch
| item | change | evidence | status |
|---|---|---|---|
| 1 rib fronts | `RIB_END`, `RE_FIT`, `hsBox`, `reSector`, `ribEndTools`; called in latchX's C2W block (cut with the well, `wc`). The 4 edges are slot wall x the R1.5 seam round: an R1.5 fillet there is degenerate (the ball centre sits on the round's axis), which is why l59 got 0/4. The blend is now built: a sphere R1.5 on the round's axis 1.5 off the slot wall, a cylinder along the rear-face edge below it and a cylinder along the top edge in front of it. A corner that fails is reported (gbgSkipped "rib end z .. NOT built", gbgRibEnd "built n of 4") and falls back to the l61 R1. | MCP run 2 on a stand-in lip with the l61-measured geometry: all 4 tool sets built (round found, rear tangency < 0.02, top found, 12 sector booleans). The stand-in's final cut threw in the control too, because of a stub bug (its `body` query held the tools), so the carrier result was NOT seen in Onshape. Local concept (rib_concept.py: the same construction cut from the stl_l61 L carrier, 3.49 mm3) + T_JSON edge_probe: z 235.5 0/100 reachable in every state; z 240.4 / 247.6 / 252.5 still 26-55 reachable connecting / kit off (CTL 37-55). UNDETERMINED: the mesh boolean on the coarse export leaves sliver triangles (max break 180 deg on every target), so the probe cannot separate real edges from boolean slivers. Prove it on the Onshape export (`proofs/ribfront_concept*.log`, `shots/rib_front_*`). | built in the stub; carrier cut UNDETERMINED |
| 2 button print | The lugs are built to `LUG_TOP_C2` 13.5 and cut to the plate-top plane (the same ring-zone prism as the plate), so the plate front bridges lug to lug. | `proofs/print_btn_concept.log` + `print_btn_patch_split.log`: plate-front free area 83.1 -> 44.9 mm2. Of that, 39.4 mm2 lies between the lugs (an 8.4 bridge, both ends on a lug) and 5.5 mm2 is 0.6 mm edge lips at the arc starts. The audit tool still groups them as one patch, so it reads CHECK. | patch 1 fixed; **patch 2 OPEN (design)** |
| spring (lead) | l62s patch applied as is: AliExpress 304SS 0.3 x OD5 x 45, BSP_BORE 2.8, SPR_BORE 2.8, pins 1.9, BSPR[2] 20.78 (bolt 16.2), SPR_STOPS [16.2, 14.3], names | `proofs/forces_ali_LB16.2_ks{0.95,1.0,1.05}.log`: press mu .2 11.76 / 12.38 / 13.00 N; return 3.45-3.81; re-latch 1.504 / 1.585 / 1.666; solid margin 1.2; controls red | PASS (inside +-5 % only) |
| 3 wing wall | no change | See below | mesh artefact |

**Item 2, patch 2 (design, for the lead or owner):** the cap column's front wall faces down in the -t' print. It is a ledge of about 2 mm (h 4.1, 34.5 mm2) over air, because the cap stands 2.5 mm beyond the plate top in d'. A 45 deg support from the plate cannot reach it, since the plate top (52.6 deg in print) diverges from a 45 deg line, and the ring sits in the space in front. Getting rid of it would mean cutting the visible dome or filling the 0.5 ring gap. The tilted orientations pass the flat-face test, but they have no flat bed (`btn_orient_audit.log`), and the d'-up orientation leaves 5 hidden undersides. Options: (a) accept it as a 2 mm cantilever inside the ring gap and check its droop against the 0.5 gap on the coupon; (b) re-design the cap or plate step. Recommendation: (a).

**Item 3:** the 5.11 is a mesh artefact. The ray hits one export triangle that spans z 288.8..316.7, a 30 mm chord across the top fade (`wall_probe.py`). The exact Onshape bulge loft (MCP run 2) gives a 3D minimum distance of 6.58 or more from t' -7.2 onward, and 6.68-6.79 at the 5.11 site (t' -5.5). A minimum distance can't exceed the D5 ray length, so D5 is at least that. A fine local reconstruction (`wall_analytic.py`, `proofs/wall_analytic.log`) gives the per-slice D5: parent 6.02 / roof 6.36 at t' -11.2, rising to 7.3 / 8.7. The control runs the same rays on the export and gets 4.60 against a fine 7.28. One exception is ESTIMATE: 5.98 exactly at the mouth-zone edge (t' -11.22, z 211, the floor/parent corner), which is wl_checks' floor [mouth] 5.96. **No FS-wing push.**

## The push (one milestone; skill §5-§7)
1. Scratch first: build `fs_l62d` in SCRATCH, then postPush. Read `gbgRibEnd`, which must say "built 4 of 4" on both sides, and `gbgSkipped` / `gbgLowR`: the 4 rib-front R1 must be gone.
2. FS-kit only (Kit PS + Carriers PS). The wing is unchanged.
3. Export once, then run `run_checks.sh` plus:
   - `T_JSON=l60/rib_front_targets.json edge_probe` with its CTL;
   - the drop-in (lugs narrower, spring bores smaller);
   - latch_checks (print audit; clashes latched and pressed);
   - ring_seam;
   - pinch.
4. Re-run forces only if the guides change (they don't).

## Not decided / for the owner
- Item 2 patch 2 (above).
- Springs: the rate is unknown before sorting. Buy 100 and keep 167-184 g at 14.3. If most springs fall outside the band on one side, re-tune BSPR[2] (l62s README).
- Epoxy (lead item 4): the high Tg is REAL. REVIEW.md: tenon root "pins bond-limited", 410 N; the load test is 300 N at 60 C. The BOM is now Loctite EA 9394 AERO: room-temperature cure 5 days, Tg dry 78 C, 20.7 MPa lap shear at 82 C after the RT cure (Henkel TDS). No oven, because of the PETG.
