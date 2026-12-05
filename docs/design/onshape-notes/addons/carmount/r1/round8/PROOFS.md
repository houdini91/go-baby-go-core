# carmount round 8: gate-3 proofs, "Runner + Spine" (D-cm-033/034/035/036), 2026-12-03

Concept meshes: smooth SDF parts (`work/kit8.py`), the real l62 chair, and the ESTIMATE car shells S (CLA45, 203 mm seat) and M (Jeep). Paper strength uses the mech conventions (hot 60 °C, ≥ 2×).
Tools:
- `work/strength8.py`
- `work/checks11.py`, which wraps the skill's `probe.py` and `printcheck.py`
- `work/sections11.py`, `work/bom11.py`
Every check runs a negative control. Raw output: `work/strength8.json`, `work/checks11.json`, `work/checks/*.log`, `work/coverage11.json`, `work/bom11.json`.

| check | result | control (must be red) | verdict |
|---|---|---|---|
| Overhang strength (chin bending + rear spool punching/plate) | o max at 2×: 0° 70, 10° 64, 20° 66, 30° 76 mm. At 0°, o 66: chin 2.23×, punching 2.09× | flat 14 mm runner at o 44: 0.20×; rear anchor at L 100: 1.74× | PASS for o ≤ 66 (10°: ≤ 64) |
| Joints: chair counterbore (+1 mm) / nut shear-out / spool bolt through the runner / pill key / front lock | 2.06 / 2.13 / 2.40 / 2.17 / 3.15× | (in the families above) | PASS |
| Back stack, foot screws (88 N self-tapper, ESTIMATE) | 4 screws: D ≤ 44 (2.15×). 6 screws: D ≤ 66 (2.22×). Conservative reading (85 N up and out at once): 4 screws only to D 11 | 60 mm foot at D 66: 1.17× | PASS with 6 screws for 55–66; conservative reading open (coupon) |
| Clash 0° / 30° (Jeep on the seat; short seat at o ≈ 66; deepest stack) | 30° Jeep: 0. Other cases: key ↔ rail lining 3.7 mm³ (0.3 sliding fit at the 0.45 mesh); runner ↔ seat 24.6 mm³ (short seat, o 66, seat-front curl) | runner 2 mm into the chair: 6,927 mm³ | PASS within mesh noise, except the seat-curl touch (ESTIMATE seat) |
| Gaps (< 5.5 or ≥ 12) | chin to seat front 0.5–1.9; runner to seat 2.5; foot lobes to chair 12 (key ≥ 12); foot to seat back 0; rail 0.3; zip slots 4.5; lock slot 5.0 | page-10 4 mm key: lobe gap 9 | PASS |
| Flush heads | chair M6 −0.1; spool M6 −0.3; front lock 0; stack/tack −6; foot −0.5 | page-10 counterbore: +0.9 | PASS |
| Trap, lock slot (chair alone) | 12.0 mm deep = the empty 12 mm slider channel (the captive slider is not modelled) | 7.5 slot: 13.5 | OPEN: re-probe with the slider |
| Trap, rail (chair alone) | 13.2 mm: the dovetail undercut pockets | 7.5 slot: 15.6 | FAIL: shallower lips or a filler strip in CAD |
| Trap, key front / runner nut slot (kit left in the car) | not run (tool argument error, time-boxed) | – | OPEN |
| Pinch S1 (lower the chair) / S2 (slide-on stack) | S1 failed on the earlier pill-key build at the runner edges (H22 motion). S2 is now a slide-down (D-cm-036) and was not re-run | – | OPEN |
| Print (earlier run) | spool PASS (15 mm²). Runners 0°: 0 unsupported, 213–217 mm² overhang. 30° runner: 841 mm² and 2 window roofs. Key 132, layer 87, foot 81 mm² (small features: key flanks, hole mouths) | 14×14 shelf: red on every part | FAIL against the 50 mm² latch rule; open for CAD |
| Edge radius audit | estimator calibrates R1.5 → 1.41 and sharp → 0.69, but R6 reads 4.5. Parts read 0.4–0.8 at small features (hole mouths, teardrop tips) | sharp box: red | UNDETERMINED at concept-mesh fidelity; R1.5 probe in CAD |

Coverage (fwd = mm past the thinnest spine), from `coverage11.json`:
- Jeep and Dune Racer: 0–70 mm at every angle.
- Short seat: 0° 0–40 mm; 10–30° 0–10/20 mm. Tilt alone already pushes the chair about 46–65 mm past the edge.
- Not covered: stacks over 66 + 5.5 mm. On short seats at 20–30°, the front spool lands on the seat-front curl.
