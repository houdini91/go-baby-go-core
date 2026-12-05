# Lane L3 brief: one milestone export + the car-mount acceptance checks

## Read first
- Skill `gobabygo-onshape-cad`: SKILL.md §6.
- `r1/cadprep/setup/STATE.md` (KIT eid, W, configuration ids).
- `r1/cadprep/setup/checks/README.md` (the runner, its layers and its proof on round 11).

## Preconditions
- L2 is done: `postPush` OK and the assemblies are intact.
- The owner is signed in. `governor.py status`: no STOP.

## Steps
1. `bg('mvs', async () => ({kit: await elMv(KIT)}))` (1 call). Then `python3 $SK/scripts/osh/export_cache.py need r1/cadprep/stl_cache.json kit=<mv>`. **Exit 3 = unchanged: skip the export AND the checks.**
2. ONE translation of KIT at configuration **EXPORT_ALL**, kit + base parts only: `bg('tr', () => trStartF(KIT, n => /^GBG-CM-/.test(n)))`.
   - If `trStartF` can't pass the configuration, add `configuration=<EXPORT_ALL id>` to the translation call (one edit in helpers.js, then re-run its selftests).
   - Wait with `wait_result.sh`, then call `trGet` ONCE. That is 4 calls.
3. `export_cache.py done r1/cadprep/stl_cache.json kit=<mv> <zip> r1/cadprep/stl_<mv8>`. The STLs are ASCII, in metres.
4. In the background (`run_in_background: true`; never poll):
   `r1/cadprep/setup/checks/run_cm_checks.sh r1/cadprep/stl_<mv8> m1_<mv8> r1/cadprep/checks_<mv8>`
   Read `RESULTS.md` once when notified.
5. **`canon` must show 0 unmapped and 0 missing.** If the FS names differ, fix the patterns in `checks/roles.json` (only there) and re-run with `ONLY=canon` plus the checks.
6. Report `RESULTS.md` as it is. Every FAIL gets one line: design problem (→ design cycle) or modelling problem (→ fix pass).
7. **Delete the canon folder after the run** (`rm -rf <out>/canon`): it is regenerated in about 1 min. The disk is nearly full.

## API budget
REST ≈ 5 (BUDGET.md). MCP 0.

## Rules
- A check whose control is not red is UNDETERMINED, never PASS.
- A missing part is "could not look".
- `baseref` is U2: the exported base equals the V17 capture outside the mod zones.
