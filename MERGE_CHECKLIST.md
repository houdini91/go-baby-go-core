# r5c merge checklist (re-prepared 2026-11-30, pass 3 after lane 53; nothing pushed, no PR opened, Onshape untouched)

Snapshot: laterals-r5c-x @ 1d29150 (lane 53; **lane 54 is committing**), laterals-r5c-docs @ 9fd422a (already in), laterals-v1 @ 7508b13
(= origin), main @ 48ff73e (= origin). Pass 2 was at x @ f3588b6. Pass 1 (2026-11-26) at x @ 1af7932 / docs @ 5a06f27.

## Current design (what the PR ships)
- FeatureScript in git: `featurescript/gbg_sidepad_r5c.fs` = fs52d_merged + E + the lane 53 drop-in fix (sha256 f7acf852...).
  The Onshape FS-kit text is generated from it: `featurescript/mk_kitps.sh <out> [SPS eid] [SPS mv]` = the FS + a `ChairPS::import`
  line + `gbg_sidepad_r5c_kitps.fs.tail` (the `gbgChairImport` feature). Pushed as fs53k4 (sha c6d73b8a).
- Concept A: straight push, 8 x 27 bolt into the parent-side bulge, two-part button + bolt, one ~15 x 32 flush oval button,
  3 Lee CI 012EG 13 M springs per carrier (1 bolt + 2 button), the collar one loft to the wing outline with a soft-V seam,
  M3 x 20 DIN 7991 static pins. Tell = the orange strip in the button well only (flag dropped, D-sp-022).
