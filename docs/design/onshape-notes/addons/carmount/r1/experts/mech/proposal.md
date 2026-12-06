# carmount r1, MECH expert proposal

Pick: **A, rail deck + tilt wedge pairs + rim back link**. Runner-up: **B, CG-centred rocker saddle + one ball-lock pin**.
Numbers: `work/nums.py`, `work/strength_A.json` (strength.py PASS, control red). Sketches: `sketches.html` (S/M/L cars, seat in/out, 4 poses).
The chair outline comes from the measured chair_facts numbers. It is not a traced section. Car interiors are ESTIMATES (the estimates/ folder is still empty).

## 1. Ruled out before drawing
| idea | number that killed it |
|---|---|
| Pivot + pin plate at R70 (offshelf §2) | The forward hit gives a 302–377 N·m moment (1.4 kN at CG 216–269 above the deck). That puts 5.4 kN on the pins, 2.7 kN per side. A Ø6 pin in 12 mm PETG bears at 37 MPa against the 25 MPa limit. The pin would also carry load, which breaks the "pins only lock" rule. |
| 20 mm PVC cross rails (mode B) | Span 320/410/520 with 2 × 212 N at x ±45: 53/73/98 MPa in the PVC (W 464 mm³) against ~45 MPa. The same span in 2020 aluminium: 35/48/65 MPa, 2.2× on 6063-T5 at worst. **This justifies the 2020.** |
| Tilt pivot through the X1 Ø6 channel with outboard brackets | Needs the 330 mm chair + 2 × ≥10 mm brackets = ≥350 mm, but single seats are 320–410. Fails in small cars. |
| Keeping the chair against the wall while it tilts back | Not possible. Tilting about the rear-bottom edge pushes the back into the wall, so the chair must move forward. At 30° that is **92 / 135 / 159 / 190 mm** for a wall 150 / 220 / 260 / 310 high (10°: 27–56; 20°: 57–117). Every concept loses this much leg room at 30°. |
| Rivet nuts, well nuts, toggle clamps or straps as the primary hold | Rivet nuts spin in PE, well nuts are secondary-only (offshelf §3), and the rest are friction-only joints, which the rules forbid. |

## 2A. Recommended: rail deck + wedge pairs + rim back link (0 springs, 0 moving parts)
**How it works**
1. Two 2020 rails run side to side, at y ≈ ±60 under the chair.
2. **End feet** (PETG, an L shape) sit on each rail end. One foot has 2 hole sets: M5 down through the seat ledge (mode B), or M5 sideways through the side wall (mode B, no ledge), each with a 40 × 60 backing plate. In mode A the same rails sit on the car seat, through-bolted to a backing plate under the seat shell.
3. **Wedge pair** for the chosen angle (0 / 10 / 20 / 30°): two ribbed rails at x ±45 under the bolt pattern. Each wedge has **notches that straddle both 2020 rails**, so forward and back load goes plastic-on-rail, and an M5 into a rail nut only holds it down.
4. **Chair:** 4 × M6 drop in from the seat side, through the bike-chair holes, into nuts with Ø18 washers in hex pockets in the wedge.
5. **Back:** a **rim clamp** goes over the rear-wall top edge (a U-jaw, 2 M5 through the wall plus a backing plate). **Two PETG links** (20 wide, ≥14 thick) run from it to the chair's M5 row at z 296, x ±30. The links have index holes at a 10 mm pitch, which take up the per-car gap. The back is braced at every angle.

**Parent:** fits it once, then changes the angle with the child OUT: remove 4 M6 + 4 M5 + 2 link bolts, swap the wedge pair, refit. About 10 min (ESTIMATE). Tools: 5 mm hex key, 10 mm spanner. Proof that it is fixed: no play when shaking the chair top.

**Child touches:** only the chair. The M6 heads sit in the seat counterbores under the cushion (as now), and the links are behind the back above z 260.

**Fitting to a new car** (ESTIMATE 60–90 min):
1. Remove the seat (mode B) or leave it in (mode A).
2. Cut the 2 rails to the bay width minus 2 × the foot.
3. Mark, drill Ø5.5, and bolt the feet with backing plates (8 holes).
4. Put M5 nuts in the rail slots (plain stock hex nuts fit the 2020 slot) and bolt the wedge pair on.
5. Bolt the chair on.
6. Clamp the rim, drill 2 holes, and pick the link holes.

**Print:**
- Wedges: on their side, rib face down, so the layers run along the bending length. Nut pockets are teardrop hex, peak up.
- Feet and rim clamp: L profile flat on the bed.
- Links: flat, so the layers run along the tension.

**CAD effort:** low to medium. There are 6 part types and no mechanism. The wedges are one parametric part with angle and offset.

**BOM** (fasteners from stock, never bought):

