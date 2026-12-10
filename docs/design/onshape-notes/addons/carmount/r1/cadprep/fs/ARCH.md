# Car mount r1: FeatureScript architecture (CAD prep, 2026-12-05)

Draft FeatureScript for the car-mount kit. It is written as modules from day one (no monolith), feeds a **kit-only Part Studio**, and has an MCP stub for every module.

Nothing here has run in Onshape yet. The code passed the local static check (`cmfs.py check`), and its negative controls are red. Shapes follow `round11/work/d11.py` plus the accepted D-cm-046..050 changes, aligned with round 12's in-progress `round12/work/d12.py` (read-only).

## 1. Module DAG

The arrows show imports (A ← B means B imports A). Each module imports only what sits to its left or above it:

```
cm_constants ← cm_geom ← cm_runner ─────────────┐
                       ← cm_spool ──────────────┤
                       ← cm_back ← cm_labels ───┤
                       ← cm_chairmods ──────────┤
              (cm_chairmods, cm_back) ← cm_checks┤
                                                 └─► cm_features  (the only module with defineFeature)
```

Imports are written as `//@cm-import <module>` lines. `cmfs.py studio ids.json <dir>` turns them into `export import(path : "<eid>", version : "<mv>");` for the real Feature Studios. `cmfs.py check` proves the graph has no cycles.

