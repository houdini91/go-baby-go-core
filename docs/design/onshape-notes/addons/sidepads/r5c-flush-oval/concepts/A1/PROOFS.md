# Concept proofs: A1: soft round groove (collar rear R3 chamfer stand-in + wing mouth rim R3 trumpet, neck 5.5 kept) - APPROXIMATE concept meshes

**Gate 3 verdict: FAIL** (missing kinds: fit, forces, strength, assembly, print)

| check | kind | verdict | rule | measured | limit | rule verdict | log |
|---|---|---|---|---|---|---|---|
| pinch connect seed 1 | pinch | FAIL | PINCH-5 | 0.4 | <= 0.0 mm2 | FAIL | proof_pinch_connect_seed_1.log |
| | | | control: overtravel 0.56 mm past the seat (closest point < 4 mm) | FAIL | must be FAIL | ok | |
| pinch connect seed 2 | pinch | FAIL | PINCH-5 | 0.9 | <= 0.0 mm2 | FAIL | proof_pinch_connect_seed_2.log |
| | | | control: overtravel 0.56 mm past the seat (closest point < 4 mm) | FAIL | must be FAIL | ok | |
| pinch connect TODAY (baseline) | pinch | FAIL | PINCH-5 | 0.9 | <= 0.0 mm2 | FAIL | proof_pinch_connect_TODAY_(baseline).log |
| | | | control: overtravel 0.25 mm past the seat (closest point < 4 mm) | FAIL | must be FAIL | ok | |
| probe kit-off trap (A1 wing) | probe | UNDETERMINED | - | no RESULT line (crash or time-box): a crash is not a result |  |  | proof_probe_kit-off_trap_(A1_wing).log |

## Lead's reading (2026-11-26)
- PINCH-5: 0.4 / 0.9 mm2 (seeds 1/2) at d' 2.6-2.9, t' -17.2..-17.1, z 236-237 = the SAME spot as today (0.9 mm2, min seated
  3.83 -> A1 4.36-4.39). It is the pre-existing child-side mouth-lip spot (toolkit smoke discrepancy), not caused by A1; the A1 groove
  surfaces add 0 mm2. CAD must remove that spot (round / trim the lip there) and re-run 3 seeds. Not a PASS until then.
- TRAP-KITOFF (trap_A1*.log vs base/trap_today*.log): identical to today in both boxes (20.2 mm at the parent outer face z 265-312;
  15.8 mm at the bulge's bottom corner z 200-203): pre-existing features outside A1's change; trap probe is provisional (scripts TODO).
- fit / forces / assembly / print: no moving part or print orientation changes in A1 (rounds only) -> carried from lane 28-30; re-run in CAD.
- Meshes are APPROXIMATE (45 deg x 3 chamfer stand-ins for the R3-R4 rounds).
