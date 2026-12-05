# The binding rule table

These rules are binding on every concept. The machine copy is `scripts/rules.json`: the check scripts judge against it, so a limit
changes only there, and only with an owner decision logged in DECISIONS.md.

Sources:
- the memories `gobabygo-design-principles`, `gobabygo-cad-quality-gate`, `gobabygo-hardware-from-stock`, `gobabygo-chair-car-fit`, `gobabygo-chair-onshape` and `gobabygo-pommel-body-reference`;
- r5c `latch_rethink/PROBLEM.md` and the lane logs.

The CAD-phase versions of these checks (R1.5 edge probe, D3b, kit-sharp, arm rest) are in the gobabygo-onshape-cad skill.

## Measured at gate 3

| id | rule | limit | check |
|---|---|---|---|
| FIT | at least one collision-free layout in the REAL room, every pose of the stroke | ≥ 1 | `fit2d.py` |
| PRESS-MU02 | release press, worst thumb position (centre ± 5), μ 0.2 | ≤ 12 N | `forces.py` |
| PRESS-MU03 | the same, at μ 0.3 | ≤ 15 N | `forces.py` |
| PRESS-MIN | press at the thumb centre, μ 0.2 (not a hair trigger) | ≥ 8 N | `forces.py` |
| RETURN | the button comes back by itself, μ 0.3, latched and along the stroke | ≥ 1.5 N | `forces.py` |
| RELATCH | the bolt snaps home by itself, μ 0.3 | ≥ 1.5 N | `forces.py` |
| INSERT | one-hand blind connect | ≤ 25 N | `forces.py` |
| SPRING-SOLID | spring margin to solid at the hard stop | ≥ 1 mm | `forces.py` |
| SPRING-ONE | ONE spring type in the kit; two side by side for more force; a real buyable item | 1 | `forces.py` |
| VALID-MU0 | the force model at μ 0 equals virtual work (the model is consistent) | ≤ 0.01 N | `forces.py` |
| STR-LATCH | latch parts ≥ 2× the 348 N fuse | ≥ 2.0× | `strength.py` |
| STR-WING | the wing ≥ 1.3× the load at which the first reprintable part gives | ≥ 1.3× | `strength.py` |
| STR-STALL | a 50 N forced press on a jammed latch: allowable 9 MPa (18 cross-layer / 2) | margin ≥ 1 | `strength.py` |
| PINCH-5 | no finger-accessible gap closes through 5 mm along the connect or release motion | 0 mm² | `pinch.py` |
| PROBE-CLOSE | no 5.5 mm probe fits in the space a returning part closes into | 0 centres | `probe.py close` |
| TRAP-KITOFF | kit off: no opening 5.5–12 wide and ≥ 10 deep | depth < 10 mm | `probe.py trap` |
| ASM-PATH | every part gets in along its path (snap arms as flex zones) | ≤ 0.01 mm³ | `assembly.py` |
| PRINT-UNSUP | stated print orientation: no unsupported flat down-face, no bridge > 11 | 0 | `printcheck.py` |
| PRINT-OVH | down-facing area steeper than 45° | ≤ 50 mm² | `printcheck.py` |
| XMAX | kit \|x\| | ≤ 165 mm | concept geometry / CAD skill |
| TIMEBOX | a search stops at 20 min, or at once when its control finds 0 | 20 min | `fit2d.py`, `run_proofs.py` |

**The pinch rule** is the owner's: "no gap closes below 5 mm". The stricter "never pass through the 5–12 band" rule was explained to them and not adopted. The reasons: pads go on before the child sits; the motion is a hand push, not a spring snap; and the collar stops at 5.5 mm (see the `pinch_rule` explainer). `pinch.py` reports the 5–12 band area for information only.

## Paper rules (gate 1 / 2 / the safety veto; check them by reading the concept)

**Safety and touch**
- R ≥ 1.5 on every edge a finger can reach. Edges a child's leg can touch: R 8–10+. A 1–2 mm round still reads as "pointy" to the owner.
- No sections that taper into a snapping point.
- No fastener heads or holes on child-contact surfaces. Screw tips end inside the nut.
- Pads go on BEFORE the child sits (the build guide says so). Design for a parent forcing the button (50 N) while the child leans.

**Envelope**
- Nothing on the child-side wing face (D3b = 0). The wing bulge goes outboard only, ≤ about 15 mm. Don't move existing wing features (S1/S2 slots, the teardrop, the hole column, the z186 hole).
- Nothing behind the chair back below z 260. The rear mounts are the M5 rows at z 373 (x ±37.5) and z 296 (x ±30).
- The underside stays free (a tilt mechanism lives there). Never raise the seat. Never cantilever past the frame.
- Size the add-on to THIS chair (seat 250 × 175) and to children aged 2–5. The pommel keep-low rule: nothing taller than ~10 mm closer to the backrest than 145 mm (ages 2–3) or 170 mm (ages 4–5).

**Structure**
- Plastic carries the load. Joints locate by their shape (slide-in, key, dovetail); screws only retain.
- No friction-only joints in the load path.
- No steel: PVC, PETG, carbon, standard bolts. PVC sees push/pull or short spans only. No drilling PVC.
- A reprintable kit part gives before the wing.

**Hardware**
- Real nuts only, no printed threads. DIN 7991 countersunk screws from home stock, reusing the chair's sizes (M3, M5×25, M5×30), otherwise M5. Fasteners are never on the AliExpress list.
- ONE spring type. Read the cart before listing anything. Every bought part is a real listed product. Cushions need no sewing.

**Print (Bambu P1S, PETG)**
- One flat bed face. Overhangs ≤ 45°. Horizontal holes are teardrops, peak up. Bridges ≤ 11.
- No internal supports. A minimal snap-off support is allowed on hidden faces only.
- Layers run along the main bending direction. Every part has a stated orientation. Include a fit coupon.

**Mechanism**
- One-hand blind connect, with a click. Press 8–12 N. A visible "not latched" tell.
- Small parts captive. The kit can't be assembled wrong.

**Look**
- It reads as ONE flowing piece: flush joints, no ledges ("button on a ledge" was rejected), few lines, no visible nuts.
- The add-on location looks clean with the add-on off. Openings look deliberate, "like a car exhaust tip".
- "Chair production bar." Mock-ups must be convincing and built on real meshes; label every approximate part.

**Process**
- Change nothing approved without asking. List every deviation.
- Never merge to Main without the owner's own words.
- Decisions marked CLOSED stay closed.

## Adding a rule

1. Add it to `rules.json` (id, text, op, limit, unit, check, source).
2. Add a row here.
3. If a script measures it, add the measurement and its negative control to that script.
4. Log the owner decision that created it.
