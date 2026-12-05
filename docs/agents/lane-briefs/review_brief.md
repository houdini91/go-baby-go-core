# Independent review: GoBabyGo side-pad mount X, round 5c (READ-ONLY)

You are an independent reviewer. You have no stake in this design, so find what is wrong.

## The design
A child's ride-on-car seat (GoBabyGo) gets removable side pads. Each pad hangs on a printed arm/carrier whose plug pushes into a closed socket ("mouth") on the leading edge of the seat's wing. In the last 15° the plug turns and clicks into place. A flush orange-ringed button on the parent side releases it: the button turns a printed shaft, the shaft lifts a sliding catch, and the return springs turn the plug back. Pull-out is carried by plastic side teeth; the catch only stops rotate-back.

## Standing owner rules (every one binding)
- No sharp parts: R ≥ 1.5 on every edge.
- No pinch points.
- Screw tips never protrude.
- Small parts captive; can't be assembled wrong.
- Real nuts only; screws from stock (M5 DIN 7991).
- One spring type.
- Kit |x| ≤ 165.
- Nothing on the child-side face: the inner wing face is identical to the original.
- Plastic carries the loads; screws and latches only lock.
- A reprintable kit part gives before the wing: wing ≥ 1.3× first-gives; teeth, catch, etc. ≥ 2× the 348 N corner fuse.
- Printable with no internal supports.
- Pad top 25–50 mm below the armpit.

## Read (all under <worktree:r5c-x>/models/seating/laterals/)
- viewer/review_r5c/ACCEPTANCE.md: the definition of done, with current PASS/DEVIATION/OPEN marks and evidence.
- viewer/review_r5c/cad/PROGRESS.md: the build log. The HANDOFF sections of lanes 8–15 (Sessions 9–16) hold the numbers.
- featurescript/gbg_sidepad_r5c.fs: the CAD source.
- Calc scripts in viewer/review_r5c/cad/: xs_strength.py, press_b.py, l12/press_ball.py, l13/, l14/, l15/.
- STLs in viewer/review_r5c/cad/stl/. These are ASCII, in METRES. Right-side duplicates end " (1)".
- Shots: viewer/review_r5c/cad/l15/*.
- Docs: ROUND5_PLAN.md (Round 5c section), PRINT_GUIDE.md, BOM.

## Rules for you
- Read-only. Do NOT edit, create or commit anything in <worktree:r5c-x> or anywhere in git.
- Do NOT open Onshape and do NOT use the Onshape MCP tools.
- You may run local Python (trimesh/manifold3d in <scratchpad>/l10venv) on COPIES of the STLs.
- Write any scratch files only under <scratchpad>/reviews/<your-lens>/.
- A CAD lane is fixing these KNOWN items right now, so don't re-report them unless you think the planned fix is wrong:
  1. Wing at the catch notch is 1.0× first-gives.
  2. The catch ends overlap the socket floor during release.
  3. The collar back pinch during the last 2–5° of the turn.
  4. E2 depth D0 nut-pocket margin.
- Already accepted as DEVIATIONS, pending the owner: mouth lip gap up to 2.3 mm; wobble 0.8 mm at 60 mm; press force 17.9 N at μ 0.3 (with dry PTFE).

## Output
Write your report to <scratchpad>/reviews/<your-lens>.md and return it as your final message.

For each finding give:
- severity: BLOCKER / MAJOR / MINOR;
- the evidence: a number plus the command or file:line you checked;
- what fails, and the concrete fix.

Check claims in ACCEPTANCE against the evidence. Don't take a PASS on trust: re-measure at least the three PASS lines most relevant to your lens. Say what you could NOT check.

Keep it under 1,200 words.
