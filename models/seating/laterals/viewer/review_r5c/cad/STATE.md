# r5c X lane 32 state (Phase 1 done; Phase 2 not started)
git: Phase 1 = 57a0d11 (this file in the next commit). Not pushed. Onshape: FS1 mv e400c59c, PS1 mv 3dc8959b (= lane 30; FS1 is BEHIND git).
Scratch FS 'SCRATCH lane32 FS' e ca56901159a29ff8a4ecb2d6 = git FS (compiles, 2 specs, NOT built). Delete it at the end.

## Phase 1 changes (FS + scripts; full numbers in PROGRESS Session 32)
1. Pins PIN_T -3.2 -> +5.0, both hexes flats +-t'. Sweep cad/l32/plug_sweep.py (in l15/checks.sh; NC = l30 ps1d must FAIL).
   ps1d: REV 1.71 / LIN 1.47. Estimate at +5: REV >= 2.06 (PASS), LIN 1.85. Latch zone LIN 1.91 is inherent (finding).
2. Spring Lee CI 012EG 13 M (leespring.com product page + US catalogue PDF): 0.30 x OD 5.54 x 44.45, 0.061 N/mm, solid 4.01.
   Bolt LB 19.4: press 7.84 / 10.03 (<= 12 / 15), return 1.77, re-latch 1.99 (>= 1.5), insertion 11.6 (<= 25), solid margin 1.59.
   Bore 6.1, end-coil grips, button guide pin. Alternatives that fail press: Gutekunst D-042J-03, Lee LC 016C 14 M.
3. Up-stop: POCKET tip clearance 0 (bolt on the pocket floor), HOOK_FREE 0.45. Snap strain 1.30 %.
4. Tell strip snaps in (end bumps). Standing tell NOT built (OPEN: needs an owner decision; see PROGRESS).
5. Plate removed (PLATE false). Web slots show again (looks).
6. Stowage NOT built (OPEN).
7-8. PRINT_GUIDE and BOM done. ACCEPTANCE not yet updated.

## Phase 2 (in order)
1. Check one PS GET for a 429.
2. Scratch PS: copy PS1, delete and re-add the wing + kit features from SFS. Read the warnings.
3. Fix, then push FS1. Check: 2 specs, part count, review 4aa2e4aa all fixed 0 missing, kit-off b6514e54.
4. Carriers 4+4, coupon. One export.
5. Run l30/run_all.sh + l15/checks.sh (plug sweep) + edge probe + controls.
6. Review colours, shots in cad/l32 (3 or more in the browser), ACCEPTANCE, delete the scratch, commit.

## Lead audit items
(1) PS1 errors Sketch 33 / Fillet 15 / Fillet 18 (not Main's Sweep 3 / Fillet 13 / Fillet 14): find out whose they are and fix.
(2) Carrier set L/R errors in both carrier tabs.
(3) Skipped R0.5 rim rounds.
(4) DONE: Assembly 1 support_left/right_wing removed (18 -> 16, 0 broken).

## Pitfalls
- Raw XSRF cookie value.
- Update can't re-point a feature to another FS: delete and re-add it.
- Calls over 45 s: use bg + the loopback sink. Helpers are in <scratchpad>/l32/serve/helpers.js (server srv32.py, port 4432, currently stopped).
- Stop on any 429.
- Run the plug sweep with the core venv (shapely).
