# Lane NN brief: <one-line goal> (<design>, <branch>)

## Read first (only these)
- Skill `gobabygo-onshape-cad`: SKILL.md (the pipeline: concept gate, MCP inner loop, integration, export + checks, review assembly, handoff).
- `<cad dir>/STATE.md` (≤ 2 KB). Do NOT read PROGRESS.md end to end; grep it for <the 1–2 terms you need>.
- <the 1–3 review or spec files this lane acts on, with paths>.

## Owner decisions (YYYY-MM-DD), not to be re-opened
- ...

## Concept gate (skip only if the concept is already built)
- Local feasibility proof: <script + number + its negative control>, or Phase 1 produces it BEFORE any Onshape call.
- Reviewer pass on paper: <done: file | Phase 1 item>.

## Phase 1: local + MCP scratch (no Part Studio API)
1. <item>: target <number>, measured by <check / script>.
Write every FS change into the git FS. Test each changed function with `fs_modules.py compose` + a stub + `mcp__onshape__test_feature` (SKILL.md §3). Commit after each item.

## API budget (references/api-budget.md)
- MCP: `get_api_usage` at the start: <n> remaining. This lane may use <= <60> MCP requests (about 8–10 per test_feature).
- REST (browser): this lane's budget is <= <60> calls through the governor (`window.LANE = '<lNN>'` before loading helpers.js). Start with `governor.py status`; if STOP is set or the regen lock is held by another lane, do no browser steps and report it.
- Push gate: after each MCP pass, `governor.py record mcp <fs> --bundle <t.fs> --lane <lNN>`. FS1 accepts only bytes that built in scratch (postPush records it).
- Report: `governor.py status --lane <lNN>` (REST calls used / budget, statuses, refusals, STOP) + MCP start -> end, in STATE.md and the final report.

## Phase 2: Onshape (only if the Chrome tab is signed in and `governor.py status` shows no STOP)
- Scratch first (`SCRATCH laneNN`). FS1 gets only code that built in scratch, byte-identical.
- After every FS1 push: `postPush(PS1, FS1, <N>)` is ok, meaning 2 specs, PS1 part count = <N> (state it if it changes), no feature in ERROR, and the gbgKitErr text is empty (read its `verdict`). Feature states alone are NOT enough: a kit failure is only a warning. Also: review assembly all fixed / 0 missing; kit-off complete. Else revert within 2 min.
- ONE export batch per milestone (`export_cache.py` skips unchanged mvs). Then run `run_checks.sh` with OLD and GBG_NC_STL set.
- Shots: <list>, at least <n> in the Onshape browser, beside the approved render, from the same view.
- Delete the scratch, close the tabs, `loopback.sh stop`. Commit; don't push; no Onshape version; no merge.

## Efficiency rules (binding)
- One FS push per milestone, never one per idea. Heavy checks run locally on STLs, never inside a feature.
- Never poll a regen in model turns: `bg()` + `wait_result.sh` with run_in_background, notified once.
- Ration REST: every call goes through the governor (6/min, 60/h, all lanes). On a STOP (any 429 / 5xx): stop Onshape work, commit, report. No retries, and never clear the STOP yourself.
- Use `$SK/scripts/`; don't copy scripts into cad/lNN/. New standing checks go into the skill, with their source.
- Run independent local work in parallel (background jobs) while Onshape regenerates.

## Anti-spin
- A rebuild over 15 min, or the same error twice: switch approach, and write down why.
- Searches and sweeps: a 20-min cap. Stop as soon as the control finds zero fits, and report the null result with numbers.
- A check whose negative control is not red is UNDETERMINED, not PASS. "Could not look" is never a pass.
- Low on context: clean commit + STATE.md handoff. Never leave FS1 half-pushed.
- Never type credentials. If signed out: MCP tests and git work go on; report `BLOCKED: Onshape signed out` for the browser steps.

## Handoff
- Overwrite `cad/STATE.md` (template; ≤ 2 KB) at every commit point. Append the detail to PROGRESS.md "Session NN".
- Report: a table of number vs target vs PASS/FAIL/UNDETERMINED, each with its command + log path; what's BUILT vs GIT ONLY; microversions; shots; **API used: REST <n>/<budget> (governor line), MCP <start> -> <end>**; open items for the owner.

## Autonomy (owner rule, 2026-11-30)
Fix small issues yourself, as an expert modeller would. This covers geometry, tolerance and placement tweaks, edge rounds, clearances, and fixes to the check tools, as long as every owner rule (references/owner-rules.md) and the approved look still hold. Log each fix in STATE.md / ACCEPTANCE with the reason and the evidence, and do NOT stop to ask.

Escalate to the lead ONLY if a fix would break an owner rule, visibly change the approved look, or change parts or cost.

Before you call anything a design issue, confirm it with an independent test (a different method, or a negative control), not by re-running the same check.
