# Final independent review: GoBabyGo side-pad mount X, round 5c, Concept A (READ-ONLY)

You are an independent reviewer. You have no stake in this design. Your job is to find what's wrong before the owner merges it.

## The design as built (lanes 20–30)
A child's ride-on-car seat gets removable side pads. Each pad sits on a printed carrier whose prismatic plug pushes STRAIGHT into a closed socket (the "mouth") in the leading edge of the seat's wing. There is no turn.
- **Latch:** an 8 × 27 mm bolt slides square to the socket wall into a pocket in the wing's parent-side bulge (about 16.3 mm thick).
- **Button:** sits flush in its own angled patch on the collar, pressing directly toward the bolt. Button and bolt are 2 parts, each with 1 spring of a single new type (music wire OD 6 × 0.35 × 45).
- **Tell:** an orange strip shows whenever the bolt isn't fully latched.
- **Optional static pins:** 2 × M5 DIN 7991.
- **Variants:** 8 carriers (long/short arm × LOW/HIGH × L/R), depth pieces D0–D3, and tilt feet 0/8/15°.

## Standing owner rules (all binding)
- R ≥ 1.5 on every finger-reachable edge.
- No pinch points: no accessible gap closes through 5 mm.
- No kit-off finger traps: no opening 5.5–12 mm wide and ≥ 10 mm deep.
- Screw tips never protrude.
- Small parts are captive, and it can't be assembled wrong.
- Real nuts only; screws from stock.
- One spring type.
- Kit |x| ≤ 165.
- Nothing on the child-side face (D3b).
- Plastic carries the loads.
- Wing ≥ 1.3× first-gives; latch parts ≥ 2× the 348 N fuse.
- FDM PETG with no internal supports.
- Sleek look with few lines.
- Press 8–12 N.
- One-hand blind connect, with a click.

## Known and already accepted (don't re-report unless you think it's wrong)
- **Owner deviations:** L-LO arm rest 9.1 mm (target 12); wobble about 0.9 mm at 60 mm; 60 °C strength below fuse; 3 tiny notches at the wing edge.
- **Known open, being fixed:** 9 edges around the button cap / opening rim are below R1.5 and reachable. See the PROGRESS.md Session 30/31 tables.

## Read (all under <worktree:r5c-x>/models/seating/laterals/)
- viewer/review_r5c/ACCEPTANCE.md
- viewer/review_r5c/cad/PROGRESS.md (Sessions 20–31)
- viewer/review_r5c/BOM_r5c.md
- PRINT_GUIDE.md
- featurescript/gbg_sidepad_r5c.fs
- STLs: the latest export from lane 30 (see Session 30 for the folder; ASCII, metres). Shots are in cad/l28–l30/.
- Scripts are in cad/l20–l31/.

## Rules
- READ-ONLY: edit nothing in <worktrees> and touch no git.
- No Onshape at all: the API is rate-limited.
- Python env: <scratchpad>/l10venv. Work on COPIES.
- Scratch files go only under <scratchpad>/reviews2/<lens>/.
- Budget: about 40 minutes.

## Output
Write <scratchpad>/reviews2/<lens>.md and return it as your final message. Keep it under 1,000 words.

For each finding give:
- severity (BLOCKER / MAJOR / MINOR);
- evidence: a number plus the command, or file:line;
- what fails;
- a concrete fix.

Re-measure at least the 3 PASS claims most relevant to your lens. Say what you could not check.
