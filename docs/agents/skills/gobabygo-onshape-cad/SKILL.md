---
name: gobabygo-onshape-cad
description: "GoBabyGo Onshape CAD lanes as one pipeline: concept gate, an MCP-first FeatureScript inner loop (mcp__onshape__test_feature on stubbed inputs, errors as text), integration push + background regen wait, one export per milestone with the local mesh checks, review-assembly protocol, STATE.md handoff and the per-lane API budget. Use whenever you work on the GoBabyGo chair (GbG_chair_forth) add-ons in Onshape: side pads / laterals r5c, headrest, pommel, wing, carriers, coupons. That covers testing or pushing a .fs (MCP or the Chrome tab), splitting the FS into modules (fs_modules.py), waiting for a Part Studio regeneration, exporting STLs, running the local checks (interference, R1.5 edge probe, pinch, strength sweep, print audit, arm rest, D3b, |x|), keeping the review assembly intact, writing STATE.md or a lane / reviewer brief, and the fast-architecture migration (modules, kit-only Part Studio). Use it even when the task only says \"CAD lane\", \"lane N\", \"push the FS\", \"test the feature\", \"export and check\", or \"r5c\"."
---

# GoBabyGo Onshape CAD: the AI modelling pipeline

A timing retro of 32 agent-hours (lanes 8–32) found:
- 8.9 h polling regens;
- 10 h on concepts that failed late inside Onshape;
- 3.5 h on browser REST (45 s CDP cap, 429s, sign-outs, errors read off screenshots);
- 2–5 h on handoffs.

The fix is structural. Prove concepts before CAD. Iterate on FeatureScript in the **Onshape MCP scratch** (seconds, errors as text), not by pushing a 282 KB file and waiting minutes for a regen. Touch the real Part Studio once per milestone.
`SK=docs/agents/skills/gobabygo-onshape-cad`.

References (read the one you need):
- `references/mcp.md`: the MCP's capabilities, limits and costs (measured), what the scratch can and can't see, the stub pattern.
- `references/onshape-rest.md`: browser REST endpoints, the governor (limits, STOP, regen mutex, settle, push gate), push quirks, XSRF, FeatureScript pitfalls.
- `references/api-budget.md`: per-lane REST budgets and what each step costs.
- `references/checks.md`: each local check, its gate and its negative control.
- `references/owner-rules.md`: the standing owner rules in full.
- `references/fast-architecture.md`: the module split + kit-only Part Studio migration (plan, step by step).
- `scripts/README.md`: every script, its source and its test status.
- `templates/`: STATE.md, lane brief, reviewer brief, `stub_feature.fs`, `stub_padshell.fs`.

