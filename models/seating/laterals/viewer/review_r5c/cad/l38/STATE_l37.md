# r5c X state (lane 37 oval, 2026-11-27)
git: HEAD = lane 37 commit (not pushed). FS git = fs37d = FS1 (cmp-identical). Revert copy: l37/fs1_before_l37.fs (= fs36d).
Onshape: FS1 = fs37d, PS1 mv 9a607e8a, 47 parts, specs 2, kitErr empty. Carrier tabs L/R 27 parts each, ok. Scratch deleted.
Chair – Assembly 88a86efd: 56 inst, all fixed, 0 missing (partIds auto-tracked, no re-sync), right kit transform kept.
Kit-off b6514e54: 16 inst ok, now in the Chair folder.
Built (D-sp-012): B stadium 12x24 button + scoop + 2 webs (4.3, 4.9 slots), spring t' -21, per-arm SNAP_T, no jog (prints
 on its -t' face), tell strip t' -23.6..-18.4, flag foot 252.4; A1 = collar rear roll R4.5 top+bottom (cylinder cutters,
 COL_ROLL); bulge fades 11/25/15 (+station 275); D M3x20 DIN 7991 pins (CSK r 3.0 -> 2.0 wall); pad 'PD r5c' 4 mm on the
 tangent plane at y 42.
Checks: l37/checks (+ proofs_A1_built, proofs_B_built). Shots l37/shot_onshape_*.
## Next
1. Locate + fix the assembly drop-in overlap (latch_checks 4: 0.74 mm3 at u 8, ~0.16 at u 1-6, 'rest' x carrier).
2. Coupon labels CPN-P / CPN-W: glyphs whole but box not on one clean face (engrave_any FAIL) -> remove (owner rule).
3. Parent-side 'proud' facet (x 162.3-162.5 at t' -22..-21 vs wing 161.5) NOT fixed: the button facet = plug face; design call.
## OPEN (owner)
- Groove: top/bottom rolled; parent side not (above). Kit-off trap probe 20.2 mm (same as before, provisional tool).
- Collar D1: 9 sharp (7 in the flag head cavity as before + 2 x 20-22 deg at the well's low end); cap rear edge R1 (as before).
## Pitfalls
- run_checks: latch_checks/print_audit had the old spring name (fixed in skill); kit_sharp/latch_reach nan crash (fixed).
- probe.py --box needs '--box=-8,...' (argparse); the concept proofs.json has the bug.
- print_audit models the button z-face-down only (new orientation not audited).
API: MCP 1793 -> 1787 (2 calls, 6 req); browser REST ~90, no 429.
