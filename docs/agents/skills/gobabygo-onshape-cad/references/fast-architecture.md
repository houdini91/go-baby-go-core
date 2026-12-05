# Fast architecture: modules, a kit-only Part Studio, carriers on the same studio (PLAN; nothing here is built yet)

**Why.** Today one 282 KB Feature Studio (FS1) feeds PS1. PS1 replays about 236 chair features, then the wing feature, then the kit (PS1 170–210 s after a push). The carrier tabs are copies of that history. Every push recompiles everything and regenerates every tab: 8.9 h of regen waits in the retro.

## TOP PRIORITY after the merge: a kit-only Part Studio first
**Why first:** a full PS1 regen per push (about 236 chair features + wing + kit; 170–210 s measured, over 60 min worst seen) is the main time cost and the main 429 risk. The account-wide 429 of 28–29 Nov came from regen polling and two overlapping full regens (PS1 + its scratch copy) that gave 500/503s. A kit-only studio regenerates the kit against a derived wing. Do step 4 (KIT fast) as soon as the r5c work is merged, ahead of the module split (steps 1–3): it doesn't need the modules. Keep steps 0 and 4 and their checks; step 2's cycle-breaking can follow. The REST cost of each step is in `api-budget.md`; every step goes through the governor.

**Goal.**
- A push recompiles one module.
- Kit iteration regenerates only the kit, against a cached wing.
- The owner's review assembly keeps working throughout.

Measure every speedup claimed here (the regen seconds before vs after, same case). None of it is measured yet.

## Where the file stands (measured with `scripts/fs_modules.py`, r5c-x FS 282,359 B on 2026-11-26)
`fs_modules.py split <fs> <dir> --group scripts/fs_modules_gbg.json` gives:

| Module | Bytes | Holds |
|---|---|---|
| constants | 10.2 KB | header enums, frames, mount X / arm / joint / pad / fits constants, part numbers |
| geom | 23.8 KB | small helpers, smooth geometry (rrLoft), the arm path |
| wing | 91.4 KB | WING (chair change), WING: MOUNT X, `gbgSidePadWingX`, `findWing`, `wingPoint` |
| kit | 114.7 KB | pad, depth piece, KIT X (minus the latch), layouts, one side, `gbgSidePadX` |
| latch | 26.2 KB | `latchX`, `chFloor`, `chT` (button / bolt / tell) |
| checks | 16.3 KB | CHECK, `armRestCheck`, `checkAllX`, `kitSharp`, `kitAudit`, `reportParts`, KIT_AUDIT* |

**Import cycles found: 5.** Feature Studio imports must form a DAG. The cross-module uses are over-counted (a local variable that shares a top-level name counts as a use), so confirm each one by grep before you move code.
- **wing → kit:** `PIN_T PIN_Z guardFail pinHoles`. The wing cuts the pin holes with kit code.
- **kit ↔ latch:** latch uses 50 kit constants (`BTN_* CH_* BSPR CSPR JAW JOG …`), and kit calls `latchX`.
- **kit ↔ checks:** checks call `buildSideX` and friends, and `gbgSidePadX` calls the checks.
- **latch / checks → wing:** `edgeDihedral roundEdgesR` (generic helpers that live in the WING section), and `nrm` (in FEATURES, used by the pad).

## Target layout (each module imports only the modules to its left)
`constants` ← `geom` ← `wing` ← `latch` ← `kit` ← `checks` ← `features`
- **constants:** every top-level `const` that more than one module uses, including the KIT X block that the latch uses, plus `PIN_T` / `PIN_Z`.
- **geom:** helpers, plus `edgeDihedral`, `roundEdgesR`, `nrm`, `guardFail` and `pinHoles` (the shared pin-hole cutter).
- **features:** only the two `defineFeature`s (`gbgSidePadWingX`, `gbgSidePadX`) and their enums. These are what the Part Studios reference.
- A module is a real Feature Studio: `FeatureScript 3112;`, the std import, then `export import(path : "<eid>", version : "<mv>");` per dependency. Its body is the slice from `fs_modules.py`.

