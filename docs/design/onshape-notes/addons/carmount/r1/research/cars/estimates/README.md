# Cockpit ESTIMATES for 13 ride-ons (car-mount r1)

Every number here is an ESTIMATE. None of them is a measurement. Units are inches in `estimates.json` and mm in the STLs.

Each value has a status:
- `ESTIMATE_PHOTO`: pixel picks made by eye on one product photo or manual drawing, scaled by a published overall L or W. Perspective is not corrected. The URL is in `src`. The annotated image is in `annot/`.
- `ESTIMATE_LISTING`: a published seat or backrest number, used directly as the rear wall height.
- `ESTIMATE_ANALOGY`: no usable photo was found in the time box. These use class ratios (sports/suv, jeep/truck, utv/buggy) calibrated on the 3 photo-scaled cars. Treat them as placeholders.

## Photo-scaled sources (annot/)
| image | scaled by | what it gave |
|---|---|---|
| dune_side.png (Target GUEST_66cd55bd…) | overall D 51.18 in | seat/floor/side-wall/headrest heights, rear wall→dash 26.8 in |
| dune_front.png (Target GUEST_f1102e67…) | overall W 29.72 in | inner wall-to-wall width 18.75 in (→19.5 after the depth correction) |
| jeep_back.png (BCK85 manual p.10 BACK VIEW) | overall W 30.5 in | tub outer width 24.2 in, tub top 14.7 in above ground |
| cla_side.png (Costway CLA45 "rocking mode" side view) | overall L 43.3 in | cockpit rim 16.3 in, seat-back top 18.8 in, sill 3.3 in, dash→seat back 20.3 in |

Scale cross-checks disagree. The Dune tyre comes out at 14.1 in and the Jeep drawing tyre at 10.1 in, so the scale error is about ±10–15% on top of the ± values.

## Seat removed
No photo of a seat-removed recess with a known scale was found. The opening and ledge values are placeholders: opening = cockpit width − 2 in, ledge 0.75 ± 0.5 in. The `*_without_seat.stl` files only show where a ledge would sit.

## Battery (from cars.json manuals)
- Front/hood: PW Jeep Wrangler (and Barbie Jeep, assumed), PW Lightning McQueen 12V, Peg Perego Gator XUV, Peg Perego RZR 900.
- Rear: PW Dune Racer (battery door at the back end).
- Under the seat: PW KFX and Lil' McQueen 6V (not in this set), and the Costway TY327424.
- Unknown: the generic/licensed imports.

The earlier finding ("mostly front") holds for the Power Wheels and Peg Perego cars only. It does NOT hold for the Dune Racer or the cheap imports.

## Meshes
- `stl/<id>_with_seat.stl` and `stl/<id>_without_seat.stl`: box shells (floor, side walls, rear wall, dash end, seat block or ledge ring). Walls are 0.4 in thick.
- Origin: x = car centreline, y = 0 at the rear-wall front face (+y toward the dash), z = 0 at the cockpit floor. Units are mm.
- `contact_sheet.png` shows all 13 "with seat" shells.
- Rebuild with `measure.py`, then `build.py`. Both need the scratchpad downloads, so they are kept for provenance only.