| module | bytes (≤ 40 KB for put_featurescript) | holds |
|---|---|---|
| `cm_constants.fs` | 26.0 KB (generated; most of it is "why" comments) | 161 constants (104 from constants.json, 57 provisional) + `RAIL_PROF` + 7 derived. **Do not edit**: re-run `gen_constants.py` |
| `cm_geom.fs` | 27.1 KB | Structural numbers (EPS, OVR, BIG, HEX_R_PER_AF …). Frames: `zBot`, `carFwd/Up/Back`, `noseD`, `rearY/rearPt/slotAxis`, `tiltIx/carIx`. Smooth outlines: `cornerData` / `skRoundPoly`, `clipHalf`, `polyPrism`, `polyLoft`, `xzPrism/xzLoft`, `pillTdPts` (pill with a teardrop end), `slotTentPts` (slot with a tent roof). Tools: `tdPrism` (TRUE teardrop, flanks `TD_BETA`, with cap), `halfSpace`, `boxW/cylW/coneW/sphereW`. Guarded booleans: `cutAway`, `unite`, `overlapVol`. `roundTry`, `bedChamfer(…, deg, …)` (OFFSET_ANGLE, no fallback). Errors: `guardFail` / `kitErr` (→ `gbgKitErr`), `warn` (→ `cmWarn` + `gbgSkipped`). `engraveText`, `partLine`, `stage` |
| `cm_runner.fs` | 16.6 KB | `runnerProfile`, `railHead`, `runnerBody`, `tentPts`, `lockTools` (cap15), `spoolTools` (+ pill socket), `splitBays`, `windowPolys` (post + chin keep), `chinRelief`, `zipTools`, `stationCuts`, `reliefCuts`, **`buildRunner(ctx, id, tilt, car, side)`** (= runnerBody + stationCuts + reliefCuts + mirror; split so the stubs stay ≤ 30 KB: stub_runner / stub_runner_relief; labels: stub_labels / _back / _key) |
| `cm_spool.fs` | 5.9 KB | `spoolAxis`, `hexPts`, `spoolKey`, **`buildSpool(ctx, id, bossH, tilt)`**, `spoolPlace(tilt, side, y, bossH)` |
| `cm_back.fs` | 16.1 KB | `stackFrame(tilt)`, `stackSeq(depth)`, lanes (socket tents), `layerT`, taper tongue/groove, `ventTools`, `diamondPts`, **`buildKey` / `buildLayer` / `buildFoot`** |
| `cm_chairmods.fs` | 10.2 KB | `findBase`, `probeHoles` (x ±45), `fillTools` (today's 4 holes + bore bands), `lipPts`, `teethTools`, `tSlotTool`, **`chairMods(ctx, id, base)`** |
| `cm_labels.fs` | 4.9 KB | `runnerLabels` (0/25/DROP lines + text, angle + L/R, FRONT arrow), `spoolLabel`, `layerLabel`, `footLabel`, `keyLabel` |
| `cm_checks.fs` | 12.2 KB | `staticChecks()` (constants only), `checkText`, `clashText` (overlap volumes) |
| `cm_features.fs` | 15.8 KB | Enums, `buildKit`, `buildBack`, `printLayout`, `railCoupon`, `reportAll`, and the two features |

The whole set is about 135 KB (joined: `cmfs.py flat stubs/out/_flat_all.fs`, 134 KB), and every module is under 40 KB.

### Round 13 (lane B, #25)
Ported from `round13/work/d13.py` (the geometry the round-13 proofs ran on), numbers only through `constants.json` `CAD` (written by `constants13.py` from d13; `gen_constants.py` reads `CAD.<NAME>` first):
- **Runner:** cap15 lock holes (`BORE_CAP` above `BORE_CAP_Z`, `FLARE_CAP` under a rail head, `FLARE_CAP_OPEN` at −58.4); washer / nut pocket ends as 50° tents; true teardrops (`TD_BETA` 40, 50° from the bed); bed chamfer at `BED_CHAMFER_DEG`; spool-key pill socket (`SOCKET`, drafted, teardrop +x end); window post `WIN_POST` and chin keep `CHIN_KEEP`; chin relief `CHIN_RELIEF`; no tack recess.
- **Chair base:** today's 4 holes at x ±45 filled (`CHAIR_FILL`), the x-axis bore filled in the runner bands only (`BORE_FILL`, D-cm-054), before the cuts.
- **Back:** domino socket roofs as tents; the 25 layer `25·cos(tilt)` thick (`layerT`); VENT25 vents with teardrop roofs and the DIAMOND44 window (mouths R3); layer bed chamfer `KIT_CHAMFER_DEG`; foot: the explicit membrane (`FOOT_MEMBRANE`: the bore is split, not cut through), the nut pocket `FOOT_NUT_AF` dropping in from the top, a blind hole `FOOT_BLIND_WALL`, zip slots `FOOT_ZIP_DEEPER` with tent roofs.
- **Spool:** pill key on the boss (`SOCKET`, `SPOOL_KEY` bumps 0.4 proud of the DRAFTED flank, D-cm-056); bore + nut (`SPOOL_NUT_AF`) along the runner bore axis; boss heights per car × tilt × station (`SPOOL_BOSS_H`, ESTIMATE shells; undefined = no spool there).
- **Equivalence:** `fsequiv.py` compares cm_constants.fs with d13 by an independent mapping, plus FS outline formulas against d13's SDFs (`EQUIV.json`; `RED=1` control). A push changes only the module that was edited, plus its dependents if Onshape needs the version cascade (see CHECKLIST step 4).

## 2. Features (what the Part Studio references)

**`GbG CM chair base (car-ready)`** (`gbgCmChairBase`).
- Parameter: report static checks.
- Finds the derived base, the one solid containing `CHAIR_FIND_PT`, and throws if it does not find exactly one.
- Probes today's 4 holes at (±`CHAIR_HOLE_TODAY_X`, `CHAIR_HOLE_TODAY_Y`): it reports the measured centres, and a missing hole is a kit error (`gbgKitErr`).
- Fills (round 13) today's 4 holes (`CHAIR_FILL`) and the x-axis bore inside the runner bands (`BORE_FILL`, D-cm-054), then cuts:
  - per side, the channel minus the teeth, with lead-in lofts and the click bumps on the teeth's 45° faces (`clickBumpXZ`: 0.7 proud, 0.3 into the rail flank when sliding, free in the rail dimple at a position; proofs13_l `click`);
  - the detent Ø5.8 below z 7.4, the Ø6.6 bore and the snug Ø18.4 × 6.6 counterbore (`CB_D`, `CB_DEPTH`) at `LOCK_CHAIR_Y` at x ±`RUN_X`;
  - the Ø13 access hole at `ACCESS_Y` (round 13: y 16 only);
  - the back T-slot: lead-in at the bottom, 45° roof, no M5 slot.
- Names the part `GBG-CH-BASE-CR`.

**`GbG CM kit`** (`gbgCmKit`). Parameters:

| parameter | values |
|---|---|
| View | REVIEW / PRINT / COUPONS |
| Tilt | 0° / 15° / 30° |
| Car profile | S small car (chin) / M Jeep / L Dune |
| Side | L (+x) / R (−x) / both; the first side listed is the fitted one |
| Chair position | 0 / +25 / DROP (+50) |
| Explode the other side | yes / no |
| Show | spools / back / car-seat block / labels |
| Report | static checks / clash vs the chair base |

How it reports:
- Errors are caught at the top, reported as a warning `Kit failed at <stage>: …` and written to **`gbgKitErr`** (what `helpers.js postPush()` reads; any text there fails the push). Missing geometry (window corners, mouth edges, a chamfer, the hole probe, a membrane that cannot work) calls `guardFail`: recorded in `gbgKitErr` and thrown. No fallback geometry.
- Lowered radii (`roundTry` below its first radius) and designed omissions (no spool at a station) go into `cmWarn` (the feature warning) and `gbgSkipped` (printed by `postPush`).
- The report text (part lines and failed static checks) goes into `cmReport`.

## 3. Parts, numbers, print orientation

Part numbers are **proposed**. They need the owner's OK, as GBG-SP-* did. They live in `PN` in the constants.

| part | name pattern | per | print orientation |
|---|---|---|---|
| Runner | `GBG-CM-RUN<00/15/30>[C]-<L/R>` (C = chin, small car) | tilt × side (× chin) | **On its side, inboard face on the bed.** Vertical holes are teardrops, peak +x. Rail flanks are 45°. Nut pockets open on the bed face. Windows go through x |
| Spool | `GBG-CM-SPL-<car>` | car (boss height) | Plate down; the nut pocket opens on the bed |
| Back key | `GBG-CM-KEY<tilt>` | tilt | **Standing on its flat (car-horizontal) bottom.** The T and slot axis then lean 5 + tilt ≤ 35°, so the T lips print as walls (TODO: flat-bottom cut, see §6) |
| Layer 11/25/44 | `GBG-CM-LAY<t>-<tilt>` | size × tilt (the groove is tilt-coded) | On its rear face (sockets are recesses on the bed; the front tongue flares 22° from vertical) |
| Foot | `GBG-CM-FOOT-<tilt>` | tilt | On its rear (seat-back) face, with a 1 mm bed chamfer |
| Car-ready base | `GBG-CH-BASE-CR` | 1 | Pan down, as today (the channel roof is OPEN, see checks) |
| Coupons | `GBG-CM-CPN-RAIL` / `-TOOTH` | 1 | Runner slice on its side; chair slice pan down |

**Sides.** Side +1 is +x, which is the child's LEFT. Chair parts confirm this (`left_arm_rest` sits at +x), and so does the side-pad enum ("Left (+x)").
- d12.py labels +x as "R". That is flagged for the design lead.

## 4. Kit-only Part Studio (no 236-feature chair regen per push)

A new branch made from chair Main V17 holds these tabs:
1. **9 Feature Studios** `CM 1 constants` … `CM 9 features`. Each is pushed with `put_featurescript` (≤ 40 KB, DAG order).
2. **Part Studio `CM kit`** with these features:
   1. **Derived** (std importDerived, `AT_ORIGIN`) of the chair Part Studio at a **version** (Main V17), with **base part only**. A cached version means no chair regen.
   2. `GbG CM chair base (car-ready)`. It finds the derived base by `CHAIR_FIND_PT`.
   3. `GbG CM kit`, View = REVIEW (tilt 15, car M, both sides, position 0, explode on).
   4. Optional extra `GbG CM kit` instances, suppressed by default: PRINT, COUPONS, 0° and 30°, car S. They're cheap and live only in the kit studio.
3. **Review assembly `CM review`**, every instance fixed:
   - the `CM kit` Part Studio (all parts);
   - the other chair parts (arm rests, mid / top back, wings), inserted from the chair Part Studio at Main V17 (read-only, no regen).

Rule from SKILL §7: never leave the review assembly broken. If a push breaks it, revert within 2 min.

**Review layout** (owner rule, built by `buildKit`, so the assembly only inserts):
- The **fitted side** (the first in Side) is at the chosen position. Runners, spools and the stack move with the car along +y by the position. The chair and the key stay put.
- The **other side** is out of its channel at the drop position (y + `POS_DROP` = 50) and `EXPLODE_DZ` = 70 below. That puts it 70 mm out along the insertion path, so both the channel teeth and the rail gaps can be seen.
- The **back**: key in the T-slot, layers + foot docked (stack depth `CAR_STACK` + 25 at +25).
- The **car-seat block** (grey, translucent, reference only): its top is the runner underside minus `SEAT_GAP`, its depth is `CAR_SEAT_D`, and its back face is the foot's rear face.

## 5. Constants pipeline

- `round13/work/constants13.py` writes `round8/HANDOFF/constants.json` (frozen 8 Dec, D-cm-056) including a `CAD` block: every number the FS reads, by FS name, taken from the d13 model the proofs ran on.
- `gen_constants.py` reads `CAD.<NAME>` first, then the legacy alias paths, and writes `cm_constants.fs` and `MISSING_CONSTANTS.md`: 161 constants, 115 from the json, 46 PROVISIONAL (kit8 profile shapes, labels, colours, review block, coupon, probe, part numbers).
- A missing REQUIRED key fails with exit 2 and nothing is written. `--strict` exits 1 while any constant is still PROVISIONAL.
- After a json change: re-run gen_constants, `cmfs.py check`, `fsequiv.py` (+ `RED=1`), `cmfs.py flat`, then `cmfs.py bundles` (the lead's session: it calls fs_modules.py).

## 6. Riskiest FS parts (expect the iterations here)

1. **Runner outer round `roundTry(R6 → 4 → 1.5)` on the whole outboard loop**, after the nose clip at 15/30°.
   - The 30° nose cut leaves a long slanted face, and the chin has short edges.
   - If R6 fails, the fallback is visible but the look changes.
   - Not built yet: the chin needs R_NOSE 10 (child legs).
2. **`skRoundPoly` radius fit** on the clipped profiles (small-car chin at 0°: the chin is only ~28 long). A radius that does not fit throws with the vertex. Fix that by changing the radii in the constants, never by skipping.
3. **The window clip + R7 opening (`WIN_R`, d13's R7 since 8 Dec; was 6) + mouth rounds** (`windowPolys`, then `roundTry(R_MIN)` on the inner loops). Since the 8 Dec smoke, each clipped window is OPENED by WIN_R exactly as d13 does it (`cm_geom.openConvex`: inner offset by R, then every corner rounded at R): short edges vanish instead of failing the corner fit, a window with no R7 disc inside is dropped (d13 drops it too), and the old WIN_MIN_H clip is gone (d13 has none). fsequiv compares every M15/M30 window with d13 `runner_window12` (Hausdorff 0.009 mm) plus the window count; RED (WIN_R 8) goes red. Mouth edges are picked by point-in-polygon. No tack recess any more (round 13).
   Outer edges (smokes 1-3): the outer loop is one tangent chain, so Onshape rounds it with ONE radius. A split set was refused in smoke 3 (FILLET_ADJOINING_EDGE_NOT_FILLETED). d13 instead clamps per location (0.88 × the local half-thickness). `RUN_R_OUTER[car][tilt]` = d13 `fs_outer_round`: d13's smallest round, down to 0.5, and on chin runners also ≤ 4 (`CHIN_LOOP_R_FS`). On S0, R6 and R5.5 failed and R4 built (smoke 1). Values: S 4, M0/L0 5 (ski nose), the rest 6. DEVIATION on the small car: FS R4 everywhere, while d13 has R6 on the rest of the loop and 5.68..10 on the chin (R_NOSE 10 clamped). fsequiv reports both parts and asserts R_MIN ≤ FS ≤ d13. A failed round falls to R_MIN with a visible warning, except on chin runners: the chin sits in the child's leg band (owner rule R8–10), so a failed round there is a guardFail. **DEV-6, decided C (soft sleeve), D-cm-057 (owner poll 9/10 Dec): the CAD stays as built; a sleeve covers the small-car runner front (BOM, ASSEMBLY, coupon C7).** The background: the leg-band chin edges are R4 in the FS and 5.7–6.4 in d13, against the rule of 8 (`chin_round_probe.py`; picture s0_chin.png). Reaching R8 would need a longer chin bottom (9.8 → about 17 mm), a deeper nose (about 18 mm), a construction that rounds the chin apart from the tangent loop, and it still would not round the print-bed edge (1 mm chamfer). **Fit-table guard (8 Dec, #27):** `buildKit` calls `fitGuard` first. Any car/tilt outside the owner's fit table (`FIT_TILTS`, generated from constants.json FIT_TABLE, D-cm-056: S 0; M 0/15/30; L 0) is a kit error, "not in the fit table (D-cm-056 …)", raised before any geometry is made. fsequiv ports the guard and compares every car × tilt with proofs13_l's fit table; the red control (S15 added) is caught. The runner-level stubs (stub_runner, stub_runner_relief) skip any runner outside the table and print "skipped: not in fit table" (`inFitTable`, cm_geom), so a stub smoke never fails on a runner nobody builds. The skipped lines start with "--" in the summary.
**Plan-view nose (fixed 8 Dec, #27):** `noseCutter` cuts the d13 `runner_plan` front: an R15 bullet (`NOSE_PLAN_R`) on the outboard front corner, and on the inboard side a line tangent to it at TD_BETA from the print-up axis, run to the bed face. It sits 0.1 mm (`NOSE_PLAN_SET`) behind the nose plane, so the cut is never tangent to the profile's nose face. The outer round now takes `sideWallEdges`: every edge on the outboard face, the bullet or the inboard line, minus the two vertical tangency lines and the bed face. Not modelled: d13's 0.5 mm bed strip and R2 soften at the bed corner (the bed chamfer covers them), and d13's R15 plan **tail**, because the "0" position mark sits on the flat outboard face at y 110. fsequiv compares the front window with d13: Hausdorff 0.10; the red control (the old square front) reads 6.2. The chin profile also gets kit8's (nose + 6, −10) point (`CHIN_NOSE`); the FS chin front was about 4 mm fuller (fsequiv: 0.21 vs kit8; the red control without the point reads 3.9).
4. **The key.**
   - It mixes the stack frame and the sheared slot frame (trim half-space, T extruded along `slotAxis`).
   - Its print orientation needs a flat bottom that isn't cut yet (TODO).
   - The front-face rounds (`LAYER_R`, then `R_MIN`) are required: a failure is a kit error (the key is handled loose, child-reachable).
5. **Foot soften**: concave edge selection (edges parallel to X and CONCAVE) and an R10 fillet across lobes, waist and spine.
6. **Rail lead-in / tail lofts** (`xzLoft` of 8-point polygons), and the union with the outer-rounded runner top.
7. **Chair T-slot tool**: an oblique extrude along `slotAxis`, a vertical lead-in loft at the open bottom, and a roof half-space.
   - `opExtrude` with a direction that is not the sketch normal is assumed to work: it's used for the T on both sides.
   - Fallback if it doesn't: sweep, or a sheared box.
8. API assumptions to confirm on the first MCP call:
   - `fCone`;
   - `skText` with "°";
   - `qAdjacent(face, EDGE, EDGE)` for face loops;
   - `opChamfer` EQUAL_OFFSETS on a whole face loop;
   - `inverse(Transform)`.

## 7. Design findings from the prep (for the design lead; static checks reproduce them)

Status 8 Dec (round 13, D-cm-055/056): the first five findings below are closed by round 13 as noted; the rest stand.
- **Back gap at +25 when tilted.** CLOSED by the 25 layer at 25·cos(tilt) (`layerT`; D-cm-050 #10 + round-12 fix). Was: the key moves only 25·cos(tilt) toward the seat back, so a 25 mm layer left the chair short at 15/30°.
- **Click.** CLOSED (8 Dec): the chair bump now stands 0.7 proud on the tooth's 45° face (0.3 into the rail flank when sliding, free in the 0.6 dimple at a position; proofs13_l `click`, control red). The click force is still coupon C1.
- **Runner wall** −8.4 washer pocket vs the front spool well: round 13 washer layer 18.6 (Ø18 washers) and the true-teardrop well; covered by the round-13 layout ligaments (PASS).
- **Spool axis.** CLOSED: the spool's bore and nut follow the runner bore (chair z); the boss, plate and key stay car-vertical.
- **Chair channel roof**: now a 24.8 bridge if the base prints pan-down (rule ≤ 11): DEV-4, lead-accepted with coupon C5 (tree supports as the fallback).
- **Domino lanes.** The socket is closed at the bottom and the tongue reaches w −28. Confirm which part slides down onto which; stub_back prints the stack, not the assembly motion.
- **d12 key body** front is `yrp − 1.5`, inside the chair rear plane over v ±20, which would clash outside the slot mouth. Here `KEY_FRONT_GAP` = 0.
- **d12 side label**: +x is "R" there; the chair convention makes +x LEFT.
- **Lock bolt length**: the BOM's M6×30 ends 0.6 below the nut; M6×25 ends inside it (rule). Parked lift 15.8 for ×25.
