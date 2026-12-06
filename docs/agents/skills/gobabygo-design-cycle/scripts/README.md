# scripts/: the concept-proof toolkit (gate 3) and the page tools (gate 4)

Every check judges against `rules.json` through `gbg/common.Report`. Each check:
- prints a table, then `VERDICT …`, then a final `RESULT {json}` line;
- exits 0 PASS, 1 FAIL, 2 UNDETERMINED (a blind control, a missing mesh, a time-box);
- always runs its own negative control. A control that is not red makes the check UNDETERMINED.

**Sources.**
- `C` = `<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad`, which is READ-ONLY.
- `SP` = the 24–26 Nov session scratchpad `<scratchpad>`.

Only working lane code was generalised. Paths became arguments, and the r5c specifics moved into `examples/`.

**Python.**
- Most tools: any venv with trimesh, manifold3d, scipy and networkx (`SP/l10venv`).
- `fit2d.py` also needs shapely, which the core viewer venv `models/seating/laterals/viewer/.venv` has.
- `run_proofs.py` picks a venv by itself: `GBG_PY` first, then the core venv, then l10venv.

**Units and frames.**
- Onshape STLs are ASCII in METRES. `load_stl` scales them to mm. Concept meshes you make yourself: pass `--units mm`.
- `--frame r5c_S` is the side-pad wing-tip frame (d' across the tip, + = parent side; t' into the wing; z up). It is copied from `C/l9/sframe.py` as an exact 4×4 affine.
- Parts: `STEM` or `STEM@L` / `STEM@R`. The side is picked by the bbox centre x, because Onshape names both sides `X.stl` / `X (1).stl` at random.

## The tools

