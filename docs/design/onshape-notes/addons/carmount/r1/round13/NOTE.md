# Round 13, lane A (branch `carmount/r13-gate5-l`): partial, chair-dependent checks pending

**Status: PARTIAL.** Gate 5 stays OPEN. No constants were frozen and D-cm-055 is not written yet.

Chair-dependent checks still pending (they need the real chair STLs `stl_l62/*.stl`, which are laptop-only):
- pan_overhang;
- chin13;
- tacks;
- carbody / fit_table;
- trap (runner lock bores, chair Ø13);
- the car-ready base and channel-crop print checks;
- the U3 fill (D-cm-054) in the car-ready base: modelling it and re-proving ligaments / channel roof against it.

The laptop round-13 numbers for these are in `proofs13.json`. Lane A did not re-run them, so it gives them no verdict.

Lane-A results: `proofs13_l.json` (driver `work/proofs13_l.py`; shells `work/shells13.py`). Meshes and caches went to `$TMPDIR` and are not committed.

## What changed in the code
1. **Spool socket.** `work/d13.py`: the runner's spool pill socket is in (26 × 10 × 3.5 + 0.2, under both spool stations, aligned to the runner bottom).
   - The stale "no pill socket" comment is fixed.
   - There is now a `SPOOL_SOCKET` switch, used only by the red control.
2. **`nose_lines()` without the chair STLs.** It falls back to `nose_lines_facts()`, which reads `research/chair/chair_facts.json`.
   - Why it is exact: the plane is c = max(n·p) − 2 over the chair, with n = (Rx(θ)·FLIP)ᵀ ŷ. For θ ≥ 0, n_y < 0 and n_z ≤ 0, so the maximum lies on the envelope corner (y −90, z 0). The footprint's front edge is that corner.
   - Cross-check: the tilted runners reproduce the laptop round-13 print numbers. The two unsupported patches match exactly: 536.2 / 17.6 at 15°, and 1,083.8 + 273.8 at 30°. Overhang areas match within 0.3–3.8 mm²: 917.2 and 1,593.2 are identical, 589.8 vs 586.0, 799.0 vs 796.4.
3. **`work/shells13.py`.** It regenerates the ESTIMATE car shells from the committed `estimates.json`, running build.py's own mesh block unchanged.
   - build.py's first half needs the photo pixel picks, which are laptop-only, so `measure.py` was not re-run.

## Results (lane A, computed here)
| check | verdict | numbers | red control |
|---|---|---|---|
| car shells vs estimates.json (26 STLs) | PASS | worst box error 0.0 mm. S/M/L: W 401/564/495, rear wall→dash 516/559/681, seat 135/127/107, rear wall 241/152/239 mm | width +1 in → 12.7 mm, red |
| spool socket, 0/15/30°, y 16 and 96 | PASS | depth 3.70–3.73 (key 3.5); plain key overlap 0.00 mm³; click bumps 1.8–2.8 mm³ (by design) | no socket: 273–283 mm³, depth ≤ 0.15, red |
| print runner_0_0 | FAIL | overhang 455.7 mm² (> 50), unsupported 0 | shelf, red |
| print runner_15_0 | FAIL | 1 unsupported (spool-well roof 17.6 wide), overhang 917.2 | shelf, red |
| print runner_30_0 | FAIL | 2 unsupported (17.6, 15.6), overhang 1,593.2 | shelf, red |
| print runner_15_56 (small car) | FAIL | 1 unsupported (17.6), overhang 589.8 | shelf, red |
| print runner_30_66 (small car) | FAIL | 3 unsupported (17.6, 16.2, 0.6), overhang 799.0 | shelf, red |
| print spool | PASS | overhang 15.6 | shelf, red |
| print key_0 / 15 / 30 | PASS | overhang 3.4 / 7.8 / 22.8 | shelf, red |
| print layer11 | PASS | overhang 27.5 | shelf, red |
| print layer25 | FAIL | overhang 50.7 (limit 50) | shelf, red |
| print layer44 | FAIL | overhang 50.7 (limit 50) | shelf, red |
| print foot | FAIL | overhang 127.1 | shelf, red |

Compared with the laptop round 13, the stack, key and spool numbers are identical, and the runners differ only as noted above. No print FAIL was fixed in this pass.

Where the overhang comes from (facet clusters, ESTIMATE reading of the mesh):
- **layer44:** two ≈ 12 mm² patches on the 45° diamond-window flanks (tessellation at 43–47°).
- **layer25:** ≈ 23 mm² in three patches near the rear-face socket roofs (u ≈ 21.5).
- **foot:** ≈ 40 mm² at the M6 nut pocket / drop-in slot ceiling (u ≈ 2, w 24–30).
- **runners:** spread over the lock-station pockets and flares (≈ 14–18 mm² each), the nose and the tail slot, plus the 17.6 flat spool-well roof (`cap=12`).

Fixing these is a geometry change (window or roof angles, pocket roofs, the spool-well spot face). It was left for a design pass.
