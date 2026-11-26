# r5c X state (lane 39 flush skin, 2026-11-27) - STOPPED before FS1 (4 scratch builds; FS1 / PS1 / assemblies untouched)
git: HEAD = lane 39 commit. FS git = fs39d (NOT built clean). FS1 = fs37d (l39/serve copy cmp-identical), PS1 mv 9a607e8a, 47 parts.
Scratch kept: SCRATCH lane39 FS c692bf78c876a7921d2c1a94 / PS ea4d3727f798579d2adb1f0e (features point at the scratch FS; it holds fs39d = broken).
## Built in git (D-sp-016)
skinCutter(): x>=161.4 box + R8 crease spandrel CUT (a fillet can't: the crease t' -20.6 is 1.2 in front of the collar rear; MCP stub
l39/stub_skin*.fs), t'<-14.6, on the whole carrier after the plug union; carrier re-found by its point + crumbs (19.8 mm3).
Nose sections 0/1 shifted -3.9 d' (2: -1.95), t' kept. CSPR/BGUIDE -2.05; SNAP_T low +0.6; TELL front -22.4 (roof was 0.19,
l39/tell_roof.log); TF_WIN -2.0 (flag channel broke the skin); stadium teardrop ends (tzStadium); CPN-P/W labels removed;
rim / cap / latch-inside selectors use skinD(); crease check = sharp 25-50 deg edges only; no isCrease filter on the collar round.
## Scratch results
fs39b (nose -5 t'): knife nose 160-163 deg. fs39c (47 parts, kitErr empty): nose OK; flag channel open through the skin (x 161.4,
t' -24, z 258-298, 127 deg, L 40.7); collar bottom/top where the R8 blend meets the R4.5 rear roll: R0.5 / R0 (d 10.4 t -22.2 z 205.3
49 deg L 19; d -1 t -23.3 z 205.1; d 10.5 t -20 z 302.4 33 deg); D1 re-check 16 sharp. fs39d: 'latch: tools: flag channel: Execution error'.
## Next
1. Debug fs39d flag channel (MCP stub of the TC tools at TF_WIN 5..13), or move the flag in t' instead (design call).
2. Blend x roll edges: design-cycle (roll radius / roll start vs crease) - R1.5 rule fails as built in fs39c.
3. Then: scratch build -> FS1 push -> post-push checks -> export + full checks -> shots -> ACCEPTANCE / BOM / PRINT_GUIDE.
## Pitfalls
- test_feature drops the console on ANY notice (unused catch var, unused local): compose + check before sending.
- settle(PS, 47) never ends when the kit fails: use settle(PS, null) + fsVar.
- l38 concept missed: tell recess roof 0.19, flag channel through the skin, blend x roll edges.
API: MCP 1787 -> 1734 (53 of 60); browser ~40 calls, no 429.
