# r5c X state (lane 43, 2026-11-27) - STOPPED at gate 3: (a'') failed in the MCP stub; no build, no push, no export
git: HEAD = lane 43 commit. FS git = fs39d + flag lowered 2.0 (D-sp-017; NOT built). FS1 = fs37d, PS1 mv 9a607e8a, 47 parts, assemblies
untouched. Scratch kept: SFS c692bf78 / SPS ea4d3727 (fs39d). Brief build steps NOT run. Crest change of (a'') NOT in git (stub only).
## Lane 43 (l43/progress.txt, l43/stub43.fs case 4, l43/l43_owner_choice.png; D-sp-018)
- (a'') = (a') + roll straight ~50 deg through the rear plane (-18.5/3.6, -14/9.0): rim dihedrals now 52-104 deg, yet collar-alone round
  fails the same 5 edges at R3..1.5; after union 6 sharp: rear corner (17/-21.1/206.5), (16.8/-21.3/303.7); child rim (-2/-20/255 L119);
  x-plane x loft (9.8/-33.5/213.8), (13/-29/277.3). Lane 42's tangency cause REFUTED: the collar-alone ORDER breaks them.
- Closest flush stays lane 41 (iii) (union-first): 4 rear-corner edges (16.5/-24.3/301, 18.8/-21.4/207, 19.3/-19.6/209.7, 19/-20.3/299.4).
## Next (owner via lead)
1. Choose: keep FS1 (collar proud) / (c) facet ~1.6 proud near the rear corner (paper estimate, untested; ~1 MCP call to prove) /
   (iii) flush with 4 sharp edges (fails R1.5). Page: l43/l43_owner_choice.png (owner-eye + rear-corner zoom).
2. If (c): stub43 case 2 order + facet cutter PATCH_D+delta tapered t' -24 -> rear; ONE call with the control (case 2).
## Deviations to record at build: nose 3.9 d', tell strip 4.0, front press ~12.8 N (D-sp-016), flag lowered 2.0 (D-sp-017).
## Pitfalls
- ANY notice drops the MCP console (stub43 compiled notice-free).
- Per-edge loops skip edges re-created by neighbours: re-scan with fresh queries.
- Stub nose edges (t' -42.4, -42) fail without the arm: ignore.
API: MCP 1619 -> 1610 (9 of 60, 1 test_feature); browser 0 calls, no 429.
