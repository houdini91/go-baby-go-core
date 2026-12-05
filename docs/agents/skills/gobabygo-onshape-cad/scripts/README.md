# scripts/: one maintained copy of each lane tool

**Sources.**
- `C` = `<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad`. Commits are on git branch `laterals-r5c-x` (`git log -1 -- <file>`).
- `SP` = the 24–26 Nov session scratchpad `<scratchpad>`. It is untracked and can be wiped, so the skill copy is now the only durable one.

**What changed in each copy.** Only these generalisations, with no logic changes:
- hardcoded lane paths became arguments or env vars;
- `sys.path` points at the script's own folder, not `lNN/`;
- outputs go to `OUT` or the cwd, not into the repo.

The lane comment headers are kept, so the history stays readable.

**Smoke tests (2026-11-26).**
- Inputs: lane 30's ps1d export (`SP/l30/stl_ps1d`, which has logged results) and `C/stl` (ASCII, metres).
- Python: `SP/l10venv` (trimesh, manifold3d, scipy, matplotlib). The strength chain used the core viewer venv `models/seating/laterals/viewer/.venv`.
- Logs: `SP/skill_smoke/`.
- "= lane 30" means the output is byte-identical to lane 30's log on the same export.

## osh/: Onshape push, wait and export (browser side + loopback)
| File | Source | Usage | Smoke test |
|---|---|---|---|
| `governor.py` | new 2026-11-29 (after the account-wide 429 of 28–29 Nov) | the shared REST governor: token windows 6/min + 60/h (+ per-class caps), per-lane budget, `calls.jsonl` log, global STOP (429: Retry-After + 15 min; 5xx: 30 min), regen mutex, push gate (sha256 manifest). State in `<cache>/gbg-onshape` (`GBG_GOV_DIR`) under an flock. Served by `loopback.py` at `POST /gov/<op>`. CLI: `status [--lane L]`, `clear --as owner\|lead --reason R`, `budget`, `record mcp\|scratch`, `gate`, `lock`/`unlock`, `log`, `config` | PASS: `selftest_governor.js` + CLI smoke (status / clear refused without --as / gate / lock contention) |
| `selftest_governor.js` | new 2026-11-29 | `node selftest_governor.js [--helpers H --loopback L]`: a real loopback.py per case (temp state, `GBG_GOV_TEST_CLOCK=1`), the real helpers.js in node vm pages with a fake Onshape fetch + fake clock. 9 controls: burst of 20 throttled, 429 global STOP, 503 30-min STOP, second regen lock refused, push gate (untested hash / FS1 before scratch / edited bytes), governor unreachable, settle ≤ 5 checks at x2 gaps, lane budget, no LANE | PASS: 9/9 RED. Revert proof: against the pre-governor helpers.js + loopback.py all 9 UNEXPECTED (exit 1) |
| `loopback.py` | `SP/l32/srv32.py` (it merged `SP/fsserve/serve.py` + `SP/fsserve/stlsink.py`; 12 lanes had their own `serve/` + `srvNN.py`) | `python3 loopback.py <dir> [port]`: GET `/f/<name>`, POST `/put/<name>` (atomic write, sanitised basename), POST `/gov/<op>` (the governor), CORS for cad.onshape.com, 127.0.0.1 only | PASS: OPTIONS 204 + PNA header, GET, POST, path traversal refused |
| `loopback.sh` | new wrapper (lanes kept `srvNN.pid` by hand) | `loopback.sh start <dir> [port]` / `stop <dir>` / `status <dir>`: PID file in the dir, refuses a port another server holds | PASS: start, double start, busy port (both a loopback and a foreign server), stop, status |
| `helpers.js` | `SP/l32/serve/helpers.js` + `SP/l33/serve/l33.js` (newest of 12 copies, l14–l33) | eval in the Onshape tab (set `window.LANE` first). **Every Onshape call goes through `gfetch` (the governor)**; `pushFS` = gate + regen lock; `settle` = one wait + ≤ 5 checks; **`postPush(ps, fs, want)`** (specs + part count + feature states, ERROR fails, WARNING listed + gbgKitErr via one fsVar; the mandatory post-push check; `verdict` line), `fsStates`/`classifyStates`/`fsVarMap` (pure parsers, node self-tested), `pushFS`, `parts`, `elMv`, `trStart`/`trGet`, `exportStl`, `copyEl`, `addFeat`/`updFeat`/`repoint`/`repointAll`, `featList`, `psStatus` (was `status`, which clashes with the DOM's `window.status`), `fsVar`, `rpt`, `bg`, the 429 STOP. **New, untested:** `settle`, `specs`, `signedIn`, `postPush` | syntax only (node). UNTESTED in the browser: needs a signed-in Onshape tab |
| `selftest_featurestates.js` | new 2026-11-28 (lane 47 bug: featureStates is an array, read as a map; plus the blind gbgKitErr regex) | `node selftest_featurestates.js`: loads the real helpers.js in a node vm with a stubbed fetch (no Onshape calls), runs `fsStates`/`psStatus`/`postPush` on canned `/features` JSON (array, array with `value.message`, map) and the real BTFSValueMap fsVar shape. Exit 0 = all as expected, 1 = blind | PASS: 9 cases, 6 negative controls RED (wing ERROR in 3 shapes, gbgKitErr set, a missing state, no featureStates). Revert proof: against the pre-fix helpers.js 7 cases come out wrong, every control GREEN |
| `wait_result.sh` | generalises lane 29's `until [ -s …zip ]` loops + lane 32's `bg()` → sink | `wait_result.sh <dir> <name\|file.zip> [timeout]`, run_in_background. Exit 0 done / 1 page error (prints STOP on a 429) / 124 timeout | PASS: done, error + 429, timeout |
| `export_cache.py` | new (lanes kept `mv_l28b.txt`, `mv_l29.txt` by hand) | `need <cache> eid=mv…` (exit 3 = all cached, skip) / `done <cache> eid=mv <zip> <out>` / `show` | PASS on `SP/l30/serve/ps1d.zip`: need → unpack 45 files → cached → changed mv re-requested |
| `unpack.py` | `C/l13/unpack.py` 20fe5c8 (2 copies, l12/l13) | `unpack.py <zip> <out>`: strips `<element> - `, restores `Ø` from cp437 | PASS (45 files; names fixed: lane 30's dir still has the cp437 `├Ш` names) |

## fs_modules.py: split / join / compose the FeatureScript (new, 2026-11-26)
| File | Usage | Test (2026-11-26, `SP/fsmod/`) |
|---|---|---|
| `fs_modules.py` | `split <fs> <dir>` (21 section files: column-0 `// ===== TITLE =====` banners + the prelude's `// ---- name ----` sub-banners, all at depth 0) · `split <fs> <dir> --group fs_modules_gbg.json` (6 modules: constants / geom / wing / kit / latch / checks, `//@fsmod NNNN` piece markers, module dependency graph + CYCLES) · `join <dir> <out>` · `verify <fs> [dir] [--group map]` · `list` · `deps <fs> <sym>…` · `compose <fs> <out> <sym>… [--stub f]` (a minimal MCP test bundle: version + std import + the transitive top-level items, every def exported so the compile is notice-free) | **Round trip BYTE-IDENTICAL** (sha256 and `cmp`): the live r5c-x FS (282,084 B at 11:5x, then 282,359 B after the live lane's edit) in both modes, and 8 git revisions c5a33a9..76b58bf (265–282 KB). Negative controls: 1 byte added to a module → join differs; a marker removed → exit 2; a truncated file → "depth 1 at end", exit 2; an unknown symbol → exit 2. **compose + MCP:** the `buildPadShell` bundle (16.8 KB) built in `test_feature`: 1 body, bbox y −27..55 / z 190..270, 24,683 mm³ |
| `fs_modules_gbg.json` | the r5c module map (section regex → module, symbol overrides such as `latchX` → latch) | gives 5 cycles today (see `references/fast-architecture.md`) |

The parser is line-based: it tracks the `(){}[]` depth, skips `//` comments and `"strings"`, and refuses block comments and unbalanced files instead of guessing. Cross-module "uses" over-count (a local variable named like a top-level symbol counts), so confirm with grep before moving code.

## checks/: mesh checks (S frame, r5c part names)
| File | Source | Usage | Smoke test |
|---|---|---|---|
| `sframe.py` | `C/l9/sframe.py` a1253fe + new loader | the S frame (`toS`, `QS`), `load`/`loadS` (old API), **new** `mm()` (metres → mm), `load_dir`, `side`, `stem_of`, `left`/`right(d, stem)` (side by bbox x), CLI `python sframe.py <dir>` | PASS on `C/stl`: 21 L / 21 R / 3 C, `(1)` copies resolved, missing part → SystemExit |
| `latch_checks.py` | `C/l29/latch_checks.py` 91e9f78 (3 copies: l27, l28, l29) | `latch_checks.py <dir> [old dir]`. Env `CTL`/`CTL5`/`CTL8`/`CTLT` = controls, `BTN_ZUP`, `ONLY8`. Covers \|x\|, interference, press, capture/tell, assembly, openings, skin + **D3b**, kit-off, print | see the results table |
| `print_audit_latch.py` | `C/l29/print_audit.py` 91e9f78 (sections 8 of latch_checks) | `print_audit_latch.py <dir>` [`BTN_ZUP=1`] | ps1d = lane 30 (both orientations); C/stl: see the results table |
| `print_audit.py` | `C/l14/print_audit.py` 94e3d9c (the general one; l28/l29 copies are the wrapper above) | `print_audit.py <stl> <up x,y,z \| auto> [--mirror] [--json]` | PASS: tell strip all-clean, button shows support on the wrong faces (discriminates) |
| `latch_reach.py` | `C/l29/latch_reach.py` 91e9f78 | `latch_reach.py <dir> [break deg]`, `CTL=1` | ps1d: CTL = lane 30 |
| `edge_probe.py` | `C/l30/edge_probe.py` 8b2d182 | `edge_probe.py <dir>`, `CTL=1`. Targets `T` are r5c ps1d edges: update them per round | ps1d: both = lane 30 |
| `kit_sharp.py` | `C/l17/kit_sharp.py` f6d9ffc | `kit_sharp.py <dir> --scene [--rmin R] [--probe D] [--only stem] [--detail]`. Control: `--rmin 3` | ps1d: the first 148 lines = lane 30; it also audits `carriers/` (globs recursively; lane 30 ran before that folder existed). **l63 fix:** a `carriers/` S-LO/S-HI/L-HI file is probed against its own scene (L-LO carriers out, pad group up by the arm-end dz 22.0/65.98/87.97); before, the pad group stayed at L-LO height and the tenon edges it covers read reachable. Control `--legacy-scene` (stl_l62: S-LO 508 vs 283, HI 578-624 vs 255-374 mm in >=60-deg features) |
| `pinch_push.py` | `C/l20/pinch_push.py` 5458378 | `pinch_push.py <dir> [carrier stl] [neck G]` | PASS |
| `pinch_probe.py` | `C/l33/pinch_probe.py` (UNTRACKED, lane 33 live) | `pinch_probe.py <press u> <dir>` | see the results table |
| `carwing_depth.py` | `C/l12/carwing_depth.py` 3ea8876 | `carwing_depth.py <dir>` | ps1d: = lane 30 within ±0.001 mm (random surface sampling) |
| `channel_skin.py` | `C/l28/channel_skin.py` 13914c4 | `channel_skin.py <dir>` | ps1d = lane 30 |
| `lipgap3.py` | `C/l13/lipgap3.py` accea28 (after l10/lipgap, l12/lipgap2) | `lipgap3.py <dir>` | runs (EXIT 0) |
| `carbon_skin.py` | `C/l13/carbon_skin.py` 5e6a312 | `carbon_skin.py <dir>`, control `SKIN=3` | see the results table |
| `armrest_sweep.py` | `C/l27/armrest_sweep.py` ddfaed5 (2 copies, l17 turn-in / l27 straight push) | `armrest_sweep.py <dir> [carriers subdir]` | see the results table |
| `interfere.py` + `common.py` | `review_r5c/options/interfere.py`, `common.py` 6bd769f | `[OUT=dir] interfere.py LABEL <dir>` → `interfere_LABEL.json` | see the results table |

## strength/: force model and strength (latest versions)
| File | Source | Usage | Smoke test |
|---|---|---|---|
| `strength_d.py` | `C/l28/strength_d.py` 214a9a8 (lane 32 fixed it in place; 4 copies: l21, l22, l25, l28 — plus `strength_a.py` in l20) | `[A_VARIANT=D1T] [E=8] [ZB=z0,z1] [CUT_T=t] [OUT=dir] <py> strength_d.py [mu]`. Needs `GBG_EXHAUST` (default `<worktree:r5c-x>/models/seating/laterals/viewer/exhaust`); that chain `chdir`s into `review_r5/cad/strength_r5b` | PASS (EXIT 0, 33 s). **Fixed a repo-write:** a relative `OUT` used to land in the repo after the chdir; now `abspath` |
| `plug_strength.py` | `C/l31/plug_strength.py` 88fa8ff (3 copies: l28, l29, l31) | `CASE=ribs\|full\|tip\|lowrib\|lowrib31\|ribs31 [RIBTOP] [WEBFLOOR] [CUT] <py> plug_strength.py` | PASS: `CASE=lowrib31 WEBFLOOR=5.3 CUT=-11.8` json **identical** to lane 31's |
| `plug_sweep.py` | `C/l32/plug_sweep.py` 214a9a8 | `[GATE=REV\|LIN] [MIN] [TAGS] [PINMOVE=old,new] [OUT] <py> plug_sweep.py <dir> <carrier stem> [t0 t1 dt]`; exit 1 = gate failed | see the results table |
| `spec_a.py`, `armfwd.json` | `C/l20/spec_a.py` 5458378, `C/l21/armfwd.json` 4f58419 | the Concept A design numbers and the arm/fuse per direction, read by strength_d | used by the runs above |

## Plug-sweep negative control: the crash bug (lead, 2026-11-26)
The hygiene lane found that `C/l15/checks.sh` ran the sweep with a relative `OUT=l15`. `plug_sweep.py` → `strength_d.py` → `h2h_strength.py` `chdir()`s into `review_r5/cad/strength_r5b`, so every sweep crashed while writing its JSON, AFTER the gate. Its negative control read RED because of the crash, not the gate. The repo fix is `<worktree:r5c-mergeprep>` 83749d8 (absolute OUT).

The skill copy can't hit this:
- `plug_sweep.py` resolves `OUT` to an absolute path (`OUT0`) BEFORE importing strength_d;
- `strength_d.py` does the same (`OUTD`);
- `run_checks.sh` passes an absolute `OUT`.

`run_checks.sh` now calls the control RED only when the log has EXIT=1, no Traceback, AND `plug_sweep_<tag>_NC.json` was written. It flags any sweep Traceback as a CRASH. Verified:
- ps1d (pins t' −3.2): REV 1.71 → EXIT 1, JSON written, no Traceback. The summary says "RED by the gate (json written, no crash)" (`SP/skill_smoke/nc2`).
- Positive control, same mesh with `PINMOVE=-3.2,5 HEXFLAT=1`: REV 2.06, 0 of 93 sections below 2.0 → EXIT 0 (`SP/skill_smoke/pm/pm5.log`). So the gate both passes and fails on real numbers.

Env names follow the repo batteries after fa56525: `GBG_VENV`, `GBG_CORE_VENV`, `GBG_STL_DIR` (sframe default dir and run_checks default arg), `GBG_NC_STL`. `GBG_CHAIR_MESH` is not used by any skill script.

## run_checks.sh
It merges `C/l30/run_all.sh` be1c4a7 and `C/l15/checks.sh` 214a9a8. There were 8 battery copies before: `checks.sh` in l12–l17 and `run_all.sh` in l29–l30. Usage is in the file header and in SKILL.md §7.

## Results table (filled from SP/skill_smoke)
Inputs:
- **ps1d** = `SP/l30/stl_ps1d`, lane 30's export, which has logged results. `C/stl` holds the same export (the carriers are byte-identical), so the C/stl run gave the same numbers, up to random surface sampling.
- Run: `OLD=SP/stl_8cb5 GBG_NC_STL=SP/l30/stl_ps1d run_checks.sh <dir> <tag> SP/skill_smoke/<tag>`. Wall time about 25 min per export (memory-bound; another agent was running).

| Check | Status | Evidence |
|---|---|---|
| latch_checks + CTL / CTL5 / CTL8 / CTLT | **PASS (reproduces)** | all 5 logs byte-identical to lane 30. Controls red: CTL tell 3 rays + overlap 45.9 mm³; CTLT no follow; CTL5 slot 10.40; CTL8 2 unsupported. The design FAIL (pressed slot 5.24 > 5) is the known lane 30 item |
| print_audit_latch (both orientations) | **PASS (reproduces)** | = lane 30 |
| print_audit.py (general) | **PASS** | tell strip clean in all 6 orientations; button shows support (discriminates) |
| latch_reach + CTL | **PASS (reproduces)** | = lane 30; CTL reaches more (93 vs 76 edges pressed) |
| edge_probe + CTL | **PASS (reproduces)** | = lane 30 |
| kitsharp + `--rmin 3` | **PASS** | the first 148 lines = lane 30 (the rest is the later `carriers/` folder); control flags 97.6 m vs 69.0 m of edge |
| channel_skin | **PASS (reproduces)** | = lane 30 |
| carwing | **PASS** | = lane 30 within ±0.001 mm (sampling) |
| pinch_push | **PASS** | = lane 30 within sampling (8271 vs 8256 points; closing through 5 = 0 in both) |
| armrest | **PASS** | = lane 30 within ±0.2 mm, same verdicts (L-LO 9.1 YES = the accepted deviation) |
| pinch_probe (u 8.9) | **PASS (reproduces)** | = lane 33's negative-control log on ps1d (13 centres, clearance 3.53) |
| plug_sweep REV / LIN / HI / NC | **PASS (reproduces; control red by the gate, not a crash; positive control EXIT 0)** | ps1d REV 1.71, LIN 1.47, FIB 1.45 = STATE.md / lane 32 (EXIT 1 = gate fails, as required for this pre-fix export). Per-section values differ by ≤ 0.015 from the 10:05 lane 32 log: strength_d was edited in place at 10:19 (214a9a8) |
| strength_d / plug_strength | **PASS** | plug_strength lowrib31 json identical to lane 31 |
| lipgap3 | runs | EXIT 0; there is no recent lane log to compare with (last run lane 13–16) |
| carbon_skin + `SKIN=3` | **runs; FINDING** | the control is red. The base run also FAILS on ps1d: 4 pins at y 44.8 sit 14–23 % outside their carrier (skin −3.57). Last pass was lane 17 (8cb5). Probably the pins now cross into the depth piece (the check only looks inside the carrier), but it could be real: UNDETERMINED, the lead should look. Note: it exits 0 on FAIL |
| interfere.py | **runs** (EXIT 0, 530 s, C/stl) | 24 pairs. Not marked deliberate: depth piece × pad shell 5.6 mm³ per side, depth piece × clip ring 0.6, carrier × wing 1.1 / 0.7 (= the carwing slivers, depth ≤ 0.19). There is no recent lane run to compare with (last `options/interfere_l17_8cb5.json`), so the lead should judge the depth-piece overlap |
| osh/* | see the osh table | helpers.js: browser needed, NOT TESTED |

## Not carried over (superseded designs; still in `C/`, git history keeps them)
- l10/l11 captive-button / insert / wall-skin and the ret_wobble checks: the lane 11 button and arm design.
- l16–l26 turn-in / rocker / link / bar latch studies.
- `render*.py`, `edit_fs*.py`, `patch_*.py`: one-off FS patchers and renders.

## TODO (missing tooling; not invented here)
- **Module studios:** the `fs_modules.py studio` command (wrap each module with the header + `export import(path, version)` lines, push in DAG order). It needs the answers from migration step 1 first (`references/fast-architecture.md`).
- **An assembly check helper** (instances fixed / suppressed / missing partIds for the review and kit-off assemblies). Lanes did it inline, and no saved code exists. Write it once and test it on a signed-in tab.
- Browser-test `settle`, `specs`, `signedIn` and `postPush` in helpers.js, then remove their UNTESTED note.
- **Parametrise the part stems and S-frame constants** (one `design.json`) for the next design round. Today they are r5c literals in each check.
- A `./q` source index over the FS file and these scripts.
- Fold `pinch_probe.py` into git once lane 33 commits it.
- Done: the "local osh REST client" TODO is replaced by the approved Onshape MCP (`references/mcp.md`).
