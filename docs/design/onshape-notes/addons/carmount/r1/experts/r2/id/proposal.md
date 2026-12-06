# ID / 3D modeller, round 2: carmount (2026-12-01)

Every car number is an ESTIMATE (13-car shells, ±10–15 %; most are analogy, not photo). The chair outline is measured (real l62 sections). Script: `work/fit_cars.py` → `work/fit_cars.log/json`. It copies the `fit_legroom.py` kinematics (5y P95 child, 2D rigid chair) and runs three controls: C1 intrusion 142.7 RED, C2 tiny cockpit −469 RED, C3 null mode-B inputs give 0.0 gain. Sketches are in `sketches.html`: 24 side views, R2-A in S/M/L, seat in/out, 0–30°.
Cars: **S** Costway CLA45 (photo), **M** PW Jeep Wrangler (analogy; the usual GbG car), **L** PW Dune Racer (photo).
Assumed, ESTIMATE:
- deck height: seat line +32 in mode A, ledge top +12 in mode B;
- mode-B rim is the body rim (Dune 123 from the photo; the others use the side-wall top);
- removed seat-back thickness 50;
- jaw plate 5 mm;
- vertical dash; wheel rim 150 behind the dash, 40 above it.

## 1. QUESTION 1: tilt without losing the rear position
**No rigid placement beats the 0.7 line against a given rim, and that is a proof, not a search.** At a fixed angle the hip sits at a fixed spot relative to the chair-back line. The back may not cross the wall below the rim corner. So the rearmost hip comes when the back line passes **through the rim corner**: that is R2-A. The only freedom left is to slide along the back line, which gives tan(θ+5°) = 0.70 mm back per mm up at 30°. That is the measured trade line. A pivot at the stay, at the cavity or anywhere else lands on the same line or in front of it.
**The only way to gain is to move the rim corner itself:**
- lower it (hip loss ≈ 0.61·h_w − 55 at 30°);
- push it back (mode B removes the seat back, +50 ESTIMATE).

**Mode B on the body rim does both.** In all three cars it puts the 30° hip **24–58 mm BEHIND the seat-in 0° hip**. In M it is even 8 mm further back than mode B at 0°, because h_w 95 is below break-even.

Cells read: hip back (+ = rearward vs seat-in 0°) / seat rise / straight legs, wheel OFF (clr = over the dash) / straight leg under the wheel, wheel ON (− = hits it) / bent knee to wheel / head top above floor. R2-A:

| car | mode | h_w | 0° | 10° | 20° | 30° |
|---|---|---|---|---|---|---|
| S | A | 209 | 0/0/−203/+76/51/830 | −20/+20/−223/+9/−15/836 | −36/+44/clr/−56/−43/830 | −48/+70/clr/−125/19/813 |
| S | B | 166 | +50/−20/−153/+100/81/810 | +38/−1/−165/+25/16/814 | +29/+20/clr/−51/−26/806 | +24/+43/clr/−132/12/785 |
| M | A | 120 | 0/0/−159/+8/0/822 | −5/+18/clr/−65/−23/825 | −6/+37/clr/−140/26/815 | −4/+55/clr/−222/90/790 |
| M | B | 95 | +50/−20/−109/+32/51/802 | +50/−3/clr/−50/29/805 | +53/+14/clr/−134/55/792 | +58/+30/clr/−228/108/765 |
| L | A | 207 | 0/0/−37/−23/101/802 | −20/+20/clr/−119/93/808 | −35/+44/clr/−215/124/802 | −46/+70/clr/−317/179/785 |
| L | B | 111 | +50/−20/+13/0/153/782 | +47/−3/clr/−103/151/785 | +47/+15/clr/−209/178/773 | +51/+33/clr/−326/226/748 |

**R2-B at 30°**, as hip back / seat rise:

| car | mode A | mode B |
|---|---|---|
| S | −73 / +33 | +3 / +13 |
| M | −19 / +34 | +47 / +14 |
| L | −72 / +33 | +37 / +13 |

So R2-B is 15–37 mm lower, and its head is 17–37 mm lower, but it gives up 11–26 mm of rear position. It sits on the same line.

What this means:
- **Straight legs need the wheel OFF.** From 20°, every car and both concepts clear the dash with the wheel off. With the wheel on, a tilted straight leg runs into the rim in every car from 20° (−51 to −326).
- **With the wheel ON the knee must bend.** In the S car the knee hits the wheel at 10–20° in both concepts (−15 to −43). Those angles need the wheel off in small cars.
- **Head.** The shells have no roof or roll bar. The head top sits 748–836 above the floor and 310–422 from the rim corner. Head clearance to a roll bar is UNDETERMINED until a car is measured.

## 2. Pick: **R2-A rim-rest, used B-first** (seat out, jaw on the body rim). Runner-up: R2-B.
- **What stays in the car:** two 2020 rails running fore-aft (2.66× strength), capped feet, and the rim jaw.
- **The wedge carries all three per-car numbers:** angle, rear raise (3–37 mm) and set-forward (−55 to +97 mm, as a rear tail). So the metal never moves, and the only thing that changes is which printed wedge goes on. It is one parametric part. In CAD, a `wedge(θ, raise, setfwd)` feature needs about 1 day; the jaw, caps and post about 1 day more.
- **Parent, once per car:** set the rails and feet (ledge hooks for mode B, a through-bolt with a backing plate for mode A). Hook the jaw over the rim and snug 2 bolts that hold it down only. About 30–45 min, ESTIMATE.
- **Parent, angle change (on the bench, child out):** take the chair off its wedge (4 × M6), bolt on the next wedge and move the stay pin to that angle's hole. About 5 min.
- **Parent, daily:**
  1. Lower the chair with its wedge onto the rails, notches over the rails.
  2. Push it back until the rear key drops into the jaw socket. The back now rests on the jaw pad.
  3. Fit 2 lock screws into captive nuts (lock only).
  4. Clip the stay ball-lock pin at the z296 M5 pair.
  About 1 min, ESTIMATE.