- **Lane 53 fixes (all built, ACCEPTANCE "Lane 53 status"):** button springs + lugs 4 mm rearward (t' -24.3): the button drops in
  (0.000 mm3 rigid); the tell is hidden when latched (0 rays); carbon-pin skin 1.50 / channel skin 1.25 (no THROUGH); the collar
  child-side fold (E) mostly fixed (one reachable 1.4 mm fin left at t' -37.0 z 284); print audit button 0 unsupported.

## Onshape architecture (new in lane 53)
- **"Side pads – FS kit r5c"** (Feature Studio, e 1805b88d): the FS-kit text (fs53k4).
- **"Side pads – Kit r5c"** (kit-only Part Studio, e 0ecd7053, mv 87b63560, 47 parts): `gbgChairImport` instantiates the build of
  **SCRATCH lane39 PS** (e ea4d3727, mv 435cac48, fs47i wing) and keeps its 7 chair parts (picked by creating feature, because
  getProperty is refused inside a regen), then `gbgSidePadX` builds the kit. Regen after an FS-kit push: about 180 s.
  **The SCRATCH lane39 PS / FS must stay** while the kit PS imports from it (pinned to mv 435cac48).
- **"Side pads – Review r5c (kit PS)"** (assembly, e cd952528): 47 instances, 47 fixed, 0 missing.
- **FS1 ("Side pads – Feature Studio r5c") stays at fs47h for now**: PS1 (Chair – Part Studio) never loaded on fs47i (lanes 49, 52 /
  52b: > 45 min), so lane 52 reverted FS1 to fs47h. PS1 / FS1 were not touched in lane 53. Chair – Assembly and the kit-off assembly
  still read PS1 (fs47h kit).
- std Derived could not be used (REST importDerived 400, UI picker hangs); `gbgChairImport` replaces it with the same effect.
- **Merge note: Main's chair Part Studio is no longer affected by the kit.** Once the tab clean-up lane removes or suppresses the kit
  feature in PS1 and re-points the assemblies to the Kit PS, merging `sidepads-r5c-x` into Main no longer changes Main's chair
  Part Studio feature list for the side pads (the wing is still built in the SCRATCH PS that the kit imports; how the reprinted wing
  reaches Main is part of the tab clean-up decision).

## Topology
- `main` 48ff73e is an ancestor of laterals-v1 (never PR'd). laterals-v1 @ 7508b13 and laterals-r5c-docs @ 9fd422a are both already
  contained in r5c-mergeprep, so only r5c-x moves.
- Neither r5c branch is on origin. Every main PR so far (#1-#18) has been small and merged with a merge commit.
- Onshape mirrors this: `sidepads-r5c-x` was branched from 'sidepads-v1 head', and `sidepads-v1` is not in Main either.

## Trial merges (branch r5c-mergeprep, local only)
| merge | result | conflict and resolution |
|---|---|---|
| laterals-r5c-x @ f3588b6 (e217391) | 1 conflict | `cad/l15/checks.sh`: kept the hygiene side (GBG_CORE_VENV / GBG_NC_STL). Same behaviour. |
| laterals-r5c-docs @ 9fd422a (9b623fb) | 1 conflict | `laterals/README.md`: kept the Concept A rewrite and carried the docs facts over (M3 pins, 3 springs). |
| **laterals-r5c-x @ 1d29150 (772ecdf, lanes 52-53)** | **clean, 0 conflicts** | Hygiene on the merged tree: untracked `l53/stub_col.fs`, `l53/t_col.fs` (MCP stubs) and `cad/stl_cache.json` (machine-local export cache with worktree / scratchpad paths; now in `review_r5c/.gitignore`). LANES.md rows l52 / l53. New scripts `mk_kitps.sh`, `l53/dropin/*.py` take paths from arguments / the script dir. |
| laterals-v1 @ 7508b13, main @ 48ff73e | already up to date | - |
Rule for later trial merges: design and CAD files (FS, ACCEPTANCE, STATE, BOM, PRINT_GUIDE, lane folders) from r5c-x; hygiene kept.
**Watch:** de69643 edits 3 design files that x owns (PRINT_GUIDE "Dry PTFE" + BT row, BOM forces note) for the lane 53 press. If
lane 54 rewrites them, take x's text and re-check that it carries the lane 53 press (13.2 N) before rebuilding the PDFs.

## Path: PR A (squash) r5c-x -> laterals-v1, then PR B laterals-v1 -> main
Why squash PR A: 350+ lane commits carry no review value. Keep the history on a tag.

### 0. Still to do after lane 54 (BLOCKING)
- [ ] Lane 54 finishes and commits (`git -C ~/gbg-wt/r5c-x status` clean; it still shows untracked l40 / l46 / l47 stubs, l47/checks,
      shots, s4hi from earlier lanes). Trial-merge it here again (same rule) and re-scan its lane folder (.fs stubs, paths, caches).
- [ ] The lane 54 / design items from STATE "Next": the E residual fin (t' -37.0 z 284, 1.4 mm reachable); latch §5 slot zone 5.59
      (< 5); kit_sharp 61 features / 3141 mm and latch_reach 56 edges / 145 mm (improved, still FAIL); the web-slot notches.
- [x] Arm rest L-LO 7.45: accepted deviation (lead decision).
- [ ] Rulings still open: the two 4.9 x 1 mm web-slot notches at the oval rear rim (shot
      `cad/l53/shots/03`); latch §4 pair drop-in 0.051 mm3 (strict < 0.01, mesh level); the collar-top flag dropped (D-sp-022 vs
      D-sp-003); plug sweep HI UNDETERMINED (no HI carrier in the kit PS).
- [ ] Tab clean-up lane (STATE "Next" 4): PS1's fate (suppress the kit feature, not delete), re-point Chair – Assembly (88a86efd,
      56) and the kit-off assembly (b6514e54, 16) to the Kit PS, keep the SCRATCH lane39 PS as the wing source.
- [ ] A full export from the final Kit PS including the HI carriers and the coupon, the battery re-run (`l30/run_all.sh`,
      `l15/checks.sh`), logs committed.
- [ ] Save Onshape version **"r5c X"** on `sidepads-r5c-x` (ACCEPTANCE F10) and put its id + the Kit PS mv into buildpack.toml,
      PR_DRAFT and the README.
- [ ] Final pictures from the last lane's shots -> `release/review/*.png` (the 4 lane 53 crops are drafts), then rebuild the PDFs.

### 1. Hygiene
Done on r5c-mergeprep (passes 1-3). Still open for the owner:
- [ ] Logs: about 530 `.log` on the branch. Proposal: keep the cited files, `l28`-`l33` and `l47`-`l53` whole, archive the rest.
      Lane 53 logs / json record absolute worktree and scratchpad paths of the meshes they read: kept as records (as before).
- [ ] Scripts: lane copies (strength_d.py x4, ...). Move the standing battery into `cad/tools/`, drop the obsolete l15 turn checks.
- [ ] PNG / JPG: lane shots tracked where cited (l53/shots 4 files, 0.46 MB). Still tracked from before: `l19/pinview_before.png`
      (1.4 MB) and `l12/lipring_local.stl`.
- [ ] `l19/fs_l19_pinholes.patch` and `l47/*_attempt*.patch`: drop them or keep them as records.
- [ ] Repo weight (`cad/l51/REPO_WEIGHT.md`): pickles 2 x 15.9 MB, geodata.json x 3, mock5b / r5mesh STLs. Before PR B:
      `git rm --cached` + .gitignore, and **squash PR B** (owner's call).
- [ ] `release/*.pdf` (about 1.3 MB) and `review/*.png` (0.9 MB): ship them in git, or only as release assets (owner).
- [ ] Headrest gauge a6bec8e (SP-2 29 -> 22): keep it in PR A and call it out.

### 2. Git (the owner runs these, or OKs them)
- [ ] Tag the full lane history: `git tag r5c-x-lanes laterals-r5c-x && git push origin r5c-x-lanes`.
- [ ] Bring r5c-mergeprep's own commits into r5c-x: 653229e fa56525 fffcded 83749d8 ab89513 (hygiene), 772ecdf's hygiene part
      (or merge the branch), de69643 (release sources), 23a5796 (PDFs; rebuild after the final shots anyway). Skip the `TRIAL:`
      merge commits and the root `MERGE_CHECKLIST.md` / `PR_DRAFT.md` commit (prep notes, not for the repo).
- [ ] Push `laterals-r5c-x` and open PR A: base `laterals-v1`, body = PR_DRAFT.md with the TBDs filled. Squash-merge after review.
- [ ] PR B: `laterals-v1` -> `main`, with the pickle / geodata decision made first. Only with the owner's OK (ROUND5_PLAN 6.16).
- [ ] Clean up: `git worktree remove ~/gbg-wt/r5c-mergeprep && git branch -D r5c-mergeprep`.

## Release PDFs (run on the merged tree, 23a5796)
`python3 models/seating/laterals/release/build.py` wrote the BuildPack (21 pages) and the Checklist (1 page); `--selftest` PASSED.
`--check` gives **EXIT 1: 27 problems** (20 TO FILL + 7 missing images; was 35 before the lead's rulings) and 1 warning (36 STLs not in `stl/`; they come from the final
export). Pass 2 had 43.
- Done this pass: sources for the lane 53 design (deviations 1, 5, 7-11; press 13.2 N in tests / PRINT_GUIDE / BOM; spring position;
  the three Onshape tabs on the cover and in "What it is"), the stale "lane 33 stowage pockets not built" CHECKs removed, and 4 images
  cropped from `cad/l53/shots`: cover, fitted_on_chair, collar_seam, latched_check (drafts: replace with the final shots).
- Images still missing (7): assembly_parts, assembly_carrier, assembly_pad, heights, connect, release (need posed / exploded views
  or renders), spring_weigh (a photo).
- Meta: release date (cover + CHANGELOG); the "r5c X" version id + Kit PS mv (cover, CHANGELOG).
- CAD checks: R1.5 on reachable edges (kit_sharp 61), H1-H6 heights (last on lane 15 carriers), slice times / grams, the spring force
  at 14.3 mm and its pass band in ACCEPTANCE, deviation 4 (lane 32 strength estimate), deviation 5 notches and 11 slot zone after
  lane 54.
- Lead decided (2026-11-30, owner's "decide like an expert" rule) and filled in: arm rest 7.45 accepted, tug test, hot-chair rule, depth
  rule, foam / cover BOUGHT (owner substitutes from stock). Still open: the web-slot notches (lane 54 is fixing them).
- Assembly section `confirmed = false`: check it against the final PRINT_GUIDE, then set it in buildpack.toml.

## Onshape (doc 3dffc9f60676d33d64824a88; browser only, stop on any 429 / 504; the owner's OK before anything touches Main)
- [ ] Tab clean-up lane (above): PS1 kit feature suppressed, assemblies re-pointed to the Kit PS, counts checked on a fresh UI load.
      Decide whether FS1 / PS1 keep fs47h or the wing moves to its own source; until then **FS1 stays at fs47h**.
- [ ] **Main's 6 pre-existing errors** (lane 48): Sweep 3, Sketch 33, Fillet 13 / 14 / 15 / 18 (chair features, not side pads). Record
      them as the baseline on a fresh browser load of Main (last known V16 2dca4850...). Fixing them is the owner's call.
- [ ] The Finish report's named low-radius fallbacks (rim pass 2 R0.5, collar round 3 R1, collar R2.5 fallback) are the accepted
      R0.5-1 deviation, not errors.
- [ ] Remaining scratch tabs: SCRATCH lane37 oval PS / FS, SCRATCH lane32 FS, lane 40-47 scratch tabs, `sidepads-v1` "SP review
      (scratch)" / "review (temp)". **Keep SCRATCH lane39 PS / FS** (the kit's wing source).
- [ ] Save version "r5c X" after the final checks.
- [ ] **Merge preview** of `sidepads-r5c-x` into Main (read-only): tabs added (FS kit, Kit PS, Review asm, the SCRATCH lane39 source),
      renamed Main-origin tabs (Part Studio 1 -> Chair – Part Studio, Assembly 1 -> Chair – Assembly, headrest / pommel studios),
      the Chair – Assembly instances. After the clean-up, Main's chair Part Studio should show no side-pad kit feature change.
- [ ] Merge only with the owner's quoted OK. Afterwards, on a fresh UI load: no red features beyond the 6-feature baseline,
      headrest pod and pommel mount present, assemblies without broken instances. Save the Main version with a name.
- [ ] Update the README "Onshape views" section and the memory note (Main version id).

## Hygiene lane, pass 3 (2026-11-30, commits 772ecdf, de69643, 23a5796; nothing pushed)
- **Merge** of x @ 1d29150 (lanes 52-53): clean. New lane folders l52 (BRIEF, progress) and l53 (BRIEF, progress, checks, dropin,
  e_box.log, shots).
- **.fs stubs**: `l53/stub_col.fs`, `l53/t_col.fs` untracked (x committed them; `cad/l*/*.fs` already ignores new ones here).
  The new `featurescript/gbg_sidepad_r5c_kitps.fs.tail` + `mk_kitps.sh` ship (they make the FS-kit text).
- **Paths**: `cad/stl_cache.json` (absolute r5c-x and scratchpad paths, written by the export tooling) untracked + ignored. New
  scripts have no hardcoded paths. `l53/BRIEF.md` cites a scratchpad folder for the independent drop-in verification: text only.
- **Secrets**: none found.

## Hygiene lane, pass 2 (2026-11-30, commits ab89513 + c7c85d7 (PDFs); nothing pushed)
- **Paths**: 15 scripts that are new since pass 1 (l33 pinch_probe / render_stand, l38 x6, l39 cap_skin, l43 render_l43, l47 fitS2 + render/{load,scene,views,views47}) hardcoded `/home/mikey/.claude/skills/...` (the skill moves), the r5c-x worktree, the scratchpad or `~/Pictures/Screenshots`. They now use `GBG_SKILLS` (default `~/.claude/skills`), `GBG_RESEARCH` (default `~/research/onshape/gobabygo`), `GBG_SHOTS_DIR`, `GBG_STL_DIR`, and script-relative `../l9`. All compile. They are documented in cad/LANES.md.
- **.fs stubs**: 36 lane `.fs` (MCP test stubs l39-l47, t47*/_min, the FS1 snapshot `l37/fs1_before_l37.fs` 287 KB, `l14/sp_review_test_scratch_contents.fs`) were removed with git rm --cached. None is cited outside its own lane progress file. `review_r5c/.gitignore` now ignores `cad/l*/*.fs`.
- **Session tooling**: `l47/signin_wait.sh` (polls copies of Chrome's cookie DBs for a new onshape session cookie timestamp; no values) was untracked and ignored. It does not belong in the design repo. Secrets: none found.
- **Meshes / exports**: no STL / 3MF / pickle was added since pass 1. `stl_l51` tracks only its README, and `stl_l47` is not tracked (the rule `cad/stl_l*/*` is from the l51 docs lane). Added `cad/**/*.pkl`. Lane folders l35-l51 track only logs / json / txt / md / scripts / cited shots.
- **LANES.md**: rows for l34-l52 + the tab lane, the new env vars, and the archive step now keeps l47-l51 whole.
- **README**: the Onshape views after the tab lane, the fs47i status, and the open items (arm rest 7.7, D3b lip, skin rulings).
- The l15/checks.sh plug-sweep bug from pass 1 is fixed on x too (6d4c881), so the earlier warning to the CAD lead is closed.

## Hygiene lane, pass 1 (2026-11-26, commits 653229e fa56525 fffcded 83749d8)
- viewer/.gitignore: `*.stl` except the curated mock5b/ + r5mesh/, `*.3mf`, `*.pyc`, venvs, `review_r5c/cad/l*/*.png`, `cad/**/tmp/`. The 7.5 MB `l22/left_wing_grown_E8.stl` was untracked.
- 43 scripts moved to env vars (`GBG_VENV`, `GBG_CORE_VENV`, `GBG_STL_DIR`, `GBG_NC_STL`, `GBG_CHAIR_MESH`). The battery smoke test was identical to the committed logs.
- The l15/checks.sh plug-sweep crash (relative OUT) was fixed. With the fix, the negative control is genuinely RED.
- Pickles: `cases.py` regenerates them in 12 s (equal within 1e-9). Proposal: git rm --cached them + squash PR B.
- Headrest gauge a6bec8e is the intended F5 update. Keep it in PR A and call it out.
