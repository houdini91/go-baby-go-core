# r5c X state (lane 47, 2026-11-29) - D-sp-021/022 fix set + S2/S3 button, fs47h (git HEAD); FS1 push in progress (see l47/progress.txt)
FS1 = fs47h when push_h lands (was fs47d with the wing X in ERROR 23:05-01:30). Scratch SFS/SPS = fs47h.
## Built
Collar 6-corner spline loft to the wing outline + S3 child hold (COL_EXT_T -33), seam 0.40 two-level + R1.5, no facet/pod/flag,
button 15x32 oval (2 Lee @ t' -28 z 236/252, install 14.3, roof 1.0, rib t' -21, dish 1.2, roofed slots), bolt LB 16.5, LIP_RS [1.5], concentric pin rims.
## Open / deviations (ACCEPTANCE lane 47)
nose cap 7 sharp (provisional, S5 solver), #11 crease R0 (provisional), oval rear rim = named exception (largest of 1.5..0.5),
child face 0.5 over the wing face edge at the seam (D3b plane), forces marginal (+-2 % k): weigh springs 1.84 N @ 14.3.
## Next
1. push_h verdict (postPush + fstat) -> Chair Assembly ids (carriers / springs re-insert if missing) -> export -> run_checks -> l47/render/views47.py.
2. S5 nose.patch (lead) -> scratch -> FS1.
## Pitfalls
- A same-line edit can comment out the next decl (LIP_PIN_R): grep '//.*const X =' after every patch.
- featureStates = array of {key,value}; postPush (fixed helpers) reads it. Kit regen ~20-30 min per push.
- Carrier partIds change on topology changes: the assembly instances go missing; re-insert + transform + Fix.
API: MCP 1493 -> ~1360 (lane ~130 of 250); browser no 429.
