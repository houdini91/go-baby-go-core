# r5c X state (lane 55, 2026-12-01; l54 body below)
l55 BLOCKED: Onshape signed out (no XSRF, Sign in shown). 0 REST/0 MCP. PS1 light (suppress kit via ONE POST features/updates SUPPRESSION; id unconfirmed: Faju3zgg6Og3cOz_1 per l6) NOT done: cad/l55/progress.txt.
git: sidepads-r5c-x (local). FS unchanged since l53 (fs53k4); FS-kit e 1805b88d mv d727c44b. Kit PS e 0ecd7053 mv 87b63560 (47).
Carriers (kit-only, no chair history): e caea4e3d mv b891ddac, CAR_L + CAR_R = 8 carriers + 32 pins + 7 chair. Export cad/stl_l54.
Review e cd952528: 47/47 fixed; right kit 70 mm out along -t', left latched.
Old carrier tabs d305c538 / 8af50fa6 NOT deleted (retire rename hung, state unknown). PS1 / FS1 untouched.

## Standing rule: review assemblies
One side's kit latched; the other side's whole kit (20 inst.) pulled 60-80 mm straight out along -t' (L: TH, R: x mirrored); everything fixed; a shot of each side.

## Next (in order)
1. ONE FS-kit push, MCP stub first (new MCP budget): (a) collar top 333.6 -> ~320 (COL_OUT top corners; nothing below z 305; wall over roof >= 4.5);
   (b) wavy top 334.3 at t' -31 (blend overshoot); (c) LO start cap edge takes no round (E fin + D mark + S-LO warnings); (d) owner sliver +
   V-notch (locate in UI first). Spec: cad/l54/progress.txt.
2. Wing BULGE_Z[1] 338 -> 320: SCRATCH lane39 PS only, once, at the end.
3. Chair – Assembly + kit-off: any REST read hangs (PS1). Rebuild from Kit PS + SCRATCH PS, or owner decides.
4. Then delete the old carrier tabs (check the UI first).

## Open owner decisions
- Rear-rim notches: not clearable invisibly (l54/webtrim.py). The design lane owns the button/opening.

## Accepted deviations
- R0.5-1 oval rim + seam; R1.5 mouth edge; press 12.3-13.3 N; arm rest L-LO 7.45 (kit PS); slot zone 5.59.

## Live pitfalls
- Don't REST-read anything that depends on PS1 (Chair – Assembly, old carrier tabs): 300-500 s hangs.
- Assembly occurrencetransforms refuses fixed instances: unfix in the UI, move, re-fix.
- plug_sweep.py chdirs: pass absolute paths (else NO MESH).
- featurescript class 4/h shared: a throttled call waits silently in gfetch.

API l55: REST 0/30, MCP 0; STOP none. l54: MCP 1331 -> ~1313 (2 test_feature; cap 15 overrun by ~3). REST l54 28/60 (2 aborted status 0), STOP none.
