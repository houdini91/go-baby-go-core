# carmount round 4c: seat-out side-to-side (2026-12-02)

Paper ESTIMATES (no CAD), hot, 13 cars 401–584 mm, need ≥ 2.0. Proofs in `proofs/r4c_checks.*`, sketches in `img/`.

## Physics
Beam moment = load × distance from the end support.
- Printed pads at x ±150 take all DOWN load near the ends.
- Rear-bolt uplift (x ±45) reaches x ±150 only via a **steel bridge**.
- Ladder links alone: uplift 2,124 → 1,615 N only.
- The front beam governs (987 N down + 350 N forward per side).

## Hard-stop margin, widest car
| layout | PVC | PVC+2CF | 20×20×2 | 40×20×2 | 30×30×3 |
|---|---|---|---|---|---|
| 1 ladder | .05 | .33 | .58 | 1.44 | 1.97 |
| 1+ pads | .06 | .36 | .65 | 1.57 | **2.18** |
| 2 pads+bridge | .08 | .59 | .87 | **2.02** | 2.93 |
| 3a rear floor ties | .07 | .40 | .74 | 1.78 | 2.51 |
| 3b ties+toe-stop | (850 N: .44) | **3.37** | 6.55 | – | – |
| 4 three beams | .06 | .40 | .70 | 1.77 | 2.36 |

- **Plain PVC fails in every layout.** Even fully tied down, it would need 3–9 pipes.
- **20×20×2 never passes** (best 1.05).

## Aluminium follow-up (`proofs/r4c_alu.*`)
Allowable = yield (6061-T6 240, 6063-T5 145 MPa); sag = static 850 N at the pads, widest car.
- **All 6063-T5 fail** (best 1.33). **Layout C fails with any Al** (best 1.64).
- B passes only with **6061-T6 30×30×2 (2.21×)** or 40×20×2 (2.06×).
- Lightest pass: front 30×30×2 + rear/bridge round 30×2, 0.75 kg (mixed profiles).

| B, 401–584 mm | hard stop | steel kg | sag mm |
|---|---|---|---|
| **Al 6061-T6 30×30×2** | 2.21–5.17 | **0.64–0.86** | 0.50 |
| steel 40×20×2 | 2.02–4.39 | 1.87–2.51 | 0.11 |

**New pick: B in 6061-T6 30×30×2**, one profile, ~1.6 kg lighter than steel. The alloy must be **verified 6061-T6**: 6063 is common on AliExpress and fails.

## Steel B (earlier pick)
- 2 × **40×20×2 rectangular steel tube**, 40 mm upright, at y −80 and +100.
- A 300 mm rear bridge in the same tube.
- 2 printed links, 40×36 (2.38×).
- 4 pads and 4 end shoes.
- Hard stop **2.02× (584) to 4.39× (401)**. 850 N ≥ 18×, forward ≥ 3.8×.
- Steel 1.9–2.5 kg.

**Runner-up C:** 2 × 30×30×3, no bridge. 2.18–3.54×, 1.9–2.9 kg, fewest parts.

**PVC + carbon** passes only with 3b (0.36 kg): floor ties 808 N each, toe-stops 1.4 kN forward + 2.4 kN down. Floor capacity **UNDETERMINED**; check on the Jeep.

## Fixings, per end of B (D-cm-014)
Loads: rear uplift 860 N, front down 987 N, forward 350 N.
- **Self-tapping screws only: FAIL.** It needs 17 per end; 4 give 0.48×.
- Split:
  - ledge shoe in compression: 5.78× (ledge ESTIMATE);
  - 2 × M5 + nut + bar for uplift: 2.62×;
  - printed Ø40 boss in a hole-saw wall hole, forward: 2.86×.
- Wall only: 3 bosses per end.

## Controls
- **Round 4b reproduced:** PVC 0.043 (0.04); LC1 1.89 (1.89).
- **Red as required:** 10× load 0.37, 40×30 link 1.66, 20×20 front beam 0.87, one self-tapping screw 0.58.
- **Green as required:** the short-span control, 8.71.

Al controls: steel B reproduced (2.02/3.69), 6063 20×20 red (0.53), sag formula exact.

**Not run:** CAD, pinch, print, chair-base strength. The 2.02 is thin.
