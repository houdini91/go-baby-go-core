# ID / 3D modeller proposal: carmount r1 (2026-12-01)

Numbers: "meas" = measured on the l62 chair meshes (`work/geo.py`, `work/piv.py`); "EST" = estimate. The car photo estimates had not arrived (`research/cars/estimates/` empty), so the cars are the PROBLEM.md ranges. Sketches: `sketches.html` (S/M/L × seat in/out, 4 tilt poses, top views), `side_0deg.svg`, `side_30deg.svg`, `top_z1.svg` (traced with section_svg.py, concept dashed).

## 1. Ruled out before drawing
- **Cheeks on the arm-rest walls:** the chair is already 330 wide (meas, x ±165). The smallest seat pads are 318–320 (12.5–13 in). Any cheek makes it wider still.
- **One-piece plate under the whole chair:** 330 × 200 meas against the 256 mm P1S bed.
- **Classic tilt-in-space pivot at the CG:** the rear-bottom drops 49–53 mm at 30° (meas). The whole chair would ride about 50 mm higher at every angle, and the back still swings rearward.
- **Pivot high on the back (z 296):** the back stays put, but the CG rises 106 mm and the front wedge is 153 mm tall at 30° (meas). That hurts the 15° side-tip margin.
- **Recline ratchet or sofa hinge:** dynamic and one-way (offshelf §2). Avoid.

## 2. A (recommended): "wedge + back stay", fixed parts, no moving joint
**How it works.**
1. A **car plate** stays in the car. It is two printed halves on two 20 mm PVC rails.
   - Mode A (seat in): 4 M6 through the car seat, with printed backing plates underneath.
   - Mode B (seat out): the rails run to the side walls and end in printed shoes, each with 2 M5 and a 40 × 60 backing plate. A rim-clamp shoe is the ledge variant.
2. **One wedge per angle (0/10/20/30)** slides onto the plate's front-loading dovetail. 2 M5 knobs hold it; each knob is a printed knob on a real M5 screw.
3. The chair bolts to the wedge with its existing bike-chair 4 × M6, which run into captive nuts in the wedge.
4. **Virtual pivot = the chair's rear-bottom edge.** That gives the lowest CG rise: +25/43/53 mm, and the front edge rises 35/68/100 (meas).
5. **Found while drawing:** at that pivot the back would go INTO the car wall below its top, by 47/98/159 mm at z 260 (meas). So each wedge also sets the chair **forward**: 22/69/123 mm in the M car (EST, from the wall height). The legroom cost at 30° is about 96 mm net.
6. A **back bridge** (a printed blade on the free z 296 M5 pair, above the z 260 flush zone) and a **back stay** with 4 labelled holes run to a wall shoe. On cars with no back (ATVs), the stay goes to a 20 mm PVC goalpost on the plate. That braces the back at every angle.

**What the parent sees and does.**
- Once per car, a volunteer fits the plate and the shoes. EST 45 min, with a drill, a 4 mm hex key and a 10 mm spanner.
- Daily: chair + wedge slide in as one unit from the front until the wedge face sits **flush** with the plate face. Then 2 knobs, then 1 ball-lock pin in the stay.
- **Latched tell:** a step at the joint means "not home", and you can feel it blind. The pin's ring sits flat on a "0/10/20/30" engraved collar.
- Changing the angle is a bench job: swap the wedge (4 M6) and the stay hole. A therapist decides it, not daily.

**What the child touches.**
- Kit on: the seat only. The M6 heads stay in the existing counterbores under the cushion.
- The wedge front sits 10 mm behind the seat edge, with R 8–10 on its edges for the calves.
- Kit off: the car plate with a dovetail channel at least 20 wide. That is outside the 5.5–12 trap band; the probe must confirm it.

**Look.**
- The wedge sits only under the base (x ±88), so there is a 77 mm **shadow gap** under each arm rest. The chair reads as one piece that floats; the mount disappears.
- The wedge sides continue the base's side planes flush. One crease, no ledges.
- No nuts are visible: every nut is captive inside.

