# r5c X: lane folder index

Each `lN/` folder holds the scripts, logs and shots from one CAD lane. The full narrative is in `PROGRESS.md` (session N+1 = lane N), and the line-by-line evidence is in `../ACCEPTANCE.md`. Lanes 1-8 have no folder; their work is in `PROGRESS.md` sessions 1-9 and the root-level `*_strength.*` / `beak_*` / `press_*` files. There is no lane 24.

The export tags in log names (e.g. `_b897`, `_ps1d`) are Part Studio microversion prefixes or lane export names. "Superseded" means that the lane-20+ Concept A latch replaced the mechanism the lane tested (turn, cams, catch, button B). The evidence still stands for the parts that carried over (wing, socket, carriers, arm rest).

| Lane | Date | What it established | Key log(s) |
|---|---|---|---|
| l9 | 11-24 | Press force decided by calculation; collar loft, button B and the new release (superseded). | (none; see PROGRESS session 10) |
| l10 | 11-24 | Nose-plug channel off the parent face, crush ribs, seam rounds, button pull-off and return wobble. Created the `l10venv` check venv. | `l10/pulloff.log` |
| l11 | 11-24 | Button captive on the release arm (jaw pull-off >= 40 N), lip gap, carrier x wing, first review assembly. Wrote the first mesh battery (captive, insert, wall skin, parent face). | `l11/pulloff_jaw.log`, `l11/captive_check.log` |
| l12 | 11-24..25 | Press force re-run (ball model), lip gap, carrier x wing depth, wobble bands. Wrote `l12/checks.sh` (the first standing battery). | `l12/press_ball.log`, `l12/carwing_70b4.log` |
| l13 | 11-24 | One bounded lip-ring try (failed, so no ring), wobble bands + preload, carbon skin on all 8 settings, the 8 carriers. | `l13/final_bands_70b4.log`, `l13/carbon_skin_70b4_negctl.log` |
| l14 | 11-24 | Closed the OPEN acceptance items: HI nose, right carrier tab, B3 as built, print audit, coupon option, BOM, **F5 rod gauge SP-2 22**. | `l14/print_audit_1062.log`, `l14/gauge_pin22.log` |
| l15 | 11-25..26 | Catch-notch strength fix (superseded), ROOF_ANG 46, E2 depth, release sweep. `l15/checks.sh` is the standing battery (extended by l32 with the plug sweep). | `l15/e2_depth.log`, `l15/xb15_strength.log` |
| l16 | 11-25 | P1 latch strength (13-high teeth, superseded), P2 collar pinch, P3 E2 D0 T0 2.05, D1 rounding bug fixed with a negative control. | `l16/xb16_strength.log`, `l16/checks_scr16b.out` |
| l17 | 11-25 | Safety: kit rounds audit, collar and arm-rest pinch, arm-rest sweep for all 8 carriers, tell (old). | `l17/armrest_sweep_carriers_8cb5.log`, `l17/checks_scr17c.out` |
| l18 | 11-25 | Release shaft strength (superseded), E2 D0 at 8/15, blank cap, arm-rest check for each carrier. | `l18/e2_nut.log` |
| l19 | 11-25 | Static-pin holes: the axes are aligned (<= 0.03 mm); the "odd shape" is the teardrop notch. Patch applied in lane 27. | `l19/pinalign_before.log`, `l19/rimshape_before.log` |
| l20 | 11-25 | Concept A Phase 1: straight push + one sliding bolt into the bulge (owner's pick). | `l20/strength_a_D1T.log`, `l20/press_a.log` |
| l21 | 11-25 | Concept A with the bolt square to the wall (D1T, 27 tall); E8 strength. | `l21/strength_d_E8.log` |
| l22 | 11-25..26 | Parent-side bulge (~16, faired, D3b 0), direct push E8. The grown-wing STL is regenerable with `l22/bulge_grow.py`. | `l22/strength_d_E8_l22.log`, `l22/direct_push_E8.log` |
| l23 | 11-25 | Option (b), no-link bar/ramp drive: STOPPED, with two blockers proven with controls. | (PROGRESS session 24 HANDOFF) |
| l25 | 11-25 | Direct press on a ~37 deg patch: STOPPED (thumb and bolt 25 mm apart, guide too short). | `l25/direct.log`, `l25/strength_d_E8_l25.log` |
| l26 | 11-25 | Two-part lost-motion button + bolt (same spring type): Phase 1 PASS. This is the chosen design. | `l26/final.log`, `l26/floor.log` |
| l27 | 11-25 | Phase 2 FS edits: turn mechanism out, latch in, l19 pin patch in (scratch-built). | `l27/latch_checks_scr27f.log` |
| l28 | 11-25..26 | Concept A built in FS1/PS1, both carrier tabs and the coupon; the tell follows the bolt; plug strength; no silent fallbacks. | `l28/latch_checks_ps1b.log`, `l28/captured_LB2137.log` |
| l29 | 11-25 | Looks (cap plate, fewer lines), R1.5 safety, button printed flat, coupon ladders, L-LO arm rest. Wrote `l29/run_all.sh`. | `l29/latch_checks_scr29g.log`, `l29/print_audit_scr29g.log` |
| l30 | 11-25 | L-HI regression root cause and fix, HI crease, coupon rebuild, R1.5 edge probe, full battery on ps1d. `l30/run_all.sh` is the standing battery. | `l30/edge_probe_ps1d.log`, `l30/armrest_ps1d.log`, `l30/latch_checks_ps1d.log` |
| l31 | 11-25 | R1.5 on the cap/rim edges: fs31a compiles, NOT BUILT (Part Studio API 429). | `l31/captured_fs31a.log`, `l31/cap_profile_ps1d.log` |
| l32 | 11-26 | Final fix round: standing plug sweep (REV >= 2.0 with a negative control), stock Lee CI 012EG 13 M spring, up-stop, standing tell, stowage. | `l32/plug_sweep_ps1d.log`, `l32/captured_CI012EG13M_LB19.4.log` |
| l33 | 11-26 | PRINT_GUIDE draft, collar-top tell flag (later dropped, D-sp-022), web tops flush with the facet (fs33b), pinch probe with a negative control. | `l33/pinch_probe_ps1d_NC.log` |
| l34 | 11-26 | Tenon joins after the collar trims (pin bores open since lane 27); depth piece x pad shell film marked deliberate; pin skin probe. | `l34/pin_skin_probe.py` |
| l35 | 11-26 | Kit builds again (fs35d: detent spheres via opSphere, BPOST restored); FS1 = fs35d, 47 parts. Stopped: Onshape signed out. | `l35/fs1_push.json`, `l35/kit_err_fs34a.json` |
| l36 | 11-26 | Foam inside the cover fixed (concentric hollow rim), collar round 3, engravings removed (owner: whole or none); FS1 = fs36d. | `l36/foam_cover_fs36b.log`, `l36/engrave_face_fs36b_CTL1.log` |
| tabs_l37t | 11-26 | Onshape tab clean-up: one Chair - Assembly (+ kit off), tabs renamed into folders, r5 / scratch tabs deleted. | `tabs_l37t/tabs_after.md`, `tabs_l37t/assembly_instances_final.txt` |
| l37 | 11-27 | r5c-flush-oval (D-sp-012) built: 12 x 24 stadium button, rear roll R4.5, M3 static pins (D-sp-015); FS1 = fs37d, export stl_37d (the D3b / fit baseline). | `l37/checks/*_fs37d.log` |
| l38 | 11-27 | Flush skin proven locally (step -0.11, pinch 0) but front-end press 12.78 N > 12 -> D-sp-016; drop-in overlap located. | `l38/checks/latch_checks_fs37d_newzone.log`, `l38/pinch/` |
| l39-l45 | 11-27 | Flush-skin / rear-corner attempts (fs39d, fused cutter, loft-carried roll, option B rise, rolling-ball cut): all stopped at gate 3 on R1.5 at the roll x skin corners. Notes only, no FS1 change. | `l39..l45/progress.txt`, `l40/stub_roll_result.log` |
| l46 | 11-27 | D-sp-020 oval pod on the lane 41 flush loft (fs46), MCP stubs only. Superseded by D-sp-021. | `l46/progress.txt` |
| l47 | 11-28..29 | D-sp-021 / 022 fix set: one closed-spline collar loft to the wing outline (seam 0.40), 15 x 32 flush oval button with 2 springs, well tell (flag dropped), S5 nose = **fs47i** (the current design). Wing X ERROR incident (LIP_PIN_R) found and fixed. FS1 left at fs47h. | `l47/forces/built_TH0.log`, `l47/progress.txt` |
| l48 | 11-29 | UI-only verification: Main's 6 red features are pre-existing; assemblies intact (56 / 16); fs47i not pushed (FS1 331 KB too large for MCP put). | `l48/progress.txt` |
| l49 | 11-29 | fs47i pushed to FS1 through the UI editor (sha-matched), PS1 never loaded (429) -> reverted to fs47h. | `l49/progress.txt` |
| l50 | 11-29..30 | Blocked (signed out), then a governor STOP (504 after a 1207 s scratch regen). No change. | `l50/progress.txt` |
| l51 | 11-30 | fs47i verified on the SCRATCH Part Studio (only Main's pre-existing errors), export stl_l51 (README only in git), full local checks + shots; docs lane rewrote BOM / PRINT_GUIDE to fs47i and listed the repo weight. | `l51/checks/*_l51.log`, `l51/REPO_WEIGHT.md`, `l51/shots/` |
| l52 | 11-30 | fs47i on FS1 again: PS1 never loaded in > 45 min (l52 / l52b), FS1 reverted to fs47h, stopped by the lead. | `l52/BRIEF.md` |
| l53 | 11-30 | Kit-only Part Studio "Side pads – Kit r5c" (gbgChairImport from the SCRATCH lane39 PS + FS-kit "Side pads – FS kit r5c", `featurescript/mk_kitps.sh`), every pending fix built (springs t' -24.3 drop-in, tell hidden latched, carbon / channel skin 1.50 / 1.25, collar E fold mostly fixed), export stl_l53, review assembly "Side pads – Review r5c (kit PS)". PS1 / FS1 untouched. | `l53/progress.txt`, `l53/checks/*_l53.log`, `l53/dropin/sim_l53.log`, `l53/shots/` |
| l52d | 11-30 | Design lane E: collar child-side front knife edge (extra COL_BLEND station), loft-fold emulation; check-tool fixes (D3b child face, channel_skin, print audit orientations) with controls. | `l52d/E/LOG.txt`, `l52d/patches/` |
| l54 | 11-30 | Carriers on the kit-only setup ("Side pads – Carriers r5c", 8 carriers), review kit-out pose (R 70 mm out), diagnoses (E fin / D mark = LO start cap, wavy top, notches). Mirrored R carriers (`l54/mir/`) are generated and not tracked. | `l54/progress.txt`, `l54/checks/` |
| l55 | 12-01 | PS1-light / assembly re-point: BLOCKED (signed out, then a 503 governor STOP); nothing applied. | `l55/progress.txt` |
| l55d | 12-01 | Design lane: clean button concepts (today / A / B / C), forces + drop-in proofs; C2 = trim ring + domed pillow cap (D-sp-023), tell on the aperture's lower wall. Local only. | `l55d/proofs/`, `l55d/patches/l55e_C2_constants.diff` |
| l56 | 12-01 | Option C: branch `sidepads-r5c-main` from Main V16 (w 172aae62); merge probe (Onshape picks a strategy per tab); Main V16 PS1 baseline; wing_equiv + negative control. | `l56/progress.txt`, `l56/shots/merge_probe_*.jpg`, `l56/neg_control.json` |
| l56d | 12-01 | Design lane: collar flat rounded nose (R12 shoulders, cutter face t' -37) + flat 320 top; wing bulge top 320. | `l56d/PROOFS.md`, `l56d/HANDOFF.md` |
| l57 | 12-01 | Wing PS = Derived(PS1 @ V16) only; collar nose + 320 top in the FS (MCP stub PASS); STOPPED on a 503. | `l57/progress.txt` |
| l58 | 12-01 | Frozen-source wing on `sidepads-r5c-main`: BLOCKED (server errors on both import routes). `l58/fs/fswing58.fs` is the pushed FS-wing text (tracked). | `l58/progress.txt`, `l58/checks/wing_neg_v16.json` |
| l58w | 12-01 | Worktree r5c-wing: `gbgSidePadWingBase` + `gbgSidePadWingLite` (lean wing, bulge top 320, 8 deg mouth flare, rounds edge by edge); local emulation tools `l58w/tools/`. Merged into x in l59. | `l58w/HANDOFF.md`, `l58w/tools/wl_checks.py` |
| l59b | 12-01 | Worktree r5c-button: C2 trim ring (GBG-SP-TR) + domed cap + TELL2, snap arms / dish removed, BSP_T -28.2. Merged into x in l59. | `l59b/progress.txt` |
| l59 | 12-01 | Merged r5c-wing + r5c-button; C2 MCP gates PASS; wing lite STOPPED on the real V16 right bolt-pocket mouth (1 edge takes no R1.5). | `l59/progress.txt`, `l59/fs/mcp_run5.txt` |
| l60 | 12-01 | Wing lite bolt pocket runs through the socket back end (removes the 70.6 deg mouth edge); Wing PS 7 parts, no errors. | `l60/progress.txt` |
| l61 | 12-01 | Kit PS (49 parts) + Carriers PS (8) + review assembly "Side pads – Review r5c" (c2b7eb5b) on `sidepads-r5c-main`; export stl_l61, full checks, shots. FS-kit text = `mk_kitps.sh <out> eebd18e023b16dae39e5636d 3abc695cef0ad4e9eccca153` (fs61k.fs differs only in a comment and the import feature's display name; not tracked). | `l61/progress.txt`, `l61/checks/`, `l61/shots/` |

Lane folders (and their sub-folders such as `fs/`, `proofs/`) hold MCP test stubs (`*.fs`) while a lane runs; they are ignored by `../.gitignore` and are not tracked (the shipping FS is `featurescript/gbg_sidepad_r5c.fs`). Export folders `stl_l*/` keep only their README.

## Standing check battery (re-run on every export)
- `l30/run_all.sh <stl dir> <tag>`: latch checks with 4 controls, print audit (and z-up), latch reach (+CTL), kit sharp, pinch push, carrier-wing depth, channel skin. The logs go to `l30/`.
- `l15/checks.sh <stl dir> <tag>`: carwing, lip gap 2/3, carbon skin, parent face, captive, insert, wall skin, plug sweep REV/LIN/HI, and the plug-sweep negative control (it MUST print "RED as required"). The logs go to `l15/`.
- Environment (both scripts): `GBG_VENV` (venv with numpy, trimesh, manifold3d, scipy, rtree, networkx; default `viewer/.venv`), `GBG_CORE_VENV` (venv with shapely, for the plug sweep; default `GBG_VENV`), and `GBG_STL_DIR` (the folder that holds the reference exports `stl_8cb5/` and `l30/stl_ps1d/`; default `cad/stl`). `GBG_NC_STL` overrides the negative-control export. Older scripts read `GBG_CHAIR_MESH` (default `~/research/onshape/gobabygo/chair_mesh`). Lane 33-47 scripts also read `GBG_SKILLS` (default `~/.claude/skills`; `sframe` from gobabygo-onshape-cad/scripts/checks, `gbg` from gobabygo-design-cycle/scripts), `GBG_RESEARCH` (default `~/research/onshape/gobabygo`) and `GBG_SHOTS_DIR` (l47 render compares; default `~/Pictures/Screenshots`). Lane 52-61 scripts read `GBG_SKILLS` the same way; the l55d / l56d proofs read `GBG_STL_L53` / `GBG_STL_L54` (default: the `cad/stl_l53` / `cad/stl_l54` exports, script-relative), and `l54/checks/run_car.sh` reads `GBG_VENV`, `GBG_SKILLS` and `GBG_NC_STL` / `GBG_STL_DIR` like `l15/checks.sh`.

## Proposed post-merge archive step (NOT executed)
1. Tag the full lane history before anything moves: `git tag r5c-x-lanes <merge commit>` and push the tag.
2. Move the standing battery and its direct dependencies into `cad/tools/`: `l30/run_all.sh`, `l15/checks.sh`, `l29/latch_checks.py`, `l29/print_audit.py`, `l29/latch_reach.py`, `l17/kit_sharp.py`, `l20/pinch_push.py`, `l12/carwing_depth.py`, `l28/channel_skin.py`, `l28/captured.py`, `l28/strength_d.py`, `l32/plug_sweep.py`, `l27/armrest_sweep.py`, `l30/edge_probe.py`, `l9/sframe.py`, and `l10/parentface.py`. Fix their relative imports, then re-run both batteries and diff the logs against the last lane's.
3. Keep every log and shot that ACCEPTANCE.md, PROGRESS.md or STATE.md cites (the table above lists the key ones). Keep `l28`-`l33` and `l47`-`l61` whole.
4. `git rm` the uncited logs and the superseded script copies in `l9`-`l27` (about 400 files). They stay reachable through the `r5c-x-lanes` tag, and this file plus PROGRESS.md stay as the index.
