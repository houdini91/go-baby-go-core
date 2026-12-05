# Car mount r1: Onshape structure for the CAD session (prepared offline, 2026-12-04)

Goal: one integration pass with a handful of fast regens. No push ever regenerates the ~236-feature chair, and Main is never touched (owner rule: branch only; merge only with the owner's OK in their own words).
Budget per step: `BUDGET.md`. Lanes: `lanes/`. Chair numbers: `INTERFACE.md`.

## 0. Fixed ids (known)
| what | id | source |
|---|---|---|
| document GbG_chair_forth | `3dffc9f60676d33d64824a88` | NOTES.md |
| Main version V17 "side pads r5c" | `c3f304eec5c9de8b1d78a4a3` | memory gobabygo-chair-onshape |
| rollback version "pre side-pads r5c merge" | `9beb123485df6d677a29fc91` | memory |
| chair Part Studio ("Part Studio 1") element | `1c89007ad952836e45a389e2` (the element id from the Main URL; element ids persist across versions; confirm at V17 = U1) | NOTES.md URL |
| base body / partId (capture) | `J/H` (confirm at V17 = U1) | chair_bodydetails.json |
| side-pad precedent | V17's side-pad tabs already use a Derived from V16 (Wing PS + wing-lite, Kit PS, Carriers PS); Main's chair Part Studio is unchanged | memory |

## 1. Branch
- **`carmount-v1`**, made from **version V17** (Versions & history → V17 → "Branch to create workspace"). Onshape makes branches from a VERSION, not from a workspace head (skill onshape-rest.md).
- How: the L2 lane clicks it in the signed-in tab (0 governor calls), or makes one REST call (`POST /api/documents/d/{did}/workspaces` with the V17 version id; confirm the body against the API docs before using it).
- Record the new workspace id W from the URL.
- Main stays untouched. The r5c ARCHIVE branch is not used.

## 2. Tabs on `carmount-v1` (create in this order)
### 2a. Feature Studios: modules, a DAG from day one, each ≤ 40 KB
The FS lane (`r1/cadprep/fs/`) owns the real split; replace these names with its list. Expected layering (each imports only to its left):

`CM constants` ← `CM geom` ← {`CM chairmods`, `CM runner`, `CM back`, `CM spool`} ← `CM features`

| studio | holds |
|---|---|
| `CM constants` | GENERATED from the round-12 `HANDOFF/constants.json`, never retyped |
| `CM geom` | splines and lofts, teardrops, rounds, `guardFail` (no silent fallbacks) |
| `CM chairmods` | the base mods on a GIVEN body: channel + teeth, lock holes + snug counterbores, Ø13 access holes, fill of the y 54.45 hole, T-slot + lip cut, labels |
| `CM runner` | the runners per tilt 0 / 15 / 30, L and R |
| `CM back` | the T key per tilt, layers 11 / 25 / 44, foot |
| `CM spool` | the spools |
| `CM features` | only the `defineFeature`s, which the Part Studio references |

- **Create** each studio with `mcp__onshape__create_feature_studio` (allocation, no governor).
- **Push** each with `mcp__onshape__put_featurescript`. Push only code that passed its L1 stub. Take `governor.py lock <lane> <kit PS eid> mcp-put` first, because a push into a studio that feeds the Part Studio IS a regen.
- **Import probe first** (fast-architecture step 1, never answered): does pushing B update A's `export import(path : B, version : mv)` by itself?
  - If NO: the push order is DAG order, and every dependent's import line gets B's new microversion (read it with `get_featurescript`).
  - Fallback if the cascade misbehaves: push the joined single file (`fs_modules.py join`) as ONE studio `CM all (joined)` with the browser `pushFS` (0 allocation), and keep the modules in git only.
- **Error reporting:** the feature writes any kit failure into the variable **`gbgKitErr`**, so `helpers.js postPush()` works unchanged (it reads `gbgKitErr` with one `fsVar`). A kit failure is otherwise only a feature WARNING.

### 2b. Part Studio "Car mount kit" (kit-only; no chair history)
| # | feature | notes |
|---|---|---|
| 1 | **Derived** (std `importDerived`, AT_ORIGIN) of the chair Part Studio **at version V17** | parts: base + the unchanged parts the review needs (arm rests, mid/top back, wings, wing supports). A version is immutable, so the derive never regenerates the chair. Placement in the chair frame (INTERFACE.md) |
| 2 | `CM chair mods` (from `CM features`) | a boolean on the DERIVED base body; renames it `GBG-CM-BA car-ready base` |
| 3 | `CM kit` | runners, keys, layers, foot, spools in the **pose contract**. Params: `view` = EXPORT_ALL / REVIEW_T0 / REVIEW_T15 / REVIEW_T30 / KITOFF / DROP |

**Part-studio configuration "View"** drives the `view` parameter of feature 3. Set it up once in the UI: 0 governor calls (REST fallback: 2 calls).
- **EXPORT_ALL:** every tilt variant overlaid in place, with the chair at position 0. The checks need this.
- **REVIEW_T0 / T15 / T30:** one tilt with the chair at position 0.
- **DROP:** the chair at +50, lifted 40.
- **KITOFF:** the chair bodies moved 600 mm along +x (the chair alone with its car-ready base: "clean with the add-on off"). Runners, spools and the stack stay where they are (what stays in the car).

**Pose and name contract.** The acceptance runner relies on this. It is matched in `checks/roles.json`; edit the patterns there if the names change.
- Chair frame, mm, installed, chair at position 0: runner top = chair underside = z 0, runner centre x ±45, −y front.
- Names:
  - `GBG-CM-BA car-ready base`;
  - `GBG-CM-RN-T<θ> runner` (L and R; Onshape adds " (1)");
  - `GBG-CM-KY-T<θ> key`;
  - `GBG-CM-LY-<t> layer`;
  - `GBG-CM-FT foot`;
  - `GBG-CM-SP spool`;
  - hardware with "(reference, stock)" in its name, which the checks ignore.
- Layers and foot: the T0 reference stack, docked in size order behind the T0 key (11, 25, 44, then the foot; tongues nested). `backgap` reads the layer pitch from this.
- Spools: at their T0 (Jeep) pose under the runners.

### 2c. Assembly "Car mount review"
- Instances:
  - "Car mount kit" at configuration REVIEW_T0;
  - a second instance at REVIEW_T30, 500 mm along +x;
  - a third at DROP, 500 mm along −x.
- All fixed.
- 3 inserts + 1 transform + 1 fix = 5 calls. Owner rule: every instance fixed, 0 suppressed, 0 missing.

### 2d. Kit-off view
- Assembly "Car mount kit-off": one instance at configuration KITOFF, fixed (2 calls).
- The owner can also just flip the Part Studio configuration (0 calls).

## 3. Where the chair-base mods live, and what that means for the merge
**Preferred: a derived-body boolean in the kit studio** (feature 2 above).
- A push or regen touches only the kit studio: Derived (cached version) + chair mods + kit. The 236-feature chair never regenerates.
- **Main's chair Part Studio stays as it is.** The car-ready base is a NEW part, `GBG-CM-BA car-ready base`, in "Car mount kit". That matches the design: the car-ready base is a reprint option, and the bike-seat base stays.
- **The merge only adds tabs** (studios, the kit Part Studio, assemblies). No chair feature changes, so the merge risk is low. It is the same pattern as the V17 side-pad merge, which derived from V16.

Consequences:
1. The car-ready base is pinned to **V17's base**. A later edit to the chair base on Main does NOT flow into it until someone repoints the Derived to the new version, which is a deliberate step: regen, export, then the checks.
2. Two bases exist: the bike-seat base (Part Studio 1) and the car-ready base (Car mount kit). The print guide must name the car-ready base for car use.
3. Another add-on that also modifies the base needs its own derived copy, or must chain off `GBG-CM-BA` (a Derived of a Derived). Decide that when it happens.
4. Assemblies that show "the chair in the car" use V17's chair parts minus the base, plus the car-ready base.

**Rejected alternative:** an in-context feature at the end of the chair Part Studio (as the pommel mount did). Every push would regenerate 236 features (170–210 s, the main 429 risk), and the merge would change Main's chair.

## 4. One-time ids to record in STATE.md (L2 fills these in)
| key | value |
|---|---|
| W (carmount-v1 workspace) | |
| chair PS eid at V17 / base partId at V17 (U1) | |
| studio eids: constants / geom / chairmods / runner / back / spool / features (+ mv after the last push) | |
| KIT (Car mount kit PS eid), mv at export | |
| Derived feature id, `CM chair mods` feature id, `CM kit` feature id | |
| configuration "View" ids: EXPORT_ALL / REVIEW_T0 / REVIEW_T15 / REVIEW_T30 / DROP / KITOFF | |
| REV (Car mount review asm eid), KOFF (kit-off asm eid) | |
| export cache file (`export_cache.py`) and the STL dir | |
| `helpers.js` window values: `D`, `W`, `FS1` = `CM features` eid, `PS1` = KIT eid, `CARPS` unused | |

## 5. Not in this plan (deliberately)
- Saving an Onshape version: only if the owner asks.
- Merging to Main: needs the owner's OK in their own words.
- Polling regens: use `settle` once + `wait_result.sh` in the background.
- More than one export per milestone: `export_cache.py` skips unchanged microversions.
