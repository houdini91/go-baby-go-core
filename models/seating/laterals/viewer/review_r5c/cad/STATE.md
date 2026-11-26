# r5c X state (lane 33 HANDOFF, no build)
git: HEAD (this commit). Not pushed. Onshape UNCHANGED: FS1 mv e400c59c, PS1 mv 3dc8959b (lane 30). Scratch FS 'SCRATCH lane32 FS' (SFS
ca569011...) = fs33b (compiles, 2 specs, NOT built). No scratch PS. No PS API call made by lane 33.

## In the git FS, not built (fs31a + lane 32 + lane 33)
- fs31a R1.5 edge fixes; lane 32: pins t' +5, Lee spring, up-stop, tell snap, PLATE false.
- Plate (lead): cap end -15.0 (lip starts -13.8, l33/lip_start_ps1d.log); web tops FLUSH with facet (cap-edge R1.5 pass covers them).
- Collar-top tell: new orange part GBG-SP-TF (flag in a button socket), channel + cavity + window 3.2x8 in collar dome t' -24..-20.8.
- Stowage: 2 cap pockets in the depth piece's tenon-socket floor (D0: 1). Pin stowage OPEN.
- Audit 1: the 6 PS1 errors are pre-existing on Main: leave them; list in ACCEPTANCE.

## Next (skill gobabygo-onshape-cad)
1. One parts(PS1) GET (429?). copyEl PS1 -> SCRATCH PS; repointAll(SPS, FS1, SFS); bg + settle.
2. Fix; cmp; push FS1; check specs 2, parts (+2 flags), review 4aa2e4aa fixed/0 missing (+ add flag instances), kit-off.
3. Carrier tabs (audit 2), skipped rounds (audit 3), coupon; one export.
4. run_checks.sh + l15/checks.sh + l33/pinch_probe.py (NC l33/pinch_probe_ps1d_NC.log RED) + l33/render_stand.py (eye 600,-350,1300).
5. Shots, ACCEPTANCE/BOM, delete scratch, commit.
