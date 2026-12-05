---
name: gobabygo-cad-lane-workflow
description: "How to run GbG Onshape CAD agent lanes efficiently — measured time sinks (regen polling, browser REST, churn, handoffs) and the rules that avoid them"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-30T08:36:42.484Z
---

The owner asked on 2026-11-26 that the measured time sinks shape how CAD and modelling tasks are managed from now on: "take all this into consideration in how you manage the tasks and modelling tasks". The retro measured 32 agent-h over 24–26 Nov 2026. The time went to:
- Onshape regen polling: 8.9 h;
- design churn, where concepts failed late inside Onshape: 10 h;
- hidden API stalls: 3.7 h;
- browser REST (45 s CDP cap, 429s, Chrome sign-outs): 3.5 h;
- handoffs, re-reading a 255 KB PROGRESS file with 193 duplicated scripts: 2–5 h.

**Why:** each of these is avoidable by structure, not by smarter agents.

**How to apply:**
- **Prove each concept on paper or in local code before any Onshape lane.** Run expert or reviewer passes before a CAD build, not after. Time-box searches at 20 min, and stop as soon as the control finds zero.
- **Batch FeatureScript edits.** Make one push per milestone, never one per idea. Run heavy checks locally on STLs, never inside a feature.
- **Never poll a regen through model turns.** Wait in a background script and notify once.
- **Ration Onshape REST.** Use one export batch per milestone. On a 429, stop Onshape work at once. Check the Chrome sign-in before starting a lane.
- **Give each lane a short state file and a shared check toolkit,** not a long PROGRESS file and copied scripts. Keep lane scope narrow enough to finish within one context.
- **Run independent work in parallel** (docs, reviews, audits). Serialise only the Onshape workspace.
- **Pending fixes:** split the FS into modules + kit-only Part Studio (plan: skill references/fast-architecture.md; tool scripts/fs_modules.py). The Onshape MCP is approved and replaces the "direct client needs an API key" idea: MCP-first inner loop, ~60 requests/lane.

See [[gobabygo-cad-quality-gate]] and [[gobabygo-chair-onshape]].

**Parallel agents.** On 2026-11-26 the owner asked for at least 3–4 agents working at once, each specialised: CAD build, docs/PDF, git merge-prep, read-only Onshape investigation, reviewers, and tooling/skills. Give each its own worktree, and never leave a single serial lane running on its own. Reusable tooling lives in the personal skill `docs/agents/skills/gobabygo-onshape-cad`. Point every CAD lane brief at it.

**429 lesson (2026-11-29).** Two overlapping full regens (PS1 and the scratch PS) caused about 2 h of 500/503 errors, then an account REST 429 with Retry-After of about 18 h.
- Under that 429 the Onshape web UI also cannot load a Part Studio regen ("Onshape encountered a problem"), so UI workarounds fail.
- The MCP still answers, but put_featurescript can't safely carry the 331 KB FS.
- **How to apply:** never overlap regens. Treat a 429 as a hard stop for ALL Onshape routes except small MCP test_feature work. Tell the owner the true ETA at once, not after several failed workarounds.

**API conservation is a standing owner priority (restated 2026-11-30: "remember how we conserve the API ... and we do things efficiently").** Every Onshape lane must follow these:
- **All REST goes through the skill's governor** (`scripts/osh/governor.py`: 6/min, 60/h, STOP on 429/5xx, one-regen mutex, push gate). Check `governor.py status` before dispatch. Never clear a STOP early, and never retry. Each lane gets a stated budget (≤60 REST, ≤20 MCP) and reports its governor line.
- **Full-chair regens are the expensive, fragile step.** On 2026-11-29 a forced scratch regen hit a 504 after 20 min. Avoid them: review and check from an export of an already-built studio (scratch), and push to FS1 / PS1 as ONE final step. Never force a regen just to record a pass.
- **The kit-only Part Studio** (fast-architecture.md step 4) is the structural fix. Do it first after the r5c merge, or sooner if full regens keep failing.
- **Onshape signs out after a few idle hours** (twice on 29–30 Nov). Check the sign-in with one UI look, not REST calls, before every dispatch. Don't plan unattended overnight lanes.
- **Lead checks are UI looks or a single call,** never polling. Waits run in background scripts and notify once.

**Owner direction (2026-11-29):** "rebuild after bulk of code changes and optimize the way we access the API so it does not hit rate limit, as we plan to continue extensive design efforts in the next weeks."
- Plan: a governor in the skill (rate cap, shared stop flag on 429/5xx, one-regen mutex, no-poll settle, a push gate on tested hashes).
- Then a kit-only Part Studio as the first job after the r5c merge.

**Lane autonomy (owner, 2026-11-30): CAD and design lanes fix small issues themselves.** Owner's words: "you don't expect the model service to come back with every little issue and just allow it to take small measures to make it work", and "do the best logical thing an expert 3D modeller would do".
- A lane may make any small geometry, tolerance or placement change, and any check-tool fix, that keeps every owner rule and the approved look. It logs each one with the reason and the evidence. It does not stop to ask.
- **Escalate only** when a fix would break an owner rule, visibly change the approved look, or change cost or parts.
- The lead decides everything else, and gives the owner finished results, not menus.
- Before escalating a "design issue", verify it is real with an independent test, not a re-run of the same check. Several escalations had come from stale check tools.

**Stop asking, default to YES (2026-12-03, said twice: "yes to all stop asking", "stop asking question with yes or no just default to yes").** The owner said "yes to all, stop asking" after a stream of "want me to…?" closings.
- **How to apply:** in GbG design work, take the recommended default and keep going.
  - Report decisions as done, with no "shall I / want me to" endings.
  - Ask only for genuine owner-only choices (product direction, money, the cart, main merges). Even then, give one question with a default.
  - The cart, Onshape Main and git main still need explicit OK.
