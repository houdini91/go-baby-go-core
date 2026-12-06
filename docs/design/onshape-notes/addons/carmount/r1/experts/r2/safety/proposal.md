# Car mount r2: safety / ergonomics proposal (round 2)

Details and commands are in `hazards.md`. Data: `work/body_cars.log` (13 estimate shells; controls C1 and C2 red). Every car number is an ESTIMATE.

## 1. QUESTION 1 in one paragraph
No fixed-wedge geometry beats the line. Every car sits at 0.69–0.70 mm of rear position per mm of seat rise, and so does a lower mode-B deck. The rear position can only be kept or gained through two per-car facts:
- the removed seat-back thickness in mode B, which shifts the whole curve back;
- **hooking the jaw on the car's lowest solid rim in mode B.** In the Dune Racer that rim is about 98 mm above the chair underside instead of 214, and the hip ends up **35–47 mm FURTHER BACK at 30° than at 0°**.

Tilt gives straight-leg room in every shell from 20° (wheel off). **The binding body check is the knee against a wheel that stays on, at 10–20°**: it is negative in 10 of 13 cars in both families.

## 2. Pick: R2-A rim-rest. Runner-up: R2-B low wedge
Why R2-A wins on safety:
- At 30° it keeps 16–35 mm more hip.
- Its knee-to-wheel clearance is better at 30° (+9 against −12 at worst).
- The back always bears on something, so there is no free gap behind the chair. R2-B leaves an open gap between the back and the rim whose size changes per angle.
- It costs a higher seat (+56…+84 against +34) and a lower tip margin (1.79 against 1.93, both PASS).

For both:
- **Parent:** lifts the chair out, swaps the single keyed wedge, lowers the chair, then bolts 4 × M6 plus the stay. The child is out.
- **Child:** touches only the chair. The jaw is hidden behind the back, 106–264 mm below its top edge.
- **Parts:** the wedges are stored out of the cockpit (H15).

The print orientation and the CAD effort belong to the mech and ID reviewers. I have no safety objection to printing the wedge on its flat base.

## 3. Veto table
| concept | verdict | conditions (rule id) |
|---|---|---|
| **R2-A rim-rest** | **OK with conditions** | <ul><li>Back-to-jaw gap ≤ 2 mm at every angle, shimmed per car (PINCH-5).</li><li>Jaw pad inside the back width − 15/side, R1.5 on the edges, R8 on the cockpit-facing ends (R1.5 / leg R).</li><li>Single-piece wedge with an asymmetric key, wrong orientation overlap ≥ 5 (H17, `assembly.py`).</li><li>Capped rail ends, re-probed per `hazards.md` (TRAP-KITOFF).</li><li>Per-car admission at every angle up to θ: knee ≥ 25 to the wheel or the wheel off, head ≥ 50 including the roll bar (Q3, H6/H8).</li><li>Mode B: jaw on the lowest solid rim, plus a battery cover on under-seat-battery cars (H20).</li><li>The angle changes only with the child out (Q1a).</li></ul> |
| **R2-B low wedge** | **OK with conditions** | <ul><li>All of the above.</li><li>**Plus** a fixed rear stop or pad, so the chair can't slide back into the gap between the back and the rim. The gap must be ≤ 2 or ≥ 12 at every angle (PINCH-5).</li><li>**Plus** the knee check: it fails at 30° in 4 cars (Veneno, CLA45, McQueen, Silverado), so in those cars the wheel comes off.</li></ul> |

## 4. What gate 3 and the coupons must show
- **Fit:** `body_cars.py` (or fit2d on the shells) on the **owner's real car**, with 3 measured numbers (rim height, wall to wheel rim, wheel-rim height).
  - Knee to wheel ≥ 25 at 0/10/20/30, or the wheel off.
  - Head ≥ 50, including the roll bar.
  - Controls C1 and C2 red.
- **Pinch:** chair lowering onto the jaw, 0 mm² on the pad; control red.
- **Assembly:** each wedge PASSes 0.000 in its correct orientation and FAILs with ≥ 5 overlap when rotated 180° (8 runs).
- **Probe trap:** cap end (axial, 0–12 box) < 10; side groove < 10 deep; empty key landing < 10; jaw throat < 10. All controls red.
- **Tip:** ≥ 1.0 at 15° sideways, at the worst pose on the owner's car (1.79 estimate).
- **Coupon:**
  - the rim jaw on a real PE rim with the chair loaded: the back-to-pad gap under a 1.4 kN-equivalent push stays ≤ 2 mm;
  - the key on a 2020 offcut refuses the 180° wedge by hand.

## 5. Owner questions (restated for fixed wedges), with my lean
- **Q1. When can the angle change?** The wedges only come out with the chair lifted, so the child is out by construction. **Lean: (a) child out.** The pinch rule stays at 5 mm.
- **Q2. Existing chair M6 holes, 17 mm deep with the kit off:** **lean: printed plugs**, cheap.
- **Q3. Body clearance:** knee ≥ 25 to the wheel (or the wheel off) and head ≥ 50 to any car part, **at every angle up to the chosen one**; tilt > 0° needs the headrest or a therapist's OK. **Lean: yes.** Expect "wheel off" for 10–20° in most cars.
- **Q4. Cord or strap tails:** there are almost none now (bolts, no pins). **Lean: no tethers.** The wedges are stored outside the car.

## 6. Risks, honestly
- 10 of the 13 cars are class-analogy shells.
- The wheel position is a guess, and roll bars are missing. **The knee and head verdicts are "measure your car", not pass/fail.**
- The +40 mm mode-B seat-back gain is an assumption.
- The low-rim result rests on one photo note (Dune).
- No SVG sketches were made in the time box.
