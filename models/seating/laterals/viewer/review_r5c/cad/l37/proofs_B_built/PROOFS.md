# Concept proofs: B: stadium 12 x 24 cap t' -27..-15, 2 webs 4.3 x 6.8 in 4.9 slots, button spring at t' -21 (pick)

**Gate 3 verdict: UNDETERMINED** (missing kinds: fit, pinch, assembly, print)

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
