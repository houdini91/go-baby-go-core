# r5c X state (lane 42, 2026-11-27) - STOPPED at gate 3 again: no parent rear-corner fix passed R1.5; no build, no push, no export
git: HEAD = lane 42 commit. FS git = fs39d + flag lowered 2.0 (D-sp-017; NOT built). FS1 = fs37d, PS1 mv 9a607e8a, 47 parts, assemblies
untouched. Scratch kept: SFS c692bf78 / SPS ea4d3727 (fs39d) for the next build. Brief steps 1-6 (build/checks/shots/docs) NOT run.
## Lane 42 (l42/progress.txt, l42/stub42.fs, l42/l42_closest_result.png; D-sp-018)
- (b) impossible on paper: crease t' -20.3..-20.8 is 1.0-1.3 in front of the rear plane; (a)+(b) = (a).
- Root: plug r8.5 arc TANGENT to the facet d' 19.5 -> rear crescent width 0.75/0.13/0.01 -> 0 (cusp) at z ~291.5 / 218.5.
- (a') collar rounded ALONE before the plug union: cusp edges gone + plug-alone scallop round R3 OK, but the collar-alone rim
  fails R3..1.5 (5 of 6 edges): (iii)'s roll meets the rear plane ~tangent (dihedral -> 0 along the rim chain).
- Control (lane 41 iii) re-run RED: same 4 edges (16.5/-24.3/301 a73, 18.8/-21.4/207 a81, 19.3/-19.6/209.7 a99, 19/-20.3/299.4 a99).
## Next (lead / owner)
1. Decide: (a'') = (a') + roll ending >= 30 deg to the rear face (touches the approved crest roll), or (c) facet proud (D-sp-010).
2. (a''): stub42.fs case 3 + change the last loft sections (-19.9/-18.5); ONE call (~9 req). Pass -> lane 39/40 build queue.
## Deviations to record at build: nose 3.9 d', tell strip 4.0, front press ~12.8 N (D-sp-016), flag lowered 2.0 (D-sp-017).
## Pitfalls
- ANY notice (unused var/catch, BOOLEAN_SAME_INPUT) drops the MCP console: lane 42 lost a call to 'fails set but not used'.
- Per-edge loops skip edges re-created by neighbours (stale queries): re-scan with fresh queries.
- Stub nose edges (t' -42.4, -34.5) fail without the arm: ignore. 'box' is a FS keyword.
API: MCP 1655 -> 1619 (36 of 60, 4 test_feature); browser 0 calls, no 429.