| item | qty | cost (ILS) |
|---|---|---|
| 2020 rail, 400–600 (item 1005001604693930) | 2 | 43 |
| PETG, about 1.0 kg: 4 wedge pairs + 4 feet + clamp + links + plates (ESTIMATE) | — | about 80 |
| Optional 25 mm cam strap as a secondary tether | — | 4 |
| **Total** | | **≈ ₪127** |

## 2B. Runner-up: CG-centred rocker saddle
**How it works**
1. Two curved PETG runners under the chair (the chair bolts to them with 4 × M6). They are arcs centred at the loaded CG, about R 230.
2. The runners ride in two concave saddles on the same 2020 deck. Curved dovetail lips stop the chair lifting.
3. One Ø6 ball-lock pin (item 1005013552592319, ₪10.59, the only spring in the kit) goes through the runner and the saddle at 4 holes, 40 mm apart.

**Why it is attractive:** a forward hit acts through the arc centre, so the pin only sees the CG offset. That is 183 N (e 30) to 335 N (e 55): 4.6 MPa in bearing, a ≥5× fuse margin. Tilting is tool-free, the chair is nearly balanced when the pin is pulled, and the parent pulls one pin.

**Why it is second:**
- It raises the chair by **≥ 53 mm** plus the runner depth (the rear underside drops 25 / 43 / 53 mm at 10 / 20 / 30°).
- It slides an arc past the saddle ends. That is a turning pinch path, and `pinch.py --turn` is NOT validated.
- The ball-lock pin force is unmeasured (ESTIMATE 5–15 N to insert).
- CAD effort is higher.

## 3. Dead ends and answers (A)
| dead end | answer | number |
|---|---|---|
| Pins carry the tilt moment | Wedges in compression plus bolts in tension | Rear M6 tension 1,046 N at 0°, 1,505 N at 30°. The head on the counterbore runs at 5.3 MPa (9.4× fuse). |
| PVC too soft across the bay | 2020 rails | 65 MPa worst (520 span) |
| No factory holes, generic | New holes through ledge, wall or seat, with backing plates | 8 + 2 M5 per car |
| Back must stay braced at every tilt | Rim clamp + indexed links | Needed, not optional: at 20–30° the EMPTY chair's CG is 2–26 mm behind the rear deck edge |
| Ledge OR side wall | One L-foot with both hole sets | — |

**Load paths (A)**

| load | carried by |
|---|---|
| Down, 850 N | Chair underside on the wedge top (≈ 5,600 mm², 0.15 MPa) → notch tops on 2020 → feet → ledge or seat |
| Forward, 1.4 kN | M6 bearing in the chair pan (3.6 MPa) → wedge notch faces on the rail (960 mm², 1.5 MPa) → feet bolts in the car wall, plus link tension |
| Uplift / rear-row tension | M6 head on the Ø20 counterbore → nut + washer in the wedge (6.7 MPa) → M5 to the rail → feet bolts in tension through backing plates |
| Rearward (tilted, reverse) | Chair back → rim clamp pad in compression |
| Lateral (15° tip ≈ 65 N; side bump ESTIMATE 750 N) | Wedge M5 bearing + feet butting against the walls |

## 4. What the proof must show
| check | limit | for A |
|---|---|---|
| fit (fit2d, side section) | ≥1 layout per pose, legs clear of the dash | Leg room at 30° with the 88–173 mm shift |
| strength | ≥2× 348 N on every part | Done on paper. Weakest: the links, 2.5× at 10 thick (**0.83× at 60 °C**). At 14 thick: 3.5×, still 1.16× hot. They need a carbon core or a hot-rule decision. |
| tip | 15° sideways, 30° back | Loaded and empty, CG ±30 |
| pinch / probe | none closing ≥5 mm | No motion with the child in. Check the wedge-to-chair gaps kit-off. |
| assembly | each wedge drops over the rails | — |
| print | wedge on its side | ≤50 mm² overhang |
| **Coupons** | (1) M5 + 40×60 backing plate pull-out and bearing in 2.5 mm PE car wall: target ≥ 700 N per bolt (shear 175 N per bolt at 1.4 kN is marginal on the bare wall: 14 MPa against PE ~20). (2) Wedge notch on a 2020 offcut, 1.5 kN push. (3) Link at 60 °C. | |

## 5. Risks, honestly
- **Leg room at 30°:** the 88–173 mm forward shift may hit the dash or pedals in small cars. 20° (57–117) may be the real maximum for some cars. A therapist needs to know this.
- **Wall bolt bearing in thin PE is the weakest link and is unmeasured.** The coupon decides it.
- **Hot car:** PETG at 60 °C loses about 2/3 of its strength. The links fail the fuse rule hot as sized.
- **Wedges carry a fixed forward offset.** The wall height varies by car, and the links take up the rest (±55 mm between S and L). The ID expert may want notch sets for 3 wall classes.
- Changing the angle takes tools (by design, "fixed").
- Mode A depends on the car seat shell's own factory screws to hold the 1.4 kN. That is untested.
