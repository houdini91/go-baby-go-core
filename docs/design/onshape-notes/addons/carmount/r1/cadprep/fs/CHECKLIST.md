# Car mount r1: modelling-session checklist (ordered)

`FS=docs/design/onshape-notes/addons/carmount/r1/cadprep/fs`, `SK=docs/agents/skills/gobabygo-onshape-cad`.

**Request costs** (measured in the skill's mcp.md; the allocation is shared, 2,500/yr):
- `test_feature`: about 10–27 requests;
- `put_featurescript`: about 3–5 (untested);
- `get_api_usage` / notes: about 1.

**Owner** = the human. **Lead** = the agent that runs the session. **Design** = the round-12 design lane.

| # | step | who | MCP requests | parallel with |
|---|---|---|---|---|
| 0 | **Round 12 lands.** `python3 gen_constants.py` (fails loudly on a missing required key). Add aliases for any renamed keys. Then `python3 gen_constants.py --strict`: the remaining provisional list is `MISSING_CONSTANTS.md` | Design → Lead | 0 | — |
| 0b | Design answers the **questions** at the top of MISSING_CONSTANTS.md and the ARCH §7 findings (back gap at tilt, click, runner wall 3.6, spool axis, channel roof, tack recess over W1, side labels, lock bolt length). A finding that changes the design goes back to design-cycle gate 3, **not** into CAD | Design (+ owner picks) | 0 | 1–2 |
| 1 | `python3 cmfs.py check` (0 ERROR), then `python3 cmfs.py bundles` (every bundle ≤ 30 KB, sizes printed) | Lead | 0 | 0b |
| 2 | `get_api_usage`: note `remaining`. If it is below 300, stop MCP use and tell the owner | Lead | 1 | — |
| 3 | **MCP inner loop**, one `test_feature` per bundle (text of `stubs/out/t_*.fs`), in this order: **t_checks** (static checks, cheapest; confirms the constants compile) → **t_spool** (proves `fCone`, `roundTry`, `opChamfer`, the hex pocket) → **t_chair** (stand-in base: probe, teeth lofts, T-slot oblique extrude, coupon) → **t_runner** (12 cases; use `caseN` to bisect) → **t_back** (3 tilts × 2 positions; prints key/layer overlap) → **t_labels** (`skText` "°", engraving). Fix compile/runtime errors in git, re-run only the failing bundle. Same error twice, or 15 min on one function: change approach and write down why | Lead | about 6 × 15 = 90 first pass, plus about 4 × 20 = 80 iterations, ≈ **170** | Run them one at a time: it is not known whether scratch calls collide. Local work goes on in parallel |
| 4 | **Owner: sign in to Onshape** in the Chrome profile the extension uses (only needed for steps 6–9 if the browser does the Derived feature, push checks, exports or screenshots). Never type credentials for the owner | **Owner** | 0 | 3 |
| 5 | Branch `carmount-r1` from **Main V17** (UI or REST, owner OK for a new branch; never edit Main). Create 9 Feature Studios `CM 1 constants … CM 9 features` plus Part Studio `CM kit` (`create_feature_studio`, or UI) | Owner or Lead | about 9 × 3 = 27 | — |
| 5b | **Import probe** (fast-architecture step 1): put `cm_constants`, then a 1-line studio that imports it. `get_featurescript`. Answer: does pushing B update A's `version:`, or must A be re-pushed (cascade)? | Lead | about 15 | — |
| 6 | Fill `ids.json` (eid + mv per module), `python3 cmfs.py studio ids.json studios/`, then **put the 9 studios in DAG order** (constants → geom → runner/spool/back/chairmods → labels → checks → features). Each put returns compile errors as text. Cascade versions if 5b says so | Lead | about 9 × 4 = 36 (plus a re-push cascade, about 20) | — |
| 7 | In `CM kit`: **Derived** feature (chair Part Studio at version **Main V17**, base part only, AT_ORIGIN), then `GbG CM chair base (car-ready)`, then `GbG CM kit` (REVIEW, 15°, car M, both, position 0). One regen, waited in the background (`bg()` + `wait_result.sh`), never polled. Read the feature info / warnings (`cmReport`, `cmWarn`) | Owner (UI) or Lead (browser REST via the governor) | 0 MCP (browser REST about 10) | — |
| 7b | **Negative control** for the derive: change nothing in the chair. Confirm `GbG CM chair base` reports the probe offsets and its tool count; flip the kit feature to 30° then back. Only `CM kit` regenerates (the time is measured) | Lead | 0 | — |
| 8 | **Export once** (one translation for `CM kit`), then run the **local checks** on the STLs: interference against the real chair mesh (0/15/30 × 0/+25), the drop path, trap probe (lock bores, windows, access holes, zip slots), pinch, print audit (overhangs, bridges, teardrops), R ≥ 1.5 edge probe, `|x|` ≤ 165. Each runs beside its negative control (`run_checks.sh`, `ONLY=…` subsets) | Lead | 0 | 9 |
| 9 | **Review assembly `CM review`**: insert `CM kit` (all parts) + the chair rest parts from Main V17, all fixed. Screenshots from the approved page-14/15 views, side by side with the round-12 renders, with the arm rest visible | Owner sign-in + Lead | 0 (browser about 10) | 8 |
| 10 | `STATE.md` (≤ 2 KB: branch, microversions, built vs git-only, next steps, open decisions, the API line start → end). Then `get_api_usage` | Lead | 1 | — |

**Totals:**
- MCP ≈ 1 + 170 + 27 + 15 + 56 + 1 ≈ **270 requests**. That is more than one lane's ~60. Split it:
  - **lane A**: steps 0–3, about 170 requests (or 2 lanes: checks/spool/chair, then runner/back/labels);
  - **lane B**: steps 5–7 + 10, about 100;
  - **lane C**: steps 8–9, browser only.
- Browser REST ≈ 30 through the governor.

**Where the owner must act:**
- Onshape sign-in (step 4);
- OK for a new branch from Main V17 (step 5);
- picks on any design finding (0b);
- OK on the part numbers;
- screenshot review (step 9).

The owner's explicit OK, in their own words, is needed before anything is merged to Main.

**Parallel:**
- 0b (design answers) runs alongside 1–3 (MCP tests don't need final values: the bundles regenerate in seconds).
- 8 (local checks) runs alongside 9 (assembly and screenshots).
- Docs / BOM / print guide can run alongside the whole session.
- Serialise only the Onshape workspace (one regen at a time, governor mutex).

**Fallback:**
- If the module/import route is blocked at 5b, `python3 cmfs.py flat all.fs` gives a single 124 KB studio. Push it with the browser `pushFS` (never through MCP).
- `stubs/integration_kit.fs` (bundle `stubs/out/int_kit.fs`, 63 KB) is the integration smoke for a scratch studio. It only goes through `test_feature` if no studio route works (≈ 18k tokens per call).
