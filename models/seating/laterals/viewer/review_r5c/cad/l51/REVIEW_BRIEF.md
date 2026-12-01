# r5c X independent review (fs47i, export cad/stl_l51 from the scratch PS)
READ-ONLY. No Onshape, no MCP, no git commits. Write only in cad/l51/review_<lens>/ (findings.md + any images/scripts).
Inputs: cad/stl_l51 (ASCII STL, metres, frame r5c_S: d' across tip +parent side, t' into wing, z up), cad/l51/shots/,
cad/l51/progress.txt + run_checks logs, review_r5c/ACCEPTANCE.md, r5c-clean/HANDOFF/constants.json + STATE.md,
r5c-clean/audit/ISSUES.md (the 21 issues the owner raised), sidepads/DECISIONS.md (CLOSED decisions D-sp-021/022 and lead
decisions are constraints, not findings), FS: models/seating/laterals/featurescript/gbg_sidepad_r5c.fs (git HEAD = fs47i).
Do NOT just trust ACCEPTANCE/run_checks: re-measure at least the 3 claims most important to your lens yourself, each with a negative control.
Each finding: severity (blocker / should-fix / nit), where (part + location in r5c_S), the number measured + command, why it matters, a suggested fix
(inside the CLOSED decisions). Say what you checked and found fine. Mark UNDETERMINED where you could not look. Max ~1 page.
Lenses:
- look: does it now look like ONE clean piece: flush collar with hairline even soft-V seam on all sides, one clean ~15x32 oval button (no pod/rim/pocket, bolt hidden), no ledges/creases/sharp edges, smooth lofts; check each of the 21 audit issues is actually fixed in the shots/STL.
- safety: R>=1.5 on finger-reachable edges (named exceptions only: oval rear rim R0.5-0.75), pinch (only the collar seam waived), kit-off traps, child body (knees, groin keep-low), forces (press/return/relatch vs limits, springs at 14.3), strength vs fuse rules.
- print_merge: printable without supports in the stated orientation, bridges <=11, overhangs, wall thickness, hardware (real nuts, stock screws, one spring type), |x|<=165, D3b=0, BOM/PRINT_GUIDE consistency, diff hygiene of fs47i vs fs47h and the docs in ~/gbg-wt/r5c-docs, merge readiness of branch laterals-r5c-x.
