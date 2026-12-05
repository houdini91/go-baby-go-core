# Car mount + tilt (carmount r1): PROBLEM

## What it is
A GoBabyGo adaptive seat ("GbG chair") goes into 12 V ride-on toy cars, for children aged 2–5. This part is the interface that fixes the chair into the car, with optional TILT-IN-SPACE at 4 fixed angles.

## The job, in numbers
- **Chair** (research/chair/chair_facts.md|json):
  - 330 W × 250 D × 391 H mm, about 2 kg;
  - flat underside, about 330 × 200 mm;
  - "bike-chair" bottom pattern: 4 × Ø6.3 holes on a 90 × 87.9 rectangle at (±45, −33.4 / +54.5), plus Ø6.3 at (0, 34.5). Counterbored from the seat side; M6 bolts drop in from above;
  - cross channel Ø6.15 at y −17.8, z 10.4, through both side walls;
  - rear M5 rows: z 373 x ±37.5; z 296 x ±30; z 231 x ±30. The chair back sits flush to the car's rear wall below z 260.
  - **Loaded:** chair + 5y P95 child = 25.6 kg, CG at y −50, z 201 (ahead of the front bolt row, so the rear bolts are in tension when braking). Sweep the CG ±30 mm.
- **Cars** (research/cars/; photo estimates in research/cars/estimates/):
  - 25 models, all 12 V. Overall size 970–1370 L × 580–880 W.
  - Single seats 320–410 W; benches about 520 W. Back height 220–310.
  - The battery is mostly at the FRONT (Power Wheels Jeep, 12 V McQueen, Peg Perego Gator/RZR); under the seat only on a few (KFX, Costway TY327424).
  - Seats are fixed by 2–6 screws or knobs. Some have NO seat back (ATVs).
  - No interior cockpit dimensions are published; the photo estimates are pending.
- **Loads** (research/offshelf/): design for about 1.4 kN forward (wall hit, rear bolts in tension) and 850 N vertical, on 28 kg. Proof test: 3 drives into a 50 mm step with 25 kg. Tip-over at 15° sideways.
- **Tilt:** 4 fixed angles. Suggested 0 / 10 / 20 / 30° BACKWARD; no forward tilt; the therapist confirms. A pivot plus a pin plate (10° steps at about R70) or printed wedges.

## Hard rules
- Owner D-cm-001 requirements:
  - mode A on the original seat, and mode B with the seat removed (ledge/rim and/or side walls);
  - NO factory car holes; generic;
  - 4 discrete angles, multi-part and fixed;
  - fastened at the bottom AND the back at every tilt;
  - simple mounting.
- Shared GbG rules (skill references/rules.md):
  - R ≥ 1.5 on reachable edges, no pinch, captive small parts;
  - real nuts only, no printed threads; stock M3/M5/M6 screws;
  - one spring type if any;
  - printable without internal supports;
  - flowing look, few lines;
  - plastic carries the loads; screws and pins only lock.
- Car body: thin blow-moulded PE/PP. Through-bolt with large backing plates. Rivet nuts spin, and well nuts are for secondary loads only.
- Materials: PETG, 20 mm PVC (US ½" = 21.3 OD), solid carbon rod Ø2/6/8, 2020 extrusion if justified, AliExpress Choice parts.

## Out of scope
- Car electronics and the battery.
- Changing the chair itself, beyond using its existing holes and channel. Ask first if a new chair feature is needed.
