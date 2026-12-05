# Round 11: the D-cm-046 design made consistent and checked (concept meshes, paper ESTIMATES, hot PETG 60 °C, need ≥ 2×)
Work: work/d11.py (geometry), proofs11.py (proofs11.json), shots11.py (img/). Main sketch: img/main/ + README.md (sent to the lead).

**Layout (runner y = chair y at position 0; -y = front)**
- Spools stay at 16 and 96. The rail is a dovetail, 12 / 18 / 6 with 0.4 clearance. Heads: A from -47 to 4, B from 28 to 84. The rail is cut over the front spool bolt and stops before the rear one.
- Chair teeth (the channel lips that are left) are 18 long: TF at -18..0, TR at 58..76.
- Drop at +50: TF lands ahead of the rail start and TR lands in the spool break. Slide back 25 → +25 (1 click), or 50 → 0 (2 clicks).
- Lock, 2 M6 per side: chair holes at -33.4 (today's) and -8.4 (new), both on flat pan (the pan is flat up to y ~64), heads flush in Ø21 counterbores. Runner holes at -58.4, -33.4 and -8.4.
- Tack points:
  - front = through the spool bore at 16 (it becomes the hole-saw pilot);
  - rear = a dedicated Ø4.5 hole at 44 through head B.
  - Each has a Ø13 hole in the pan above it.
  - Today's rear chair hole at 54.5 is filled on the car-ready base.
- Back: the chair T-slot (page 10) can't take a horizontal slide. So the key rides in the chair and its rear lanes are open; it docks on the stack as the chair slides back. The back lock is an M5 from the child side (concept only).

**Proofs (each with a red control)**
| check | result | control |
|---|---|---|
| teeth held at 0 AND +25, pass the gaps at the drop | PASS (≥ 1 mm under the heads, ≥ 2 mm in the gaps) | page-13 layout: not held → red |
| rail breaks clear the spool bolt heads | PASS | continuous rail → red |
| ligaments ≥ 4 | PASS: runner min 10.6; pan min 4.0 (counterbore to access hole); access hole to lip 8.9 | today's 54.5 hole kept: 0 mm → red |
| hold-down, 850 N uplift per side | teeth TF+TR 2.12× (bearing). If only TR loads: **1.06× FAIL**. The lock bolts' washers add 5.3× | 6 mm teeth 0.71× → red |
| M6 lock, 1.4 kN forward (shank bearing) | **FAIL**: chair grip 8.6 mm → 1.23×; runner 12 mm → 1.71×; the +25 front bolt where the rail is open (6 mm) → 0.86×. With μ 0.25 friction credit: 2.14 / 2.98 / 1.49× (not a pass) | 3 mm grip 0.43× → red |
| overhang (small car only; Jeep and Dune are on the seat) | 0°: 0 / +25 = 2.72 / 2.24× PASS. **15° +25: 1.72×, 30° +25: 1.73× FAIL** (rear spool punching); 15/30° at position 0 pass (2.17 / 2.23×) | anchor at L 100: 1.73× → red |
| nothing ahead of the chair front (Jeep and small car, 0/15/30, 0/+25) | PASS: 2.0–4.3 mm behind at position 0, 24–29 at +25 | old -88 nose at 30°: 51 mm ahead → red |
| runner vs chair clash (Jeep 0/15/30 × 0/+25) | runners: 0 mm³ at all 6 → PASS. Key vs chair T-slot: **FAIL** 450–920 mm³ (10,300 at 30°/+25), because the round-8 dovetail key isn't redrawn as a T | runner raised 2 mm: 5,436 mm³ → red |
| drop and slide, Jeep 0/30° (lowered from +80, slid 50 back) | PASS: no hit with the runners or the back stack. Room behind at the drop: 62 mm at 0°. At 30° the chair back is over the seat-back top. Car/seat shells not measured (open surfaces) | chair 25 mm behind position 0: 67,889 mm³ → red |
| Ø13 access-hole trap (chair off, probe.py) | PASS: deepest 1.0 mm at y 16 and at y 44 | 7.5 slot: 23 mm → red |

**Fix candidates with numbers (owner picks; nothing locked in)**
- M6 lock, per bolt 350 N, bare bearing in chair / runner head / runner open-rail:
  - a. Raise a Ø26 × 6 boss under the cushion around each chair lock hole (grip 14.6), deepen the runner nut 2 mm (grip 14): 2.09 / 2.0 / 1.14×.
  - b. 3 M6 per side: 1.84 / 2.57 / 1.29×.
  - c. 4 M6 per side (the 4 runner holes, plus 2 chair holes): 2.46 / 3.42 / 1.71×.
  - d. A steel sleeve Ø12 OD across the joint (shoulder bolt / spacer): 2.46 / 3.43 / 1.71×.
  - e. M8: 1.64× chair.
  - f. Move the +25 front bolt under a rail head, which needs a longer head A: it costs the TF drop gap and needs a re-layout.
  - Best on paper: a + f, or d.
- Back gap at +25 is 3.0–3.4 mm (rule ≤ 2). Options:
  - a 3 mm printed shim layer: 0–0.4 mm;
  - the 3 mm rubber (squeezes to 2.5): 0.5–0.9 mm;
  - a 25 layer instead of 22 (layers 11/25/44): 0.0–0.4 mm;
  - a 22 mm position step instead of 25: 0.0–0.4 mm, but that changes the owner's 25.
- Overhang 15/30° at +25 in small cars: forbid +25 there (ESTIMATE simplest), or move the rear spool back.
- Teeth-only uplift: TR could be 36 long if the spool break were longer. Or keep the bolts mandatory (they are).

**Instrument note:** manifold intersection gave negative volumes, because the extruded rail and slot were inside out in the round-8 helper. Fixed in d11.along_y. Overlap is now measured from 0.5 mm horizontal sections. All renders were re-made after the fix.
**Not done / open:** the key isn't redrawn as a T (it clashes). Pinch, print check and edge audit not run. Car-body and seat-shell clearance not measured. The 15° chin mesh is built for the small car only.
