# Lane L1-<module> brief: MCP inner loop for one car-mount FS module (carmount r1, MCP scratch only)
Dispatch one copy per module, in parallel: `chairmods`, `runner`, `back`, `spool`. `constants` and `geom` are tested through them.

## Read first (only these)
- Skill `gobabygo-onshape-cad`: SKILL.md §4 (inner loop) and `references/mcp.md` (the stub pattern, what the scratch can't see).
- `r1/cadprep/setup/STATE.md` (≤ 2 KB) and `r1/cadprep/fs/` (the FS lane's README + your module file).
- `r1/cadprep/setup/INTERFACE.md`: the chair numbers your stub must reproduce.
- Round-12 constants: `r1/round12/HANDOFF/constants.json`. Never retype a number; `CM constants` is generated from it.

## Owner decisions, not to be re-opened
- D-cm-046 and D-cm-050 (all picks A, except 10 B: layers 11/25/44).
- Runner + Spine, drop-and-slide, 2 positions 0/+25, 2 M6 per side from the seat, Ø13 access holes, spools, T key with a tapered tongue, print on the side with 45° flanks, windows back, parked bolts, snug pockets.

## Concept gate
- The round-12 re-proof is PASS with red controls (builder: `r1/round12/`). If it isn't, STOP: this lane does not start.
- Known interface conflict (INTERFACE.md "Builder action"): the existing x-axis Ø6.16 bore at y −17.77 sits under the channel roof (0.93 skin) and near the −8.4 lock hole (2.99). The snug counterbore breaks into it. `chairmods` builds only the round-12 resolution of this. It does not invent one.

## Phase 1: MCP scratch only (no Part Studio, no browser)
1. `mcp__onshape__get_api_usage`: write `remaining` into your progress line. If it is < 300, make no MCP calls and tell the lead.
2. `python3 $SK/scripts/fs_modules.py deps <module fs> <entry fn>`, then write a stub (`$SK/templates/stub_feature.fs`).
   - chairmods: a stand-in base, i.e. a 20 mm pan slab z 0–20 (y −90…54.5), the R40.71 fillet, the back wall `y = 110 + 0.0875 z` 19.9 thick, existing Ø6.3 holes with Ø20 × 4 counterbores at (±45, −33.43 / 54.45), AND the x-axis Ø6.16 teardrop bore at y −17.77 z 10.4.
   - runner: no input body. Loop tilts 0/15/30 × L/R.
   - back: key per tilt, layers 11/25/44, foot.
   - spool: 4 spools.
3. ONE `test_feature` covers every case (loop inside the stub). println per case: the solid count, the bbox, the volume, `gbgKitErr`. Any fallback THROWS.
   - The numbers to hit: the round-12 constants (rail heads, teeth, holes, pitches). Pose contract: chair frame, position 0 (`ONSHAPE_PLAN.md` §2b).
   - Part names exactly as in ONSHAPE_PLAN §2b (`GBG-CM-…`), since `checks/roles.json` matches them.
4. Same error twice, or 15 min on one function: switch approach and write down why. A DESIGN problem (a rule can't be met) goes back to the design cycle with numbers, not into CAD retries.
5. On a pass: `python3 $SK/scripts/osh/governor.py record mcp <module fs> --bundle <t.fs> --lane l<N>` (the push gate). Commit the FS in git (`r1/cadprep/fs/`).

## API budget
- MCP: ≤ 60 requests for this lane (plan: 2–3 `test_feature` at 10–27 each, ≤ 3 `test_featurescript`, 2 `get_api_usage`). See `BUDGET.md`.
- REST (browser): **0**. This lane does not touch Onshape tabs, the browser or the governor's regen lock.

## Handoff
- Report a table: case → measured vs target → PASS/FAIL. Also: the bundle size, the `record mcp` hash, MCP remaining start → end, and the git commit.
- Update the STATE.md line for your module: `<module>: MCP PASS (hash8) | FAIL <why>`.

## Autonomy (owner, 2026-11-30)
Fix modelling issues yourself and log them. Escalate only rule breaks, visible look changes, or part/cost changes. Never type credentials.
