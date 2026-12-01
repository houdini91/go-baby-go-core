# r5c X state (lane 62d, 2026-12-01; git only, NOTHING pushed)
git: r5c-button = laterals-r5c-x eacb231 + l62d commit (FS: rib-end construction, lugs to plate top, l62s spring patch; BOM epoxy + spring).
Onshape unchanged since l61 (Kit PS f02d3ff7 49 parts; review asm c2b7eb5b). Handoff: cad/l62d/HANDOFF.md.
API: MCP 1160 -> 1142 (2 test_feature). REST l62d 0.

## Next (in order)
1. Scratch build of the l62d FS -> gbgRibEnd "built 4 of 4", rib-front R1 gone from gbgLowR; then FS-kit push (wing unchanged).
2. Export + run_checks + T_JSON rib-front edge_probe (+CTL) + drop-in + latch_checks (print) + ring_seam.
3. Sort springs (167-184 g @ 14.3) on the coupon fixture.

## Open owner decisions
- Button print patch 2: 2 mm cap-front ledge (h 4.1) in the -t' print: accept (coupon droop check) or redesign. Rec: accept.
- Ring 9.5 vs 5.5; snap arms removed = deviation. Arm rest 7.5-7.8 (closes through 12).

## Accepted deviations
- l57 list; wing lite; l60 pocket. Spring: AliExpress 304SS sorted +-5 % (lead 2026-12-01); press 11.8-13.0 N.

## Live pitfalls
- opBoolean INTERSECTION survivor: query qCreatedBy(op id) too (l62d MCP run 1).
- Caught throws (try/catch) in a stub = notices = console dropped: use try silent.
- Wing D5 on the translation mesh is a chord artefact (5.11); exact >= 6.58 (l62d/fs/mcp_run1.txt).