## 0. Before CAD
A concept enters this skill **only after the design-cycle CAD-ready gate** (skill `gobabygo-design-cycle`: brief, expert ideas, local concept proofs, owner decision page).
When CAD finds a **design** problem (the concept can't meet a rule, a fit or a strength number), stop. Send the lane back to **design-cycle step 3 (concept proof)** with the numbers. Do not retry variants in CAD. CAD fixes only modelling problems: compile errors, a failed loft, a boolean.

## 1. Lane start (in this order)
1. **Read `cad/STATE.md`** (≤ 2 KB), then your brief. PROGRESS.md is an archive: `grep` it, never read it end to end.
2. **API budget:** call `mcp__onshape__get_api_usage` and write `remaining` into your progress line.
   - The lane budget is **≤ 60 requests** unless the brief says otherwise. One `test_feature` costs about 10–27 requests (27 measured for big stubs; keep stubs small).
   - If `remaining` < 300, make no MCP calls: tell the lead.
3. **Only if this lane has browser steps:** `python3 $SK/scripts/osh/governor.py status`. If STOP is set or another lane holds the regen lock, do no browser steps; report it. Then `tabs_context_mcp`, then `signedIn()` (§5). If it is signed out, never type credentials: the MCP tests and git work go on, and you report `BLOCKED: Onshape signed out` for the browser steps.
4. **Write the progress line first:** lane, base commit, microversions from STATE.md.
5. **Stay in your owned files.** Another lane may share the worktree: `git status` before you commit.

## 2. The pipeline
```
 concept gate ──► inner loop (local + MCP scratch) ──► integration (branch FS + PS) ──► milestone export + local checks ──► review / handoff
   §0, §3            seconds/iteration, no regen          once per milestone              once per milestone                 §7, §8
```
Each stage has an exit condition. Never skip forward with a failing stage. Never go back to CAD with a design problem (§0).

## 3. Concept gate (local proof before any Onshape call)
- A **local feasibility proof** exists on the current STLs: a sweep, a section or a force model, with its negative control red. Lane 26 is the model: a 26-min local sweep, then the build.
- Reviewer passes (design / mech-strength / safety) ran on the paper concept (`templates/reviewer_brief.md`).
- The owner rules (§10) hold on paper: pinch, R1.5, kit-off traps, |x|, D3b, one spring, stock hardware.
- **Search cap 20 min:** stop as soon as the control runs find zero fits, and report the null result with its numbers.

## 4. Inner loop: MCP-first, seconds per iteration
Edit the FS **in git** (the worktree file), then test only what you changed, in the MCP scratch:
```bash
python3 $SK/scripts/fs_modules.py deps    <fs> buildDepth            # what it pulls in (bytes)
cp $SK/templates/stub_feature.fs <lane>/stub_depth.fs                 # fill: stand-in inputs, cases, println
python3 $SK/scripts/fs_modules.py compose <fs> <lane>/t.fs buildDepth --stub <lane>/stub_depth.fs
```
Then pass `mcp__onshape__test_feature` the text of `t.fs`.
- Runtime errors come back with **line + function**; that is the bisect tool.
- `test_featurescript` (a lambda) suits one-line probes, but its errors have no line numbers.

**What the scratch can and can't see** (details: `references/mcp.md`):
- It is an EMPTY Part Studio in another document: origin + 3 planes, 0 solids, `libraryVersion` 3132. Keep the file's `FeatureScript 3112;`.
- It can't see the chair, the wing, PS1, our other tabs, or our in-context kit errors (`gbgKitErr`).
- So every interface input comes from **constants or derived inputs**. Wing stand-in: any solid containing `wingPoint(s)` = `Q(9, 20, 300)` lets `findWing()` resolve. Shape it from the S-frame constants when the code cuts into the wing.
- A stub run proves that the code runs, plus its sizes, volumes and body counts. It does NOT prove the fit on the real wing: that is §5 + §6.

**Rules of the loop:**
- **One `test_feature` covers every case:** loop over LOW/HIGH × arms inside the stub, and println a line per case.
- **println what matters:** the bbox, the volume, the solid count, `gbgSkipped`, `gbgKitErr`. `reportFeatureWarning` text does NOT come back. If the compile has ANY notice ("Unused declaration"), only the notices come back: `compose` exports every def to avoid that.
- **Never send the 282 KB monolith through the MCP.** Code is model output, about 80k tokens per call. A bundle is 5–40 KB. `buildCarrierX` pulls 106 KB: stub its heavy callees, or test the callees one by one.
- **Same error twice, or 15 min on one function:** switch approach, and write down why.
- **Exit:** every changed function passes its stub with the expected numbers, and the git FS is committed.

## 5. Integration: branch FS + Part Studio (once per milestone)
**Push.**
- **FS1 is the 282 KB monolith:** push it with the browser `pushFS` (loopback server, zero tokens, no API allocation).
- **Studios ≤ about 40 KB** (scratch studios, future modules): use `mcp__onshape__put_featurescript`. It overwrites the whole studio and returns compile errors. Use it only on our branch studios, and only on code that passed §4.
```bash
SERVE=<scratchpad>/lNN/serve; mkdir -p $SERVE; cp <fs> $SERVE/fsNNa.fs; cp $SK/scripts/osh/helpers.js $SERVE/
$SK/scripts/osh/loopback.sh start $SERVE 4432        # own PID file; refuses a port another lane serves; `stop $SERVE` at lane end
```
**Push gate:** after the MCP pass, run `python3 $SK/scripts/osh/governor.py record mcp <fs> --bundle <t.fs> --lane lNN`. `pushFS` refuses bytes without that record, and for FS1 it also needs a scratch build of the SAME bytes (`postPush` OK on the scratch records it).
In the Onshape tab (`javascript_tool`), set `window.LANE = 'lNN'` (required: the governor refuses every call without it) and `window.D/W/FS1/PS1/LBPORT` if they differ from the r5c-x defaults, then:
`eval(await fetch('http://127.0.0.1:4432/f/helpers.js').then(r => r.text()))`, then `bg('push_a', () => pushFS(SFS, 'fsNNa.fs'))`. **Scratch FS first** (§7).
- X-XSRF-TOKEN = the RAW `XSRF-TOKEN` cookie. Run REST from the light Feature Studio tab, not a Part Studio tab.
- An update can't re-point a feature to another studio: `repointAll`. More quirks: `references/onshape-rest.md`.

**Wait in the background, notified once.** Never `await setTimeout` in a loop of model turns.
`bg('settle_a', () => settle(PS1, 45))` in the page: ONE wait of the expected regen time (PS1 600 s, scratch 300 s), then ≤ 5 `/parts` checks at x2 gaps. It releases the regen lock. Then in bash with `run_in_background: true`:
`$SK/scripts/osh/wait_result.sh $SERVE settle_a 2700` (exit 0 done / 1 page error, where a STOP or refusal prints a `>>>` line / 124 timeout). Do local work meanwhile.

**Mandatory post-push check:** `bg('post_a', () => postPush(PS1, FS1, <expected parts>))`. Read `verdict` (`FAIL: …` / `OK …`). `ok` requires all four:
- `specs == 2`;
- the part count equals the expected number;
- no unsuppressed feature in ERROR, and none with an unreadable or missing state (ONE `/features` read);
- no `gbgKitErr` text (ONE `fsVar` read, about 0.7 s).

WARNINGs are listed in `warnings`, not failed: a kit failure inside the feature is ONLY a feature warning, so the `gbgKitErr` text is the kit test. The MCP can't read this in-context error, so this browser read stays.
- **Self-tests after any change to helpers.js, governor.py or loopback.py:** `node $SK/scripts/osh/selftest_governor.js` and `node $SK/scripts/osh/selftest_featurestates.js`. Both must PASS, with every control RED.
- **Pitfall (lane 47):** `featureStates` comes back as an ARRAY of `{key, value: {featureStatus}}`, not a map. The old map-only parse made `psStatus().bad` always `[]`, so a wing in ERROR passed; the old `gbgKitErr` regex was blind to the real BTFSValueMap too. Both are fixed (`fsStates`, `fsVarMap`). After any change to helpers.js run `node $SK/scripts/osh/selftest_featurestates.js`: its controls must go RED.

**The browser is for:** pushing the monolith, `postPush`, assembly checks, exports, and screenshots beside the approved render. It is not for iterating FS: that is §4.

## 6. Export once per milestone, then the local checks
1. Get every element's mv in ONE call: `bg('mvs', async () => ({ps1: await elMv(PS1), car: await elMv(CARPS)}))`.
2. `python3 $SK/scripts/osh/export_cache.py need <cad>/stl_cache.json ps1=<mv> car=<mv>`. Exit 3 means nothing changed: skip the export AND the checks.
3. Make one translation per Part Studio (per-part calls 429 after 10): `bg('tr', () => trStart(PS1))`, then `bg('trg', () => trGet(<tid>, 'ps1_<mv8>.zip'))`, and wait with `wait_result.sh`.
4. `export_cache.py done <cache> ps1=<mv> $SERVE/ps1_<mv8>.zip <scratch>/stl_<mv8>` (strips prefixes, fixes `Ø`). STLs are in **metres**. Sides go by the bbox centre x (`checks/sframe.py`).
5. Run the checks:
```bash
OLD=<previous export> GBG_NC_STL=<export that must fail the plug gate> \
  $SK/scripts/run_checks.sh <stl dir> <tag> <out dir>      # parallel, ~10–25 min, run_in_background
```
- **Every check runs beside its negative control.** A control that comes back clean means the instrument is blind: UNDETERMINED, not PASS.
- A missing mesh means "could not look": never a pass. The plug-sweep control is RED only by the gate (EXIT 1, the JSON written, no Traceback).
- Subsets: `ONLY="latch_checks kitsharp"`. Gates and controls: `references/checks.md`. Strength: `scripts/strength/`.
- Heavy checks run here, never inside a feature (an in-feature CLASH_REPORT pushed the kit regen past 12 min).

## 7. The review assembly never breaks
The owner reviews in `Side pads r5c X (review)` (e `4aa2e4aa…`) and in kit-off (e `b6514e54…`). A compile error in FS1 gives 0 parts and breaks both.
1. **Scratch first:** `copyEl` PS1 + FS into `SCRATCH laneNN`. Delete and re-add the kit and wing features from the scratch FS, build, run `postPush` there.
2. Push to FS1 only code that built in scratch, byte-identical (`cmp`). Keep `fs1_before_lNN.fs` for the revert.
3. **After every FS1 push:**
   - `postPush(PS1, FS1, N)` ok;
   - the review assembly has every instance fixed, 0 suppressed, 0 missing (every partId present in PS1);
   - kit-off is complete.
   If anything fails, **revert FS1 within 2 min.**
4. One push regenerates every tab in the workspace. The first assembly insert after a push waits minutes.
5. At the end: delete the scratch elements, close the tabs, `loopback.sh stop`. Save no Onshape version. Never merge to Main without the owner's OK.

- Review assembly layout (owner rule, 2026-11-30): one side's kit fully connected (latched). The other side's kit sits fully out of its socket, moved 60–80 mm straight back along the insertion axis, so the empty socket and the plug can both be inspected. Every instance is fixed.

## 8. Handoff and the API budget
At every commit point, **overwrite** `cad/STATE.md` (`templates/STATE.md`, ≤ 2 KB, `wc -c`):
- git HEAD and the microversions;
- what is built vs only in git;
- the next steps in order;
- the open owner decisions;
- the accepted deviations;
- ≤ 5 live pitfalls;
- **the API line:** MCP remaining at start → end, plus the `governor.py status --lane lNN` line (REST used / budget, STOP).

Call `get_api_usage` again at the lane end. Detail goes in PROGRESS.md (append-only) or the lane dir. New briefs come from `templates/`.

## 9. Binding efficiency rules
- **Batch:** one integration push per milestone, never one per idea. Lanes 14, 16 and 17 each pushed about 21 times; with §4 they would have pushed once.
- **Ration the API: the governor enforces it** (the account-wide 429 of 28–29 Nov locked out even the web UI; details: `references/onshape-rest.md` §Governor, budgets: `references/api-budget.md`).
  - Browser REST goes only through `gfetch`: 6 a minute and 60 an hour across ALL lanes, a lane budget of about 60, every call logged to `<cache>/gbg-onshape/calls.jsonl`. If the governor is unreachable, the call is refused.
  - **STOP:** any 429 (Retry-After + margin) or 5xx (30 min) blocks every lane. No retries. Stop, commit, report; only the owner or lead runs `governor.py clear`.
  - **One regen at a time** (regen mutex); `settle` waits once and makes ≤ 5 checks. Never poll `/features`, never loop assembly reads.
  - MCP: about 60 requests a lane (1,802 left on 2026-11-26 for the cycle ending 2027-08-04).
  - Report `governor.py status --lane lNN` in STATE.md and in the lane report.
- **Never poll in model turns.** Use `bg()` + `wait_result.sh` (or `Monitor`) and get notified once.
- **Reuse the toolkit:** call `$SK/scripts/…`, never copy it into `cad/lNN/`. A new standing tool goes into the skill, with its source and a test.
- **Narrow scope:** finish within one context. When low: a clean commit + a STATE.md handoff, and never a half-pushed FS1.
- **Parallel:** run docs, reviews and local sweeps alongside. MCP scratch tests don't touch the workspace, so they can run while another lane holds the browser. Serialise only the Onshape workspace.

## 9b. Autonomy (owner, 2026-11-30)
- Fix small issues yourself, as an expert modeller would: geometry, tolerance, placement, rounds, clearances and check-tool bugs. Every owner rule and the approved look must still hold.
- Log each fix with its reason and evidence. Don't stop to ask.
- Escalate only when a fix would break an owner rule, visibly change the approved look, or change parts or cost.
- Before you call anything a design issue, verify it with an independent method, not by re-running the same check.

## 10. Standing owner rules (binding; full text in `references/owner-rules.md`)
- R ≥ 1.5 on every finger-reachable edge (8–10+ on child-leg edges). Nothing pointy. Splines only, never polylines.
- No pinch: no gap closes through 5 mm. No kit-off finger traps (no opening 5.5–12 wide and ≥ 10 deep).
- Kit |x| ≤ 165. Nothing on the child-side wing face (D3b = 0). Nothing behind the chair back below z 260.
- Plastic carries the load; joints locate by shape, and screws only retain. Wing ≥ 1.3× first-gives; latch ≥ 2× the 348 N fuse.
- Real nuts, no printed threads. DIN 7991 screws from home stock, in the chair's sizes (M3, M5). Screw tips end inside the nut.
- ONE stock spring type everywhere (two side by side for more force).
- PETG on a P1S: a flat bed face, overhangs ≤ 45°, teardrop holes, no internal supports, a fit coupon.
- Captive small parts. Press 8–12 N. One-hand blind connect with a click and a visible tell.
- It reads as ONE flowing piece: flush joints, no ledges, no visible nuts.
- No silent fallbacks in FS: throw a visible error. Change nothing approved without asking, and list every deviation.
- Before showing the owner: compare with the approved render from the same view, with the wing visible.
- Never edit chair Main or merge without the owner's OK. Never type credentials. Save no Onshape version unless asked. The MCP is approved, but budgeted (§9).

## 11. Speed architecture (planned, not built)
- **Split the FS:** `fs_modules.py split <fs> <dir> --group $SK/scripts/fs_modules_gbg.json` gives constants 10 KB / geom 24 / wing 91 / kit 115 / latch 26 / checks 16. The join is byte-identical. It reports **5 import cycles** to break first.
- **A kit-only Part Studio (TOP PRIORITY after the merge):** a Derived wing plus the kit feature, instead of replaying 236 chair features. A full PS1 regen per push is the main cost and the main 429 risk.
- **Carrier tabs on that kit-only studio,** not on copied chair history.
- The step-by-step migration, with checks and rollbacks, is in `references/fast-architecture.md`. Do it on a new branch, one step per lane, with the owner's OK before switching the review assembly.
