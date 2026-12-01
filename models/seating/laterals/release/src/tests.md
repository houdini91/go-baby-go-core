## Test plan

Print and test the coupon (GBG-SP-CPN-r5c) **before** any production part. Then test the first full set before a child uses it.
Sources: `PRINT_GUIDE.md` (coupon tests), `ROUND5_PLAN.md` (5c tests T1, T2, T11, T12; §5), `viewer/review_r5c/cad/STATE.md` and
`viewer/review_r5c/cad/l47/forces/` (forces of the lane 47 build), `viewer/review_r5c/ACCEPTANCE.md` lanes 53 and 61, `viewer/review_r5c/cad/l59b/progress.txt` (C2 press with the springs at t' -28.2), `DECISIONS.md` D-sp-022 (S2 / S3 spring updates).

### Before printing: weigh 2 stock springs

The 2-spring oval button passes the force rules only within about -1.5 / +2 % of the nominal spring rate (D-sp-022, S2), so check
the springs before any part is printed.

| # | Test | How | Pass |
|---|---|---|---|
| 0 | Spring weigh | Take 2 springs from the Lee CI 012EG 13 M stock. Stand each on a kitchen scale and press it down with a flat plate to **14.3 mm** (a 14.3 mm spacer next to the spring stops the plate) | About 1.9 N each (model: 0.061 N/mm x (44.45 - 14.3) = 1.84 N, about 188 g on the scale, at the nominal rate): [CHECK after final CAD: the pass band for the C2 layout (springs at t' -28.2); S2's -1.5 / +2 % was worked out for the lane 47 oval]. Outside the band: do not print; report it (the button layout needs a re-check) |

### Coupon tests (before production parts)

| # | Test | How | Pass |
|---|---|---|---|
| 1 | C-SPR spring rate | Spring fixture, stop sleeves L 16.5 (bolt) / L 14.3 (button): F = k (44.45 - L) on a kitchen scale | k 0.055-0.067 N/mm (Lee ±10 %); for the button springs see test 0 |
| 2 | Clearance ladders | Plug P, bands B, bolt channel C (0.10 / 0.15 / 0.20), pocket front K (0.15 / 0.20 / 0.30), web slot W (0.2 / 0.3 / 0.4) | The tightest gauge that slides freely sets each value |
| 3 | C-PRESS press force | Thumb at the cap's centre and at both ends of the cap in t' and in z; dry, then with dry PTFE | ≤ 12 N target. Model, C2 as built (l59b, button springs at t' -28.2): about **13.2 N at the worst point at mu 0.2** (axial; accepted band 12.3-13.3 N, deviation 8), about 18 N at mu 0.3. Record the measured value; PTFE if dry is above 12 N |
| 4 | Insertion | Blind one-hand push-in through the full stroke | ≤ 25 N, no binding (model 4.4 N at mu 0.3) |
| 5 | C-RET / C-RELATCH | Let go from every point of the stroke | The button returns and the bolt re-latches by itself (model, C2: return ≥ 4.07 N, re-latch 1.68 N) |
| 6 | Wobble | Plug in the socket slice, 20 N rock at 60 mm, with the ladder gauges | Target ≤ 0.5 mm; CAD gives about 0.9 (Deviations): pick the clearances from the ladders |
| 7 | C-HOOK | 500 connects at room temperature, then 24 h at 60 °C with the pair in, kit off | No whitening or set at the trim ring's 2 snap legs and the up-stop; the ring still flush when connected |
| 8 | C-PULL | A full printed carrier (not the coupon plug end) in a printed wing, latched, static pins OUT, pulled at a pad corner sideways to the 348 N fuse load | The carrier does not crack before the carbon fuse |

### Before use (the first full set)

| # | Test | Pass |
|---|---|---|
| 5c.T1 | Load test: 600 N, or 300 N at 60 °C, on the fitted kit (wing reprint + carrier) | No crack or creep at the tenon root, the plug, the bolt pocket (ROUND5_PLAN 5c.T1, read for the Concept A parts) |
| 5c.T2 | 300 N on the pad's front-top corner; 100 N pull at the front edge | No failure; screws not loaded |
| 5c.T11 | Clip ring retention; cover wrap | As ROUND5_PLAN 5.8 |
| 5c.T12 | Real-child fit with the PT/OT (after the first set) | Pad top 25-50 mm below the armpit, comfortable, thumb room in the car |
