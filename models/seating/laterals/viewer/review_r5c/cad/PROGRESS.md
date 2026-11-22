# Round 5c X (closed exhaust socket): CAD progress log

Lane: CAD team lead, branch `laterals-r5c-x` (worktree ~/gbg-wt/r5c-x), base laterals-v1 @ aed84ab.
Onshape: doc 3dffc9f60676d33d64824a88, branch `sidepads-r5c-x` (to be created from latest sidepads-v1). Browser only, no MCP.
Spec: viewer/exhaust/ (index.html, gen_xi.py, xi_strength.py, xi.json, check_features.py) @ aed84ab; spec changes (a) springs, (b) M5 pins, (c) print rules pending a mock commit.

## Status
| Step | What | State |
|---|---|---|
| 0 | Progress file, read spec + r5/r5b PROGRESS | done |
| 1 | FS fork gbg_sidepad_r5c.fs: socket, plug, cams, hook/ledge, catch | todo |
| 2 | Onshape branch sidepads-r5c-x, paste FS, build | BLOCKED: browser logged out of Onshape |
| 3 | Spring pockets + M5 pins (after spec commit) | blocked on mock commit |
| 4 | Coupon part, overhang check | todo |
| 5 | Clash L/R all settings, strength re-run, walls/S1 web | todo |
| 6 | Gauge, docs, STLs + shots, version "r5c X" | todo |

## Log
- 2026-11-22: lane started; progress file written first.
- 2026-11-22: read spec @ aed84ab: exhaust/index.html, gen_xi.py, xi.json, xi_strength.py, check_features.py; r5/r5b log (review_r5/cad/PROGRESS.md).
- 2026-11-22: BLOCKED. Chrome (extension tab group) opened doc 3dffc9f60676d33d64824a88: it loads the sidepads-v1 workspace as
  'This document was shared via a link and is view only', top bar shows 'Create account / Sign in'. Not logged in.
  Per brief: no credentials entered, Onshape work stopped, reported to the epic manager. No Onshape branch created.
