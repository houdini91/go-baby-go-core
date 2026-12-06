# Onshape REST from the Chrome tab: endpoints, quirks, FS lessons

The browser path costs no API allocation, but it is slow (45 s CDP cap, 429s, sign-outs). Use it for FS1 pushes of the 282 KB monolith, for `postPush` (the in-context kit error), for assembly checks and for exports. For isolated tests and module-sized pushes, use the MCP: `mcp.md`.

Collected from `review_r5c/cad/PROGRESS.md` sessions 6–33 and the memory `gobabygo-chair-onshape`. Every helper named here is in `scripts/osh/helpers.js`.

## Ids (r5c-x; check STATE.md, they change per branch)
- doc GbG_chair_forth `3dffc9f60676d33d64824a88`. Branch workspace `sidepads-r5c-x` = `87ff4ead6b299bf583000662`.
- Feature Studio 1 (FS1) `7b16bad691ee16741c16ac96`. Part Studio 1 (PS1) `1c89007ad952836e45a389e2`. Carrier tabs: L `d305c538…`, R `8af50fa6…`.
- Review assembly `4aa2e4aa2a8d336ffd14fe73`. Kit-off assembly `b6514e54144ba781186d0873`.
- Branches are made only from a VERSION (Versions & history), not from a workspace head.

## Auth
- Header `X-XSRF-TOKEN` = the raw cookie `XSRF-TOKEN`. Never `decodeURIComponent` it (that gives a 401).
- The session belongs to the Chrome profile the extension drives. When it is signed out, every lane is blocked until the owner signs in. It happened twice in 45 h: on 25 Nov 08:21–10:28 and on 26 Nov 07:55–08:03.
- Chrome blocks downloads. Bytes reach disk only by a POST to the loopback sink (`/put/<name>`).

## Endpoints that work, and how they fail
| Purpose | Call | Notes |
|---|---|---|
| FS read | `GET /api/featurestudios/d/D/w/W/e/E` | gives `contents`, `serializationVersion`, `sourceMicroversion` |
| FS push | `POST` same URL `{contents, serializationVersion, sourceMicroversion, rejectMicroversionSkew:false}` | 200 in about 1 s; the regen of the dependent Part Studios follows |
| FS compile check | `GET …/featurestudios/…/featurespecs` | count 2 = OK; 0 = compile failure (0 parts downstream) |
| Parts | `GET /api/parts/d/D/w/W/e/PS` | the cheap regen probe (`settle` uses only this); blocks while a regen runs |
| Element mv | `GET /api/documents/d/D/w/W/elements?elementId=E` | `microversionId` |
| Feature list / states | `GET /api/partstudios/…/features` | **429-prone** (Retry-After 40447 s = 11 h seen); governor cap 8 an hour |
| FS eval (variables) | `POST /api/partstudios/…/featurescript {script, queries}` | **429 after about 6 calls**, then over 1 h; ops time out with a 500 after about 5 min; governor cap 4 an hour |
| Add / update feature | `POST …/features` or `…/features/featureid/FID` | LEGACY body `{feature:{type:134, typeName:'BTMFeature', message:{…}}}`; give ALL params, or ERROR; update blocks for the whole regen -> `bg()` |
| Delete feature | `DELETE …/features/featureid/FID` | |
| STL translation | `POST …/partstudios/…/translations {formatName:'STL', partIds, units, mode:'text', resolution:'fine'}` -> `GET /api/translations/TID` -> `GET /api/documents/d/D/externaldata/FID` | ONE per Part Studio; per-part calls 429 after 10 |
| Direct STL | `GET …/partstudios/…/stl?…units=meter` | can redirect cross-origin (fetch fails); prefer translations |
| Copy element | `POST /api/elements/copyelement/D/workspace/W` + `POST /api/metadata/…` to rename | for SCRATCH tabs |

## Governor: limits, STOP, regen mutex, settle, push gate (since 2026-11-29)
On 28–29 Nov the lanes hit an account-wide 429 (Retry-After about 18 h, extended by retries), after regen polling, two overlapping full regens (PS1 + scratch: about 2 h of 500/503, retried) and repeated assembly reads. Under it even the web UI can't regenerate a Part Studio. So EVERY REST call in `helpers.js` goes through `gfetch()`, which asks the shared governor first. Budgets and the cost of each step: `api-budget.md`.

- **Where it lives.** `scripts/osh/governor.py`, served by each lane's `loopback.py` at `POST /gov/<op>`. Its state is in `<cache>/gbg-onshape/` (`state.json`, `calls.jsonl`, `manifest.json`, `config.json`), under an flock, so every lane, agent and tab shares one bucket. **Unreachable = refused** (fail closed). `window.LANE` must be set, or every call is refused.
- **Limits** (all lanes together): 6 calls a minute, 60 an hour, `/featurescript` 4 an hour, `GET /features` 8 an hour, and a per-lane budget (default 60). A throttled `gfetch` waits in the page (up to 15 min, `GOV_MAXWAIT_S`), never in model turns. Over budget = refused.
- **Log.** Each call goes to `calls.jsonl` (time, lane, method, path class, path shape, status, ms), as does each refusal, STOP, lock and gate event. `governor.py status [--lane lNN]` gives the counters and the STATE.md line.
- **STOP** (global, every lane):
  - any 429 sets STOP until now + Retry-After + 15 min;
  - any 500/502/503/504 sets it for 30 min.
  While STOP is set, every `gfetch` refuses at once. There are NO retries anywhere. Then: stop Onshape work, commit, report. Only the owner or lead clears it early: `governor.py clear --as owner|lead --reason "…"`. The rule is to wait it out. Don't work around it with tooltips, screenshots or toggling suppression either: those cost hours before.
