# Car mount acceptance checks on an STL export: `run_cm_checks.sh`

```bash
SP=<scratchpad>   # l10venv lives here (GBG_VENV)
r1/cadprep/setup/checks/run_cm_checks.sh <stl dir> <tag> <out dir>      # run_in_background; notified once
# -> <out>/RESULTS.md (one PASS / FAIL / UNDETERMINED table), results.json, logs/<job>.log (each ends with SECONDS= / EXIT=)
# subsets: ONLY="canon teeth ligaments"; JOBS=n (default: MemAvailable/3 GB, capped at nproc-1)
rm -rf <out>/canon     # afterwards: the disk is nearly full; canon is rebuilt in about 1 min
```

## Layers
Only layer 1 is new mesh loading; the rest is reused.

1. **`cm_mesh.py canon`**: the ONLY place that knows file names, units and sides.
   - `roles.json` holds the regexes for part names, the print orientations and the design numbers. Round-12 `HANDOFF/constants.json` overrides the numbers when it exists.
   - Units come from the bbox (< 5 means metres). Side L = bbox centre x > 0. A runner exported on one side only is mirrored, with a warning.
   - It writes `parts/` (binary, metres), `chair/` (unchanged chair parts from chair_mesh), `scenes/T<θ>_p0|p50/` (symlinks; for kit_sharp) and `pinch/` (cropped + decimated ≤ 40k faces; for pinch.py).
   - A missing required role means "could not look" (exit 2).
2. **`cm_checks.py`**: the round-11 proofs, measured FROM the meshes. It reuses `round11/work/proofs11.py` (`layout_check`, `vol`) and `round8/work/build11.py` (`place`, `Rx`, `FLIP`).
   - `baseref` (U2): the exported base equals the chair_mesh capture outside the mod zones (< 1.0 mm). Control: the base moved by 2 mm.
   - `teeth`: teeth found by rays in the channel; rail heads and spool spot recesses found by rays from above. `layout_check` at 0 / +25 / drop +50. Controls: the base shifted 12.5 mm; one continuous rail.
   - `clash`: runners (lowered 0.3) and key vs the base, tilts × positions. Control: a runner raised 2 mm.
   - `ahead`: chair front − runner front along the car's forward axis, tilts × positions. Control: the chair 25 mm behind position 0.
   - `drop`: the chair lowered at +50 (80 → 0, **now including 6/4/2/1 mm**; round 11's 80/40/10/0 could not see a tooth landing on a head) and slid back. Control: a drop at +25.
   - `ligaments`: base horizontal sections in the runner band + vertical internal skins; runner hole-to-hole sections. A thin wall must persist over 2 levels. Control: a Ø6.6 hole 2 mm from the access hole.
   - `backgap`: layer pitches read from the docked reference stack; ESTIMATE car room from `build11.place`; gap at +25 ≤ 2. Control: the 11/22/44 set.
3. **design-cycle tools** (`docs/agents/skills/gobabygo-design-cycle/scripts`):
   - `probe.py trap`: base access holes and runner lock holes, chair off;
   - `printcheck.py`: every printed part in its `roles.json` orientation, plus the UNMODIFIED base as a REF row;
   - `pinch.py`: slide 50 / drop 30 per tilt and side; the key docking on the stack.
   - Each runs its own control.
4. **CAD-skill tool**: `kit_sharp.py --scene` (R1.5 edge audit) per tilt scene, plus `--rmin 3` as the control.

The pose and name contract the export must meet is in `../ONSHAPE_PLAN.md` §2b. `make_concept_export.py <dir>` writes the round-11 concept meshes in that contract. It is the fixture: about 136 MB, so regenerate it in about 25 s rather than keep it.

## Proof on the round-11 concept (2026-12-04/05)
Commands:
- `make_concept_export.py test_r11/export` (25 s, 136 MB; deleted afterwards);
- then `run_cm_checks.sh test_r11/export r11concept test_r11/run2`.

Wall time: **28 min** with 7 parallel jobs (memory-bound, 31 GB box). The pinch jobs are the long pole at 5–16 min each; canon takes 1 min. Results: `../test_r11/RESULTS_r11concept.md` + `../test_r11/logs/`.

**PASS 5 / FAIL 47 / UNDETERMINED 0** of 52 judged jobs. **Every negative control is RED** (each instrument can see a failure). The concept FAILs and their causes:

| check | result | reading |
|---|---|---|
| baseref | PASS, 0.845 < 1.0 | the l62 base equals the chair_mesh capture (U2 instrument proven) |
| ahead / drop / trap_base | PASS | the same as round 11. The drop check now also sees a tooth landing on a head (control 240 mm³) |
| backgap | FAIL 3.0 at +25 (all cars and tilts) | = round 11 (11/22/44). 11/25/44 is not tested here: the fixture has no 25 layer |
| clash | FAIL: key vs base 454–551 mm³ | = round 11 (the key is not yet a T) |
| teeth | layout PASS; rail-head/spool-recess clearance FAIL | NEW: the spool-break recess on the mesh spans y 4.1–29.6, wider than the paper's Ø21 + 1.5; head B's lead-in sits over it by 1.5, and the rear recess starts exactly at the head B end (0 margin) |
| ligaments | FAIL 0.93 (base, vertical), 3.06 (base, horizontal), 0.48 / 0.5 (runner T15 / T30) | NEW: the existing x-axis bore under the channel (INTERFACE.md); the −8.4 runner lock hole 0.5 mm from the front spool well on the tilt runners |
| trap_runT* | FAIL 24–45 deep | the runner lock holes are kit-off traps: the safety expert's ESTIMATE, now measured |
| print_* | FAIL | the concept meshes have no rounds, teardrops or 45° flanks. The UNMODIFIED base also fails (REF row: OVH 240 mm²), so judge the base against its REF |
| edges_T* | FAIL, about 15 m reachable below R1.45 | the concept meshes are unrounded. The control (`--rmin 3`) flags more, so the instrument is OK |
| **pinch_*** | FAIL: drop 2,600 mm², slide 250 mm², dock 2,770 mm² | **Read with care.** Drop and dock: the closing area is the DESIGNED bearing contact (chair underside onto the runner top at z 0; key onto the stack, seated gap 0.00). `pinch.py` has no seat-contact exclusion, so these numbers say "a finger on the runner top or on the stack face gets crushed at the drop / dock". That is a real use hazard, but every drop-in seat has it: the safety reviewer / owner judges it, not the gate. Slide: 250 mm² at z 3–11, x 33–58, i.e. the leading walls of the chair's Ø13 access / lock holes shearing over the rail heads, which is a candidate real pinch (finger poked through an access hole while the chair slides). Before L3, decide the `--keep` / exclusion for the contact faces (a design-cycle rule question) |

**Fixed while proving** (each was a runner bug, found because a result disagreed with round 11):
- the runner rail-head rays hit the lock and tack holes;
- the spot-face detection read the nose slope;
- the layer thickness included the tongue (now the docking pitch);
- the round-11 drop path skipped 0 < h < 6;
- section ligaments read false grazing rims;
- the pinch MemoryError (crop + decimate);
- 15 parallel jobs were OOM-killed (now memory-based);
- `printcheck --up` with a negative vector.
