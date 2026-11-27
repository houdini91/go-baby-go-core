# r5c X state (lane 40, 2026-11-27) - STOPPED: both roll x blend approaches failed in the MCP stub; no scratch build, no FS1 push
git: HEAD = lane 40 commit. FS git = fs39d + TF_WIN revert (NOT built). FS1 = fs37d, PS1 mv 9a607e8a, 47 parts, assemblies untouched.
Scratch kept: SFS c692bf78c876a7921d2c1a94 / SPS ea4d3727f798579d2adb1f0e (hold fs39d).
## Lane 40 findings
- Sharp corner edges are roll x LOFT top/bottom (along d', L 19-21, 48-93 deg) + roll x rear plane (29 deg), not mainly roll x blend.
  The R8 blend spans t' -23.4..-17.9 = the whole roll (l40/skin_geom.py), so the collar round fails at their parent ends.
- A1 (one fused cutter, roll R4.5) and A2 (fused + roll R8): tool junction R0, collar R1.5 batch R0 (l40/stub_roll_result.log;
  stub plug = box). 2 approaches -> stop: DESIGN problem.
- Flag: fs39d 'Execution error' = lane 39 edit bug (const TF_G / TF_L swallowed by a // comment), not the 2 mm move. Reverted
  per lead (TF_WIN [7, 15], consts restored). At d' 15 the channel breaks the skin (wall -0.7); lowered 2.0 the wall is >= 1.3
  (l40/flag_wall.log); moving in t' needs t' >= -21.3 (past the collar rear). Lead to choose: lower 2.0 or drop the flag.
## Next
1. design-cycle: roll start / last loft sections (t' -27, COL_T0) so the roll is tangent to the loft and clear of the R8 blend
   (or end the blend before the roll), proven locally on sections; then a stub with the REAL plugBody, not a box.
2. Flag decision (above); then the lane 39/40 queue: scratch build -> FS1 push -> post-push -> export + checks -> shots -> docs.
## Deviations to record (lane 39, unchanged): nose 3.9 d', tell strip 4.0, front-end press ~12.8 N (D-sp-016).
## Pitfalls
- test_feature: 4 cases with edge-by-edge fillet fallbacks > 300 s MCP client timeout (result lost, requests spent): batch only.
- ANY notice drops the console (rrLoft's unused catch var when hand-editing a bundle).
- Consts after a // on the same line vanish: grep them after editing comments.
API: MCP 1733 -> 1707 (26 of 40); browser 0 calls, no 429.