**Print orientation.**
- Wedges: flat bottom on the bed, the slope up. The 30° wedge is 176 × 185 × 112, EST.
- Plate halves: flat face down. The dovetail undercut is at 45°.
- Bridge and stay: on their sides, so the layers run along the length.
- Nut slots are horizontal teardrops. Lighten each wedge as an open frame underneath, without internal voids.

**CAD effort:** 1 parametric wedge feature (θ, set-forward) + plate + bridge/stay + shoes. About 1.5 days, EST.

## 3. B (runner-up): pin-plate cradle (tool-free angle)
**How it works.** The same plate and stay. Under the base, a cradle carries the pivot at the rear-bottom edge. Two fins at x ±70 hold a front index arc at R 180 (10° = 31 mm), locked by a Ø6 ball-lock pin (₪10.59).
- **Parent:** pulls 2 pins, tilts, and re-pins.
- **Child:** a gap under the thighs at the front that closes as the chair is lowered. That needs a skirt and the rule "no child in the chair when changing the angle".
- **Print:** the fins print on their sides.
- **CAD:** about 2.5 days.
- **Why it is second:** it adds a closing gap, which is a PINCH-5 risk and our history. The owner also prefers fixed parts.

## 4. Dead ends → answer
| dead end | A's answer | number |
|---|---|---|
| luggage straps "not effective" (offshelf) | bolts + shape-locked dovetail; a strap only as a tether | 0 friction joints in the load path |
| long frame tipped forward (Hackaday) | the plate stays inside the chair footprint + set-forward | CG within 38 mm of the rear edge at 30° (meas) |
| seat holes didn't match (NAU) | the chair's own 4 × M6 pattern; drill guide printed into the backing plate | 90 × 87.9 (meas) |
| rivet nuts spin in PE | through-bolt + 40 × 60 backing plate | — |
| "button on a ledge" / many lines | no button; flush wedge, shadow gap | 1 crease |
| turn pinch 1,460 mm² / 7.7 kit-off trap | no motion with the child in; channel ≥ 20 | trap probe to confirm |

## 5. What the proof must show
- **fit:** each angle in S/M/L, back clear of the wall with set-forward ≥ 0, legroom ≥ (EST) 250 mm to the dash.
- **strength:** 1.4 kN forward at z 150–250 + 850 N vertical; the dovetail and the rear M6 in tension; the wedge as an open frame; first-gives = a reprintable part.
- **tip:** 15° sideways at 30° tilt with the CG raised 53 mm.
- **probe trap:** the kit-off plate.
- **pinch:** B only.
- **print:** printcheck on each wedge.
- **Coupon:** a 40 mm dovetail slice + knob, and a backing-plate pull-out on 2.5 mm PP.

## 6. Risks
- Set-forward up to 123–185 mm at 30° eats legroom in small cars; 30° may not fit an S car (EST, needs real cockpit lengths).
- 4 wedges come to about 0.9 kg PETG and about 30 h of printing (EST).
- The car outlines are guesses.
- The mode-A wall is a soft, reclined car seat back, so the stay needs a wide shoe there.

## BOM (A, ₪; prices from offshelf links unless EST)
| item | qty | cost |
|---|---|---|
| PETG, about 1.7 kg (plate, 4 wedges, bridge, stay, shoes, backing plates) | — | 140 (EST, ₪80/kg) |
| 20 mm PVC, 1.5 m | 1 | 12 (EST, local) |
| Ø6 ball-lock pin | 1 | 10.59 |
| DIN 9021 M5 washers | 1 pack | 3.70 |
| 25 mm cam strap (tether) | 1 | 3.67 |
| M6 × 35 ×4, M5 × 25/30 ×10 + nuts | — | stock |
| **Total** | | **≈ ₪170** |
