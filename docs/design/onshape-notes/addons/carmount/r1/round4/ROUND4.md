# carmount r1, ROUND 4: the minimal kit (2026-12-02)

D-cm-009. Compact diverge → prove → page, one read-only lane, expert lenses inline (memory low). Cars are ESTIMATE; parts are APPROXIMATE concept meshes. Page: `../page5/index.html` (static renders). Proofs: `proofs/`.

## 1. Recommendation
- **Back: nothing.** The chair only rests on the car seat back.
- **Seat in, no tilt (96 g printed):**
  - on the seat: 4 corner pads and 4 bolt spacers;
  - the chair's own 4 × M6 go down through the seat into 4 jaws;
  - the jaws clamp 2 **20×20×2 steel square tubes** under the skin;
  - end caps push on the seat's front skirt.
- **Seat out, no tilt (155 g):**
  - the same tubes, cut to the opening, run front-to-back in 4 end shoes on the ledges (M5 + backing bar each);
  - 4 saddles clamp the tubes and take the M6.
- **Tilt:** 2 strips per angle (129 / 157 / 186 g a pair at 10 / 20 / 30°).
  - Each strip has a 12 mm push lip in front of the chair (keyed, D-cm-006), the chair's M6 into captive nuts, and a low rear toe.
  - Tilt preferably seat-out.
- **No riser, no second height.** Seat-out sits 12 mm below the old seat top.
- **Bumpy seat:** only the 4 corner pads touch (2–5 mm, picked in the dry fit).
- **Position-then-fix:** drill through the chair's own holes (chair = jig); jaws slide to meet them.

**Runner-up:** the same kit with 2 round 20×2 steel tubes a side, if square tube can't be had. About 2.84 (ESTIMATE); more parts.

## 2. Key numbers
**Back wobble** at the headrest under 50 N (limit 3 mm), worst direction over 0–30°, nothing at the back. k_v is the seat's stiffness per screw (ESTIMATE sweep).

| bottom layout | k_v 75 | k_v 150 |
|---|---|---|
| round-3 pucks under the screws | **4.8 FAIL** | 2.4 |
| **corner pads** (no tilt) | 2.5 | 1.3 |
| **strips + toe** (tilt) | 3.0 | 1.5 |
| steel tubes, seat out | 1.1 | – |

- Seat-back contact only stops rearward motion (2.4 → 1.4 mm).
- A locator between the chair and the seat back helps only sideways, and at tilt the chair touches just the seat back's top corner.
- Forward wobble needs k_v ≥ 64 N/mm with corner pads.
- The carbon tubes bend 0.013 mm themselves: they make the chair rigid, but don't stop the base rocking.

**Beams.** A hard stop (1.4 kN) tips the chair: the rear screws pull about 1,062 N each, and the front edge bears down. Earlier rounds checked 850 N only. Worst car, hot, front-to-back, need 2.0:

| beam | margin |
|---|---|
| PVC 20 | **0.16** |
| PVC + carbon tube inside | 0.84 |
| round steel 20×2 | 1.42 |
| aluminium 20×20 | 1.02 |
| **steel 20×20×2** | **2.41** |

- Side-to-side beams reach ≤ 0.68 with any section.
- Round 3's bridge base: 0.62. PVC under the seat skin: 0.79.

**Tilt fit**:

| | 0° | 10° | 20° | 30° |
|---|---|---|---|---|
| seat in: stays inside the seat | 8 | 8 | 6 | 6 |
| seat in: hip, mm (− = forward) | 0 | −11…−39 | −22…−81 | −36…−133 |
| seat out: fits | 13 | 13 | 13 | 7 |
| knee near the wheel (in/out) | 0/0 | 0/0 | 5/0 | 10/7 |

- In 5 cars with 7.5–8 in listed seat depth, the chair already reaches the seat's front edge at 0°, so no tilt on the seat there.
- Seat-out hip is −34 … +40 mm against seat-in at no tilt.
- Sideways tip margin is ≥ 1.93 everywhere.

## 3. Grams (PETG, Medium car; same rule both rounds)
| configuration | R4 | R3 |
|---|---|---|
| no tilt, seat in | **96** | 641 |
| no tilt, seat out | **155** | 1,594 |
| tilt 10/20/30, seat in | **225/253/281** | 1,674/2,225/2,704 |
| tilt 20, seat out | **307** | 4,531 |

- Not counted: steel tube (0.75–0.8 kg a pair) and the ledge backing bars.

## 4. Proofs and controls (every control red)
- **Fit** (`r4_fit_wobble.py`, review-2 kinematics): C1–C4 red; overhang control F2 red; tip control 0.65 red.
- **Wobble:** a rigid base gives 0.000, and the model reproduces round 3's 2.86.
- **Beams** (`r4_beam.py`): reproduces review 1's PVC 0.86, and a 10× load fails.
- **Strength** (`strength_r4.log`): every recommended item is ≥ 2.20. Both controls fail (0.51, 0.69). The FINDING rows explain the choices.
- **Not run (no CAD):** pinch, traps, print, assembly, clash.

## 5. BOM (recommended)
- **Stock:**
  - 2 steel square tubes 20×20×2 (cut per mode);
  - 4 M6×70 with Ø20 washers and nuts;
  - 4 M6×30 cross-bolts with nuts;
  - seat-out: 4 M5×30 with nuts;
  - tilt: 4 M6×30, 4 M6×45.
- **Printed:** pads, spacers, jaws, caps / shoes, saddles, bars / 2 strips per angle.

## 6. Open
1. **Owner:** OK steel square tube instead of PVC?
2. **Jeep:** measure k_v (≥ 64 N/mm), the real seat depth, access under the skin, and the ledges.
3. **Owner:** tilt on the seat (10° only) or seat-out only?
4. **DECISIONS.md** is outside this lane's scope: the lead logs D-cm-010.
