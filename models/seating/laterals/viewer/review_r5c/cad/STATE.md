# r5c X state (lane 38 flush, 2026-11-27) - STOPPED at the concept gate (no Onshape change)
git: HEAD = lane 38 commit (not pushed). FS git = fs37d = FS1 (unchanged). Onshape untouched: PS1 mv 9a607e8a, 47 parts.
Assembly / kit-off / carrier tabs as lane 37 (l38/STATE_l37.md).
## Finding (l38/)
Joint step (kit x max - wing crown x, l38/step_before_after.log): fs37d +0.07..+0.23 at t' -21..-19, +1.4..+1.5 at -23..-21,
+3.0 forward of -27 (the |x| 164.5 face). Cause: the wing face near the mouth is world-x 161.5; the collar is the 37 deg facet
+ the 164.5 face. Flush concept = skin x <= 161.4 (R8 blend into the facet, crease t' -20.6) on collar AND button: step -0.11.
Blocks (hard rules): (1) press, thumb at the front end (t' -26) on the flush face: 12.78 N mu .2 (> 12; axial push 12.10)
- the front guide shrinks to 1.4 mm and the push is 37 deg oblique (l38/flush_forces.py, press_vs_step.log); 12 N needs
the button area >= +0.8 mm proud. (2) skin over the button spring grip: 0 (needs spring stack -2.05 d'); low snap arm bridge
0.8 (needs arm t' +0.6 or root -0.4). Pinch / |x| / D3b / plug unaffected by the cut.
## Next (after a lead / owner call)
1. Choose: (a) accept ~12.8 N at the front end, (b) +0.8 mm proud button area, (c) redesign the button guide (design-cycle).
2. Then build: skin cutter (replaces xt + pt + crease fillet), spring/arm moves, edge selectors relative to the skin.
3. Coupon labels CPN-P / CPN-W removal; 2 soft sharp edges; button teardrop ends (-t' face print) - not started.
## Pitfalls
- latch_checks §4 arm zone was stale since lane 37 (the 0.74 'overlap' = the snap hooks); skill fixed in lane 38.
- skin cut moves the collar nose (t' < -38) to ~0.4 thick: the nose loft sections must move inward with it.
API: MCP 1787 -> 1787 (1 usage call); browser not used.
