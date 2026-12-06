# carmount r1, ROUND 3: simplify (2026-12-02)

Mech, ID and safety in one read-only lane. Cars **ESTIMATE** (13 shells); parts are paper. Logs: `proofs/`; page: `../page3/index.html`; folds in D-cm-004…008.

## 1. One family, no-tilt first (D-cm-008)
| | seat IN | seat OUT |
|---|---|---|
| **no-tilt (recommended)** | chair's 4 × M6 through the seat into a one-piece **under-plate**; keyed **pucks**; back **fin + slot pad** | chair's 4 × M6 into a **bridge base** on the ledges; same pucks and fin |
| **tilt add-on** | wedge between chair and pucks, bolted to the under-plate's 2nd hole set | wedge (+ H40 riser) on the same bridge base |

- **Bare bolts fail.** 4 × M6 bearing in 2.5 mm PP take the 1.4 kN push at **0.43×**.
- **The under-plate takes the push instead.** Its front face bears inside the seat's front skirt (**17×**), and the bolts only hold down (3.23×). The inner holes are the chair's own pattern; the outer holes are for the wedge.
- **The bridge base spans the opening.** Its keel ribs (10 × 70) hang into the opening: **2.44×** over 420 mm, where review 1's 20 × 20 printed-rail control fails at 0.40×. Its front face bears on the front wall (11.4×). Side-wall screws only locate (0.50×).
- **The rim jaw and the metal rails/stay are dropped.** The owner was right that the "rim" is just the seat back or body top, not a lip.
- **Bumpy seat:** Ø30 keyed pucks, 0–8 mm in 2 mm steps, picked in the dry fit and clamped by the bolt. Humps between them don't matter. **No-tilt adds ≈3 mm.**

## 2. Back = anti-wobble (D-cm-007)
**Limit: ≤ 3 mm at the headrest under 50 N.** That is half the play already accepted for the chair's side pads (0.9 mm at 60 mm, i.e. 6 mm at 400 mm).

The lumped model sweeps the seat stiffness per bolt (k_v, ESTIMATE). Controls: rigid base 0.000, hand calc 2.86 = 2.86.

| k_v | no back tie, worst 0–30° (H0 / H40) | fin + slot |
|---|---|---|
| 75 N/mm | **5.7 / 6.9 FAIL** | 1.4 / 1.2 |
| 150 N/mm | 2.9 / **3.4 FAIL** | 1.1 / 1.0 |
| 300–600 N/mm | 0.7–1.7 | 0.6–0.8 |

**How the fin and slot work:**
- A 14 mm printed fin clamps on the chair's B296 pair and drops into an upward-open slot in a pad.
- The pad stands on **3 bosses**, so it sits on any uneven seat back or body. It is fixed with 2 × M5 and a backing plate (2.00×), or with zip ties.
- **Sideways:** the slot walls hold it.
- **Rearward:** the chair back rests on the seat back.
- **Forward:** one M5 or a zip tie through the fin.
- **Tilt:** the fin just sits 10–83 mm further back in the slot, so **every angle needs no adjustment**.

**Other options measured:**
- **Zip ties** are fine as preload (1.33× at 100 N) but fail as the main load path: 0.53×, or 1.28× with 7.6 mm ties, and the PP tears at 0.76×.
- **Wood screws** in one skin: 0.63×.
- **Bolting the chair back straight through the seat back** reaches B231 in only 3/13 cars, and only at the seat's own angle.

## 3. Tilt add-on
- **Keyed + screws (D-cm-006).** The wedge top is a socket: a 6 mm rim on the front and sides. The chair's 4 × M6 lock it, and the rim takes the push at 7.1× (bolts alone with 2 of 4 touching: 1.14×). Turned 180°, the holes miss by 21.1 mm.
- **Hook + clamp loses:** 0.90× (ESTIMATE), plus pinch and a lever the child could open.
- **Wedges:** 4 per car from one parametric file, all with the same footprint, so the car is drilled once.

| 30°, 13 cars | hip (+ = back) | seat rise | knee <25, wheel on |
|---|---|---|---|
| per-car, B | **+8…+51** | +29…+45 | 6/13 |
| generic, B | −14…+41 | +14 | 7/13 |
| per-car, A | −10…−87 | +57…+85 | 9/13 |
| "adopt" rake 35° | +55 | +34 | 5/13 |

- **"Adopt the seat-back angle"** gives one angle only (rake unmeasured). Shims rejected.
- **Small car (CLA45):** the wheel has to come off from 20°.

**Heights:** H0, or **H40**, a riser keyed with 2 unequal tenons (3.09×).
- Straight legs over the dash at 20°:
  - mode A: 4/13 cars at H0, 13/13 from +20 mm;
  - mode B: 13/13 needs +40 mm.
- The cost in mode A: at 10° with the wheel on, the knee check drops to 4/13.
- **So H40 is for mode B only.**

## 4. Chair changes (proposal)
1. **A back hole pair at z 100, x ±30.** A direct bolt or zip tie through the seat back would then work in 13/13 cars at 0°.
2. **Two underside keying sockets, 30 × 6.** Real tenons for the pucks, wedge and riser.
3. **Low side zip-tie slots** for seat-out.

## 5. Install (D-cm-005)
1. Assemble the chair with its pucks or wedge, fin and pad.
2. Place it and add pucks where it rocks.
3. Mark around it. Put a tack screw in the pad and one in the plate or wedge.
4. Undo the 4 M6 and lift the chair. The fin leaves the slot, and **everything else stays put**.
5. Drill through each part's own holes (each part is its own template) and fix the plate or base and the pad.
6. Put the chair back on.

**Angle change:** child out, swap the wedge, done.

## 6. Recommendation
- **No-tilt:** under-plate or bridge base, plus pucks, fin and pad.
- **Tilt:** add the per-car keyed wedge, and H40 only in mode B.
- **Runner-up:** generic wedges. They need no measuring, but cost 36 mm of hip and need a rack.
- **BOM:** about 0.5 kg PETG for no-tilt, plus about 1 kg for tilt. Stock screws, penny washers and EVA. Roughly ₪40 / ₪95 (ESTIMATE).

## 7. Proofs
- **Controls, all red:** C1–C5, C8 (fit and riser), W1 and W3 (wobble), C6 and C7 (back).
- **Strength:** 26 items, minimum PASS 2.00. Controls fail as they should (0.40, 0.67).
- **Keying:** 21.1 mm off when turned, 0.0 when correct.
- **Pinch, probe, print and assembly: NOT RUN** (no meshes yet).

**Open:** coupon (d) seat fixings; rear-face access; keel room over under-seat batteries; on the Jeep measure h_w, rake, humps, k_v.
