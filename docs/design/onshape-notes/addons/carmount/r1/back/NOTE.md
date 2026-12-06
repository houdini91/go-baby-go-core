# carmount r1 / back: back fastening (2026-12-02)

Paper check: cars, PP and stiffness are ESTIMATES; the parts are concept outlines. Scripts: `work/`.

## Finding
The seat-back rim sits at chair z 149–373 (seat in) and 101–231 (seat out). A screw straight through z231 lands on the seat back in only 3/13 cars at 0°, and 0/13 seat out. So the fastener goes just below the rim, through a plate.

At tilt, the gap below the rim is d·tanθ. At d 40 that is 7 / 15 / 23 mm at 10 / 20 / 30°.

## Recommendation: (a) plate + wedge with a cleat, fixed by self-tapping screws
- **Plate**, one size for all cars (PETG 4 mm, about 45 g). It bolts to the chair through z231 and z296 with 4 × M5×30 and captive nuts. Low rims add an extension down to z45 (keyed + M5).
- **Wedge, one per angle** (pad at 0°; 8–30 g):
  - its lip sits on the rim top;
  - a vertical pocket takes the plate's tooth (the cleat);
  - 3 × 4.5 mm self-tapping screws hold it, PT-type or stock wood screws, with a 3.2 mm pilot;
  - foam tape takes up unevenness (install aid).
- **Install** (`install_steps.png`), all from the front:
  1. Hook the wedge onto the plate.
  2. Place the chair; the tape tacks the wedge in place.
  3. Lift the chair out and screw the wedge.
  4. Lower the chair (the cleat engages) and fit the bottom bolts.
- **Coverage:**
  - seat out: 13/13 at every angle;
  - seat in: 13/13 at 0–10°, 12/13 at 20°, 10/13 at 30°. Misses: tall backs; tilt those seat-out.
- **Runner-up: (b) M5 well nuts** in place of the screws. Stronger and removable, but need about 16 mm behind the skin: use them only where a probe confirms it.

## Loads (round-4 split; worst car and stiffness)
| wobble 50 N | braking 0.5 g | sideways | hard stop 1.4 kN |
|---|---|---|---|
| 85 N | 73 N | 70 N | 879 N |

## Candidates (margins at 60 °C)
| | pull N | wobble | brake | hard stop | blind? |
|---|---|---|---|---|---|
| **a** screws ×3 | 265 | **3.1** | 3.6 | 0.30 | yes |
| **b** well nuts ×2 | 400 | 4.7 | 5.5 | 0.45 | needs 16 mm |
| **c** push rivets ×3 | 117 | **1.4 FAIL** | 1.6 | 0.13 | needs 10 mm |
| **d** zip tie | 250 | 3.0 | 3.4 | 0.28 | **no** (can't fish the tip back out) |
| **e** VHB | 0 | — | — | — | install aid only |

Sources:
- (a) ESTIMATE from thread strip at 5 MPa hot (no thin-PP data, [Covestro](https://solutions.covestro.com/-/media/covestro/solution-center/whitepapers/self-tapping-screws-for-thermoplastics.pdf)).
- (b) No supplier pull-out figure ([Lawson](https://www.lawsonproducts.com/products/universal-neoprene-captive-brass-well-nut-m5-0-8-p80725)); 200 N per nut assumed.
- (c) [Essentra](https://www.essentracomponents.com/en-gb/news/solutions/fastening-components/nylon-fasteners-rivets-how-environmental-factors-impact-extraction-force): 49 / 78 / 245 N.
- (e) [3M](https://www.3m.com/3M/en_US/bonding-and-assembly-us/applications/material-bonding/lse-plastics/): PP needs LSE tape or a primer.

Under the hard stop the back acts as a fuse: round 4's bottom holds it alone at ≥ 2.20.

## Open (owner)
1. At 0° the chair sits 7 mm forward of flush.
2. The screw tips end ≤ 3 mm behind the skin, where nobody can reach.
3. A pull-out coupon on the real seat back.
4. Not run: clash, cleat strength, print, and the gap to the headrest lens.
