# r5c X state (lane 49, 2026-11-29) - fs47i pushed then REVERTED; PS1 will not load (429 likely)
git HEAD = fs47i (S5 nose) + lane 48/49 docs. FS1 = fs47h (43bdcb1, sha checked after reload). SFS/SPS (SCRATCH lane39) = fs47i built.
## Lane 50 re-run (22:04Z): STOP 504. pushFS(SFS, fs47i identical bytes) OK, then the scratch PS regen did not finish: first GET /parts hung 900 s -> 504 (1207 s total). Governor STOP until 22:54Z; lock held by l50 until ~22:49Z. No scratch pass recorded -> FS1 gate closed. FS1 = fs47h, PS1 untouched. cad/l50/progress.txt
## Lane 50 (21:40): BLOCKED - Onshape signed out (401 on 2nd REST call; UI shows Sign in, view-only). Nothing edited; FS1 still fs47h; plan below unchanged. cad/l50/progress.txt
## Lane 49
- UI editor push (Ace, 2 hunks, sha == 19b5920) to FS1 worked; PS1 then 'Loading studio data' ~30 min -> page error (e57384a6...).
- Reverted FS1 to fs47h (sha == 43bdcb1); PS1 again errored after 641 s (bab3b219...) -> NOT fs47i-specific.
- Control: SCRATCH PS (no FS change, cached) loads in 10 s, 236 feat / 47 parts. Lead: account-wide 429 blocks the PS1 regen too.
- Review asm / kit-off: NOT checked; likely show the kit failing until PS1 regenerates.
## Next (after ~21:30, 429 cleared)
1. Open PS1 alone; wait for its regen to fs47h (bg watcher, not model polling). postPush 47; assemblies 56/0 missing, kit-off 16.
2. Then push fs47i (pushFS or the UI-editor hunk route, cl49/progress.txt), postPush, assemblies; revert = fs47h.
3. export + run_checks -> 4. shots -> 5. ACCEPTANCE: drop nose/#11 deviations if the R1.5 probe agrees.
## Pitfalls
- A UI-editor commit to FS1 triggers a full PS1 regen; under 429 it never finishes. Do not touch FS1 while REST is 429.
- UI feature list: warnings with a report render red; read the tooltip.
- Never overlap two full regens. grep '//.*const X =' after every patch.
API: MCP 1339 (lane 49: 0 calls). Browser page-script REST: 0 calls. Onshape 429 still active (lead).
