# r5c X state (lane 58, 2026-12-01 11:15 UTC; plan C, wing frozen)
git: laterals-r5c-x (local) HEAD = l58 commit. FS = featurescript/gbg_sidepad_r5c.fs sha1 941db516 (collar nose + 320 top; MCP stub PASS; NOT pushed).
Branch `sidepads-r5c-main` w 172aae6225c9c035b9333e12:
- Wing r5c PS e eebd18e023b16dae39e5636d: V16 Derived DELETED; now Derived 1 = r5c-x version df62daf2 (09:05) SCRATCH lane39 PS, 7 parts: ERROR, 0 parts (server 'encountered a problem' x2).
- FS wing e 51fad201 = cad/l58/fs/fswing58.fs (gbgChairImport of ea4d3727 @ mv 435cac48): tried, 'Execution error' both paths; unused now.
- FS kit e 357b5d0c EMPTY. Version df62daf2: SCRATCH lane39 PS mv 435cac48 (= l53 source).
API: MCP acct 1270 -> 1223 (l58: 3 calls; parallel lanes too). REST l58 2/50, STOP none. Regen lock cli:l58 expires ~11:26 UTC.

## Built vs only in git
1. Wing PS from frozen source: FAILED (BLOCKED, server-side). 2-6 (Kit PS, carriers, export, checks, review asm): NOT STARTED.
Wing neg control ready: V16 wings vs stl_l53 FAIL (cad/l58/checks/wing_neg_v16.*).

## Next (needs a lead decision; do NOT retry the same build)
A. Build the kit on r5c-x itself (its SCRATCH lane39 PS is built/cached there: l53 route worked), or
B. on this branch, a light wing source: wing-lite (~/gbg-wt/r5c-wing) on Derived V16, or
C. ask Onshape support (codes 317b9d0e..., 36d0661c..., l56 5518b136..., a0a199df...).
First: delete the failing Derived 1 in Wing PS (or restore the V16 Derived from history).
Then l57 steps 2-7 as briefed (mk_kitps.sh <out> eebd18e0 <Wing PS mv>; 47 parts).

## Open owner decisions
- Ring 9.5 vs 5.5 (l55e HANDOFF).

## Accepted deviations
- R0.5-1 oval rim + seam; R1.5 mouth edge; press 12.3-13.3 N; arm rest L-LO 7.45; slot zone 5.59.

## Live pitfalls
- Building SCRATCH lane39 PS outside r5c-x (Derived, instantiator) fails server-side; don't retry.
- Derived picker on a version: 1st open hung >60 s, 2nd loaded in ~5 s.
- Slow POSTs inside bg(); r5c-x version POST never re-sent.
