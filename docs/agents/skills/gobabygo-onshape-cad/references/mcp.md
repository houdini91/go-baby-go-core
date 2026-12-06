# Onshape MCP (`mcp__onshape__*`): what it can do, what it can't, and what it costs

The owner approved the MCP on 2026-11-26 ("use what you can"). The old "never use the MCP" line was never the owner's rule. Every fact here was measured on 2026-11-26 unless it is marked UNTESTED. Load the schemas with `ToolSearch "select:mcp__onshape__get_api_usage,mcp__onshape__test_feature,mcp__onshape__test_featurescript,mcp__onshape__put_featurescript,mcp__onshape__get_featurescript,mcp__onshape__read_featurescript_notes"`.

## Cost: two budgets
1. **The API allocation.** 2,500 requests a year with no overage. The cycle ends on 2027-08-04, and on 2026-11-26 1,802 remained. One tool call is SEVERAL REST requests: 10 calls used 40 requests (658 → 698). That is an upper bound, because another lane may share the allocation.
   - `test_feature`: about 10–27 requests (27 measured for large stubs). Onshape truncates each notice at 300 chars and any notice drops console output: emit results as caught 250-char throws. It writes a studio, adds a trojan feature, evaluates, and cleans up.
   - `test_featurescript`: about 2–4.
   - Doc search and notes: about 0–1.
   - Assume `put_featurescript` costs about 3–5 (UNTESTED).
   Browser REST (`helpers.js`) runs under the web session and does NOT use this allocation, but it is slow and 429-prone.
2. **Model tokens.** The `code` argument is model OUTPUT: about 1 token per 3.5 bytes. The 282 KB r5c monolith is about 80k tokens per call, so never send it through the MCP. Send `fs_modules.py compose` bundles of 5–40 KB instead. One pad-shell test was 16.8 KB.

**Per-lane budget.** 1,800 requests over 8 months is about 7 a day. Plan **≤ 60 requests a lane**: about 5 `test_feature` + 3 `test_featurescript` + 2 `put` + 2 `get_api_usage`. Call `get_api_usage` at lane start and at lane end, and write both numbers into STATE.md. If `remaining` < 300, stop MCP use and tell the lead. Never change the allocation (`set_api_allocation`) on your own.

## What the scratch context IS
- Each `test_*` runs in a server-side Part Studio in a **different document** (`b6c56e0f…`, not the chair).
- It is empty: 4 bodies (the origin and 3 planes), 0 solids. `makeId("Top")` gives the Top plane (an extrude from it worked).
- `libraryVersion` 3132. Keep the file's own header (`FeatureScript 3112;`): never bump it.

## What it can't see (so stub it)
- **No chair, no wing, no PS1 history,** and no other tab of ours. `findWing()` (a `qContainsPoint` at `wingPoint(s)` = `Q(9, 20, 300)`) fails unless the stub puts a solid there.
- **No in-context kit errors.** It can't read `gbgKitErr` / `gbgSkipped` from our Part Studio. The MCP does NOT replace `postPush()` + browser `fsVar` (SKILL.md §5). Use it for pushes and for isolated function or feature tests.
- **No imports of our own tabs** (they live in another document). In theory a cross-document import of a VERSION (`docId/versionId/tabId`) would work, but the import needs that tab's microversion: UNTESTED. Don't try it against the chair while a lane is building.

## What comes back
| Case | What you get |
|---|---|
| `test_featurescript` (lambda) | the return value as typed JSON, `console` (println), `notices`. `throw regenError("x")` caught → `{customMessage:"x", message:CUSTOM_ERROR}`. Notices have **line 0** (no line numbers) |
| `test_feature`, runtime error | `message` (e.g. "Can not multiply array and ValueWithUnits"), **with line + function name** (`line 8, topLevel buildThing`). This is the best bisect tool |
| `test_feature`, success | "evaluated successfully" + `console`. **Warnings from `reportFeatureWarning` do NOT appear** (`notices: []`), so println the kit's error text from the stub |
| `test_feature` with ANY compiler notice | ONLY the notices; **the console is dropped.** "Unused declaration: X" counts as a notice. `fs_modules.py compose` exports every top-level def, so a bundle compiles notice-free |

## The stub pattern (kit features in isolation)
Template: `templates/stub_feature.fs`. Worked example: `templates/stub_padshell.fs`. It built the real r5c `buildPadShell` in one call: 1 body, bbox y −27..55 / z 190..270 (= PAD_Y0/Y1, PAD_H 80 at zc 230), 24,683 mm³, R1.5 rim OK.
1. Find the function you changed. `fs_modules.py deps <fs> <fn>` lists everything it pulls in.
2. Write a stub feature:
   - an empty-ish precondition (every parameter with a default; avoid the ids `need` / `length`);
   - build the inputs from **constants**: a wing stand-in (`fCuboid` or a section prism) that contains `wingPoint(s)`, or the S-frame numbers from `01_*`/`02_*`;
   - call the function;
   - `println` bbox / volume / body count / `getVariable("gbgSkipped")`.
   - Loop over cases inside ONE feature (the gallery pattern): one call covers LOW/HIGH × arms.
3. Run `fs_modules.py compose <fs> /tmp/x.fs <fn> --stub stub.fs`, then `test_feature` with the file's text.
4. Interface geometry (the socket, the lip, the wing faces) must come from constants or from derived inputs, never from "whatever the chair has". A stub proves that the code runs and gives the right sizes. It does not prove the fit on the real wing: that is the integration step plus the local STL checks.

## Notes store
`read_featurescript_notes` is shared across sessions. Read it once per lane, not per call. One note says "fall back to pairwise lofts if a loft fails". For GbG that fallback must THROW a visible error (owner rule: no silent fallbacks).

## put_featurescript
- It overwrites the WHOLE studio and returns compile errors. Use it only on our branch studios, and only on code that already passed `test_feature`.
- Until the modules exist (fast-architecture.md), FS1 (282 KB) is pushed by the browser `pushFS` (zero tokens, no allocation). The MCP put is for studios ≤ about 40 KB.
- `get_featurescript` reads a studio by w/v/m. Use it to `cmp` what is live against git.
