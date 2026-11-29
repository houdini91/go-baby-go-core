# r5c X state (lane 47, 2026-11-29) - STOPPED on browser 429 (retry-after 66071 s, ~18 h from ~01:40)
git HEAD = fs47i (S5 nose.patch on fs47h 43bdcb1). FS1 = fs47h. Scratch SFS/SPS = fs47i (built: wing/kit WARNING, kitErr empty).
## Built
fs47h on FS1: collar 6-corner spline loft + S3 hold, seam 0.40 two-level R1.5, no facet/pod/flag, 15x32 oval button (2 Lee, install 14.3,
roof 1.0, rib -21, dish 1.2), bolt 16.5, LIP_RS [1.5], concentric pin rims.
fs47i (scratch only): S5 collar start -37 LO / -35 HI: nose + #11 skips gone; only skip left = oval rear rim (named exception).
## OPEN BLOCKER
PS1 postPush verdict FAIL: chair features Sweep 3, Fillet 13/14/15/18 in ERROR. Unknown if pre-existing or from the wing change.
First call after the 429 clears: GET /features on PS1 + SPS (feature index vs Wing X). If caused by fs47h: revert FS1 to
l47/serve/fs1_before_l47.fs and report; do not push fs47i until explained.
## Next (after 429 clears)
1. resolve blocker -> 2. fs47i -> FS1 (one push), postPush -> 3. Chair Assembly 56/0 missing (re-insert carriers if ids moved), kit-off 16
-> 4. one export, run_checks -> 5. views47 shots + collar front vs fs37d -> 6. ACCEPTANCE numbers, drop nose/#11 if R1.5 probe agrees.
## Pitfalls
- Never overlap two full regens (PS1 + SPS): gave ~2 h of 500/503.
- grep '//.*const X =' after every patch (LIP_PIN_R incident).
- featureStates = array {key,value}; use the fixed postPush verdict.
API: MCP 1493 -> 1340 remaining (lane 153). Browser: 429 at ~01:40, retry-after 66071 s.
