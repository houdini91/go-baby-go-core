# Lane L2 brief: integration on branch carmount-v1 (kit-only Part Studio, Derived base, modules, review assembly)

## Read first (only these)
- Skill `gobabygo-onshape-cad`: SKILL.md §1, §5, §7; `references/onshape-rest.md` (governor, push quirks); `references/api-budget.md`.
- `r1/cadprep/setup/ONSHAPE_PLAN.md` (THE structure), `STATE.md`, `BUDGET.md` (your numbers), `INTERFACE.md` (U1–U4).

## Preconditions (all of them; else report BLOCKED and stop)
- Every L1 module reported MCP PASS with a `governor.py record mcp` entry for the exact bytes.
- `OWNER_ACTIONS.md` step 1 is done: the owner is signed in to Onshape in the Chrome profile the extension drives. Check with `signedIn()`. Never type credentials.
- `python3 $SK/scripts/osh/governor.py status` shows no STOP and no regen lock held by another lane.
- `get_api_usage`: remaining ≥ 300 + this lane's ≈ 90.

## Owner rules
- Branch only. **Never edit Main, never merge, save no version.**
- One regen at a time. Never poll: `bg()` + `wait_result.sh` in the background.
- Any 429 / 5xx sets STOP: stop, commit, report.

## Steps (order matters; record every id in STATE.md as you go)
1. `window.LANE = 'l<N>'`. Serve the loopback dir (`loopback.sh start <serve> 4432`) and load `helpers.js`. Set `window.D = '3dffc9f60676d33d64824a88'`. `signedIn()` (1 call).
2. **Branch `carmount-v1` from version V17 `c3f304eec5c9de8b1d78a4a3`** in the UI (Versions & history → V17 → Branch). Record W from the URL. Set `window.W`.
3. **U1:** in the Derived dialog (0 calls), or with ONE `GET /api/parts/d/D/v/c3f304eec5c9de8b1d78a4a3/e/1c89007ad952836e45a389e2`, record the base partId (capture: `J/H`) and the other chair parts. **U3:** while in the UI, note which feature made the x-axis bore at y −17.77 (the feature list in the UI, not REST).
4. **Import probe** (fast-architecture step 1): two tiny studios A ← B.
   - `create_feature_studio` ×2, `put` B, `put` A, `put` B again, then `get_featurescript` A. Does A's `version:` follow B?
   - Write the answer into `$SK/references/fast-architecture.md` step 1 and into STATE.md. Delete the probe studios.
5. **Module studios:** `create_feature_studio` per module, in DAG order. For each push:
   - `governor.py lock l<N> <KIT eid or none> mcp-put`;
   - `put_featurescript`;
   - `get_featurescript` → `cmp` against git;
   - `unlock`.
   If the import probe says NO auto-follow: rewrite each dependent's import `version` to the pushed module's microversion, in DAG order. If that cascade misbehaves, use the fallback: push `fs_modules.py join` as ONE studio with browser `pushFS` (scratch first, §7).
6. **Part Studio "Car mount kit"** (`POST /api/partstudios/d/D/w/W`, 1 call).
   - **Derived** in the UI: GbG_chair_forth @ V17, Part Studio 1, base + the unchanged chair parts, AT_ORIGIN.
   - Then `addFeat2` `CM chair mods` and `CM kit` (3 calls each; each takes the mutex).
   - `bg('settle_k', () => settle(KIT, <n parts>, {expected_s: 120}))`, then `wait_result.sh <serve> settle_k` in the background. Record the regen seconds: that is U4, the speed-up claim.
7. `bg('post_k', () => postPush(KIT, <CM features eid>, <n parts>))`. It must be `OK` (specs 2, the part count, no ERROR, no `gbgKitErr`).
8. **Configuration "View"** on `CM kit.view`, set up in the UI (EXPORT_ALL / REVIEW_T0 / REVIEW_T15 / REVIEW_T30 / DROP / KITOFF).
9. **Assemblies:**
   - "Car mount review": REVIEW_T0 + REVIEW_T30 (+500 x) + DROP (−500 x), all fixed.
   - "Car mount kit-off": KITOFF, fixed.
   - Read each once: every instance fixed, 0 suppressed, 0 missing.
10. Screenshots in the Onshape UI beside the approved round-12 renders, same views, the chair wing visible: iso, side (x+), top, underside, back.
11. `loopback.sh stop`. Write STATE.md: every id from ONSHAPE_PLAN §4, the KIT mv, the regen seconds, the API line.

## API budget
- REST (governor): lane budget 60, planned ≈ 24–36 (BUDGET.md). `governor.py status --lane l<N>` goes in the report.
- MCP: ≈ 90 (7 creates, the import probe, 7 puts, 7 gets, 2 usage).

## Anti-spin
- A regen over 15 min, or the same error twice: switch approach (the joined-studio fallback) and write down why.
- A design problem goes back to the design cycle. Don't retry variants in CAD.

## Handoff
A table of step → result → ids; the regen time vs PS1's 170–210 s; API used (REST n/60, MCP start → end); any deviation from ONSHAPE_PLAN with its reason.
