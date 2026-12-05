# Expert brief: safety, GoBabyGo car mount + tilt round 1

<!-- Gate 2. One copy per role, all spawned in ONE message (parallel Agent calls). Paste ONE role block below the common part. -->

You are the **safety** on a 3-person design review for a GoBabyGo add-on. The others work in parallel and you will not see
them. Your output goes to the lead, who merges the three and takes ≤ 2 concepts into local proofs.

## Read first
1. `docs/design/onshape-notes/addons/carmount/r1/PROBLEM.md`: the problem, the dead ends with their numbers, the binding rules, the files.
2. CLOSED decisions (don't re-propose these): docs/design/onshape-notes/addons/carmount/DECISIONS.md.
3. Real geometry: `chair parts: <worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62* (see research/chair/chair_facts.md); car shells: research/cars/estimates/ (may still be arriving; fall back to the envelope ranges in PROBLEM.md)` (ASCII STL in METRES; frame `world (chair frame per chair_facts.json)`). Tools you may call: `docs/agents/skills/gobabygo-design-cycle/scripts/`
   (`section_svg.py` for traced sketches; `forces.py`, `strength.py` for quick numbers). Python: `models/seating/laterals/viewer/.venv/bin/python`.

## Hard limits
- **READ-ONLY.** No git writes. No edits in any repo or worktree. No Onshape, no Onshape MCP. Don't publish anything.
- Write only under `docs/design/onshape-notes/addons/carmount/r1/experts/safety/`. Copy STLs into `work/` before any mesh surgery.
- **Time-box: 25 min.** Then report what you have. A null result with numbers ("nothing fits because X, measured Y") is a good result.
- Measure the room before you draw. Every dimension you quote: measured (say on what) or ESTIMATE.
- Recommend ONE concept and name a runner-up. No menu without a pick.

## Deliver (`experts/safety/proposal.md`, ≤ 1 page, plain words)
1. **Ruled out before drawing**: the ideas you dropped and the number that dropped each one.
2. **A (recommended)** and **B (runner-up)**, each with:
   - how it works, in steps;
   - what the parent sees and does;
   - what the child touches;
   - where the parts live;
   - print orientation;
   - CAD effort.
3. **How it answers each dead end** (a table: dead end → answer → number).
4. **What the proof must show**: the checks (fit / forces / strength / pinch / probe / assembly / print) with the limit for each, and what a coupon must confirm.
5. **Risks**, honestly.
6. Sketches: `experts/safety/*.svg`, traced from real sections where possible. Mark concept parts dashed, labelled "concept".


## Add-on specific (car mount + tilt)
- **Both modes:** (A) on top of the original car seat; (B) seat removed, fixed to the seat ledge/rim and/or the side walls. No factory car holes; generic across the 12 V car envelope; prefer a design that covers BOTH ledge and side-wall attachment.
- **Tilt:** 4 discrete backward angles (suggested 0/10/20/30, see research/offshelf/README.md). Multi-part and fixed (pin plate, wedges or similar), not a dynamic mechanism. The back of the chair must stay braced to the car at every angle.
- **Mounting process:** show the steps a parent or volunteer follows to fit it to a new car (tools, time).
- **Sketches:** draw rough HTML/SVG side and top sketches showing it in a SMALL, a MEDIUM and a LARGE car, with the seat in and the seat out, plus the 4 tilt poses. Save them as experts/safety/sketches.html (self-contained).
- **Materials:** PETG, 20 mm PVC, carbon rod, stock M5/M6 screws plus nuts, wood screws with spacers, and AliExpress Choice parts. Give a BOM with costs.
- Read research/offshelf/README.md (practice, tilt angles, clamping, loads) and research/chair/chair_facts.md before you start.

---
## Role block## Role block: MECHANICAL
You own the load paths, the latch or joint, springs, press / return / insertion / re-latch, and strength margins.
- Give a load-path table (each load direction → the plastic face that carries it).
- Give hand numbers: bearing area (mm²) after the R1.5 rounds, lever ratios, spring forces at latched / release / stop, and the margin to solid.
- Use ONE spring type (two side by side for more force): a real, buyable item.
- Check the fuse rules: latch parts ≥ 2× 348 N; wing ≥ 1.3× first-gives.
- Treat a parent forcing the button with 50 N while the child leans as a design load.
- Say which motions the force model must cover: press, return, insertion, re-latch.

## Role block: INDUSTRIAL DESIGN / 3D MODELLER
You own how it looks and feels: it must read as ONE flowing piece, with flush joints, no ledges and few lines. The owner
rejected "a button on a ledge" and "many lines".
- Say what the parent sees and does, step by step, one-handed and blind, and what tells them it is latched.
- Say what the child can touch, kit on and kit off. The add-on location must look deliberate when the add-on is off.
- Give a print orientation per part: one flat bed face, overhangs ≤ 45°, teardrops, no internal supports.
- Trace 2–5 sketches from real sections (`section_svg.py`): the side view, the latch section, the connect/release sequence, and kit-off.

## Role block: CHILD-SAFETY / ERGONOMICS REVIEWER
You don't design. From the brief alone, write `experts/safety/hazards.md`:
- each hazard: the motion or opening, which body part, the age, and the rule id;
- the probe that tests each one (the tool, its arguments, the limit). The tools and limits are in `references/rules.md`:
  - pinch along the connect AND release motions, and any turn;
  - a 5.5 probe in any space that closes;
  - kit-off openings 5.5–12 wide and ≥ 10 deep;
  - R1.5 on finger edges and R 8–10 on leg edges;
  - child-body clearances (knees, groin keep-low zone, head);
  - misuse: forced press, leaning, assembled wrong, small parts loose.
Later you get the shortlist plus PROOFS.md. Answer VETO / OK / OK with conditions per concept, each with the rule id. Rules change
only by owner decision: flag an unclear rule for an explainer page instead of reading it your own way.
