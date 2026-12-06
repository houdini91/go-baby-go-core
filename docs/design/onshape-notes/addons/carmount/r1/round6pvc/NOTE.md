# carmount 6pvc: seat-out PVC at real 12 V speeds

Paper ESTIMATES, hot, 13 cars, need ≥ 2× (`r6pvc_checks.log`).

**Speeds.** Power Wheels: 4 / 8 km/h with a lockout ([Mattel](https://shop.mattel.com/products/power-wheels-jeep-wrangler-bck85)). Gator: 3.6 / 7.2 km/h ([Bass Pro](https://www.basspro.com/shop/en/peg-perego-john-deere-gator-xuv-550-battery-powered-vehicle-for-kids)). Remote-control cars: 3–5 km/h ([Costway](https://www.bestbuy.com/product/costway-ride-on-car-licensed-mercedes-amg-gt3-kids-car-with-remote-control-3-speeds-black/J9VXH3P729/sku/10553767)).

**Stop.** Assumed 4.6 cm (plastic nose, tyres, mount flex; not measured), so 8 km/h gives 5.5 g. A 2.5 cm stop would give 10 g.

**Why free-span fails.** Wall-to-wall, the chair pushes 140–240 mm from a support. Put a support beside each bolt and the pipe is only squeezed; the load goes to whatever holds that support down.

| km/h (g) | free-span 40×3 | feet + bridge 40×3 / 40×2.4 / 32×2.4 | screwed sleds: 40×3 pipe / screws per sled | seat shell: screws to car |
|---|---|---|---|---|
| 8 (5.5) | 0.59 | 0.66 / 0.55 / 0.34 | 1.61 / 14 | 11 (or M5 bar 2.04×) |
| 6 (3.1) | 0.95 | 1.17 / 0.98 / 0.60 | 2.84 / 8 | 5 |
| 5 (2.1) | 1.26 | 1.67 / 1.40 / 0.86 | 4.07 / 6 | 3 |
| 4 (1.4) | 1.71 | **2.59 / 2.17** / 1.33 | 5.95 / 4 | 2 |

## Answer per speed (all 13 cars)
- **8 km/h:** no PVC pipe layout passes.
  - Only the cut-down seat shell passes (spools ≥ 2.20×; M5 bar or 11 screws to the car). Else aluminium.
- **5–6 km/h:**
  - seat shell plus 3–5 screws; or
  - 40×3 PVC (0.55 kg) on screwed sleds: feet at x 80–120, 6–8 screws each. Floor strength is UNDETERMINED.
- **4 km/h, lockout on:** 40×3 or 40×2.4 PVC (0.55 / 0.45 kg) on plain feet at x 60–150.
  - Bridge: printed PETG (3.46×) or PVC (3.51×).
  - Wall ends: 220 N uplift each, so an M5 bar or 3 screws.
- **Pipe on the floor:** needs cradles (flat floor 0.21×; cradled 40×3 1.33–3.78×). Creep negligible.

**Controls.**
- r4c PVC 40 reproduced: 0.59.
- Red as expected: feet take no uplift; one screw 0.26×; bare M6 0.43×.
