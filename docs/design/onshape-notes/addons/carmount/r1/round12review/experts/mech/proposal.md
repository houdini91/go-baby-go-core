# Round 12 review: mechanical expert (paper only, every number is an ESTIMATE)
Base: round 11 (D-cm-046/047). Load cases from the brief: hard stop 1.4 kN, 850 N vertical per side, hot PETG at 60 °C (bearing 8.33, shear 6, bend 13.33 MPa), need ≥ 2×. Calcs: `work/hand12.py` → `work/hand12.json`. Sketch: `idea1_lock_section.png`.

## Ranked ideas

**1. Let the hardware we already have carry the hard-stop shear: snug pockets, +1 washer.** *(Kills 3 FAILs at once: chair 1.23×, runner 1.71×, open rail 0.86×.)*
- Change, chair: make the lock counterbore Ø20.4 (snug on the Ø20 washer, was Ø21) and 6.6 deep. Stack 2 Ø20 washers under the ISO 7380 head. The head stays flush, and the washers now push on the counterbore wall like a steel puck. The 1-washer version gives 1.99× (borderline).
- Change, runner: make the nut layer of the side slot 10.2 wide in y (nut flats), and keep the washer layer at 20.6. The nut then bears on the slot walls, and it can no longer spin.
- ESTIMATE, at 350 N per bolt: chair 2.52×; runner under a head 2.95×; runner over the open rail (+25 front bolt) 2.09×. Control: 3 mm grip gives 0.43× (red).
- Tilt runners (15/30°) are 50–100 mm tall at the lock stations. Drop the nut 8 mm deeper there and the grip of 20 mm alone gives 2.86×. Only the 0° runner needs the nut-flat trick.
- Removes: fix options a (boss), b/c (3–4 bolts), d (sleeves, not in stock) and f (re-layout). Adds one stock washer per bolt; no new part types.
- Risk: the parts only share the load once the clearances close. The shank has 0.3 mm radial play; the washer has 0.2 + 0.2. Print tolerance on Ø20.4 matters.
- Kill check: a printed coupon (pan slice + runner slice + bolt) at 60 °C, pushed with 700 N (2 × 350). FAIL if it slips more than 0.5 mm or the walls crush. If the shank is still overloaded first, open the chair hole to Ø6.8 so the washers engage first.

**2. The small-car "+25 at 15/30°" punching FAIL is a model error, not a design problem.** *(Kills 1 FAIL with no geometry change.)*
- proofs11 computed +25 as `tip(θ, o+25)`, with the rear spool at chair y 96. That moves the rear spool forward with the chair. In the real build the runners stay put (they are tacked with the chair at position 0), so the lever L does not shrink by 25.
- With the runner fixed: 15°/+25 punching 2.08×, plate 2.42×; 30°/+25 2.10× / 2.44×; 0°/+25 2.67×. My code reproduces r11's 1.72× as a control.
- So no "forbid +25" rule is needed and the rear spool does not have to move.
- New case to check instead: at +25 the chair front sits 24–29 mm ahead of the runner nose. The front-edge load (about 1.19 kN per side at the hard stop) then bends the chair pan over the nose. Round 11 did not check this. Kill check: a pan-section bending calc at the nose; if the pan is about 60 × 20 solid it is ~1.5× (ESTIMATE, the section is unknown).

**3. Rear tooth alone (1.06×) is a bolts-missing case: rate it as a moment about the front pivot with the bolts in.**
- The forward lock already depends on the bolts. With no bolts the chair slides off the front on the first hard stop, so "teeth only" isn't a real 2× case.
- With the bolts in, the tipping moment is taken by TR (1.06 × 850 N at a 157 mm lever) plus 2 bolt washers (2262 N each at 57 and 82 mm): 3.4× (rigid ESTIMATE). Moving one bolt to the rear (idea 8) gives 5.0×.
- Kill check: the bolt preload must survive 60 °C creep, so re-torque after the first warm week. A printed coupon on hold-down with a bolt left loose should still hold ≥ 1×.

