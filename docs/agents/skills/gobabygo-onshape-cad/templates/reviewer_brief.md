# Independent review: <design>, <round> — lens: <design / mech-strength / safety-use / print> (READ-ONLY)

You are an independent reviewer. You have no stake in this design. Find what's wrong before the owner sees it or merges it.
Run this review on the PAPER concept before any CAD lane, and again on the built CAD. Don't run it only at the end.

## The design (5–8 lines: what it is, how it connects, the mechanism, the variants)
...

## Standing owner rules (binding)
See `gobabygo-onshape-cad/references/owner-rules.md`. The numbers to hold it to:
- R ≥ 1.5 reachable edges;
- no gap closes through 5 mm;
- no kit-off trap (5.5–12 wide and ≥ 10 deep);
- |x| ≤ 165; D3b = 0;
- wing ≥ 1.3× first-gives; latch ≥ 2× the 348 N fuse;
- press 8–12 N; one spring type (stock); real nuts; captive small parts;
- PETG with no internal supports; one flowing piece.

## Known and already accepted (don't re-report unless you think it's wrong)
- Owner deviations: ...
- Known open, being fixed: ...

## Read
- `<cad dir>/STATE.md`, ACCEPTANCE.md, BOM, PRINT_GUIDE, the FS file.
- STLs: `<export dir>` (ASCII or binary, METRES; sides by bbox x, see `scripts/checks/sframe.py`).
- Toolkit: `docs/agents/skills/gobabygo-onshape-cad/scripts/` (README lists each check, its gate and its control).

## Rules
- READ-ONLY: edit nothing in the worktree and touch no git. No Onshape writes; no MCP calls (they spend the shared API allocation).
- Python: `<venv>`. Work on COPIES. Scratch goes only under `<scratchpad>/reviews/<lens>/`.
- Budget: about 40 min. Searches have a 20-min cap.

## Output
Write `<scratchpad>/reviews/<lens>.md` and return it as your final message, under 1,000 words. For each finding give:
- severity (BLOCKER / MAJOR / MINOR);
- evidence: a number + the command, or file:line;
- what fails;
- a concrete fix.

Re-measure at least the 3 PASS claims most relevant to your lens, each with a negative control showing the instrument can see a failure. Say what you could not check (UNDETERMINED), and why.