## Step-by-step migration (each step ends with a check and a rollback; do one step per lane)
**Do it on a NEW branch** (`fast-arch`, made from a VERSION of the r5c branch). r5c-x / PS1 / the review assembly are never touched until step 7. The owner's OK is needed before step 7.

0. **Baseline.** On the new branch, time a PS1 regen after a trivial FS push (`bg()` + `wait_result.sh`), and the carrier tab regen. Record the part count, and export + `run_checks.sh` as the reference ("ref export").
1. **Probe the import mechanics** in one scratch studio pair (A imports B): 2 MCP `put_featurescript` + 1 `get_featurescript`, about 15 requests.
   - Question 1: does a REST/MCP push of B update A's `version:` by itself, or must A be re-pushed with B's new microversion? The docs only say "populated automatically on commit" (the UI).
   - Question 2: does a Part Studio pick up the change in B when only B changed?
   Write the answers here. If A must be re-pushed, the push tool has to cascade: push B, read B's mv, rewrite the import lines of its dependents, push them in DAG order.
2. **Break the cycles in git, still ONE file.** Move the code as listed above. Every move is a pure cut/paste of top-level items: no logic edits.
   - Check: `fs_modules.py split --group` shows CYCLES 0.
   - Check: the FS compiles (`specs == 2`), the same part count, and the export is identical to the ref export within mesh sampling (`run_checks.sh` gives the same numbers).
   - Rollback: `git revert`.
3. **Make the module studios** (6 + features) on `fast-arch`. Add a `studio` command to `fs_modules.py` that wraps each slice with the header and the import lines; it is not written yet. Push them in DAG order, then point PS1-copy's two features at the `features` studio (`repointAll`).
   - Check: PS1-copy has the same part count and the same `postPush` result as step 0.
4. **Kit-only Part Studio "KIT fast".**
   - Feature 1: a Derived feature (std `importDerived`, `AT_ORIGIN`) of PS-wing (a copy of PS1 truncated after `gbgSidePadWingX`), selecting only the parts the kit and the checks need: both wings, the arm rests, the seat back panel.
   - Feature 2: `gbgSidePadX`. `findWing` (`qContainsPoint` at `wingPoint(s)`) works on derived bodies at the same placement.
   - Expectation, to verify: a kit-only push regenerates the derive from cache (PS-wing unchanged) plus the kit only, instead of 236 chair features.
   - Check: the same kit part count; the kit STLs from KIT fast vs the ref export: `interfere.py`, D3b, and |x| all equal within sampling.
   - Negative control: change one wing constant. KIT fast must show the change ONLY after PS-wing regenerates. That proves the derive is live and not frozen.
5. **Carrier tabs on KIT fast.** Rebuild the L / R carrier tabs as Derived (from KIT fast: carrier parts only) or as KIT fast + view params. Delete the copied chair history.
   - Check: `armrest_sweep.py <dir> carriers` and `plugsweep_HI` give the same numbers as the ref export.
6. **Optional, for fastest kit iteration only:** a frozen wing import (a Parasolid of the wing at a stated mv). It is stale by design: label it `FROZEN wing mv xxxx`. It is never used for a milestone export or for D3b.
7. **Switch the lanes** (owner OK first):
   - FS1 becomes the `features` studio (or a thin re-export);
   - the review assembly gets KIT fast instances, or stays on PS1, which now imports modules;
   - SKILL.md §4–§6 are updated to "push the changed module only";
   - `fs_modules.py join` keeps producing the monolith for git diffs and for the browser fallback.
   Rollback: the old FS1 + PS1 stay in the r5c branch, untouched.

## Budget for the whole migration (estimate)
About 6 lanes. Per lane: MCP about 40–60 requests (puts, plus `test_feature` per moved module), browser about 30 Part Studio calls, 1 export. Total about 300 of the 1,800 remaining requests. Do steps 0–2 first: they cost about 20 requests and remove the cycles that block everything else.

## Expected effect (to be measured, not claimed)
- **A push:** one module, 10–115 KB instead of 282 KB.
- **MCP pushes:** become possible for every module but kit (about 115 KB ≈ 33k tokens; split kit further into pad / carrier if that is too much).
- **Kit regen:** cached derive + kit, instead of chair + wing + kit.
- **Carriers:** they follow KIT fast and no longer replay the chair.
