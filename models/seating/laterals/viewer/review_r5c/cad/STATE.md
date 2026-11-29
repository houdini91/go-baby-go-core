# r5c X state (lane 48, 2026-11-29 ~07:00) - fs47i NOT pushed: no safe route while browser REST is 429
git HEAD = fs47i (S5 nose.patch) + lane 48 docs. FS1 = fs47h (unchanged). SFS/SPS (SCRATCH lane39) = fs47i built.
## Verified in the UI (lane 48, no /api)
- PS1 fs47h: 47 parts; red = Sweep 3, Sketch 33, Fillet 13/14/15/18 (also red in SCRATCH -> pre-existing Main) + wing/kit (Finish-skipped report, built).
- Review asm 56 inst, 0 red/missing, one kit in one out; kit-off 16, 0 red.
- fs47i scratch: only skip = button opening rim 5/8 R1 (named exception), no SHARP, no LOFT_INVALID, seam 0.4.
## Why not pushed
FS1 = 331 KB. MCP put_featurescript needs the full code inline (~100k output tokens, no cmp): forbidden by the skill.
## Next (in order)
1. 429 clears (~retry-after 52700 s from 06:50 -> ~21:30 29 Nov): browser pushFS fs47i -> FS1 (cmp with SFS), postPush 47..49.
   (Or, with lead/owner OK: UI paste into FS1 editor from a loopback file; revert = paste fs47h 43bdcb1.)
2. Assemblies 56/0 missing, kit-off 16 -> 3. export + run_checks -> 4. shots (owner angles, push front, in/out, mouth, button, collar vs fs37d, latch section)
5. ACCEPTANCE: drop nose/#11 deviations if the mesh R1.5 probe agrees.
## Pitfalls
- UI feature list: warnings with a report also render red (ns-list-item-error); read the tooltip, not the colour.
- Never overlap two full regens. grep '//.*const X =' after every patch.
- Lane 47 stubs (stub47i/j) hardcode the OLD nose stations: stale for fs47i; write new stubs if MCP checks are needed.
API: MCP 1340 -> 1339 (lane 48 used 1 call: get_api_usage). Browser REST 429 (not called).
