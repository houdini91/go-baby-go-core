# r5c merge checklist (pass 4, 2026-12-01; new architecture: branch `sidepads-r5c-main`; nothing pushed, no PR, Onshape untouched)

Snapshot: laterals-r5c-x @ eacb231 (lane 61; **lane 62 is working**: l62d in ~/gbg-wt/r5c-button), merged here as 435d756.
laterals-r5c-docs @ 9fd422a and laterals-v1 @ 7508b13 already in; main @ 48ff73e (= origin). Pass 3 was at x @ 1d29150 (lane 53).
**Owner (via the lead, 2026-12-01): full merge to main in git and in Onshape approved, docs on par with the headrest.** Each
irreversible step below still gets one final go from the lead right before it runs.

## Current design (what ships)
- FS in git: `featurescript/gbg_sidepad_r5c.fs` @ 0a7d62e (sha256 25284a51...): lean wing (`gbgSidePadWingBase` + `gbgSidePadWingLite`:
  bulge top ~317-320, mouth R1.5 + 8 deg flare, pocket through the socket's back end), collar with a flat rounded nose + 320 top,
  C2 button (domed pillow cap, 9.5 trim ring GBG-SP-TR-r5c, no snap arms, tell on the opening's lower wall), springs t' -28.2,
  press about 13.2 N. FS-kit text = `featurescript/mk_kitps.sh <out> eebd18e023b16dae39e5636d 3abc695cef0ad4e9eccca153`
  (= the pushed fs61k apart from a comment and the import feature's display name).
- Onshape (doc 3dffc9f60676d33d64824a88, branch `sidepads-r5c-main` from Main V16, w 172aae6225c9c035b9333e12):
  Wing PS eebd18e0 (Derived Main V16 PS1 + wing base + wing lite, 7 parts) -> FS-kit 357b5d0c -> Kit PS f02d3ff7 (49 parts) ->
  Carriers PS 1521b1bc (8 carriers) + review assembly c2b7eb5bf55e7acf2ed5ffb8 (49 instances, L latched, R 70 out). The tab
  clean-up was re-applied there. `sidepads-r5c-x` is a frozen archive: **never merged**.

## A. Still open before any merge (after the lane 62 fixes)
- [ ] **Lane 62** finishes and commits: the 4 rib-front edges R1 (t' -14.7, reachable kit-off / connecting) -> R1.5 or an owner
      OK; the C2 button's 2 unsupported down-faces (spans 4.9 / 2.3) -> coupon or tweak. Then: Kit PS + Carriers PS regen,
      export, the battery (`l61/checks` set: run_checks.sh, wl_checks + CTL, dropin61 + CTL, ring_seam + CTL, edge_probe), ACCEPTANCE
      lane 62. Trial-merge it here again (rule below) and re-scan its lane folders.
- [ ] Owner rulings (STATE "Open owner decisions"): ring 9.5 vs 5.5 and the snap arms removed; arm rest 7.5-7.8 on all 8 carriers.
- [ ] Open checks from lane 61: D5 wall >= 5.11 (below the l58w 6.27 emulation figure; verify on a finer export); the tell's
      C2 assembly path (TELL2_INS) and the spring order (hung from the parts vs dropped into the chimneys) for PRINT_GUIDE step 4 / 5.
- [ ] Kit-off assembly on the new branch (STATE "Next" 4), if the owner still wants it in Main.
- [ ] Export the coupon (kit option "Test coupon") and the final STLs into `models/seating/laterals/stl/` (names in `stl/README.md`,
      now incl. GBG-SP-TR-r5c); slice them (times / grams into PRINT_GUIDE §4 and `release/src/print_settings.md`).

## B. Onshape: merge `sidepads-r5c-main` into Main (browser; stop on any 429 / 5xx; REST budget about 5)
Lane 56 found that Onshape's merge picks a strategy **per tab** (`cad/l56/shots/merge_probe_*.jpg`). This branch only ADDS tabs, so
Main's chair Part Studio (232 features, its **6 pre-existing errors**: Sweep 3, Sketch 33, Fillet 13 / 14 / 15 / 18) and its
assemblies are untouched by design (same-tab edits would merge feature by feature; Feature Studios are keep / replace only).
1. [ ] **Pre-merge Main version** (rollback point): on Main, save a version, e.g. "Main pre side pads r5c", if Main has any change
       after V16 (`cad/l56/shots/main_history_0changes_after_v16.png` showed none on 12-01; re-check). Record its id here. Note:
       three Main versions are named "V16"; the branch was made from 2dca4850.
2. [ ] **Version "r5c X"** on `sidepads-r5c-main` after lane 62 (ACCEPTANCE F10). Record its id + the Kit PS microversion in
       `release/buildpack.toml` (`onshape`), `release/src/what_it_is.md` (remove the CHECK marker), `release/CHANGELOG.md`,
       PR_DRAFT.md and the laterals README "CAD (Onshape)".
3. [ ] **Merge preview** (read-only) of "r5c X" into Main. Expected: **added tabs only for geometry**: "Side pads – FS wing r5c",
       "Side pads – FS kit r5c", "Side pads – Wing r5c", "Side pads – Kit r5c", "Side pads – Carriers r5c", "Side pads – Review r5c".
       **Also expected, metadata only:** the re-applied tab clean-up renamed Main-origin tabs on the branch (Part Studio 1 ->
       "Chair – Part Studio", Assembly 1 -> "Chair – Assembly", GbG Pommel Mount -> "Pommel – Feature Studio v0.7.3", GbG Headrest
       v1.0 -> "Headrest – Feature Studio v1.2", Headrest v1.0 -> "Headrest – Part Studio v1.2", Headrest review gallery ->
       "Headrest – All parts") and filed them in folders (`cad/l56/progress.txt`). **Decide before merging** whether Main takes the
       renames (owner/lead); if not, set those tabs to "Keep Main" in the per-tab strategy row. **Stop** if the preview shows any
       *feature* change in a Main-origin Part Studio, Feature Studio or assembly. Screenshot the dialog into the merge lane's folder.
4. [ ] Merge (the lead's final go).
5. [ ] **Post-merge Main baseline** on a fresh UI load, against lane 56's step 0 record (`cad/l56/progress.txt`,
       `cad/l56/shots/main_v16_ps1_baseline.jpg`): PS1 still 232 features with exactly the same 6 red features and Parts (9) =
       7 chair + 2 wing supports; headrest receiver and pommel mount present; Main assemblies without missing / broken instances;
       the new tabs regenerate (Wing PS 7 parts, Kit PS 49, Carriers PS 47, review asm 49 instances, 0 errors besides the
       Finish-report warning). Save Main version "Main + side pads r5c (pre-first-print)".
6. [ ] Rollback if 5 fails: restore Main to the pre-merge version (step 1); the branch stays as it is.
7. [ ] Afterwards: rename the archive workspace "ARCHIVE r5c-x – PS1 broken" (UI), update the memory note (Main version id),
       the laterals README "CAD (Onshape)" and the root README Onshape link if the doc is shared differently.
- Remaining scratch tabs on the archive branch need no action (never merged). Fixing Main's 6 errors stays the owner's call.

## C. Git: the PRs (the owner runs these, or OKs them)
- [ ] Tag the full lane history: `git tag r5c-x-lanes laterals-r5c-x && git push origin r5c-x-lanes`.
- [ ] Bring r5c-mergeprep's own commits into r5c-x (or merge this branch after lane 62): the hygiene commits (653229e fa56525
      fffcded 83749d8 ab89513, the hygiene part of 772ecdf and 435d756), the release sources (de69643, a87fd7a, d94ef7e, the docs
      commit of pass 4) and the PDFs (rebuild after the final shots anyway). **Design files this branch edited that x owns:**
      `PRINT_GUIDE.md`, `viewer/review_r5c/BOM_r5c.md`, `README.md` (laterals), `stl/README.md`. If lane 62 rewrites them, take x's
      text and re-apply the C2 rows (trim ring, no snap arms, tell, t' -28.2 / 13.2 N) before rebuilding the PDFs.
      Skip the `TRIAL:` merge commits and the root `MERGE_CHECKLIST.md` / `PR_DRAFT.md` (prep notes).
- [ ] Push `laterals-r5c-x`, open **PR A** (base `laterals-v1`, SQUASH), body = PR_DRAFT.md with the TBDs filled.
- [ ] **PR B** `laterals-v1` -> `main` (approved by the owner): decide the repo weight first (pickles 2 x 15.9 MB, geodata.json x 3,
      mock5b / r5mesh STLs: `git rm --cached` + .gitignore, and squash PR B), and whether `release/*.pdf` ship in git.
      PR B also carries the root README side-pad section and the 3 `assets/sidepads_r5c_*.png`.
- [ ] Clean up: `git worktree remove ~/gbg-wt/r5c-mergeprep && git branch -D r5c-mergeprep`.

## D. Images to refresh after the final CAD build
All are drafts from `cad/l61/shots` (lane 61). Replace them from the final build's shots (same file names, PNG, small):
- Root README / laterals README: `assets/sidepads_r5c_on_chair_onshape.png` (from 01 iso), `assets/sidepads_r5c_button_latched_onshape.png`
  (from 04), `assets/sidepads_r5c_kit_out_mouth_onshape.png` (from 02). 43-113 KB each.
- Build pack `models/seating/laterals/review/`: `cover.png` (01), `fitted_on_chair.png` (03), `latched_check.png` (04),
  `connect.png` (02), `collar_seam.png` (06, local render), `release.png` (07, local render). Still missing: assembly_parts,
  assembly_carrier, assembly_pad, heights (need posed / exploded views), spring_weigh (a photo).

## Release PDFs (pass 4, on the merged tree)
`python3 models/seating/laterals/release/build.py`: BuildPack 21 pages, Checklist 1 page; `--selftest` PASSED.
`--check`: **EXIT 1, 25 problems** (pass 3: 27) + 1 warning (37 STLs not in `stl/`). Remaining:
- Meta: release date (cover + CHANGELOG); the "r5c X" version id + Kit PS mv (cover, What it is, CHANGELOG).
- Images missing (5): assembly_parts, assembly_carrier, assembly_pad, heights, spring_weigh.
- CAD checks: R1.5 on reachable edges (rib-front, lane 62); C2 button print supports (lane 62); H1-H6 heights (last on lane 15
  carriers); slice times / grams; the spring pass band for the C2 layout; the tell insertion path and the spring order (assembly).
- Owner: arm rest 7.5-7.8; ring 9.5 vs 5.5 + snap arms removed.
- Assembly section `confirmed = false` (set it after the final PRINT_GUIDE check).
- Closed this pass: deviation 4 (lane 61 plug sweep 2.08 / 1.92 / 2.08), deviation 5 (web-slot notches gone with C2), deviation
  11 / now 13 (slot zone 5.59 x 9.2 deep: no trap, listed), 2 images (connect, release).

## Hygiene, pass 4 (2026-12-01; commit 435d756, nothing pushed)
- **Merge** of x @ eacb231 (lanes 54-61 + the r5c-wing / r5c-button worktree merges via l59): 1 conflict, `cad/stl_cache.json`
  (modify/delete) -> kept the hygiene side (untracked, ignored). No design-file overlap.
- **.fs stubs**: 24 lane `.fs` (MCP stubs / bundles in l52d / l54 / l56d / l57 / l58w / l59 / l59b / l60 and `l61/fs/fs61k.fs`)
  untracked; `.gitignore` now `cad/l*/**/*.fs` (sub-folders too) with `!cad/l58/fs/fswing58.fs` (the pushed FS-wing text, cited in
  ACCEPTANCE lane 58).
- **Big files**: 4 generated `l54/mir/*.stl` (1.4 MB, mirrored carriers) untracked + `cad/l*/mir/` ignored. Largest tracked adds
  now are PNG renders (l55d / l56d img, <= 0.44 MB each; about 12 MB of lane images in all, cited by HANDOFF / PROOFS).
- **Paths**: 18 new scripts hardcoded `/home/mikey/.claude/skills/...`, the r5c-x worktree, the core repo's venv or the scratchpad.
  Now `GBG_SKILLS`, `GBG_STL_L53` / `GBG_STL_L54` (script-relative defaults), `GBG_VENV`, `GBG_NC_STL` / `GBG_STL_DIR`; all compile,
  `l61/ring_seam.py`'s import path resolves. Logs / json keep absolute mesh paths as records (as before).
- **Secrets**: none (l55 progress mentions the XSRF cookie's presence only, no value).
- **LANES.md**: rows l52d, l54-l61 (incl. l58w / l59b), the new env vars; the archive step keeps l47-l61 whole.

## Earlier passes
Pass 3 (772ecdf, de69643, 23a5796, a87fd7a): x @ 1d29150 clean; `stl_cache.json` ignored; lead decisions filled in the build pack.
Pass 2 (ab89513): 15 scripts to env vars, 36 lane stubs untracked, session tooling ignored. Pass 1 (653229e fa56525 fffcded
83749d8): viewer .gitignore, 43 scripts to env vars, l15 plug-sweep crash fixed, pickles proposal. Open owner items carried over:
log archive (about 600 `.log`), lane script copies -> `cad/tools/`, `l19/pinview_before.png` (1.4 MB), `l12/lipring_local.stl`,
patch files, the headrest gauge a6bec8e (SP-2 29 -> 22: keep in PR A and call it out).
