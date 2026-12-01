## Test plan

Print and test the coupon (GBG-SP-CPN-r5c) **before** any production part. Then test the first full set before a child uses it.
Sources: `PRINT_GUIDE.md` (coupon tests), `ROUND5_PLAN.md` (5c tests T1, T2, T11, T12; §5), `viewer/review_r5c/cad/STATE.md` and
`viewer/review_r5c/cad/l47/forces/` (forces of the lane 47 build), `viewer/review_r5c/ACCEPTANCE.md` lanes 53 and 61, `viewer/review_r5c/cad/l62/checks/forces/` (final forces with the sorted springs), `DECISIONS.md` D-sp-022 (S2 / S3 spring updates).

### Before printing the kit: sort every spring (test 0)

The spring (304 stainless 0.30 x OD 5 x 45, AliExpress, 100 bought) has no published rate, and the button's force rules hold only
within about ±5 % of the design rate (lane 62 / l62s). So every spring is weighed, and only the ones inside the band are used.

| # | Test | How | Pass |
|---|---|---|---|
| 0 | Spring sort | Print the coupon's rate tester first (stop sleeves L 16.2 / L 14.3). Tare the kitchen scale with the tester on it; put a spring in and press the plate down until it stops on the **14.3 mm** sleeve. Read the scale | **Keep 167-184 g** (1.64-1.81 N; k 0.0533-0.0589 N/mm, F = k (45.0 - 14.3)). Bag the keepers by 5 g; the 3 springs of one carrier come from one bag. Reject the rest. If most springs miss the band on the same side, stop and re-tune the FS from the measured rate (PRINT_GUIDE §2) |

### Coupon tests (before production parts)

| # | Test | How | Pass |
|---|---|---|---|
| 1 | C-SPR spring rate | Rate tester, stop sleeves L 16.2 (bolt) / L 14.3 (button): F = k (45.0 - L) on a kitchen scale | k 0.0533-0.0589 N/mm: 1.64-1.81 N at L 14.3, 1.53-1.70 N at L 16.2 (the test 0 band) |
| 2 | Clearance ladders | Plug P, bands B, bolt channel C (0.10 / 0.15 / 0.20), pocket front K (0.15 / 0.20 / 0.30), web slot W (0.2 / 0.3 / 0.4) | The tightest gauge that slides freely sets each value |
| 3 | C-PRESS press force | Thumb at the cap's centre and at both ends of the cap in t' and in z; dry, then with dry PTFE | ≤ 12 N target. Model, final build (lane 62, sorted springs): **11.76-13.0 N at the worst point at mu 0.2** (accepted deviation 8), 16.6-18.4 N at mu 0.3. Record the measured value; PTFE if dry is above 12 N |
| 4 | Insertion | Blind one-hand push-in through the full stroke | ≤ 25 N, no binding (model 4.4 N at mu 0.3) |
| 5 | C-RET / C-RELATCH | Let go from every point of the stroke | The button returns and the bolt re-latches by itself (model, lane 62: return ≥ 3.45 N, re-latch 1.50-1.67 N) |
| 6 | Wobble | Plug in the socket slice, 20 N rock at 60 mm, with the ladder gauges | Target ≤ 0.5 mm; CAD gives about 0.9 (Deviations): pick the clearances from the ladders |
| 7a | Button cap-front ledge | Look at the coupon's button: the 2 mm ledge on the cap front printed as a cantilever with no support | Flat and clean, no droop that the trim ring can catch (accepted deviation 16); else print the buttons with a support there |
| 7 | C-HOOK | 500 connects at room temperature, then 24 h at 60 °C with the pair in, kit off | No whitening or set at the trim ring's 2 snap legs and the up-stop; the ring still flush when connected |
| 8 | C-PULL | A full printed carrier (not the coupon plug end) in a printed wing, latched, static pins OUT, pulled at a pad corner sideways to the 348 N fuse load | The carrier does not crack before the carbon fuse |

### Before use (the first full set)

| # | Test | Pass |
|---|---|---|
| 5c.T1 | Load test: 600 N, or 300 N at 60 °C, on the fitted kit (wing reprint + carrier) | No crack or creep at the tenon root, the plug, the bolt pocket (ROUND5_PLAN 5c.T1, read for the Concept A parts) |
| 5c.T2 | 300 N on the pad's front-top corner; 100 N pull at the front edge | No failure; screws not loaded |
| 5c.T11 | Clip ring retention; cover wrap | As ROUND5_PLAN 5.8 |
| 5c.T12 | Real-child fit with the PT/OT (after the first set) | Pad top 25-50 mm below the armpit, comfortable, thumb room in the car |