- **Latched tell:** the wedge's rear face is flush with the jaw face, with no step you can feel. The pin ring lies flat on the stay's engraved angle number.
- **What the child touches:** the seat and the jaw's top edge behind the back. That edge gets an R ≥ 3 roll and a 3 mm TPU strip where the back bears. The wedge front sits 10 mm behind the seat edge, with R 8–10 for the calves.

## 3. Role questions
1. **Pictures:** see `sketches.html`. It shows the jaw, the hip arrow, the rise arrow, the straight-leg line (wheel off) and the wheel rim. I drew R2-A only; R2-B differs at 30° by the numbers above.
2. **Keyed wedge** (`sketches.json` has the sizes):
   - **Size:** 176 wide (x ±88), which keeps the 77 mm shadow gap under both arm rests. 160–185 deep. Front height 12 / 48–51 / 86–96 / 124–144 at 0 / 10 / 20 / 30°. All fit the P1S 256 bed, worst case 144 × 185 × 176.
   - **Fits one way:**
     - a rear key tongue fits only the jaw socket;
     - the chair's bolt pattern is not symmetric front to back (−33.4 / +54.5, plus the hole at +34.5), so a reversed wedge can't take the chair.
   - **Angle at a glance:** a big embossed numeral on both side faces, one filament colour per angle, and 0–3 tactile ribs on the front face.
   - **Print it on its side**, with the profile on the bed. Upright, the 20.2 mm rail notches would be 20 mm bridges, over the 11 mm limit. On its side they are vertical slots with no bridges. The chair load also runs in the plane of the layers.
   - **Open frame:** a 4 mm top skin, 3 mm sides and ribs, and 2 rail saddles. In the M car, mode B:

     | wedge | mass | print time |
     |---|---|---|
     | 0° | 300 g | 12 h |
     | 10° | 380 g | 15 h |
     | 20° | 460 g | 18 h |
     | 30° | 530 g | 21 h |
     | **set of 4** | **≈ 1.7 kg** | **≈ 67 h** |

     A worst-case S-car mode-A set is about 1.8 kg and 72 h. All ESTIMATE.
3. **Jaw, stay and pad:**
   - **Jaw:** one printed U-saddle 60 wide that follows the rim, with an aluminium-flat spine. Its front face is the chair's bearing pad.
   - **Stay:** a 25 × 4 aluminium flat, with one labelled hole per angle.
   - **No-rim cars (ATVs):** a 2020 "goalpost". Two 2020 uprights rise from the rear rail caps to h_w ≈ 100, joined by a 2020 crossbar. The same jaw clips over the crossbar as if it were a rim. One part covers every car, and the post *is* the rim. Mech must check the upright's bending at 1.4 kN; it probably needs a diagonal back to the rails.
4. **Feet and caps:** one family, a 2020 end plug with a 3 mm skirt (it closes the T-cavity trap) and a socket. Three inserts fit the socket:
   - (a) a flat pad for on-seat use;
   - (b) an L-hook for the ledge;
   - (c) a side-wall locator, which only locates: no through-bolts carry load (D-cm-003).
5. **Storage (H15):** the wedges stay at home in a labelled tote, not in the car. Only the car-side kit lives in the car.

## 4. Gate-3 must show
- **fit** on one measured car: mode B 30° hip ≤ 0 mm forward of the seat-in 0° hip; knee to wheel ≥ 25 mm or the wheel off; head ≥ 50 from any roll bar. Controls C1 and C2 red.
- **strength** at 1.4 kN forward and 850 N vertical, using the 60 °C PETG column. Wedge notch faces and saddles ≥ 2×; jaw ≥ 2× (coupon on a 2.5 mm PE offcut); goalpost upright ≥ 2×.
- **print:** the wedge on its side, bridges ≤ 11, 0 unsupported. Then measure the real 30° print time against 21 h.
- **assembly:** a wedge put on reversed must FAIL (this is the key's control); the correct one is 0.000.
- **probe trap**, kit off: capped rail ends, the jaw socket and the empty wedge notches. No 5.5–12 mm opening ≥ 10 deep.
- **pinch:** the key going into the jaw socket along its push: 0 mm² closing through 5 mm.

## 5. Risks
- **Every car number is an estimate.** 10 of the 13 cars are analogy. The mode-B rim height, seat-back thickness and ledge are placeholders, and they drive the whole answer. Measure the owner's car first: rim height above the ledge, and seat-back thickness.
- **Per-car wedges multiply:** car × mode × angle. That is about 1.7 kg and 67 h of print per car and mode. If the therapist uses only 2 angles, print 2.
- **Mode A in cars with a tall seat back** (S and L, h_w ≈ 208) loses 46–48 mm at 30°. R2-A cannot fix that; mode B can.
- The model draws the wall on the chair-back slope, while the real seat backs vary. The 2D model is ±30 mm.
- The goalpost strength is unchecked.
