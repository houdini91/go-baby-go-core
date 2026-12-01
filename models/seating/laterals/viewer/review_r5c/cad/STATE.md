# r5c X state (lane 57, 2026-12-01 09:25 UTC; plan C, wing frozen)
git: laterals-r5c-x (local) HEAD = l57 commit. FS = featurescript/gbg_sidepad_r5c.fs sha1 941db516 (l56d collar nose + 320 collar top; MCP stub PASS; NOT pushed). r5c-design merged (96b3d29).
Onshape branch `sidepads-r5c-main` w 172aae6225c9c035b9333e12:
- Wing r5c PS e eebd18e023b16dae39e5636d: Wing X DELETED (it had finished, in ERROR: 'Finish skipped', mouth edges < R1.5). Now Derived 1 (PS1 @ V16) only, 9 parts, regen 986 ms.
- FS wing e 51fad201 (plain FS mv 20199e73); FS kit e 357b5d0c EMPTY.
- r5c-x: 3 versions 'r5c-x wing build fs47i (frozen source)' (09:05/09:11/09:15 UTC, one POST, 503 after 600 s, server retries). Use the 09:05 one.
API: MCP 1288 -> 1279. REST lane l57 1/60 (503:1); STOP until 09:45:44 UTC (503 on POST versions).

## Built vs only in git
1. Wing PS recovered: BUILT (Derived only). 2. Frozen-source version: SAVED (x3).
3. Derived from the version / Kit FS+PS / export / checks / review asm: NOT STARTED (STOP).
4. C2 trim ring + dome + TELL2: NOT IMPLEMENTED (latch rework, cad/l57/fs/progress.txt). Wing bulge 320 trim: DEFERRED (wing frozen).

## Next (in order, after STOP clears)
1. Wing PS: replace Derived 1 with a Derived of the 09:05 version's SCRATCH lane39 PS (7 parts; else gbgChairImport on it). Gate: wing_equiv vs stl_l53 PASS, V16 neg ctl FAIL.
2. FS-kit = mk_kitps.sh <out> eebd18e0 <Wing PS mv> (FS 941db516); Kit PS, settle 300 s, postPush 47 parts, no gbgKitErr.
3. One export, run_checks vs stl_l54 + drop-in/pinch/tell + R1.5 collar nose; review asm (L latched, R 70 mm out).
4. C2 in its own lane (owner OK on ring 9.5 still open).

## Open owner decisions
- Ring 9.5 vs 5.5 (l55e HANDOFF).

## Accepted deviations
- R0.5-1 oval rim + seam; R1.5 mouth edge; press 12.3-13.3 N; arm rest L-LO 7.45; slot zone 5.59.

## Live pitfalls
- Run any POST that might be slow inside bg(), never a direct javascript_tool eval (45 s CDP cap).
- Version POST on r5c-x takes > 600 s and the server retries it: never re-send.
- Don't REST-read PS1-dependent tabs on r5c-x.
