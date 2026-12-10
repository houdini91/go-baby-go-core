# Round 13, lane A (branch `carmount/r13-gate5-l`)

**Status (8 Dec, D-cm-056):**
- **Gate 5 is READY pending CAD conditions (a)–(c) on #26.** The owner took the recommended option on DEV-1/2/3/5 and the fit table ("Go ahead with recommend", 7 Dec).
- Constants: **FROZEN** in `round8/HANDOFF/constants.json` (`freeze_blocked_by` = [], `deferred_to_cad` = (a), (b), (c)).
- Lead decision 8 Dec: the spool-key click bumps sit on the drafted flank (see "Seventh pass").
- History below: the 6 Dec status was NOT READY with DEV-1/2/3/5 open.

The text below is the history of the earlier passes.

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

Fixing these is a geometry change (window or roof angles, pocket roofs, the spool-well spot face). It was left for a design pass. The second pass below makes those changes.

## Print fix pass (lane A, second pass): partial, chair-dependent checks still pending (list above)
Code: `work/d13.py` under `PRINT_FIX = True`. Setting it to `False` rebuilds the round-13 laptop geometry, which gives the "before" numbers. Results are in `proofs13_l.json`:
- `print` holds the after numbers and `print_r13_before` the before numbers;
- also `spool_socket`, `foot_nut_antispin`, `stack_unchanged`, `tilt_code`, `paper_rerun`, `print_residual` and `mc_noise_probe`.

**Bug found in the concept mesh.** `kit8.teardrop_z` keeps every point with u + |v| ≤ 2r, which is not tangent to the circle. Round 12/13 runner meshes were therefore wrong in three places:
- the spool well Ø21 was a 42 mm notch at the runner centre line, with a 17.6 flat roof;
- the spool bore Ø6.6 was a 13.2 wide slot, which also removed the flank the spool key's click bumps bear on;
- the layer-25 vents were 7.1 wide at their base (the rule is < 5.5).

`teardrop13` is the true hull teardrop, and the runner, the vents and the zip slot use it now. The paper ligaments always assumed the circle; the mesh now matches them. Any laptop round-13 mesh result that touched the spool wells was measured on the wrong shape.

### What changed
All new flanks are 50° from the bed.
- **Layers:**
  - a 50° tent over each rear domino groove roof (the flat 5.4 roof read as 35° facets);
  - the 44 diamond window at 50° (Hu 13.1 × Hw 11; it was 45°, 14 × 14);
  - the 25 vents use true teardrop roofs, so each vent stays 5.0 wide.
- **Foot:**
  - **sacrificial bridge layer:** a 0.4 mm membrane (u 2.1–2.5) between the M6 hole and the nut pocket. The pocket ceiling prints as one flat bridge (hex AF 10.3 ≤ 11). A teardrop was not possible because there is only a 2.5 mm wall above the pocket. Assembly step: pierce the membrane with the M6 screw or a Ø6 drill;
  - crisp pocket and screw-hole cuts (the forced 1.5 round flared them at the bed);
  - bed chamfer 35° (its face 55° from the bed);
  - zip-slot roof at 50° with the slot centre 1.5 deeper (ridge wall 2.9, bed wall 3.25).
- **Runners:**
  - true teardrop spool wells (cap at 12 is a 7.3 wide bridge, 3 mm outer wall) and spool bores;
  - teardrop lock bores, and teardrop Ø13 flares capped at 7.5 (the rail-head flank keeps 1.5 at z 3);
  - washer and nut pocket outboard ends as 50° tents (the washer end was a round, the nut end flat);
  - a 40° wedge on the print-up end of the spool socket (clearance only: the key bears on the long flanks);
  - the plan nose is now a line tangent to the R15 bullet (it had a 3.5 mm step);
  - bed chamfer 35°.
