---
name: gobabygo-design-principles
description: "Mikey's design rules for GoBabyGo printed add-ons — printable, no points, flowing, functional, then pretty"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-11T22:05:16.290Z
---

Every GoBabyGo add-on part must be, in priority order: **easy to print**, **not pointy** (no sharp corners or edges, safe for kids), **flowing** (smooth organic transitions), **functional**, and then **pretty**.

**Why:** Mikey stated this as the bar for chair add-ons. The parts are for children with disabilities, printed by volunteer chapters.
**How to apply:** Flat bed face and no supports (overhangs ≤45°; bridges only for small hole and nut ceilings). Generous fillets on every exposed edge. Small chamfer on the bed edge, not a fillet. No fastener heads or holes on child-contact surfaces where avoidable. Make the FeatureScript parametric so chapters can resize. Related: [[gobabygo-chair-onshape]]

**Scale and structure (Mikey's correction, 2026-11-11):** size add-ons to THIS chair (seat 250×175 mm) and its users, children 2–4 (maybe 5). Don't use stationary-seating products or my own anthropometric rules to justify bigger parts; v0.4 of the pommel was rejected as way too big. Never cantilever a part past what the chair frame supports. If something must reach out, support it with a pipe tied into the chair's skeleton (the pipe channels through the back and seat). The chair sits on the original car seat location (no legs), unlike a stationary modular chair.

**Ergonomics first (Mikey, 2026-11-11):** "ergonomics and functionality are very important, not only that it fits the model visually." A clean CAD fit check isn't enough. Check every add-on against the child's body: where it touches (e.g. the knees land 105–183 mm past this chair's pan edge for ages 2–5), the clearances (groin) and the clinical purpose, using anthropometric data and a clinician-style review.

**Materials (Mikey, 2026-11-11):** "we don't use steel, only PVC". Structural members are kit 20 mm PVC pipe plus printed PETG plus standard bolts and pins. Design load paths so PVC sees push/pull or short spans, never a long bending cantilever.

**Chair tilt and materials update (Mikey, 2026-11-11):** the chair is sometimes tilted. A tilt mechanism lives UNDER the chair, so add-ons must mount to the chair itself, leave the underside free and never raise the seat. Screws into the chair are OK. A 10 mm carbon rod is an acceptable bought part (alongside PVC). Update 2026-11-12: Mikey has 6 mm carbon rods at home and confirmed carbon is fine; the pommel v0.7 rod channels are sized for 6 mm. Prefer slim interchangeable printed parts on a common mount over chunky blocks.

**Print and comfort details (Mikey, 2026-11-12):**
- Every edge a child's leg can touch needs a big round: 8–10 mm or more. A 1–2 mm round still reads as "pointy" to Mikey.
- Choose a print orientation with one flat bed face and layers that run along the main bending direction.
- A built-in snap-off support is fine if it's minimal and only touches hidden faces.
- Horizontal holes must be teardrops, with the 45° peak pointing up in the print orientation.
- Design fits for Mikey's Bambu P1S and include a fit-test coupon.

**Mechanisms and parts (Mikey, 2026-11-12):**
- Stay mostly 3D-printed + 20 mm PVC. Small bought parts are OK (AliExpress, foam), e.g. spring index plungers or knobs.
- Stability and reproducibility weigh most. Kids hit the add-on harder in a moving car, so no friction-only joints (ball joints, knob-in-slot, PVC clamp collars) in the load path; use pins, teeth or printed holes.
- No drilling PVC: not repeatable between chapters, and it weakens the pipe.
- Do the main mechanics first; extras such as straps and button mounts come later.
- Show options as 3D mock-ups on the real chair with a child to scale; flat diagrams are hard for Mikey to read.

**Joints (Mikey, 2026-11-12):**
- Every connection must locate by its shape (slide in or key in snugly). Screws only tighten.
- Use the chair's joint family: tongue-in-groove, M3 into captive nuts, gussets, teardrop holes.
- Standard screws only: M5 star knobs, M3, and the kit's small wood screws for PVC, which pushes against a back stop like the kit's PVC mounts.
- The plastic must carry the load. Carbon rods are backup, not the main structure.
- Kids bash their heads, so parts must be strong and still sleek.
- Round every edge; no pointy gussets or tips (bad for printing and for kids). Joints should be bulky and screwed tight.
- Prefer few, strong joints. One part per child (e.g. a mast printed at the child's height and reach) beats stacked modules.
- Fine adjustment should be printed variants with clear debossed labels, not adjustable mechanisms, unless they're really needed.
- Headrests: the base model puts the pad on the backrest line extended upward, following the backrest recline. Reach offsets go behind and in front of that line.
- Headrest (2026-11-12): Mikey rolled back to v0.4.1 as the baseline. He disliked the "flow" iterations (lofted mast, glove, flush pocket). Make further visual changes in small steps on that baseline and confirm the direction before big reworks.

Add-on mounts (owner, 2026-11-19): the chair-side mount must look clean when the add-on is OFF. It should read as a neat "add-on location", never as a missing piece of the chair. Every child-touchable edge is rounded (R ≥ 1.5, larger on visible edges), with no scrape points. Remove leftovers of superseded mounts entirely.
Visible openings are fine if they look deliberate, "like a car exhaust tip": fully radiused flared lip, constant wall, smooth inside, following the part's flow. Never ragged, sharp-cornered, or looking like a missing piece.
