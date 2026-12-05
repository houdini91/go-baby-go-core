# Why the CAD work is slow: where the time went (lanes 8–32, experts, reviewers)

**Scope:** the 36 subagents that ran from 24 Nov 11:00 to 26 Nov 08:06 UTC. Together they used **32.0 agent-hours**, 3,946 model requests and 4,560 tool calls.

**Method:** a streaming parse of each transcript.
- Every second of each agent's life is counted in exactly one bucket. Priority is tool wait, then model, then idle.
- Model time runs from the `api-request` record to the last reply block of that request.
- Scripts and data are in `perf_retro/` (`parse.py`, `onshape.py`, `gaps.py`, `agents.json`). The chart is `hours_by_cause.png`.

## Hours by cause

| # | Cause | Kind | Agent-h | Evidence |
|---|---|---|---|---|
| 1 | Design churn: concepts later dropped | (c) | **10.2** (overlaps rows 2–7) | Turn-in latch, lanes 16–18: 4.9 h. It ended with "pause to rethink the latch". Concept A link → rocker → bar → angled patch, lanes 19–25: 4.0 h. Experts and explainer page: 1.3 h. |
| 2 | Waiting on Onshape regenerations and jobs | (a) | **8.9** | 720 sleep-polls in 130 waits. The median wait was 1.5 min, the longest 32.5 min. Of the 8.9 h: 6.2 h `setTimeout` polls, 0.8 h `until … sleep` loops, 1.9 h model turns between polls. |
| 3 | Model turns outside waits | (b) | 10.8 | The median request took 4.8 s. The 100 requests over 60 s took **3.9 h** of long thinking. |
| 4 | Hidden API stalls | (a) | **3.7** | 72 model requests got no reply. Each was re-sent about 180–200 s later, and the retry answered in about 4 s. Example: lane 14, 20:03:23 → 20:06:25. The agents never see this. |
| 5 | Onshape REST and browser calls | (a) | **3.5** | 1,466 `javascript_tool` calls, about 180 FeatureScript pushes, 44 CDP "timed out after 45000ms" errors (about 0.6 h). Also 30 results containing 429, and 148 screenshots (0.3 h). |
| 6 | Local compute (STL, trimesh, sweeps) | (b) | 2.3 | One command in lane 8 ran 18 min. The harness moves any command running over 180 s to the background. |
| 7 | Idle on background jobs or lead messages | (b) | 2.0 | Lane 23's `rocker3d.py` search ran 10:35–12:03 and found **0 fits** before the lead stopped it: 92 min of idle gaps. |
| 8 | Handoffs between lanes (start-up and context) | (a) | 1.7–4.6 | 25 lanes. Each made 7–26 reads before its first edit. The 15 Onshape lanes took a median 17 min to their first push. PROGRESS.md (255 KB) was re-read 4–15 times per lane. |
| 9 | Owner sign-in: Onshape signed out in Chrome | blocked | 2.1 (calendar) | Signed out 25 Nov 08:21–10:28, so lanes 19–22 could only work on paper. It happened again 26 Nov 07:55–08:03. |
| 10 | Waiting for the owner's review overnight | blocked | 15.5 (calendar) | 25 Nov 03:55 → 07:45 and 25 Nov 20:10 → 26 Nov 07:53. These are owner decisions, not slowness. |
| – | Lead gaps between lanes | lead | 1.4 (calendar) | Usually 0–1 min. The outliers are 47 min (24 Nov 10:21 → 11:08) and 17 min before lane 21. |

Rows 2–7 plus "other tools" (1.0 h) add up to exactly 32.0 h. Row 1 slices the same hours by design concept, not by activity.

**The split:**
- **(a) Framework and tooling:** about 16–19 h (rows 2, 4, 5, 8).
- **(b) Agent logic:** about 15 h, of which about 4 h was avoidable (long thinking, the dead-end search, anti-spin retries).
- **(c) Design churn:** about 10 h.
- **Waiting on the owner:** about 17.6 h of calendar time.

## Top causes and fixes

### 1. Onshape regeneration sets the pace (8.9 h, plus most anti-spin losses)

`gbg_sidepad_r5c.fs` is **268 KB in one Feature Studio**. Each push sends about 250 KB; pushes of 247,108 and 251,453 bytes were logged. Every push recompiles the whole file and regenerates every Part Studio that uses it:
- kit: about 2 min
- wing: about 3 min
- check toggles on: 12–25+ min
- lane 5: one run took over 60 min and the REST call returned 500.

