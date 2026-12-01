# Lane 50 brief: land fs47i in FS1, verify, export, check, shots (r5c X, Onshape branch sidepads-r5c-x)

You are the ONLY Onshape editor. One regen at a time, ever.

## Read first (only these)
- Skill `gobabygo-onshape-cad` (~/.claude/skills/gobabygo-onshape-cad): SKILL.md, references/api-budget.md (the governor).
- ~/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad/STATE.md and cad/l49/progress.txt (UI-editor hunk route, sha checks, revert).
- ~/research/onshape/gobabygo/addons/sidepads/r5c-clean/BRIEF_COMMON.md, HANDOFF/constants.json, HANDOFF/STATE.md.
- cad/ACCEPTANCE.md (lane 48 block) - you update it at the end.

## Facts at dispatch (21:40, 29 Nov) - lead-verified
- Onshape REST 429 is gone: lead's one GET /features on the scratch PS = 200 (232 features), signed in. Governor: STOP none, lock free.
- git worktree ~/gbg-wt/r5c-x, branch laterals-r5c-x, HEAD 8a4527b. The git FS = fs47i, sha256 84fe00ce...a421061e370 (331,011 B).
- FS1 holds fs47h (sha 405ab658...4dbc6db34f, = git show 43bdcb1). That is the revert target.
- Governor gate: MCP pass recorded for fs47i (lead, S5 MCP E). Scratch pass NOT yet recorded - your scratch build + postPush records it.
- Onshape doc 3dffc9f60676d33d64824a88, workspace 87ff4ead6b299bf583000662. Scratch PS ea4d3727f798579d2adb1f0e (SCRATCH lane39 PS, FS = SFS, already holds fs47i - CHECK its sha first). Chrome tabs 693427756 / 693427820 are on the scratch PS; use one, close the other.
- PS1 has not regenerated since lane 49 (FS1 changed twice under the 429). Its first open will be a full regen.

## Steps (strictly serial; never two regens at once)
0. `governor.py status`; MCP get_api_usage (expect ~1339). Set window.LANE='l50' before helpers.js. Budget: <= 60 REST, <= 20 MCP.
1. Scratch rebuild, TIMED: make the scratch PS regenerate fs47i (if SFS already == fs47i, force one regen, e.g. a no-op edit or the UI "Regenerate" via the feature list); record start/end in progress. postPush(scratch) -> OK records the scratch pass. If the scratch is not clean: stop, revert nothing on FS1, report.
2. Open PS1 alone; let it regenerate on fs47h first ONLY if that is needed to see the baseline - otherwise push fs47i straight away to avoid a second full regen. Lead's preference: push fs47i FIRST (one regen), via pushFS (byte-checked, governor gate) or the l49 UI-editor hunk route if pushFS can't carry 331 KB; sha must equal 84fe00ce... after reload.
3. Wait for the PS1 regen with bg() + wait_result.sh in the background (never model polling). postPush(PS1, FS1): OK = no feature in ERROR except the 6 pre-existing Main errors BY NAME (Sweep 3, Sketch 33, Fillet 13, Fillet 14, Fillet 15, Fillet 18), gbgKitErr empty, part count as before (state it). Anything else: revert FS1 to fs47h within 2 min (sha checked), stop, report.
   If PS1 does not finish within 25 min or any 429/5xx: stop, keep FS1 as is only if postPush OK; otherwise revert. Report.
4. Assemblies: Chair - Assembly (e/88a86efd05bd47afe857cda0) 56 instances, 0 missing, kit fixed; kit-off assembly (b6514e54...) 16 instances. Read them once each.
5. ONE export batch (export_cache.py) of the kit parts + wing, then run_checks.sh (OLD + GBG_NC_STL set). Must include: R1.5 edge probe (nose cap now expected clean; only the named rim exception S4 R0.5-0.75 allowed), pinch (collar seam waived by D-sp-021 only), interference, print audit, |x|<=165, D3b=0, arm rest.
6. Shots (Onshape browser, save PNGs to cad/l50/shots/): owner's angles (see r5c-clean/audit/shots), front, full chair, kit-off, button close-up, collar front vs fs37d render, latch section.
7. Update cad/ACCEPTANCE.md (lane 50 block), BOM_r5c.md if part list changed, STATE.md (<=2 KB). Commit locally (no push, no Onshape version, no merge). `loopback.sh stop`; close extra tabs.

## Binding
- Never type credentials; signed out -> BLOCKED report. No changes to Onshape Main or git main. No version save.
- Any 429/5xx: STOP, commit, report. Never clear the governor STOP. No retries.
- Not your job to redesign: a design-level problem (new interference, force/limit outside) -> stop and report it (gate 6), do not fix in CAD.
- R>=1.5 finger edges except named exceptions; printable without supports.

## Report (final message)
Table: number vs target vs PASS/FAIL/UNDETERMINED with command + log path; scratch regen time; PS1 regen time; FS1 sha; assemblies counts; shot paths; API used (governor status --lane l50 line, MCP start->end); open items.