**4. Rear tack goes through the runner's unused lock hole (y −58.4). The dedicated Ø4.5 tack hole goes.**
- At position 0 (tacking), runner hole −58.4 is free. Put the second Ø13 pan access over it, so the chair access holes are at −58.4 and 16 (were 16 and 44).
- A 4 × 30 tack passes the pre-fitted M6 nut (minor Ø ~4.9). The Ø8 head sits on the runner top.
- Gains:
  - one runner feature fewer;
  - one tack screw size (4 × 30 ×4, all removed later);
  - the tack span grows from 28 to 74 mm, so the runner holds square better while you drill;
  - today's chair hole at 54.5 no longer clashes (r11 had to fill it), so the car-ready base differs less from today's;
  - pan ligament: −58.4 access to the −33.4 counterbore is 8 mm (≥ 4).
- Kill check: driver reach at −58.4 past the arm rests (pan flat there); trap probe at the new hole.

**5. Back gap at +25 (3.0–3.4 vs ≤ 2): the gap is exactly 25 − 22, so fix it with a part we already have.**
- No new print: stick the cart's 3 mm rubber (D-cm-037) on the rear face of the 22 layer. It squeezes to 2.5, leaving a 0.5–0.9 mm gap.
- Cleanest, but it reopens the closed layer sizes (D-cm-045 #9): layers 11/25/44. Install resolution doesn't matter, because the runners are always placed against the stack at position 0; only the +25 increment has to match. The shim part goes away.
- Kill check: rubber creep at 60 °C under the rearward load (re-measure the gap after an oven soak).

**6. Back key: one profile, docked by a taper.**
- Redraw the key's chair side as the T-slot profile minus 0.4 (kills the 450–920 mm³ clash). Make its stack side a 20° tapered tongue into a matching groove on the front of every layer and the foot. It self-centres laterally as the chair slides back, and the M5 back lock carries fore-aft.
- Same part count, but the "lanes open" fudge goes and nothing needs to line up by eye.
- Kill check: the clash re-run at 30°/+25 (the 10,300 mm³ case), and print the key without supports.

**7. Put the relief windows back (D-cm-048). The margin is there.**
- At 15/30° the runner's chin is 3–7× and the rail neck 6.8×. Windows cost almost nothing if a solid band of at least 10 mm is kept under the rail heads and around each nut slot and spool column.
- Kill check: the runner bending at the chin with the windows in (round-8 style section check), and the 4 mm ligaments.

**8. (Only if the idea-1 coupon fails) move one lock bolt per side to the rear: chair y ≈ 60, runner 60/35 (both under head B).**
- Uplift 5.0×, and the bolts are 68 mm apart instead of 25.
- Costs:
  - a re-layout (the nut slot passes 0.8 mm under the front spool spot face: tight);
  - the chair counterbore lands near the pan curve (flat to ~64).
- Kill check: ligament and pan-curve sections.

## What I would NOT change
- **Dovetail rail + 18 mm teeth, drop-and-slide, click bump:**
  - 2.12× uplift with both teeth;
  - self-centring;
  - no front screw, nothing ahead of the chair;
  - owner-closed.
- **2 M6 per side, M6 size:** 3–4 bolts or M8 add daily screws or a new size. Idea 1 gets 2× with the same 2.
- **Spools at 16/96 and the 90 mm foot with 4 screws:** they pass (2× to a 44 stack); idea 2 removes the only reason to move the rear spool.
- **No extra key or lug parts and no steel sleeves:** the owner rejected small extra pieces, and sleeves aren't in stock. Idea 1 reuses the washers and nuts as the "sleeve".

## Two FAILs (or more) with one change
- Idea 1 fixes all three M6 lock FAILs. It also makes idea 3's moment case valid (bolts at 2×), so 4 of the 6 open items go together.
- Idea 2 fixes the small-car FAIL with no change at all.
- Left after 1–3: the back gap (5) and the key clash (6), which are both small redraws.
