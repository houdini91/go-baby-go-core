# page13/new: concept pictures for the car-mount decision page (open points: rail joint, rail profile, tacking, runner to seat, tilt 15)

Concept shapes only (no strength numbers). Car shells and seats are ESTIMATES. Anything marked "rough concept" in the picture is a quick sketch.
Made offline with work/shots13.py (it reuses the page12 helpers copied into work/: shots.py, lib12.py, gl12.py, kit12.py).
Rebuild: `PYTHONDONTWRITEBYTECODE=1 <l10venv python> work/shots13.py [name ...]` (about 1–4 s per picture).
Mesh cache: work/cache8 = symlinks to round8/work/mesh_cache plus the new 15° files (lib12 points build11 here, so nothing is written into round8).

Rail layout used in every rail picture: the rail is printed on top of each runner (z 0 to 6), cut away over the front spool bolt (y 16), and stops with a tapered lead-in before the rear spool bolt (y 96). The chair slides on from the back. Positions 0 / +25 / +50 = chair moved forward. The lock point in the chair is at y 80, so it uses runner holes at y 80 / 55 / 30.

- lock_A_bolts.png: Lock A. Rails on both runners, channel under the chair (purple, see-through). Click bumps and a hole at each position. Two M6 go down from inside the seat (under the cushion) into the runner. Chair shown at +25. Rough concept.
- lock_A_bolts_2.png: Side view. Solid chair at 0, see-through chairs at +25 and +50. Red ticks mark the three runner lock holes. The runner front always stays behind the chair front.
- lock_B_pin.png: Lock B. Same rails. A spring pin with a pull ring sits in a printed cup on the seat pan (right side only; the left rail only guides). The pin drops into the hole for each position. Rough concept.
- lock_B_pin_2.png: Close-up cut along the right rail: pull ring, steel pin Ø6, spring, printed cup and cap, pin tip 12 mm into the rail and runner, and the next hole (+25). Rough concept.
- lock_C_cam.png: Lock C. Same rails with no holes or bumps. A cam lever on each chair side, near the rear, turns an eccentric inside the seat pan. The eccentric presses the rail down to clamp it at any spot. Scale marks on the rail. Rough concept.
- prof_A_dove.png: Dovetail rail. Left: cut across (12 wide at the root, 18 at the top, 6 tall, 0.4 clearance in the chair channel, click bump). Right: the back end of the runner rail with the tapered lead-in, and the rail stopping before the rear spool bolt.
- prof_B_T.png: T-rail, cut across (stem 9 wide, head 18 wide, 7 tall). The T-channel in the chair is outlined in purple. Rough concept.
- prof_C_flat.png: Plain rounded rail, cut across (16 × 6, no undercut). The chair would lift off if the bolts or pin were out. Rough concept.
- tack_A_boltholes.png: Chair on the car (Jeep, 0°). A driver goes down through the chair's own M6 holes to a 4 × 30 pan-head screw in the runner's bolt hole, into the car seat. No extra holes and no bush.
- tack_A_boltholes_2.png: Section through the front M6 hole: driver shaft in the Ø6.6 chair hole, pan head sitting on the runner, tip in the car seat. The note says the screw head (Ø8) will not pass the chair hole, so the screw goes into the runner before the chair goes on.
- tack_B_front.png: Ø13 access holes in the seat pan at the front only (one per runner). At the rear, the tack goes through the rear M6 hole.
- tack_C_tape.png: No tacks. Two tape pads under each runner. The chair is lifted off (see-through, red arrow) and the runners stay put. Rough concept.
- seat_A_spools.png: Today's method, exploded: M6, runner, seat skin with Ø41 hole-saw holes (red), and the printed spools (boss in the hole, plate under the skin, nut inside).
- seat_B_screws.png: Self-tapping 5 × 40 screws with printed Ø28 washers, 3 per runner, straight into the seat plastic. No spools, only pilot holes. Rough concept: the screws grip only about 2.5 mm of plastic.
- seat_C_bolt.png: Exploded: 3 M6 × 35 per runner through Ø7 holes in the skin, into one long printed backing strip (40 × 210 × 6) with hex nut pockets, under the seat skin. Rough concept: the strip goes in from under the seat.
- tilt15.png: Side view of the 15° runner in the medium car (Jeep) with the chair on it. A red dashed line marks the chair front. The joint is drawn as it is today (keys); the rail is not drawn here.

How the chair gets onto the rails (new point). Sliding on from the back needs about 200 mm of room behind the runners, which is inside the car seat back.
- on_A_drop.png: Drop and slide. The rail on each runner has two 25 mm gaps (y −55..−30 and 4..28). The chair keeps short teeth (what is left of the channel lips, 20 long, purple). The chair drops straight down with the teeth through the gaps, then slides back 25 mm so the teeth sit under the rail heads. Red arrows show the drop and the slide. The chair at drop height is see-through. Rough concept.
- on_A_drop_2.png: Side view cut at the right rail. The chair at drop height (see-through, 25 mm forward) and the engaged chair (solid). Pale purple = teeth at drop, purple = teeth engaged under the heads. Rough concept.
- on_B_front.png: Slide on from the front. The chair starts held over the footwell, 210 mm ahead of its place (see-through), and slides back onto the fixed rails. The red dashed line is the car seat front edge. Rough concept: someone holds the chair level at rail height the whole way.
- on_C_loose.png: First install only. The chair is slid onto the loose runners on the bench, and the whole thing is lowered into the seat (spools already in). Later removals still need A or B.
