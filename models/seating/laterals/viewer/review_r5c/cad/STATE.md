# r5c X state (lane 35 HANDOFF: BLOCKED, Onshape signed out ~19:36 UTC)
git: HEAD (this commit, after 9dbb028). Not pushed.
Onshape: FS1 = fs35d (= git FS, FS mv 08a18ec7), PS1 mv fd680507 = 47 parts (45 + 2 tell flags), specs 2, gbgKitErr empty (14:17 UTC).
ALL 38 kit partIds changed; the 7 chair ids did not. Review asm 4aa2e4aa: rebuild (delete gone ids, insert new parts)
died mid-run ('Failed to fetch', session lost): PROBABLY PARTIAL. Kit-off b6514e54: chair only, expected intact (unchecked).
Scratch still exists: 'SCRATCH lane35 PS' b6c545ea991035eaff00bf75 + 'SCRATCH lane32 FS' (SFS) = fs35d. Delete both.

## Cause of lane 34's failed push (l35/kit_err_fs34a.json)
Never c5a33a9: lanes 31-33 code was never built. 1) fSphere(Vector centre) = precondition fail (wants a Query) ->
'latch: tools: Execution error'; now opSphere AFTER shearS (fSphereS). 2) lane 32 commented out const BPOST ->
undefined at 'latch: carrier cuts'. 3) bolt grip tool BL+"sg" never sheared/cut -> loose 'Part 11/32'.
The kit failure is only a feature WARNING: psStatus.bad stays empty; check parts + gbgKitErr.

## Next
1. Owner signs in. asmChk REV/KOFF; rerun asm_rebuild (l35 helpers in PROGRESS-free form: delete instances whose
   partId is gone, POST /instances for missing PS1 parts), Fix all in the UI, 0 missing. Send ASSEMBLY UPDATED.
2. Audit: gbgSkipped (l35/build_scratch_fs35d.json): button opening rim 1 edge < R1, pass 2: 4 < R0.5 (t' -19..-25,
   z 257.8 = flag channel at the well top); collar D1 re-check 23 sharp convex edges (incl. 156 79 299 = flag window).
   Carrier-tab 'Carrier set' errors: recheck (same latch code, likely fixed by fs35d).
3. One export, run_checks.sh + l34/pin_skin_probe.py + pinch + render_stand + plug sweep (>= 2.0); shots l35/.
4. Pin stowage: lane 33 found no hidden 21 mm face on every depth piece: NOT cheap, OPEN.
5. ACCEPTANCE/BOM/PRINT_GUIDE, delete scratch, commit.
## Pitfalls
- Never type credentials. Machine slept 14:20-19:36 UTC mid-REST.
- First assembly insert after a push waits minutes.
