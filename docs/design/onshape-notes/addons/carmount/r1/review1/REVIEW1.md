# carmount r1: REVIEW 1 (2026-12-01)

Commands, logs and controls are in `proofs/README.md`. Every control came back red. **Car data is missing:** `research/cars/estimates/` is empty, so all car numbers are ESTIMATE (the S/M/L envelope).

## 1. Cross-critique
**Mech A** (2020 rails + notched wedge pair + rim jaw + links)
- Strengths: nothing moves. The notch faces take the forward load at 17×. The rim jaw is 4.0×.
- Weaknesses:
  - 2020 rails running across the car FAIL under the full forward load: 1.59 / 1.14 / 0.85 at 320 / 410 / 520 mm spans.
  - A wedge PAIR can be fitted mirrored, which gives forward tilt (H17).
  - The PETG links drop to 1.17× at 60 °C.

**ID A** (PVC rails + dovetail wedge + 2 knobs + wall shoe)
- Strengths: the look; bare-plate trap PASS (1.5 mm).
- Weaknesses:
  - The **PVC rails FAIL under the vertical load alone**: 0.86× at 320. This confirms mech's 53–98 MPa.
  - In a forward hit, the wedge slides out along the dovetail, so the knobs carry the load: 1.79×. That breaks the "screws only lock" rule.
  - The wall-shoe bolts bear on 2.5 mm PE: 0.50×.

**Mech B (rocker) and ID B (pin plate): REJECTED (paper).**
- Mech B raises the chair by at least 53 mm and has a turning closing path that pinch.py can't yet check.
- ID B has a closing gap under the thighs (H1, H2).

## 2. Proofs
**Legroom** (5y P95 child, side section; ESTIMATE). D-cm-002 makes this the main fork.
- **With no wall, tilting about the rear edge moves the hip BACK by 55 mm at 30°.** The forward shift comes only from the rear wall. At 30°, hip loss ≈ 0.61·h_w − 55 mm, where h_w is the rim height above the chair underside. Break-even is h_w ≈ 90–100 mm.
- **Any rigid-chair geometry sits on one trade-off line:** about 0.7 mm of rear position gained per mm of seat rise.

| M car, 30° | hip | seat rise | head top (y, z) | knee to wheel |
|---|---|---|---|---|
| F0 rear-edge pivot + slide (r1) | −107 | +34 | 199, 609 | 46 |
| F1 back rests on the rim | −75 | +81 | 231, 656 | 10 |
| F3 raise +100 | −38 | +134 | 268, 709 | 8 |
| F2 rear drops 100 into the cavity | −178 | −66 | 128, 509 | 156 |

F2 (pivot below the deck) is worst; "behind the wall line" exists only once raised over the rim (F3).

- **Tilt still adds straight-leg room despite the shift, because the feet rise.**
  - At 0° the legs are 229 / 135 / 41 mm short (S / M / L).
  - With a 45° toe board, both F0 and F1 clear from 20°.
  - With a vertical front wall (worst case), only F1 and F3 clear at 30°. F0 stays 259–375 mm short.
  - With the wheel on, F1 in the L car hits the rim by 48 mm (ESTIMATE).

**Strength** (2× design margin):
- **Rails:**
  - PVC: 0.43–0.86, FAIL.
  - Printed: 0.80, FAIL.
  - 2020 running fore-aft (forward load along the rail): 2.66, PASS.
  - 2040 across the car: 2.46, PASS.
- **Rear M6 bolts at 1,505 N:** 4.7× under the head, 3.75× at the nut.
- **Back stay:**
  - PETG links: 3.5× cold, 1.17× hot.
  - Aluminium flat: 3.3×.
- **Wall attachment:** rim jaw 4.0×; wall shoe 0.50×.

**Tip** (15° sideways at 30° tilt, ignoring the car's own mass): worst margin 1.47 (S car, mode A, +100 raise). PASS.

**Kit-off traps:**
- An **open 2020 rail end FAILS** (the T-slot cavity runs the whole length), so every rail end needs a printed cap or foot.
- The top slot (1.5 mm) and the dovetail (1.5 mm) PASS.

## 3. Safety veto pass
- **Mech A: OK with conditions.**
  - Keyed wedges (H17).
  - Rail ends capped (TRAP-KITOFF).
  - The knee/wheel check per car (H8).
  - Captive nuts (H15).
  - Angle changed with the child out (Q1a).
  - Q2 is still open.
- **ID A: VETO as drawn.** Screws carry the load (STR 1.79), and the PVC and wall-shoe items FAIL.

## 4. Shortlist for round 2 (one shared kit, two wedge geometries)
**Shared parts:**
- 2020 deck with printed end feet/caps;
- one **keyed** wedge per angle, notched over the rails, taking the chair's 4 × M6;
- a **rim jaw** over the rear rim, with an aluminium-flat stay to the z296 M5 pair.

**The two geometries:**
1. **R2-A "rim-rest" (develop first).** The wedges raise the rear so the back rests on the jaw at every angle (F1).
   - Hip −30 / −55 / −75 mm, seat +22 / +50 / +81 (M).
   - Clears even a vertical dash at 30°.
   - Head no higher than at 0°.
2. **R2-B "low wedge" (F0).** The lowest seat, head and CG, and the best with the wheel on. It loses 80–135 mm at 30°.


## 5. Forks decided
- **Rails: 2020 aluminium.** Mech r2 picks the orientation: fore-aft, or 2040 across.
- **Wedge attachment: notches over the rails plus a key.** Dovetail + knobs is rejected.
- **Back connection: a rim jaw**, with its bolts only holding it down. A through-bolted shoe is rejected. The stay is aluminium, not PETG.
- **Mode A and mode B share everything except the feet.**
  - Mode A: the rails go through-bolted onto the car seat, and the jaw hooks the top of the seat back.
  - Mode B: L feet go to the ledge, and the jaw hooks the body rim.
- **30° with the forward shift:** no cap by car size. Each car gets its own wedge raise and set-forward from its measured h_w. 30° is allowed when:
  - the knee is ≥ 25 mm from the wheel, or the wheel is off;
  - the head is ≥ 50 mm from the car (the Q3 proposal).

## 6. REJECTED (lead to log)
PVC rails 0.86×; printed rails 0.80×; dovetail + knobs 1.79×; wall shoe 0.50×; pivot below the deck −178 mm; mech B; ID B.

## 7. Missing
- **Car estimates**, per car:
  - rim height (mode A and mode B);
  - cockpit length;
  - dash and toe-board shape;
  - wheel position;
  - seat-back thickness;
  - rear-deck depth.
- **Coupons:** the rim jaw on PE; the wedge notch on a 2020 offcut.
- **Owner:** Q1–Q4.
