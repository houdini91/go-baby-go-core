# r5c X state (lane 56, 2026-12-01 08:50 UTC; plan option C)
git: laterals-r5c-x (local). FS = featurescript/gbg_sidepad_r5c.fs (sha f7acf852, unchanged since l53).
Onshape NEW branch `sidepads-r5c-main` from Main V16 2dca4850 (Main: 0 changes after it): w 172aae6225c9c035b9333e12.
- FS wing e 51fad201cb4e5ef06cc9bd01 = plain FS, mv 20199e73, specs 2.
- FS kit e 357b5d0cf384fb43ba0ff4ac: EMPTY (not pushed).
- Wing r5c PS e eebd18e023b16dae39e5636d: Derived 1 (whole PS1 @ version V16, 9 parts, OK in <10 s) + 'GbG Side Pad Wing X (chair) 1' (defaults).
  Regen NEVER finished: 2x 'Onshape encountered a problem', 'Recover Part Studio'.
- PS1/assemblies/headrest/pommel: rename + folders only. r5c-x: frozen, untouched.
API: MCP 0; REST lane l56 used 3/60 (200:3), STOP none.

## Built vs only in git
1. Branch + tab clean-up: BUILT.
2. Wing r5c PS: BLOCKED (wing X regen hangs); no export; wing_equiv UNDETERMINED (neg control FAIL ok).

## Next (in order)
1. Fresh UI load of the Wing PS. If it still hangs: roll back above Wing X, test it once in SCRATCH (or try the gbgChairImport fallback).
   Then settle + postPush (7 parts), export, run l56/wing_equiv.py vs stl_l53.
2. Push FS-kit = mk_kitps.sh <out> eebd18e0 <Wing PS mv>, then step 4.

## Open owner decisions
- none new (merge probe: per-tab Keep/Replace/Merge exists, so a merge can exclude tabs).

## Accepted deviations
- R0.5-1 oval rim + seam; R1.5 mouth edge; press 12.3-13.3 N; arm rest L-LO 7.45; slot zone 5.59.

## Live pitfalls
- Wing X on Derived(V16) hung > 30 min (r5c-x: 1.5-3 min on PS1). No retry loop.
- Three versions named "V16 Main": the real one is 2dca4850 (1:23 PM).
- Don't REST-read PS1-dependent tabs on r5c-x.