- **Regen mutex.** Only one Part Studio regen may be in flight across all agents. `pushFS`, `copyEl` (a Part Studio copy is a full regen), `addFeat`/`addFeat2`/`setFeat`/`updFeat`/`repoint`/`repointAll` take it, and it is re-entrant for the same page. `settle()` releases it with its verdict; otherwise it expires after 45 min. If an op fails before any regen starts, the lock is released at once. A STOP keeps the lock until it expires. For a regen outside the page (MCP `put_featurescript` into a studio of our document): `governor.py lock <lane> <PS eid> <op>` … `unlock <lane>`.
- **`settle(ps, want)` does not poll.** It makes ONE wait sized by the expected regen time (`regen_expected_s`: PS1 / FS1 600 s, scratch / default 300 s; `opts.expected_s` overrides). Then it makes at most 5 `/parts` checks, at gaps of 60, 120, 240 and 480 s, each through the bucket. Worst case: 5 calls in 25 min for PS1. It returns `{ok, verdict, parts, checks}`. Then run `postPush` (4 calls).
- **Push gate.** `pushFS` hashes the text it will push (sha256), and the governor checks that it equals the served file and that the manifest has:
  - (a) an MCP `test_feature` pass for that hash: `governor.py record mcp <fs> --bundle <t.fs> --lane lNN`, run right after the MCP test passed on a bundle composed from that exact file;
  - (b) for FS1 only, a scratch build pass for the same hash. `postPush` records it by itself when the scratch push built clean (`scratchRecorded: true`).
  Edit one byte and both must be redone. Before an FS1 push, the live FS1 text is saved as `fs1_before_<hash8>.fs` and recorded as `revert`, so the 2-minute revert passes the gate. Dry run: `governor.py gate <fs> fs1|scratch`.
- Self-test: `node scripts/osh/selftest_governor.js` (9 negative controls; all go UNEXPECTED against the governor-less build).

## Reading a feature's message without /featurescript
- **`featureStates` is an ARRAY of `{key: featureId, value: {featureStatus: OK|WARNING|ERROR|INFO}}`**, not a map (lane 47). Read it only through `fsStates()`, which takes both shapes and maps an unreadable entry to `UNREADABLE`. Until 2026-11-28 the helpers read it as a map, so every status was undefined and `psStatus().bad` was always `[]`: a wing feature in ERROR passed `postPush`. The "kit failure leaves `bad` empty" note from lane 34 came from that bug.
- **A kit failure inside the feature shows ONLY as a feature WARNING.** So the kit test is the kit's error text, `gbgKitErr`, read with ONE `fsVar` (about 0.7 s) and parsed structurally by `fsVarMap()`. The old regex could not cross the `}}` between key and value in the BTFSValueMap, so `kitErr` was always false (checked on the lane 29/35/39 sink files). `postPush(ps, fs, want)` checks specs, parts, feature states (ERROR / missing = fail, WARNING listed) and `gbgKitErr`. It is mandatory after every push (lead, lane 34, 2026-11-26). Negative control: `node scripts/osh/selftest_featurestates.js`.
- The kit also names report parts `RPT nn …`; `rpt(ps)` reads them back through `/parts` (no `/featurescript` call).
- UI fallback: open the feature dialog and read `document.body.innerText`. Screenshots of a busy Onshape tab time out, so work by text.

## Feature-Studio-to-Part-Studio wiring
- A custom feature's namespace is `e<FS eid>::m<FS mv>`.
- In one workspace, a push moves every Part Studio's features to the new mv by itself.
- An update can't move a feature to ANOTHER Feature Studio: use delete + re-add (`repointAll`), parameters kept.
- The first assembly insert after an FS push waits minutes (assembly regen). Later inserts take about 2 s.
- Verify in the browser UI after a fresh load, not only through REST. Once REST said OK while the UI had dropped the headrest pod.

## FeatureScript lessons (each one cost a lane)
- `normalize()` every plane normal (else EXTRUDE_FAILED). Use `opSphere`, not `fSphere`.
- Use an Id parent contiguously. An op on an id outside K between K ops gives "Execution error": keep helper ops under the sub-id.
- An INTERSECTION boolean changes body identity: trim with a subtraction.
- `getProperty(NAME)` can't be read inside a feature. `evCollision` with an empty target throws.
- `opLoft` derivativeInfo: `tangentToPlane false` + vector = the profile normal.
- A comma after a `//` comment in a generated const array fails the compile: 0 parts and a broken review assembly. Always check `featurespecs`.
- Booleans of near-coincident poses (0.75° / 1.5 mm apart) give BOOLEAN_INVALID. Space them (3° / 6 mm).
- A failed loft must throw. Never fall back silently to piecewise lofts (the owner saw the layer lines).
- `BOOLEAN_SAME_INPUT`: a hole made under the target's own id.
- `shearS()` and other non-rigid transforms can't be applied to spheres (lane 34). Build the sphere AFTER the shear, at the transformed centre.
- `Array of vectors * millimeter` fails ("Can not multiply array and ValueWithUnits"). Multiply each vector.
- When `test_feature` sees any compiler notice (even "Unused declaration"), it drops the console. `fs_modules.py compose` bundles are notice-free (see `mcp.md`).

## Regen times seen (r5c, one 270 KB FS)
| Case | Time |
|---|---|
| FS push alone | about 1 s |
| kit | about 2 min |
| wing | about 1.5–3 min |
| PS1 after a push | 170–210 s (`settle` waits 600 s by default, for margin) |
| one carrier | about 30 s |
| check toggles on | 12–25+ min |
| worst seen | over 60 min, then a 500 |

Next (top priority after the merge): the kit-only Part Studio, because a full PS1 regen per push is the main cost and the main 429 risk. Then the module split. The plan is `fast-architecture.md`; the tool is `scripts/fs_modules.py`.
