# carmount round 4b (2026-12-02)

Paper ESTIMATES: worst of 13 cars (walls 401–584), 60 °C, need ≥ 2.0. Proofs `proofs/r4b_checks.*`; images `img/`. Colours: PVC white, carbon black, steel grey, **new PETG orange**, car tan, chair blue.

## Seat out, side-to-side PVC (D-cm-011): FAIL
In a hard stop, the rear pipe is pulled **up 2 × 1,062 N** at mid-span (the bolts are 90 mm apart). At 2× it needs 530 N·m; 20 mm PVC carries 12.5. A 3rd pipe removes only 70 N, and the ledge extensions shorten the span by only ~50 mm.

| variant | 850 N | fwd | hard stop |
|---|---|---|---|
| PVC 20×2, 2 pipes | 0.25 | 0.15 | **0.04** |
| PVC, 3 pipes + ledge | 0.23 | 0.16 | 0.05 |
| ½" sch40, 3 + ledge | 0.33 | 0.23 | 0.07 |
| + carbon 8 | 0.51 | 0.35 | 0.10 |
| + dowel 16 | 0.44 | 0.30 | 0.09 |
| + 2 × carbon 8 bonded | 1.76 | 1.22 | **0.36** |
| steel 30×30×3 | 12.4 | 7.4 | **2.12** |

**Wall brackets fail too.** Each end puts 1,118 N into the 2.5 mm wall. The back face of a blow-moulded wall can't be reached, so per D-cm-014 that means self-tapping screws: 4 give **0.45×**, and 18 would be needed. A ledge foot (2 × M5 + nut) holds the uplift at 2.12× but the forward load at only 0.71×.

**Minimum fix:** keep round 4's front-to-back steel 20×20×2 on ledge shoes (2.41×, ~0.8 kg). Side-to-side would need 30×30×3 steel (~2.8 kg) and still has no end support for the forward load.

## Seat in, no tubes: PASS at the chair
Each bolt gets a PETG **spool**: a Ø40 boss in a hole-saw hole through the seat skin, a 60×60×14 plate underneath, and an M6 with a nut and Ø20 washer. The corner pads stay.
- Forward: **2.86×** (control, bare bolts: 0.43×). All 4 bosses must share the load; with only 2, it is 1.43×.
- Uplift: punching 2.82×, plate 3.28×, washer 2.20× (controls: Ø20 washer 0.74×, 8 mm plate 1.07×).
- The seat must come out to fit the spools. Moulded-in seats are UNDETERMINED.
- **New:** the car seat itself must hold ~**1.1 kN** at its rear fixings. (Round 4's tubes too.) Self-tapping screws need **11**; 2 × M5 + nut under the ledge give 4.1×, if a nut can be reached there. Check on the Jeep.

**Controls:** round 4 reproduced (0.25 / 0.05), the 10× load is red, steel over a short span is green, and every seat-in control is red. **Not run:** CAD, pinch, print.
