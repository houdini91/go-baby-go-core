# Lane L4 briefs: 3 independent reviewers on the REAL export (design / mech-strength / safety-use), READ-ONLY
Make each from `$SK/templates/reviewer_brief.md` and fill it with the text below. Dispatch all three in parallel after L3.

## The design (for every reviewer)
- A PETG kit that mounts the GoBabyGo chair into 12 V ride-on cars (Runner + Spine, D-cm-046 / 050). Two runners per side set (tilt 0/15/30), on spools screwed through the car seat.
- The chair (car-ready base) drops at +50 and slides back to 0 or +25. Its channel teeth lock under the dovetail rail heads (45° flanks, click bump).
- 2 M6 per side from inside the seat lock the position: snug Ø20.4 pockets, 2 washers, nuts hidden, bolts park in the chair.
- Ø13 access holes for the tack screws.
- Back: a T key with a tapered tongue in the page-10 T-slot docks on a stack of layers 11/25/44 + a foot screwed to the seat back.
- The base mods live as a derived-body boolean in "Car mount kit" (ONSHAPE_PLAN.md).

## Read
- `r1/cadprep/setup/STATE.md`, `INTERFACE.md`, and the L3 `RESULTS.md` + logs.
- The STLs in `r1/cadprep/stl_<mv8>` (ASCII, metres; sides by bbox x).
- The approved round-12 renders and page: `r1/round12/` (the builder's img/ and page).
- Toolkit: `r1/cadprep/setup/checks/` (`run_cm_checks.sh`, `cm_checks.py`) and `$SK/scripts/`.

## Known and accepted (don't re-report unless you think it is wrong)
- Car shells are ESTIMATEs (`backgap` uses them).
- The x-axis bore conflict (INTERFACE.md): report only whether the round-12 resolution is built correctly.

## Lenses
| reviewer | focus | re-measure at least |
|---|---|---|
| design | flowing one piece, R ≥ 1.5 / child-leg R 8–10, no ledges, clean with the add-on off (KITOFF), screenshots vs the approved round-12 renders from the same views with the wing visible | `edges_T*`, the `print_*` orientations, KITOFF look |
| mech-strength | teeth hold-down 850 N at 60 °C ≥ 2×, M6 lock 1.4 kN with the snug pockets ≥ 2×, the windowed runner at the hard stop ≥ 2×, the spool punching, the real grips measured on the export (`ligaments`, the base sections) | `teeth`, `ligaments`, grips, chin sections |
| safety-use | pinch (slide, drop, dock), kit-off traps (runner lock holes, windows, Ø13 holes), a forgotten / parked bolt, nothing ahead, back gap, one-hand use, labels | `pinch_*`, `trap_*`, `ahead`, `backgap` |

## Rules
- READ-ONLY. No Onshape writes, **no MCP calls**, no git. Work on copies under `<scratchpad>/reviews/<lens>/`. Python: `<scratchpad>/l10venv`.
- About 40 min each; searches have a 20-min cap.
- Each finding: severity (BLOCKER / MAJOR / MINOR), the evidence (number + command, or file:line), what fails, a concrete fix.
- Re-measure your 3 most relevant PASS claims, each with a negative control. Say what you could not check (UNDETERMINED).
- Output: `<scratchpad>/reviews/<lens>.md` (< 1,000 words), also returned as the final message.
