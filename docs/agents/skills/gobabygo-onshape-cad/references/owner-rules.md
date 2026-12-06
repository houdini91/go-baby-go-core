# Standing owner rules (GoBabyGo add-ons)

These are binding on every lane and reviewer. Sources:
- the memories `gobabygo-design-principles`, `gobabygo-cad-quality-gate`, `gobabygo-hardware-from-stock`, `gobabygo-chair-car-fit` and `gobabygo-chair-onshape`;
- the r5c lane and reviewer briefs (scratchpad `lane20–32_brief.md`, `review2_brief.md`).

Where a rule has a number, the check that measures it is in `checks.md`.

## Priority (the owner's order)
1. Easy to print.
2. Not pointy.
3. Flowing.
4. Functional.
5. Pretty.

The parts are for children aged 2–5 with disabilities, printed by volunteer chapters. Ergonomics count, not only the CAD fit: check against the child's body and the clinical purpose.

## Safety and touch
- **R ≥ 1.5 on every finger-reachable edge,** and larger on visible edges. Edges a child's leg can touch: R 8–10+. A 1–2 mm round still reads as "pointy" to the owner.
- **No pinch:** no finger-accessible gap may close through 5 mm (the 12 → 5.5 collar closing is accepted).
- **No kit-off finger trap:** no opening 5.5–12 mm wide and ≥ 10 mm deep.
- No fastener heads or holes on child-contact surfaces. Screw tips end inside the nut.
- Pads go on BEFORE the child sits. PRINT_GUIDE says so.

## Geometry envelope
- Kit |x| ≤ 165.
- The wing's child-side (inner) face is untouched (D3b = 0). Extra thickness goes outboard only, ≤ about 15 mm.
- The chair back sits against the car wall: nothing behind it below z 260. Rear mounts are the M5 rows at z 373 (x ±37.5) and z 296 (x ±30).
- The underside stays free (a tilt mechanism lives there). Never raise the seat. Never cantilever past the frame.
- Size the parts to THIS chair (seat 250 × 175) and to children aged 2–5. Don't size from stationary-seating products.

## Structure and joints
- Plastic carries the load. Carbon rods are a backup.
- Every joint locates by its shape (slide-in, key, dovetail); screws only tighten.
- No friction-only joints in the load path.
- Wing ≥ 1.3× first-gives. Latch parts ≥ 2× the 348 N fuse (60 °C below the fuse is an accepted deviation).
- PVC sees push/pull or short spans only. No drilling PVC. No steel (PVC, PETG, carbon, standard bolts).
- Prefer few, strong joints. Use one part per child size over stacked modules.

## Hardware
- Real M5/M3 nuts only, no printed threads. DIN 7991 countersunk screws. Reuse the chair's sizes (M3, M5×25, M5×30), else M5.
- Fasteners come from home stock: never put them on the AliExpress list. Read the cart before adding anything.
- **ONE spring type** everywhere. For more force, put two side by side. It must be a real, buyable stock item, cited with its source.
- Every bought part is a real listed product: no invented parts. Cushions need no sewing.

## Print (Bambu P1S, PETG)
- One flat bed face. Overhangs ≤ 45°. Bridges only for small hole and nut ceilings. No internal supports. A minimal snap-off support is OK on hidden faces only.
- Horizontal holes are teardrops, with the peak up in the print orientation.
- Layers run along the main bending direction. A small chamfer at the bed edge, not a fillet.
- Every part has a stated print orientation. Include a fit-test coupon.

## Mechanism
- One-hand blind connect with a click. Press 8–12 N (≤ 12 at μ 0.2, ≤ 15 at μ 0.3). Return ≥ 1.5. Re-latch ≥ 1.5. Insertion ≤ 25. Margin to solid ≥ 1 mm.
- Small parts are captive, and the kit can't be assembled wrong. Show a visible "not latched" tell (orange), hidden when latched.

## Look (quality gate)
- Assembled, it reads as ONE flowing piece: flush outer surfaces where parts meet, no steps, no ledges, no leftover gaps, few lines. The owner rejected "a button on a ledge".
- Smooth single lofts and sweeps, with sections square to the path. Use splines (`skFitSpline` / `opFitSpline`), never polylines.
- No visible nuts or bulging bosses. Visible openings look deliberate, "like a car exhaust tip": a radiused flared lip and a constant wall.
- Add-on mounts look clean with the add-on OFF. Remove superseded mounts entirely.
- Before showing the owner, look at every part, and put screenshots beside the approved render from the same view, with the wing visible. "A high quality product."

## Process
- Change nothing in the approved design without asking. List every deviation and get an OK.
- Throw a visible error in FS. Never fall back silently.
- Build on a branch. Never edit chair Main or merge without the owner's OK, in their own words.
- Never type credentials. Save no Onshape version unless asked.
- The Onshape MCP is APPROVED (owner, 2026-11-26: "use what you can"; the old "never use the MCP" rule was never the owner's). It has 2,500 requests/yr with no overage, so ration it: about 60 a lane, and `get_api_usage` at the start and the end. Never change the allocation.
- Decisions marked "not to be re-opened" stay closed. Accepted deviations (r5c): L-LO arm rest 9.1 mm (target 12), wobble about 0.9 mm at 60 mm, 60 °C below the fuse, 3 notches at the wing edge.
- The owner reviews by looking: real geometry on the real chair, the direction first, every item AGREED / RECOMMENDED / OPEN (see the memory `gobabygo-design-doc-reference`).