| tool | generalises | what it does | control (must be red) |
|---|---|---|---|
| `gbg/common.py` | `C/l9/sframe.py`, the lanes' `left()` | STL load (m → mm), part find by stem + side, frames, rule table, Report, TimeBox | — |
| `forces.py` | `C/l26/twopart.py` (LP, scipy highs) + `final.py` | planar translating bodies, guides, links, springs, actuator; press / return (min / max), insertion, re-latch; spring k / solid / Wahl stress | the μ 0 run must equal virtual work (VALID-MU0); guides tilted 10° must break that |
| `strength.py` | the mech expert's hand numbers + `C/l26/final.py` 50 N stall | bearing / shear / bending margins → × fuse, × first-gives, stall margin; 60 °C shown | a known-bad item in the spec (`"control": true`) must FAIL |
| `fit2d.py` | `C/l22/rocker_fit.py` | the real room (STL section) + a concept module's candidates → a collision-free count; 20-min time-box | an unlimited room must find fits; it runs FIRST and stops the search if it finds 0 |
| `pinch.py` | `C/l20/pinch_push.py` | gap closing through 5 mm along a straight push and/or a turn about a pivot; 5–12 band seated (info) | overtravel past the seat until the closest point is < 4 mm must FAIL |
| `probe.py close` | `C/l33/pinch_probe.py` | 5.5 probe centres in the space a returning part closes into | at U 0 the count must be 0 |
| `probe.py trap` | new (lane 22's kit-off rule; replaces the r5c-specific ray probe in latch_checks §7) | regions only a 5.5 finger reaches (not a 12); depth along `--into` | a 7.5-wide, 25-long slot cut at `--ctl-at` must FAIL |
| `assembly.py` | `C/l29/latch_checks.py` §4 | insertion path sweep, manifold3d overlap per step, flex zones apart | the first part offset 0.6 must FAIL |
| `printcheck.py` | `C/l29/latch_checks.py` §8 (bridge-aware, lane 28) | rotate to `--up`; 45–80° overhang area; flat patches = bridges ≤ 11 supported both ends, or UNSUPPORTED | a 14 × 14 × 1 shelf 10 above the bed must add an unsupported patch |
| `run_proofs.py` | new | runs a concept's `proofs.json` in parallel → `PROOFS.md` / `PROOFS.json`; a missing kind blocks the gate | — |
| `section_svg.py` | `SP/latch_rethink/page/work/ext.py` `sec` + `build.py` `Fig` | a real section → a labelled SVG (CSS-variable colours, dark mode); concept parts dashed | — |
| `build_page.py` | the latch explainer / pinch-rule / options pages | page.json → one self-contained HTML + `<out>.question.json` for AskUserQuestion | — |

Examples: `examples/r5c_twopart.py` (a forces spec), `examples/r5c_strength.json`, `examples/r5c_rocker.py` (a fit2d concept).
Templates for new concepts: `../templates/proofs.json`, `../templates/decision_page.json`.

## Smoke tests (2026-11-26; logs in `SP/design_skill_smoke/`)

Inputs:
- `C/stl`: the ps1d export, byte-identical to lane 30's `SP/l30/stl_ps1d`.
- `SP/stl_8cb5`: the lane-17 export, the old turn-in latch with catch and teeth.

| tool | run | known result (source) | this toolkit | verdict |
|---|---|---|---|---|
| forces | `examples/r5c_twopart.py` | press μ.2 8.20/10.02/6.94, μ.3 9.62/12.95/7.65; return 2.69/2.03/3.59, stroke 2.06; re-latch 1.86; insert 3.74/5.00 (`C/l26/final.log`) | identical to 2 decimals | PASS; both controls red |
| forces | the lane 25 layout | press 10.21/13.45/8.23, return JAM (`C/l26/validate.log`) | identical | known FAIL reproduced (control) |
| strength | `examples/r5c_strength.json` | bolt 865 N, 12 MPa vs 45, ~1.15 kN = 3.3× fuse; stall 7.7/7.0/6.0 MPa vs 9 (mech proposal, `C/l26/final.log`) | 11.84 MPa, 1,141 N, 3.28×; 7.75/7.04/6.00 | PASS; control (14 mm² notch) 0.63× red |
| printcheck | ps1d button z-high down / bolt z up / tell d down | 36.0 mm², 4 bridges (9.9), 1 unsupported (30.6, 3.6, 2.6) / 4.5 mm² PASS / 0 PASS (`C/l30/latch_checks_ps1d.log` §8) | identical | FAIL (a known lane CHECK) / PASS / PASS; shelf controls red |
| assembly | ps1d button + bolt pair, +25 → 0 along d' | 0.000 PASS, flex 1.827/0.970…/0.582; CTL 45.947 FAIL (`C/l30/latch_checks*_ps1d.log` §4) | identical | PASS; control 45.947 red |
| probe close | ps1d button at U 8.9 | 13,438 free, 6,642 in the return space (`C/l33/pinch_probe_ps1d_NC.log`) | 13,438 / 6,642, same region | known FAIL reproduced; U 0 → 0 |
| pinch | 8cb5 carrier, straight push 60 | 1,329 mm² closing through 5 (`C/l20/pinch_push_8cb5.log`, unseeded sampling) | 1,316 mm² (seed 1) | FAIL reproduced; overtravel control red |
| pinch | ps1d carrier, straight push 60 | 0 mm² (`C/l30/pinch_push_ps1d.log`) | 0.9 / 0.5 / 0.9 mm² (seeds 1/2/3): the same 1–2 sample points every time, at d' 2.8, t' −17.2, z 236 (the child-side edge of the mouth lip) | **discrepancy**: a real, tiny closing spot that lane 30's unseeded sample missed (FAIL by the 0 mm² rule). Check it in CAD; no noise floor was added |
| fit2d | rocker E8 on 8cb5 | control 179 + 215 = 394 fits, best pin (−37.45, −6.95) L1 16; real room 0 (`C/l22/rocker_fit*_E8.0.log`) | control 394 fits, the same best pin; real room 0 / 6,248, best violation 77.9 (= lane 22's B r 0.9), 6.6 min | FAIL reproduced; control ok. (A first run was cut by the TimeBox after a laptop suspend; it now uses `time.monotonic`.) |
| probe trap | ps1d / 8cb5 wing, kit off | ps1d bolt pocket 8.39 deep (< 10) (`latch_checks` §7); 8cb5 7.7 mm teeth gap, 15–23 deep (r5c PROBLEM.md) | ps1d: 5.5 mm (the bolt pocket, < 10); 8cb5: 4.0 mm | ps1d PASS as expected; the 40 mm slot control is red (24 mm). **NOT reproduced:** the 8cb5 teeth trap (see TODO) |
| run_proofs + build_page + section_svg | the forces + strength + print + assembly set on ps1d; the template page | — | PROOFS.md written; UNDETERMINED for the missing fit/pinch kinds (as designed); page rendered and checked in headless Chrome | OK |

## TODO (missing or not generalised; listed rather than faked)

- **Strength contact model.** The xi Winkler contact solver (`viewer/exhaust/xi_strength.py` via `C/l21/strength_d.py`) computes the per-direction first-gives and wing-dent loads on real geometry. It is r5c-specific and depends on the repo's exhaust code, so it was not generalised. `strength.py` is the paper version. On built geometry, use the CAD skill's `scripts/strength/`.
- **Rotating bodies in `forces.py`.** Rockers and cams are still hand models (`C/l21/link_press.py`, `C/l23/cam.py`, marked ESTIMATE). Add a rotational DOF (a pin joint with pin friction) when a concept needs one.
- **`pinch.py --turn`.** The code path for the turn-in connect exists but is NOT validated against the 1,460 mm² that lane 17 measured. That needs the lane-17 pivot and approach parameters, re-derived from `C/l15–l17`.
- **`probe.py trap` does not yet find the 8cb5 side-teeth trap** (PROBLEM.md: 7.7 wide, 15–23 deep). It finds 4.0 mm on that export, while it does flag a cut 7.5 mm slot (24 mm). The likely causes are the probe box (z 212–300, t' to 36) missing the teeth, or the teeth gap's orientation. Re-derive the teeth position from `C/l15–l17` (`notch_limit.py`, `wallskin`) and re-validate. Until then, treat a trap PASS as provisional and cross-check with the CAD skill's `latch_checks` §7 ray probe.
- **Concept mesh helper.** Write a small `concept_mesh.py` (sketch polygon → manifold3d extrude → placed mm STL in a frame), so new parts can enter pinch / assembly / print without CAD. Today each concept writes its own few lines.
- **3D render of options.** The owner prefers 3D on the real chair for looks questions. The r5c `options/` pipeline (sdf blend + headless Chrome render of real STLs) is r5c-specific and was not generalised. Use it in place, or adapt `options/render.sh` + `scenes.py`.
- **Child-body probes** (knee, groin keep-low, head) against anthropometric data. The pommel body page generator (`docs/design/onshape-notes/tools/pommel_body_page.py`) is the starting point. There is no generic check yet.
- **Wobble / play estimate** (`C/l22/wobble_a.py`, `C/l26/wobble_b.py`). Not generalised.
- **Edge radius (R1.5) and D3b** stay in the CAD skill. They need built geometry.