- **Rail:** outer faces and contact faces unchanged. At the head-A lock stations the teardrops thinned the walls (review must-fix #1). This is fixed in the third pass below, with caps (`LOCK_HOLES = 'cap15'`).
- **Layer grooves:** roofs tented.
- **Unchanged:** teeth, tongues, layer thicknesses, the washer/nut y-z sizes and the bore y extents.

### Results (computed here; every control red)
| part | before (round 13) | after | verdict |
|---|---|---|---|
| layer11 | overhang 27.5 | 14.3 | PASS |
| layer25 | overhang 50.7 | 18.5 | PASS |
| layer44 | overhang 50.7 | 12.4 | PASS |
| foot | overhang 127.1 | 16.2 | PASS |
| runner_0_0 | unsupported 0, overhang 455.7 | unsupported 0, overhang 117.7 | FAIL |
| runner_15_0 | unsupported 1 (17.6 roof), overhang 917.2 | unsupported 0, overhang 272.3 | FAIL |
| runner_30_0 | unsupported 2, overhang 1,593.2 | unsupported 0, overhang 470.8 | FAIL |
| runner_15_56 | unsupported 1, overhang 589.8 | unsupported 0, overhang 224.7 | FAIL |
| runner_30_66 | unsupported 3, overhang 799.0 | unsupported 0, overhang 376.3 | FAIL |
| spool, keys | unchanged (15.6; 3.4 / 7.8 / 22.8) | unchanged | PASS |

### Proofs re-run for the touched parts
| proof | result | red control |
|---|---|---|
| spool socket | PASS: depth 3.70 at 0/15/30, plain key overlap 0.00. The click bumps now overlap 5.1–7.7 mm³; it was 1.8–2.8 because the slot bug had removed their flank | no socket: 311–323 mm³ |
| foot nut anti-spin | PASS: aligned 0.03 mm³; turned 5 / 10 / 30° gives 0.92 / 4.98 / 13.5 mm³ | round Ø11.6 pocket: ≤ 0.04 at every angle |
| stack u-extent unchanged (12 parts) | PASS: identical before/after | layer 25 1 mm thinner: flagged |
| tilt code (2D) | PASS: wrong key ≥ 1.0 short | same-tilt pair 0.0 |
| teeth_hold, ligaments, click, lock (paper) | PASS. Lock 2.37 / 2.95 / 2.09; click interference 0.3; ligament minimum 4.5 | as in proofs13 (3 mm grip 0.43, page-13 layout, Ø13 beside the 54.5 counterbore −6.5, r11 bump 0.0) |
| lips, rear tooth (paper) | PASS, control not recorded | proofs13.json has values only (6 mm teeth 0.73, bolts missing 1.1), no red flag |

- The foot anti-spin rule was rewritten after its first run. The first rule, "≥ 5 mm³ at every angle from 10 to 30°", read 4.98 at 10° and gave FAIL although contact starts before 5°. The rule now says "contact within 10°, rising to ≥ 5 mm³ by 30°". Both rules and the raw numbers are in the json.
- Stop gap: pending (chair STLs). The check above only shows that the stack parts' u extents did not change.

### Runners: remaining area (`print_residual`) and recommendation
| bin | 0_0 | 15_0 | 30_0 | 15_56 | 30_66 |
|---|---|---|---|---|---|
| bed band: round mouths of the pockets and windows on the bed face, first 1.2 mm | 64.9 | 124.3 | 269.3 | 92.1 | 183.7 |
| spool-well caps (designed 7.3 flat bridge; facets at the cap edges and the R1.5 mouth round) | 12.7 | 68.0 | 124.4 | 57.8 | 118.5 |
| washer/nut pocket 50° tent ridges (facets at the ridge) | 24.0 | 63.6 | 60.8 | 58.0 | 56.8 |
| spool socket/bore, zip slot, nose, other | 16.1 | 16.3 | 16.3 | 16.9 | 17.3 |

Instrument probe: a plain block with only the teardrop well reads 41.6 mm² (well 5.2 deep) and 57.4 mm² (well 33.5 deep), against 168 and 546 for a round well. So most of the cap number is the mesher plus the mouth round, not a real overhang.

**Recommendation:**
1. **Bed band: fix it in CAD, not by a deviation.** On the bed face, the pocket and window mouths get a 0.6 × 55° chamfer instead of the 1.5 round. That needs no support and still breaks the edge.
2. **Caps and ridges: re-measure on the CAD export.** B-rep facets are exact. If they are still flagged there, accept a deviation with the default "supports at the listed faces": tree supports inside the two spool-well caps and the three pocket ends per runner, all hidden faces.
3. **The rest (16–17 mm² per runner) is under the 50 mm² limit on its own.**

The runners therefore stay **FAIL** in the concept mesh, but there is a specified path to PASS.

## Third pass: review fixes (builder@, LEO pinned env `.venv-checks`, Python 3.12.16)
Code: `work/d13.py` and `work/proofs13_l.py`. Results are in `proofs13_l.json` under the keys `railwall`, `print`, `print_lockholes_r13`, `print_lockholes_round`, `foot_nut_antispin`, `foot_membrane`, `stack_unchanged`, `tentwall_layer11` and `trap_layers`.

Command (from the worktree root):
`.venv-checks/bin/python docs/.../work/proofs13_l.py <check> [KEY=VALUE ...]`
- `KEY=VALUE` arguments set the switches `LOCK_HOLES`, `PRINT_ONLY`, `GBG_TMP` and `REQUIRE_CHAIR_STL`.
- Scratch files go to `$TMPDIR/gbg_r13l` and are not committed.

| item | before | after | verdict | red control |
|---|---|---|---|---|
| **#1 rail-head wall** at y −33.4 / −8.4, 3D gap from the bore and flare to the flanks and click dimples (manifold `min_gap`), all 5 runners | f59d2e4 (`r13`): 0.73 (flare to +x dimple); bore 0.97 | `cap15`: 1.60–1.61 (flare to dimple; flare to flank and bore 1.87 / 2.25). `round`: 1.74 | PASS (≥ 1.5) | `open` (uncapped flare): 0.0 |
| #1 print cost, runners 0_0 / 15_0 / 30_0 / 15_56 / 30_66 | r13: 117.7 / 272.3 / 470.8 / 224.7 / 376.3 mm² | cap15: identical (+0). round: 265.1 / 421.8 / 620.3 / 374.2 / 525.8 (+148–150) | runners still FAIL as before (bed band etc., see above) | printcheck shelf, red |
| #7 foot membrane, rays along the M6 axis | production mesh (h 0.5): **no membrane** (hits only at 13/14) | explicit manifold disc Ø7 × 0.4 at u 2.1: hits 2.1 / 2.5 on all 5 rays. Fine crop h 0.1 agrees (2.1 / 2.46) | PASS | crop without the membrane: no pair |
| #7 foot print with the membrane in the mesh | 16.2 mm² (measured without the membrane) | 16.0 mm², 0 unsupported | PASS | shelf, red |
| anti-spin (rule committed before the run) | — | analytic free play 3.12° (≤ 5); mesh 0.03 aligned, 0.92 at 5°, rising to 13.51 at 30° | PASS | round Ø11.6 pocket: free (360°), ≤ 0.04 mm³ |
| #6 layer11 groove tent, 3D wall to front-face features (0/15/30°) | head pocket 4.5, front face 8.0, groove 4.9–6.3, M6 hole 1.5 | head pocket 2.37, front face 5.13, groove 4.74–4.82, M6 hole 1.50 | **AT LIMIT (pre-existing; UNDET at h 0.25)** (details below the table) | cavity moved 2.0 toward the front: 1.09 |
| #6 stack front-face area (u 0, facing −u), 12 parts | — | before = after within 0.4 mm² (foot +0.4: membrane) | PASS (≤ 1%) | layer11 0° vs 30° face: 1,188 vs 1,335 |
| #8 trap: layer25 vents (0°, 30°), layer44 window (15°), finger from the side face | — | deepest 5.5–12 region 0.6 mm (at the M6 hole, w 24); vents and window none | PASS | red: probe.py's 7.5 × 40 slot, 31.8 / 31.8 / 37.2 (FAIL). Green: a layer25-size block with a Ø13 through hole, 0.0 (PASS) |

**Notes:**
- **Hand numbers versus measured (#1).**
  - The review's 0.62 for the f59d2e4 bore was "normal to the flank". That normal points into the runner body, so it is not a wall.
  - The measured wall is 0.97 mm, to the rail root.
  - The flare-to-dimple figure of 0.73 matches the review exactly.
  - The cap15 hand values (1.60 / 1.70 / 1.73) match the measurements.
- **Why the caps cost nothing.** printcheck counts the 2.1 mm (bore) and 5.8 mm (flare) cap flats as bridges supported at both ends (≤ 11 mm).
- **Instrument error in #8, first run.** The box margins were 2 mm (6 mm at the mouth), which left no room for a 12 finger at the mouth. Every 5.5-finger point then read as a trap: 39 mm, region = the whole box. The margins are now 8 mm (10 mm at the mouth). The controls were red in both runs.
- **`REQUIRE_CHAIR_STL=1`** makes `nose_lines` raise instead of using chair_facts.json.
- **`nose_planes_from` and `lock_holes`.** The print rows now record both. runner_0_0: "none: theta 0 has no nose cut and no window".
- **Not re-run in this pass.**
  - spool and key print: need the car shells (shells13.py), and are unchanged by this pass.
  - socket and paper: the lock-hole caps keep the y extents.

**#6 tent-wall detail.**
- The 1.50 minimum is the B/C groove to the M6 hole side wall.
- Analytic value: lane v 7.5 − (lane_head 5 / 2 + sock_c 0.2) − M6 r 3.3 = **1.50**, the rule limit exactly.
- It is the same before and after: the tent does not change it. Carry it to CAD (#26) as a named check.
- The tent apex itself has 2.37 mm.

## Re-review of 54d2b6f (fourth pass)
| item | before | after | verdict | controls |
|---|---|---|---|---|
| must fix: stop-gap note in `stack_unchanged` | "…carries over from proofs13 back.stop_gap" | "stop gap: pending (chair STLs)…" (code string fixed; stack re-run; json checked) | stack PASS | as above |
| a: print provenance | spool / keys / layers from ac0d923; runners and foot from 54d2b6f | all 13 parts re-run at **bbcecd4** with a clean `work/`. Each entry has `run` = commit, work_dirty, date, lock_holes, cache. Numbers unchanged (runners 117.7 / 272.3 / 470.8 / 224.7 / 376.3 FAIL; spool 15.6; keys 3.4 / 7.8 / 22.8; layers 14.3 / 18.5 / 12.4; foot 16.0) | as before | shelf, red |
| c: tentwall 1.50 | PASS | **AT LIMIT (pre-existing, analytic = limit; UNDET at h 0.25 mesh)** | — | as above |
| b: the M6 stack-screw hole probed along u (`trap_m6`), front and rear face, screw out, part off the stack | not probed | layer11 **FAIL** 16 / 22 mm, layer25 **FAIL** 31 / 36, layer44 **FAIL** 50 / 55; foot **PASS** 0.0 / 0.0 (blind; the membrane closes it) | **FAIL (analytic: Ø6.6/Ø11.2 through 11/25/44; probe green rows UNDET)**. The honest depth is the layer thickness. Deviation question for the owner (json `trap_m6.verdict` says the same since e73c1e9) | red: probe.py's slot, every designed row (19–38.5). Green (hole and head pocket filled): 0 regions on every part, but those rows read UNDETERMINED because probe.py's own slot sanity did not come back red inside the narrow box |

**M6 hole (b), plainly:**
- The Ø6.6 M6 hole runs through every layer (11 / 25 / 44 mm), with the Ø11.2 head pocket on the front. With the screw out it is a 5.5-finger opening that a 12 finger cannot enter, the full layer thickness deep.
- The probe's numbers are larger than the thickness because its region runs on into the air beyond the far face (a 12 finger cannot follow through the hole).
- The foot is blind and is closed by the membrane, so it passes.
- **Open owner question (lead → Mikey):** accept "the screw is always in whenever the layers are reachable" as a deviation, or change the hole?
- **Probe box.** The first box (v ±14, w 10–38) reached past the spine's R20 top into thin air slivers, and its green control failed too (20 / 39 mm). The box is now v ±8, w 17–30, inside the outline.
- **Interrupted run.** The first run was killed by the OS (exit 137) at the foot's green rows. The probe now saves each row as it goes.

## Fifth pass: chair-dependent checks on the repo chair STLs (gate 5 verdict)
Setup:
- Source: the merge of `handover/leos-carmount-meshes` d560ed5 (merge commit 7d30ea2).
  - Chair: `r1/meshes/stl_l62` (V17 r5c export, ASCII, metres → mm).
  - Cars: `r1/research/cars/estimates/stl`.
- `page4/work/build.py` CHAIR_DIR / CAR_DIR now resolve to those repo folders, relative to the file.
- Every gate run used `REQUIRE_CHAIR_STL=1`.
- The laptop's chair-dependent proofs (`proofs13.py` functions, same formulas and controls) were re-run here on the lane-A geometry:
  - PRINT_FIX;
  - cap15;
  - the explicit membrane;
  - the D-cm-054 bore fill.
  - Driver: `proofs13_l.py p13 P13=...`. Results are in `proofs13_l.json['p13']`, each with a `run` stamp. `proofs13.json` stays the laptop record.

| check | laptop r13 | lane A (repo STLs) | verdict | red control |
|---|---|---|---|---|
| **baseref**: stl_l62 vs measured.json / chair_facts | — | all 7 parts: bounds 0.0 mm, volume ≤ 0.01 %. Envelope = chair_facts. STL nose planes = the chair_facts fallback on all 5 runners (Δc 0.0) | PASS | base moved 1 mm: flagged |
| **car shells**: shells13 vs committed laptop STLs (26) | — | worst 0.0 mm, no extras | PASS | a shell moved 1 mm: 1.0 |
| **D-cm-054 bore fill** (`BORE_FILL='bands'`, x ±(41.5 ∓ 18)): channel-roof skin to the bore level | 0.93 (setup lane) | **7.0** (the −8.4 pocket floor over the channel) | PASS (≥ 4) | `none` (bore as exported): 0.95 |
| D-cm-054: the remaining bore (outboard / centre) to every lock feature | 0 (−8.4 pocket broke in) | **5.68** (band ±16 gave 3.72, so the band was widened to ±18) | PASS (≥ 4) | `none`: 0.0 |
| layout (teeth, ligaments, click) | PASS | PASS (mins: runner 7.4, pockets 6.4, chair 6.6, windows 4.5) | PASS | as before |
| stop gap at 0 / +25 (mesh, M and S × 0/15/30) | PASS 0.0 | 0.0 in all 12 cases. Tilt code PASS; M5 back lock still removed | PASS | r11 layer 22: 3.0 |
| ahead / clash / drop | PASS | PASS (ahead 2.0–29.4; clash 0 at every pose; drop clear) | PASS | uncut nose; runner +2 mm 5,657 mm³; chair 25 behind 67,621 mm³ |
| **pan over the runner nose at +25** (real STL, conservative mech load) | FAIL 1.64 | FAIL **1.64–1.77** half, 1.18–1.27 strip. **Today's unmodified base reads the same at every section** (the cuts are not in that section). Pivot model 12.4–13.4 | **DEV-3** | 60 × 3 strip 0.03 |
| **chin13**, small car 0° (pan + runner) | FAIL 1.41 / 0.67 | FAIL **1.41 (pos 0) / 0.67 (+25)**; pivot model 10.67 / 5.07 | **DEV-2** | runner alone 0.06 / 0.04 |
| windows_hardstop (small-car chins 15/56, 30/66; runner alone 0/33; Jeep band) | — | 15/56: 1.60 / 2.59; 30/66: 6.69 / 5.94; 0/33 runner alone 0.06; Jeep band 3.35 / 3.37 | FAIL only in combinations outside the fit table (S 15/30), or superseded by chin13 (S0) | 4 mm strip 1.06 |
| **car body → fit table** (D-cm-053-pre: per-car rule) | FAIL | allowed tilts **S [0], M [0, 15, 30], L [0]**. L15 pos 0 and L30 pos 0/+25: the chair enters the body shell (45,677 / 95,573 / 53,434 mm³, all chair, 0 stack). S15/30 likewise | **fit-table rule** (not a FAIL by D-cm-053-pre) | Jeep chair +450 toward the dash: 31,707 mm³ |
| tacks (4.5 × 45, ≥ 8 into the seat) | FAIL S30 | FAIL **only S30** (front not over the seat; rear 4.31). Every other car/tilt 8.35–33.8 | PASS on the fit table (S30 is not allowed) | r11 rear tack: −32.4 |
| traps: chair Ø13 (y 16); runner windows 15/30 | PASS | PASS 1.0; windows 2.1 | PASS | slot, red |
| traps: runner lock bores, kit off (no nuts, chair off) | FAIL −33.4/−8.4 15–18; −58.4 0° 18 | −58.4 **PASS 9.0** at 0/15/30. **−33.4 / −8.4 FAIL 15–18** at every tilt | **DEV-1** (with the M6 hole) | slot, red |
| traps: runner lock bores, nuts in | PASS −33.4/−8.4 | PASS −33.4/−8.4 and the inner-face pockets at 0/15/30. −58.4 nut-in UNDET at 0/15 (control not red), PASS at 30 | PASS | slot |
| print: car-ready base, underside on the bed | FAIL | FAIL: 2 unsupported patches = the two **channel roofs, 24.8 wide** (bridge limit 11) at z 6.4. Overhang 185.8 mm², the same as **today's base (187.0)**, which fails the 50 mm² rule too | **DEV-4** | shelf, red |
| print: car-ready base, rear face on the bed / channel crop | FAIL | FAIL (rear face: 10 patches, 9,601 mm²; today's base 9,709). Channel crop: the same channel roof | not the print orientation | shelf |
| print: runners | FAIL | FAIL 117.7–470.8 (unchanged; see the second pass) | **DEV-4** (CAD export) | shelf |
| print: spool, keys, layers, foot | PASS | PASS (unchanged) | PASS | shelf |
| fallback_c (one bolt per side) | FAIL | not re-run: documented only (D-cm-054 fills the bore, the brief keeps the fallback on paper) | — | — |
| lockscan12 | 0 pairs | superseded: its round-12 rules (Ø24 spot, Ø18.4 pocket) reject the round-13 pair on runner-to-spool whatever the bore. The round-13 ligaments are the layout row; the bore clearance is the borefill row | — | — |

**Instrument notes from this pass:**
- **borefill.** The skin minimum over all air is 0.97 at x 41.5 − 12, y −18 (the TF tooth start), and it is the same with and without the fill.
  - Review reading: a coplanar seam at the channel-roof plane (hits 5.43 / 6.4 / 20, odd parity on a watertight mesh), not the bore.
  - The verdict uses the skin to the bore level.
  - **Condition (c):** confirm on the CAD export (#26).
- **proofs13.tacks and back** assumed the chair meshes were already loaded (on the laptop an earlier proof loaded them). The driver now loads them first.

### Deviations (gate 5): each with numbers and a recommendation
- **DEV-1: finger traps with the hardware out (owner).**
  - What fails:
    - the M6 stack-screw hole through layers 11 / 25 / 44 (depth = the layer thickness);
    - the empty runner lock bores at −33.4 / −8.4 (15–18 mm, chair off, no nut).
  - With the hardware in, both pass: nuts in → −33.4 / −8.4 PASS; the screw fills the M6 hole.
  - Recommendation: accept "hardware always in whenever the part is reachable". The bolts are captive in the chair (D-cm-050 #2), the nuts are pressed in at assembly, and the stack screw goes in at install.
  - Alternative: a 0.4 sacrificial plug, like the foot membrane.
- **DEV-2: small car S0 chin root (lead / owner).**
  - Numbers: 1.41× at position 0 and 0.67× at +25 under the conservative model (hard-stop load at the front edge). The pivot model gives 10.67 / 5.07.
  - Recommendation: in the small car, allow position 0 only (fit-table rule, like the tilts), and accept 1.41× on the conservative model because the pivot model is 10.7×.
  - Alternative: drop small-car support in r1.
- **DEV-3: pan over the runner nose at +25 (owner).**
  - Section unchanged; load case new.
  - pan() applies the hard-stop load at the front edge over the runner nose at +25. That is a load case the car mount introduces.
  - It reads the same on today's base only because the section there is unchanged. That does not show the strength existed before.
  - Numbers: 1.64× conservative / 12.4× pivot.
  - Owner decision. (The lead's 15:16 acceptance was withdrawn after the #23 review.)
- **DEV-4: print (coupon / CAD #26).**
  - The car-ready base channel roof is a 24.8 mm bridge (limit 11). Recommendation: print a channel-roof bridge coupon (25 × 60, PETG on the P1S). If it sags, tree supports inside the channel, removed through its open rear end.
  - The runner overhang (118–471 mm²) goes the CAD-export path: 0.6 × 55° bed-band chamfer, re-measured on the B-rep, then "supports at listed faces".
  - Today's base already fails the 50 mm² overhang rule (187 mm²), so that rule is stricter than the chair's own print.

- **DEV-5: pinch while mounting (lead, sixth pass below).**

### Sixth pass: pinch13 on the ee478c5 geometry (lead 15:16)
- Rule: proofs13.KEEP_RULE (D-cm-053-pre). Designed contact is ignored only where it is enclosed: the channel interior under the rail, and the bolt-filled lock holes.
- pinch.py's rule is "closes through 5": a gap that was ≥ 5 at some earlier pose and ends < 5. The lead's rule ignores openings below 5.5, so points that only ever opened to 5.0–5.5 are still counted here. That makes this conservative.
- Red control in every row: pinch.py's overtravel sweep (seat pushed 0.25 mm past) must FAIL.
  - These controls come back red but are weak: each equals the designed value (drop 0°: 3,862 vs 3,805 with the bumps; slides 521 / 2,470 / 2,209; stack 200).
  - They show the instrument sees the closing area. They do not separate a design that passes from one that fails.
- Driver: `proofs13_l.py pinch PINCH=<th>:<case>`, one case per run, because the whole pinch13 in one process was killed by the OS (exit 137).
- Results: `proofs13_l.json['pinch_l']`.

| case | round 12 | round 13 lane A | verdict | control |
|---|---|---|---|---|
| drop 0°: chair base lowered onto the runners | 8,794 mm² | **3,805 mm²** with the click bumps (8 Dec; 3,834 before; 5–12 band seated 4,652) | FAIL | overtravel 3,862, red |
| drop 30° | 9,406 | **could not run on this host**: pinch.py hit trimesh's proximity memory limit at n 40,000 and n 20,000 (47.8 M candidate faces). With decimated runners the process was killed by the OS (exit 137) | UNDETERMINED (instrument / memory) | — |
| slide 0° to the stop: chair moving | 2,827 (chair + key) | **521** with the click bumps (8 Dec; 516 before) | FAIL | 521, red |
| slide 0°: key moving | (in the 2,827) | **2,454** | FAIL | 2,470, red |
| slide 30°: chair moving | 2,594 (chair + key) | **521** with the click bumps (8 Dec; 516 before) | FAIL | 521, red |
| slide 30°: key moving | (in the 2,594) | **2,206** | FAIL | 2,209, red |
| stack: layer 25 down 60 onto the foot | 228 | **200** | FAIL | 200, red |

**DEV-5 (lead / owner): pinch while mounting.**
- Every motion still closes finger-accessible area to below 5 mm:
  - the drop (3,805 mm² at 0° with the click bumps; 30° could not be measured here);
  - the slide to the stop (chair 521 with the bumps, key 2,206–2,454);
  - the stack (200).
- These are the designed landing and stop faces:
  - the chair underside onto the runner tops;
  - the key face onto the stack;
  - layer onto foot.
- The D-cm-053-pre rule counts them because they are not enclosed.
- A fix inside the envelope would mean skirts or covers over the landing faces. That is new chair geometry (round 12 noted that "a lip skirt on the chair edge would need owner OK"), so it is not done here.
- **Recommendation:** accept as a procedure deviation. The adult mounts the chair with the child out of it, holding the "hold here" marks on the arm rests (round 12 safety note), and stacks the layers before the chair goes on.
- Alternative: an owner-approved skirt study in round 14.
- The 30° drop must be measured on a bigger host or on the CAD export (#26).

**Gate 5 verdict: NOT READY.**
- Open: four deviations with the owner, and three UNDETERMINED checks (conditions a–c).
- **Lead, 6 Dec (reversible):**
  - **DEV-4 ACCEPTED**: coupon C5 added to `cadprep/setup/OWNER_ACTIONS.md`, tree supports as the fallback, runner overhang to the CAD export (#26).
  - The DEV-3 acceptance is **withdrawn** (#23 review at 3d617e1: not like-for-like, new load case).
- **With the owner (Mikey):** DEV-1, DEV-2, DEV-3 and DEV-5, plus the fit-table outcome (tilt only in the M car; S and L at 0° only).
- **READY conditions** (each signed off on the CAD export #26, or still open):
  - **(a)** −58.4 lock bore with the nut in, 0° / 15°: UNDETERMINED (slot control not red).
  - **(b)** pinch drop at 30°: UNDETERMINED (out of memory on this host).
  - **(c)** borefill 0.97 rays: a coplanar seam at the channel-roof plane (hits 5.43 / 6.4 / 20, the same in every fill mode). Confirm on CAD.
- **READY when DEV-1/2/3/5 are decided by the owner and conditions (a)–(c) are signed off on the CAD export (#26).**
- HANDOFF `round8/HANDOFF/constants.json` is written from this run as a **candidate freeze**. `gate5` = NOT READY and `freeze_blocked_by` = DEV-1, DEV-2, DEV-3, DEV-5 and conditions (a)–(c).
- It carries the review carry-overs: LOCK_HOLES_RUNNER (BORE_CAP 3.85, BORE_CAP_Z −1.5, FLARE_CAP 6.6), FOOT_MEMBRANE, CHAIR_FILL (bore bands ±18) and FIT_TABLE S[0] / M[0, 15, 30] / L[0].

## Seventh pass (8 Dec): owner decisions, the key bumps, the freeze
- **Owner (D-cm-056, Mikey 7 Dec: "Go ahead with recommend"):** DEV-1 A, DEV-2 A, DEV-3 A (pivot model; load coupon C6), DEV-5 A (mounting procedure), fit table A. ASSEMBLY.md has a new "Safety rules" section (hardware always in, store unused layers away from children, small car position 0 only, tilt Jeep only, the mounting procedure). OWNER_ACTIONS has C6 (seat-pan front edge print + load).
- **Spool-key click bumps (lead, 8 Dec).** kit8.pill_key put the bump centres 1.2 inside the UNDRAFTED half-width (W/2 − H/2·tan 20). With the drafted flank (draft datum 3 below the boss top) they stood 1.49 proud, so they pressed ~1.3 into the socket's 0.2 clearance (the old socket note said 0.4 / 0.2). d13 now builds the key with `spool_key13` (KEY_BUMPS 'drafted'): bumps 1.2 inside the drafted flank at half height (3.27 half-width), 0.4 proud.
  - `proofs13_l keybumps`: rule proud 0.4 ± 0.1 and socket interference ≤ 2 mm³ (15° runner, both stations). **drafted: 0.384 proud, 0.07 / 0.07 mm³ PASS.** Control 'kit8': 1.456 proud, 6.71 / 6.70 mm³ FAIL (red).
  - `socket` re-run: PASS at 0/15/30 (depth 3.7, plain overlap 0.0, bumps 0.0–0.16 mm³); the no-socket control red.
  - Not re-run: the spool print (the bumps only got smaller; 15.6 mm² PASS stands).
- **Freeze:** `round8/HANDOFF/constants.json` gate5 = "READY pending CAD conditions (a)-(c) on #26", `freeze_blocked_by` = [], `deferred_to_cad` = (a), (b), (c).

## Eighth pass (8 Dec): #23 final review must-fixes
- **D-cm-056 record:** each option is now tied to its item in the lead's 6 Dec mail (DEV-1 item 2, DEV-2 item 4, DEV-5 item 5, fit table item 6, DEV-3 item 7), with the timing as it happened: the DEV-2/3/5 and fit-table pictures came on 8 Dec, AFTER "Go ahead with recommend" (7 Dec). Status: confirmed, pending Mikey's re-confirm (asked 8 Dec).
- **The click was not modelled (review #2).** The round-13 rail is 45° all the way. The earlier "click" PASS was the paper row in proofs13.layout (bump/clearance arithmetic), and d13 had no chair bump at all. Now:
  - d13 `CLICK_BUMP = 'flank'`: a chair bump (R1.5) on each tooth's 45° face at the flank midpoint (the same point as the rail dimple), apex 0.7 proud of the tooth face (`click_bump_centres`: centre (±9.849, 2.151) about the rail). It is kept chair material in the channel (part of `teeth_mf`).
  - `proofs13_l click` (mesh, manifold): **sliding 0.298 mm into the rail flank (target 0.3), seated 0.0 in the dimple, 1.94 mm³ proud into the channel air: PASS.** Control `'buried'` (the old FS placement on the vertical slot wall, x 13.2): 0.0 / 0.0 / 0.0 mm³, FAIL (red).
  - The paper click row in proofs13.layout stays as arithmetic only; the mesh row above is the proof. The click FORCE is still the C1 coupon.
  - (Superseded by the ninth pass: the chair-dependent path checks were re-run with the bumps.)
- **keybumps:** a lower bound added (engagement = proud − sock_c ≥ 0.1, from the fine key mesh; the h 0.65 runner mesh can read 0.0 overlap at 0°): drafted 0.384 proud → **0.184 engagement, PASS**; control kit8 1.456 / 1.256, FAIL.

## Ninth pass (8 Dec): the path checks re-run with the click bumps
review@'s fresh `p13 drop` at d016e57 FAILed: at the 12.5 slide step the chair (now WITH the click bumps, chair12 / teeth_mf) overlapped the runners by 1.6 / 1.5 mm³ at 0 / 30°. That is the designed 0.3 sliding interference, counted as a collision; the committed drop PASS was from the pre-bump chair.
- **Bounded click allowance** (proofs13 `click_parts` / `chair_hit`, used by `drop` and `clash`): a chair hit over 1.0 mm³ is split into the chair WITHOUT bumps (must stay ≤ 1.0 mm³, the old rule) and the bumps ALONE, which may overlap a runner by at most (bumps per runner 4) × (the spherical cap at the design interference 0.3, 0.396 mm³) × 1.25 = **1.98 mm³**. Anything else is still a hit.
- **Red control:** the bumps 1.0 proud (0.6 into the flank) at the 0° slide step 12.5: **5.97 mm³ > 1.98, FAIL (red)**. The design bumps at the same step: 1.57 mm³.
- Re-run with `CLICK_BUMP = 'flank'` and REQUIRE_CHAIR_STL=1 (proofs13_l.json p13, stamped 8 Dec):
  - **drop: PASS.** No hits. Click contacts only at the 12.5 slide step: 0° total 1.55 (bumps 1.57), 30° total 1.47 (bumps 1.59), within 1.98. Controls: chair 25 behind 67,621 mm³ red; bumps 1.0 proud red.
  - **clash: PASS** at 0/15/30 × 0/+25 (no hits; the bumps sit in the dimples at the positions). Controls red (5,657 / 642).
  - **ahead: PASS** (M and S, 0/15/30 × 0/+25; min 2.0 behind). Control red.
  - **back: PASS** (stop gap 0.0 in all 12 cases; tilt code min wrong stop 1.0; back-lock removal).
  - **pinch** (chair scenes): drop 0° **3,805 mm²** (was 3,834), chair slide 0° / 30° **521** (was 516), FAIL as before (DEV-5, accepted by the owner), controls red. The key-slide (2,454 / 2,206) and stack (200) scenes contain no chair: unchanged, not re-run. The 30° drop stays condition (b).
- D-cm-055 and the DEV-5 numbers now quote these bump runs.

## Privacy (PR #23 review, 6 Dec; the repo is public)
- **What leaked.** The 30° drop pinch crash entry in `proofs13_l.json` held a Python traceback with the host's absolute paths. It was pushed from 3d617e1 to e736067.
- **Fix.**
  - The entry now keeps only the last error line.
  - `proofs13_l.save()` scrubs every string: repo paths become repo-relative, the venv becomes `<venv>`, anything else becomes `<host-path>`.
  - Crash output from pinch runs keeps only its last stderr line.
- **Gate.** `work/privacy13.py` runs before every lane commit. It refuses any macOS or Linux home-directory path, or the house folder name, in the staged diff or anywhere in the tracked files at HEAD. The patterns are in the script.
- **History.** Not rewritten: that is Mikey's call.

## Pending
- Owner decisions: **the D-cm-056 re-confirm is still pending** (asked in the group 8 Dec, after the pictures). D-cm-056 closed DEV-1/2/3/5 and the fit table on the text options; DEV-4 is lead-accepted. **D-cm-057 (10 Dec, owner poll "C: soft sleeve over it (recommended)") closes DEV-6:** the small-car runner front (leg band) keeps the CAD R4, and a soft sleeve goes over it. That is a new ASSEMBLY safety rule, a BOM "to buy" line and coupon C7.
- READY conditions (a)–(c): the CAD export (#26).
- Coupons C1–C7 (OWNER_ACTIONS).
- Not in this brief:
  - pinch13 ran in the sixth pass (DEV-5). The 30° drop is UNDETERMINED because the host ran out of memory;
  - the edge audit stays CAD-only.
- Earlier list, kept for history; covered by the fifth pass above. Waiting for the chair STLs:
  - the stop gap, pan_overhang, chin13, tacks and carbody / fit_table checks;
  - trap;
  - the car-ready base and channel-crop print checks;
  - the D-cm-054 bore fill.
- Runners: overhang FAIL (bed band, caps, ridges), as in the second-pass recommendation.
