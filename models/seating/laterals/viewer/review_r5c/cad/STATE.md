# r5c X state (lane 51, 2026-11-30)
git: fs47i (sha 84fe00ce) + l51 docs. FS1 = fs47h (untouched). PS1 untouched since l49. SFS c692bf78 / SPS ea4d3727 (SCRATCH lane39) = fs47i BUILT.
## Lane 51
- Scratch PS was loaded at start (236 feat, 47 parts). postPush: only pre-existing Main ERRORs (Sweep 3, Fillet 13/14/15/18), kitErr none.
- Governor: scratch pass recorded for fs47i -> `gate fs1` PASS (mcp + scratch).
- Export: cad/stl_l51 from the SCRATCH (mv 435cac48; no support wings). Checks: cad/l51/checks; table in ACCEPTANCE.md lane 51.
- Nose cap clean on the mesh (l47 nose features gone). Open fails (most same as l47): tell 6 rays, pair drop-in 53 mm3, slot 5.59,
  carbon skin 1.00, channel skin 1.00/THROUGH t' 9, arm rest L-LO 7.7 (< accepted 9.1), D3b 0.64 on the mouth-lip line only, print btn CHECK.
## Next
1. Lead/owner: rule on D3b-at-lip, arm rest 7.7, carbon/channel skin (gate 6 = design-cycle, not CAD).
2. FS1 push of fs47i (pushFS, gate open) -> PS1 full regen: the 504 risk. Prefer the kit-only Part Studio (fast-architecture) first.
3. Then assemblies 56/0 + kit-off 16, export from PS1, re-run checks incl. HI carriers.
## Pitfalls
- A forced chair-history regen (scratch or PS1) can exceed 1200 s -> /parts 504 -> STOP. Don't force regens.
- stl_l47 has the wing-in-ERROR geometry (carrier x wing 16221 mm3): don't use it as a D3b / fit baseline; use l37o/stl_37d.
- edge_probe target list T is stale for fs47i (rim targets find 0 mesh edges).
API: MCP 1340 -> 1340 (l51: 0 MCP calls besides usage). REST (governor): lane l51 used 10/60 (200:10); STOP none.
