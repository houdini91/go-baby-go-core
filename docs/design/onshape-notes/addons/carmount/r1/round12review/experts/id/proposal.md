# Round 12 review: industrial design / 3D print (car mount)
Sources: DECISIONS D-cm-043 to 048, round11 NOTE/ASSEMBLY/BOM/d11.py, round8 NOTE/FORM_LANGUAGE/kit8.py, the round 11 and page 14 renders. Sketches: `id1_rail_profile.png`, `id2_windows.png`. Every idea keeps the closed picks: drop and slide, 2 positions, 2 M6 per side from the seat, Ø13 holes, spools, T-slot back, layers 11/22/44, 3 tilts, nothing ahead of the chair.

## Ranked ideas
**1. Print the runners on their side again (round-8 orientation) and give the rail a 45° lip.** *(top pick)*
- **What changes.** The rail keeps its 12 / 18 / 6 size. Only the flank changes: today it is a 63° dovetail; the proposal is a 45° lip with a straight top 3 mm above it. If the lips turn out too small, use the variant: 45° all the way up, 24 mm wide at the top.
- **Why it matters.** Printed on its side, today's lower flank faces the bed at 27°. It needs support, and the support would sit on the sliding face. Printed upright instead, the tilt runners are 30 mm wide and up to about 120 mm tall, so they wobble; the chin also bends across the layer lines, and the Ø20 washer slots become 20.6 mm bridges (the limit is 11).
- **What you gain on the side.** The chin and the rail neck are loaded along the layers. Any window shape prints, and the visible outboard face is a clean wall. The 45° lip also halves the force that spreads the chair's thin lips apart (it equals the uplift, against 2× the uplift today).
- **Look.** No change: the rail is hidden.
- **Risk.** The 3 mm lip is smaller than today's.
- **Kill check.** The chair-lip hold-down at 850 N and 60 °C stays ≥ 2×, and a printed 50 mm coupon still slides with 0.4 clearance and clicks.

**2. Bring the relief windows back (D-cm-048), placed around the new hardware.** See `id2_windows.png`.
- **Must stay solid:**
  - the rail band plus the lock-nut band, down to z −20;
  - a 10 mm bottom flange;
  - the spool wells (y 16 and 96, ±15);
  - the rear tack bore (y 44, ±7);
  - a 12 mm nose.
- **Windows:**
  - **W1:** one long window from the nose to the front spool, under the lock band (15° and 30°);
  - **W2:** a small window between the tack and the rear spool (30° only);
  - **0°:** the runner is only 16 tall, so it gets no side windows. Bring back the 1 mm arched belly instead.
  - **Elsewhere:** a pill window through layers 22 and 44 between the lanes; keep the foot's two lobes and its zip slots.
  - **Chair pan:** no new holes. The pan ligament is already at its 4 mm minimum.
- **Shape.** One R6 pill-cornered window per bay, edges parallel to the rail and the seat line. This is the family look from round 8.
- **Kill check.** Hard-stop bending (1.4 kN at 60 °C) of the windowed runner stays ≥ 2×.
- **Bug found while mapping.** At 15° and 30°, the rear tack bore is about 42 mm and 65 mm long, so the BOM's 4 × 35 tack does not reach the seat. Either list a tack length per tilt, or add a Ø9 well under the rail band so one short tack (4 × 30) works at every tilt. At 30° that well can open into W2, so you can see the screw land.

**3. Hide the nuts: nut slots on the inboard face, held by crush ribs, hex only.**
- **What changes.** Today the slots open on the outboard face, which is the face you see. In the side views the nuts show as dark slots.
- **Inboard version.** The slots are hidden between the runners, and they print as plain pockets on the bed face. Crush ribs (0.3 mm) hold the nut, so nothing falls out when you turn the runner over. L and R stay mirror files, which is free in CAD; the rail makes swapping them harmless.
- **Gain.** Dropping the Ø20 washer in the runner saves one hardware item and 3 loose washers. My rough check: hex-nut pull-through under 6 mm of PETG is well over 2×.
- **Kill check.** The mech expert confirms the lock-bolt uplift with no washer.

**4. Lock FAIL: from the design side, pick fix a + f.**
- **a:** a Ø26 boss under the cushion, which is invisible.
- **f:** a longer rail head A, so the +25 front bolt sits under the rail.
- No new parts and no extra screws for the parent.
- Reject c: 8 bolts on every daily on/off.
- Reject d: Ø12 sleeves aren't in stock, and they are small loose parts.
- Reject e: M8 is a second bolt size and is still 1.64×.

**5. Fewer hardware types and one tool for daily use.**
- **The back.** Change it from M5 (3 mm key) to M6 ISO 7380, so daily on/off needs only the 4 mm hex key. That means the stack screw plus the back lock; the stack-screw lengths have to be checked against stock.
- **The wood screws.** Use one type for both the tacks and the foot: a 4.5 pan head in flush counterbores. Today there are three (4 × 30, 4 × 35 and 4.5 × 30 countersunk).
- **Saving.** Hardware goes from about 9 line items to about 6.

**6. Back gap (3.0–3.4 mm at +25): no shim part.**
- Make the "22" layer a 25, so one rule covers it: moved forward 25, add the 25 layer. The gap becomes 0–0.4 mm.
- This touches closed pick 9 (11/22/44), so it is the owner's call. If the owner says no, use the optional 3 mm rubber. A separate shim is exactly the "extra small piece" the owner dislikes.

**7. Back key: redraw it as a T (needed anyway), captive in the chair.**
- The key stays in the chair and is never a loose part. It is still one key per tilt, because the angle has to live somewhere and the key is the smallest place for it.
- Optional, only if a check passes: drop the daily back-lock screw and let the back be a push stop. Kill check: the forward-pitch moment at a 1.4 kN stop, held by the rear tooth plus the lock bolts alone. The rear tooth alone is 1.06× today, so I expect this check to kill it.

**8. Small car, +25 at 15/30°: forbid it in the instructions.** No geometry change; moving the rear spool would ripple through the rail and tack layout.

**9. Conditional: the chair channel roof.** If the car-ready chair base prints pan-down, the 18.8 mm channel roof is a long bridge. A 45° peaked roof prints clean, and nothing bears on that roof. Check the base's print orientation first.

## What I would NOT change
- **Three tilt runners rather than one runner plus a wedge insert.** A car only ever gets one pair. An insert adds 2 parts, a bolted joint that has to carry 1.4 kN, and a visible seam.
- **The spools.** They clamp the seat skin from below, so they can't merge into the runner.
- **The layer stack 11/22/44 and the separate foot.** The layers are the adjustment, and you print only the ones you need. Merging them would mean reprinting for every car.
- **Making L and R identical.** It would cost the hidden nut slots (idea 3), and mirroring is free.
- **Drop and slide, the click bumps, the Ø13 holes and the chin.** They already pass, and they are the owner's picks.
