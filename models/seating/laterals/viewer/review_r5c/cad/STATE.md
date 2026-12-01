# r5c state (lane 59b C2 rework, 2026-12-01; worktree r5c-button, branch r5c-button)
git: FS featurescript/gbg_sidepad_r5c.fs = C2 (trim ring + dome cap + TELL2, no snap arms, no dish) on top of l57 941db516. NOT pushed. Lane notes cad/l59b/progress.txt.
Onshape: untouched by this lane (l57 state still holds: wing PS Derived V16 only, FS kit empty; see l59b/STATE_l57_before.md).
API: MCP 1279 -> 1214 (65 used, OVER the 60 cap: 2 of 5 runs lost to stub bugs). REST 0.

## Built vs only in git
- MCP run 2 (stub = l57 collar chain + latchX, L-LO + S-HI): C2 BUILDS, 1 solid per part (car/btn/trim/tell/bolt), xmax 162.7 (crown), collar LEFT 0. PASS: button drop-in, pressed 8.3 clean, tell latched 0/180 rays / pressed 89/180, cap-ring gap opens over the stroke (CTL red).
- Fixed after run 2, UNTESTED: lug tops rose into the ring (trim x btn latched) -> BSP_T -28.2, LUG_T [-31.3,-25.1] (lug 0.3 under the ring; press 13.20 N mu .2 axial, in the 12.3-13.3 band; return 3.88; l59b/proofs). Tell dimples concentric with the bumps (tell x car latched). Run 5 bundle l59b/fs/t_c2_m.fs ready.
- Open from run 2: pressed 8.9 btn x car (hard-stop contact or real?); ring drop-in hits the carrier u1-7 (snap-hook travel expected; run 5 splits targets); opening-rim pass 2 R1 at web-slot fronts t' -14.7 (4 edges).

## Next (in order)
1. Run 5 (new lane budget): t_c2_m.fs as is. Gates: LATCHED all F; IX lists none; PRESSED 8.85 F; UPSTOP +0.30 T / +0.20 F; ring drop-in only 'C' at the hooks, CTL +0.7u T; sharp button edges 0.
2. Commit, governor record mcp, then the l57 Next list (Wing PS from the frozen version, Kit PS 49 parts = 47 + 2 trim rings, export, checks).
3. Strength of the ring legs / plate stop: ESTIMATE only (hook strain 1.07 %).

## Open owner decisions
- Ring 9.5 vs 5.5 (lead OK'd 9.5 for this build; owner still to confirm). Snap arms removed (ring retains the button): list as a deviation.

## Accepted deviations
- R0.5-1 oval rim + seam; R1.5 mouth edge; press 12.3-13.3 N (C2 now 13.20); arm rest L-LO 7.45; slot zone 5.59.

## Live pitfalls
- const RING already exists (clip ring): the trim ring constant is TRIM. Check new names against all top-level consts.
- Stub edits: no blind str.replace (it hit stubCarrier too); dynamic ids must be unique (round(u*100)).
- A subagent hand-copies the 90 KB bundle into test_feature: ask it to confirm the call text == file.
