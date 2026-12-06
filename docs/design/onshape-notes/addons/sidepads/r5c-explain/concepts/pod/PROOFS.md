# Concept proofs: POD: flush collar + oval 12 x 24 button on a raised faired pod (APPROXIMATE concept mesh: A1 groove carrier, cut flush at x 161.4, pod = today's collar inside a sloped stadium frustum)

**Gate 3 verdict: FAIL** (missing kinds: assembly, print)

| check | kind | verdict | rule | measured | limit | rule verdict | log |
|---|---|---|---|---|---|---|---|
| forces thumb centre +-5 | forces | PASS | PRESS-MU02 | 10.095 | <= 12.0 N | PASS | proof_forces_thumb_centre_+-5.log |
|  |  |  | PRESS-MU03 | 13.058 | <= 15.0 N | PASS |  |
|  |  |  | PRESS-MIN | 8.266 | >= 8.0 N | PASS |  |
|  |  |  | RETURN | 1.825 | >= 1.5 N | PASS |  |
|  |  |  | RELATCH | 1.86 | >= 1.5 N | PASS |  |
|  |  |  | INSERT | 5.003 | <= 25.0 N | PASS |  |
|  |  |  | SPRING-SOLID | 1.4 | >= 1.0 mm | PASS |  |
|  |  |  | SPRING-ONE | 1 | <= 1 types | PASS |  |
|  |  |  | VALID-MU0 | 0.0 | <= 0.01 N | PASS |  |
| | | | control: lane 25 layout return (known JAM) judged by RETURN | FAIL | must be FAIL | ok | |
| | | | control: guides tilted 10 deg (they do work): the mu-0 validation must fail | FAIL | must be FAIL | ok | |
| forces thumb at the oval ends | forces | PASS | PRESS-MU02 | 10.095 | <= 12.0 N | PASS | proof_forces_thumb_at_the_oval_ends.log |
|  |  |  | PRESS-MU03 | 13.058 | <= 15.0 N | PASS |  |
|  |  |  | PRESS-MIN | 8.266 | >= 8.0 N | PASS |  |
|  |  |  | RETURN | 1.825 | >= 1.5 N | PASS |  |
|  |  |  | RELATCH | 1.86 | >= 1.5 N | PASS |  |
|  |  |  | INSERT | 5.003 | <= 25.0 N | PASS |  |
|  |  |  | SPRING-SOLID | 1.4 | >= 1.0 mm | PASS |  |
|  |  |  | SPRING-ONE | 1 | <= 1 types | PASS |  |
|  |  |  | VALID-MU0 | 0.0 | <= 0.01 N | PASS |  |
| | | | control: lane 25 layout return (known JAM) judged by RETURN | FAIL | must be FAIL | ok | |
| | | | control: guides tilted 10 deg (they do work): the mu-0 validation must fail | FAIL | must be FAIL | ok | |
| strength (stall, webs) | strength | PASS | STR-STALL | 1.162 | >= 1.0 x | PASS | proof_strength_(stall,_webs).log |
|  |  |  | STR-STALL | 1.02 | >= 1.0 x | PASS |  |
| | | | control: CONTROL old turn-in catch notch, 14 mm2 bearing (STR-LATCH 0.63) | FAIL | must be FAIL | ok | |
| pinch connect seed 1 | pinch | FAIL | PINCH-5 | 1.8 | <= 0.0 mm2 | FAIL | proof_pinch_connect_seed_1.log |
| | | | control: overtravel 0.25 mm past the seat (closest point < 4 mm) | FAIL | must be FAIL | ok | |
| pinch connect seed 2 | pinch | FAIL | PINCH-5 | 1.3 | <= 0.0 mm2 | FAIL | proof_pinch_connect_seed_2.log |
| | | | control: overtravel 0.25 mm past the seat (closest point < 4 mm) | FAIL | must be FAIL | ok | |
| x max (pod + button) | fit | PASS | X-MAX | 164.5 | <= 165 mm | PASS | proof_x_max_(pod_+_button).log (re-run alone after a JSON bug fix) |
| | | | control: pod 1 mm prouder (165.5) | FAIL | must be FAIL | ok | |

## Lead's reading (2026-11-27)
- PINCH-5 1.8 / 1.3 mm2 (seeds 1/2) at d' 2.8-2.9, t' -17.2..-15.2, z 235-237 = the pre-existing child-side mouth-lip spot (today 0.9, A1 0.4/0.9); the pod (parent side, d' >= 15) adds 0. FAIL until CAD fixes that lip.
- Travel: forces spec REL 8.3 release / STOP 8.9. Kit-off: wing = r5c-flush-oval A1 wing, unchanged by the pod (kit-only). Pod mesh APPROXIMATE (convex frustum stand-in).
- assembly / print not run (no moving-part change; carried from lanes 28-30; re-run in CAD).
