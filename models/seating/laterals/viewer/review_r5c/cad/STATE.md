# r5c X state (lane 36 HANDOFF, context limit)
git: HEAD = lane 36 commit. Not pushed. FS git = fs36d.
Onshape: FS1 = fs36d if l36/progress.txt says "fs36d FS1 ok" (else fs36c). Scratch 'SCRATCH lane35 PS' b6c545ea + 'SCRATCH lane32 FS' ca569011 still exist: delete.
Review asm 4aa2e4aa: LEFT kit seated, RIGHT kit pulled out 60 mm along -t' (world -36.50, -47.62, 0) as one group (lead). All fixed.
 After every push: asmChk (missing partIds -> reinsert), re-apply the right transform to new right instances, Fix all (UI).
Built lane 36: foam inside the cover (hollow concentric R7.5, 0.5 clear); collar round 3 after latchX (D1 23 -> 9 sharp:
 7 inside the head cavity, 2 at the mouth top); flag channel cut after the rim passes; button painted charcoal (display only);
 carrier + depth-piece engravings REMOVED (owner: whole or none; no clean face fits a 3 mm number).
New checks: SK/scripts/checks/foam_cover.py, engrave_face.py (controls in l36/*.log).

## Next
1. Export PS1 + both carrier tabs ONCE; run_checks.sh full + foam_cover + engrave_face (CTL=1) + pinch.py; shots l36/.
2. Coupon build: not run this lane (built via checkSet COUPON in a PS1 copy).
3. ACCEPTANCE/BOM/PRINT_GUIDE lane 36 lines are in; refresh with the check table.

## OPEN (owner / redesign)
- Collar + button redesign (flush collar, oval button) supersedes: 9 sharp collar edges, rim 1+4 slivers, bolt tip 3, pinch spot
  d' 2.8 t' -17.2 z 236 (~1 mm2, seed-dependent; pinch_push/probe 0).
- Static pin head (DIN 7991 r 4.95 at t' +5) reaches t' 10.0 = plug tip: ~0.05 mm countersink wall (owner screenshot "sphere").
- Pin stowage: no cheap place (lanes 33/35).
- Pad 'PD r5c' + coupon engravings not checked by engrave_face.
## Pitfalls
- Never re-eval helpers.js in a page with a running bg(): it resets window.R and the result is lost.
- REST occurrencetransforms refuses FIXED instances: unfix in UI first.
API: MCP 1793 at start, 0 MCP calls this lane (browser only).