PROGRESS.md logs these anti-spin stops:
- lane 9 wing boolean: 15.5 min
- lane 13 lip ring: 35 min, 2 failures
- lane 17 third run: about 25 min
- lane 18 arm-rest runs: "NO RESULTS"
- lane 14 F8 matrix: over 15 min per case

**Fixes:**
- **Split the file into modules** (wing, kit/carriers, button, checks), so a push recompiles only one. Give each check its own scratch Part Studio.
- **Batch edits:** one push per round, not one per idea. Lanes 14, 16 and 17 each pushed about 21 times.
- **Keep heavy checks local:** run clash, lip-gap and strength checks with trimesh on exported STLs, as later lanes did. Never run them inside a feature: CLASH_REPORT pushed the kit regen past 12 min.
- **Cache by version:** skip the export and the re-check when the element's microversion has not changed.

### 2. Polling through the model (inside the 8.9 h; 1.9 h is pure turn overhead)

The Chrome CDP call is capped at 45 s. So every regeneration wait became repeated `await setTimeout(44000)` calls. Each one was a model round trip that re-read a 250k–600k-token context: 720 polls in total. Lane 29 used `until [ -s …zip ]` loops instead, and the harness pushed each of those to the background at 180 s.

**Fix:** one **persistent `osh` helper**, a local Python script using Onshape API keys or OAuth. It pushes, waits on the server side and exports. Run it with `run_in_background` and `Monitor`, so the lane wakes up once, when the regeneration is done.

### 3. Hidden API stalls (3.7 h)

72 requests (about 1.8 % of all requests) hung until a retry about 3 min later, often twice in a row. This is a framework cost the agents cannot see.

**Fix:**
- Report the request IDs and timestamps (in `agents.json`) to Anthropic.
- Check whether the harness's retry watchdog can be shortened. A 60 s retry would save about 2.5 h.
- Smaller contexts make retries cheaper (see 5).

### 4. Onshape REST calls through the browser (3.5 h)

Onshape throttled and timed out these calls:
- `/partstudios/.../featurescript` returned 429 for over an hour after about 6 calls.
- `GET /features` returned 429 for whole sessions, with `Retry-After 40447` (11 h).
- REST evaluate with ops timed out with a 500 after about 5 min.
- Per-part translations hit 429 after 10.

To work around it, lanes:
- read warnings from tooltip hovers and screenshots
- inserted features suppressed, then unsuppressed them in the UI
- polled `/parts` instead.

The Chrome session also signed out twice. That blocked building for 2.1 h until the owner signed back in.

**Fixes:**
- Move REST calls out of browser `fetch` into the local `osh` client, with backoff and caching. That removes the 45 s cap, the screenshot loops and the dependence on Chrome's sign-in.
- Read kit status from one cached variable dump per microversion.
- Track the API allocation with `get_api_usage`.

### 5. Handoffs and context (1.7–4.6 h)

There were 25 lanes in 45 h. Lanes ended at 250k–600k tokens of context (lane 17 at 599k). Each new lane rebuilt its own tooling:
- `cad/l*/` holds 193 scripts.
- `strength_d.py` exists 5 times, `plug_strength.py` 4 times, `latch_checks.py` 3 times.
- 12 lanes each set up their own `serve/` push folder.

**Fixes:**
- A current-state file of **2 KB or less**: STATE.md, holding current microversions, open items and known pitfalls. Archive PROGRESS.md.
- A **`./q` index** (from the mission-context skill) over the FeatureScript file and the check scripts.
- **One prebuilt check toolkit** in `cad/tools/` (export → normalise → latch, kitsharp and strength checks) that lanes call instead of copying.
- Shorter briefs that point to STATE.md.

### 6. Design churn (10.2 h) and dead-end searches (about 2 h)

The latch went turn-in → rocker → bar → direct → two-part, and each concept was found to fail late, in Onshape.

**Fixes:**
- **Check feasibility on paper and with local code before any CAD lane.** Lane 26 did this well: a 26-min local sweep, then the build.
- **Time-box searches.** Lane 23 should have stopped at 20 min, once its first control runs found zero fits.
- **Hold the expert review first.** The 25 Nov expert reviews took 20–30 min; they should have come before the three latch lanes, not after.
- **Run independent work in parallel.** Lanes ran strictly one after another on one workspace. Coupons, edges, docs and the arm-rest sweep could have run at the same time in **separate Onshape branches**. The shared local client has to come first, because of the 429 throttling.