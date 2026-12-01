# l62s: can the latch spring come from AliExpress? (2026-12-01, local only: no Onshape, no MCP, nothing bought)

## Verdict: NO at ±15 %. Keep Lee CI 012EG 13 M.

The ±15 % rule fails for every spring, Lee's included. That comes from the mechanism, not from where the spring is bought.
Press (≤ 13.3 N at μ .2) and re-latch (≥ 1.5 N at μ .3) are both driven mostly by the bolt spring, so their ratio is fixed by the latch
geometry. Raising the rate raises the press, and lowering it loses the re-latch. The usable rate band is about **±5 % wide** (Lee at the
current LB 16.5: −10.5 % / +0.8 %; the FS comment's "−1.5 / +2 %" is older). Raising the button-spring room by 5 mm only moves
press@+15 % from 15.5 to 15.0 N (`proofs/sens.log`). So:

- **Lee** is acceptable because its catalogue rate is known (0.061) and the BOM already sorts by weight at 14.3 mm (188 g ± a few %).
- **AliExpress**: no listing publishes the coil count or the rate (checked: 1005005402501364, 1005009278595597, and the
  0.3 mm stainless search results; OD steps are 5 / 6 only, with no 5.5). Rate = G d⁴ / (8 D³ n) ∝ 1/n, so the rate is unknown to ±40 % or more.
  In this geometry only **one coil count works, even with ±5 % sorting**: 304SS 0.3 × OD 5 × 45 with **n_active 11.5–12.5**
  (k 0.054–0.059 N/mm). Carbon-steel ("steel", the Choice listing) has no window: the coil count that gives the rate goes solid
  in the button (solid > 4.4 mm). OD 6 has no window either: it needs about 6 coils over 45 mm (`proofs/sweep.log`).

## Forces (forces.py + the l59b spec `proofs/forces_S.py`; reproduces l59b r3: 13.20 / 3.88 / 1.675 exactly; μ0 validation 0.0 and both controls red on every run)

Targets: press μ .2 ≤ 13.3 N · return ≥ 1.5 · re-latch ≥ 1.5 · solid margin ≥ 1.0 mm.

| spring | LB / BI | rate × | k N/mm | press μ .2 | return | re-latch | solid margin | verdict |
|---|---|---|---|---|---|---|---|---|
| Lee (as built) | 16.5 / 14.3 | 0.85 | 0.0519 | 11.22 | 3.30 | **1.42** | 1.39 | FAIL |
| | | 0.95 | 0.0580 | 12.54 | 3.68 | 1.59 | 1.39 | pass |
| | | 1.00 | 0.0610 | 13.20 | 3.88 | 1.68 | 1.39 | pass |
| | | 1.05 | 0.0641 | **13.86** | 4.07 | 1.76 | 1.39 | FAIL |
| | | 1.15 | 0.0701 | **15.18** | 4.46 | 1.93 | 1.39 | FAIL |
| Lee, LB re-tuned for −15 % | 14.9 / 14.3 | 0.85 / 1.0 / 1.15 | | 11.56 / **13.60** / **15.64** | 3.30 / 3.88 / 4.46 | 1.50 / 1.77 / 2.04 | 1.39 | FAIL |
| AE 304SS 0.3×5×45, n 12 (ESTIMATE) | 16.2 / 14.3 | 0.85 | 0.0477 | 10.53 | 3.08 | **1.34** | 1.20 | FAIL |
| | | 0.95 | 0.0533 | 11.76 | 3.45 | 1.50 | 1.20 | pass |
| | | 1.00 | 0.0561 | 12.38 | 3.63 | 1.59 | 1.20 | pass |
| | | 1.05 | 0.0589 | 13.00 | 3.81 | 1.67 | 1.20 | pass |
| | | 1.15 | 0.0645 | **14.24** | 4.17 | 1.83 | 1.20 | FAIL |
| AE steel 0.3×5×45, n 13.5 (ESTIMATE) | 13.6 / 14.3 | 0.85 / 1.0 / 1.15 | 0.0571 nom | 11.23 / 13.22 / **15.20** | 3.14 / 3.69 / 4.25 | 1.49 / 1.76 / 2.03 | **0.05** | FAIL |

Logs: `proofs/final_*.log`. Best possible press@+15 % for any 0.3 mm spring (OD 5 / 6, L0 45 / 50, n 6–24, both materials) is 15.4 N (`proofs/sweep.log`).

## If the owner still wants to try AliExpress (contingency, NOT recommended)

- Listing: https://www.aliexpress.com/item/1005009278595597.html, "304 Stainless Steel OD:1.6mm-7mm … Wire Dia:0.3mm … Length:5mm-50mm"
  (4.9★, 21 reviews, 211 sold, US $1.15 / 10 on 2026-12-01). Variant: **Length 45mm · Wire Diameter 0.3mm-10Pcs · Outer Diameter 5.0mm**.
  Per-variant stock was not checked. Not added to the cart.
- Step 1: buy **1 pack (10)** first. Count the coils and weigh-test 5 springs in the fixture (L 14.3). Go on only if n_active is 11.5–12.5,
  the measured k is 0.0533–0.0589 N/mm (F at 14.3 = 1.64–1.81 N, 167–184 g), and the solid length is ≤ 4.4 mm.
- Step 2: order 34 needed (24 kit + 10 coupon) ÷ the step-1 in-band yield, plus 30 % spares. At least **6 packs = 60**; 10 packs if the yield is below 70 %.
- Step 3: apply `fs_l62s_contingency.patch` (below) and sort every spring to 0.0533–0.0589 N/mm (167–184 g at 14.3). If the batch centre is off,
  re-tune `BSPR[2]` from the measured k (LB = 45 − 1.535 / k_min_sorted, within 15.0–17.4); the button stays at 14.3.
- BOM line (replacement, contingency only):
  `GBG-SP-SP-r5c spring, 304 stainless 0.30 x OD 5.0 x L0 45, closed ends; AliExpress 1005009278595597 (45mm / 0.3mm-10Pcs / 5.0mm);
  qty 34 (24 kit + 10 coupon) + spares, SORTED to k 0.0533–0.0589 N/mm (167–184 g at L 14.3 in the fixture); 3 per carrier (bolt at 16.2, 2 buttons at 14.3)`

## The patch (`fs_l62s_contingency.patch`, against FS sha1 9ecc4f63, `git apply --check` OK; NOT applied, the l62d lane owns the FS)

| constant | now (Lee) | l62s | why |
|---|---|---|---|
| SPR_B / SPR_ID | [5.54, 0.30, 44.45, 0.061] / 4.93 | [5.0, 0.30, 45.0, 0.0561] / 4.4 | spring data (reference tubes, fixture post auto 3.8) |
| SPR_BORE (bolt bore r) | 3.05 (Ø6.1) | 2.8 (Ø5.6) | OD + 0.6, the same clearance as before |
| BSP_BORE (button bore r) | 3.1 (Ø6.2) | 2.8 (Ø5.6) | the same; the lugs get 0.3 narrower in z (inside, invisible) |
| SPR_GRIP r | 2.66 (Ø5.32) | 2.39 (Ø4.78) | 0.22 end-coil interference, as before |
| BSP_PIN r / BPOST r | 2.2 / 2.2 (Ø4.4) | 1.9 / 1.9 (Ø3.8) | ID 4.4 − 0.6 |
| BSPR[2] (bolt bore top) | 21.08 (LB 16.5) | 20.78 (LB 16.2) | re-latch 1.50 at the sorted low end |
| BSP_INST | 14.3 | 14.3 (no room: lug roof 1.0, 0.3 under the ring; seat 1.25 over D3b) | |
| SPR_STOPS | [16.5, 14.3] | [16.2, 14.3] | fixture sleeves |
| nameSprings | Lee … | 304SS 0.30 x OD 5.0 x 45 | part names |

Nothing outside the carrier changes. If applied, re-run the clash / drop-in checks on the lugs and pins (smaller only).
