# r5c X state (lane 41, 2026-11-27) - STOPPED at gate 3: no rear-corner fix passed R1.5; no scratch build, no FS1 push
git: HEAD = lane 41 commit. FS git = fs39d + flag lowered 2.0 (D-sp-017, TF_G/TF_L on own lines; NOT built). FS1 = fs37d, PS1 mv 9a607e8a,
47 parts, assemblies untouched. Scratch kept: SFS c692bf78 / SPS ea4d3727 (hold fs39d) for the next build.
## Lane 41 findings (l41/progress.txt, l41/l41_closest_result.png, MCP stub l41/stub41.fs = REAL stadium plug + skin cutter + trims)
- (i) REJECTED on paper (4.1-4.5 step on a 1.64 strip). (ii) 10 corner edges, batch R0.
- (iii) loft carries the roll (sections -21.0/-19.9/-18.5 lowered 0.6/1.9/4.3, no roll cutters): no roll x loft edges, crest = R4.5 roll
  within 0.06. Still 3-6 edges < R1.5 (order-dependent), ALL at the parent rear corner d' 18.8-19.4, t' -24.3..-19.4 (facet = plug face ->
  ring width 0; R8 blend meets the rear plane). D-sp-018 REOPENED BY EVIDENCE.
## Next
1. design-cycle gate 3 on the parent rear corner, (iii) as base: (a) cut vertex blend on the skin cutter's rear end, (b) blend ends >= 2 before
   the rear plane, (c) facet 0.5-1 proud near the rear (owner). Stub: case 2 of l41/stub41.fs + one change; ONE case per call (~8 req).
2. Then the lane 39/40 queue: scratch build -> FS1 push -> post-push -> export + checks -> shots -> docs (ACCEPTANCE/BOM/PRINT_GUIDE).
## Deviations to record at build: nose 3.9 d', tell strip 4.0, front press ~12.8 N (D-sp-016), flag lowered 2.0 (D-sp-017).
## Pitfalls
- 'box' is a FS keyword: a local named box = 'no features found'. Unused catch var / BOOLEAN_SAME_INPUT notices drop the console.
- Stub nose edges (t' -42.4, -34.5) fail without the arm: ignore them, they are not the rear corner.
- Profile rays must follow the lean (QS(d,t,0)-QS(d,t,1)), not world -z (off by ~2.8 in t').
API: MCP 1707 -> 1655 (52 of 60, 6 test_feature); browser 0 calls, no 429.
