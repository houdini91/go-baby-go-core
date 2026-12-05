# Item 2: pair drop-in 53 mm³ outside the snap arms (latch_checks §4)

**Real? Yes, it is a real undercut. It is not a tool artefact.**
- Control: CTL=1 (button +0.6 z) gives 84.4 mm³ and goes red (cad/l51/checks/latch_checks_CTL_l51.log).
- Located with manifold3d (scratchpad l52dA/t3.py): button (pair at +u along d') ∩ carrier, minus the arm zone.
  - u 3: two pieces of 25.7 and 25.1 mm³ at d' 9.9..12.3, t' -31.1..-28.5, z 231.9..240.1 / 247.9..256.1.
    These are the two spring LUGS against the collar skin above them.
  - u 2..8: two pieces of 0.7..1.2 mm³ at d' 22.1..22.8, t' -15.4..-14.4, z 235.8..240.1 / 247.9..252.2.
    This is the cap's rear top edge against the oval rear rim during drop-in. It is the same z as the webs.
- Section t' -29.5 (l52dA/s_d0.png, s_d3.png): the lug sits under 2.4..3.1 mm of collar skin (roof d' 9.6..12.7).
  It reaches 3.0 mm forward of the oval edge (lug front t' -31.1, oval edge BTN_T[0] -28.06). That is an undercut against the only straight assembly direction (-d').

**Cause (fs47i):**
- `gbg_sidepad_r5c.fs:2059`: `LUG_T = [-31.1, -27.6]`. The lug "runs forward of the oval under the collar skin" (comment at 2054-2055, lane 47 S3).
- `gbg_sidepad_r5c.fs:2527`: the button lug tipBox runs from t' LUG_T[0].
- `gbg_sidepad_r5c.fs:2376`: the carrier lug pocket runs from t' LUG_T[0]-LUG_GAP to BTN_T[0]+0.5, under the skin.
- The springs sit at BSP_T -28.0 (line 2058). That is ON the oval's front edge, so half of each spring and its cup are under the skin.

**Is there another path in?** No pure tilt-in path was found.
- Test: rotate the pair about a z-parallel axis at 6 pivots (t' -31..-20, d' 21..30), 0-16 deg (l52dA/tilt.py).
- Result: every pivot already collides at 1 deg (1.0-10.8 mm³) and grows from there. The 0.45 oval gap and the bolt channel lock the pair to d'.
- Not exhaustive: compound paths were not searched (time-box).

**Smallest fix inside the rules? None found.**
- Moving the springs rearward so that the lug fits inside the oval needs BSP_T >= -24.0 (lug r 4.1). It also needs the rib shortened in z (237..251 → ~240.5..247.5).
- Forces, re-run with the skill's forces.py and `concepts/S2/forces_S2.py`, `CFG=layout springs [t, 14.3] x2`, TH 0 / 17.5 / 37.3. Worst mu .2 against the 12 N limit:

  | springs at t' | worst mu .2 (N) | verdict |
  |---|---|---|
  | built -28 (control) | 11.79 | PASS. Reproduces lane 47's 11.79 / 14.63. |
  | -26 | 12.53 | FAIL |
  | -25 | 12.90 | FAIL |
  | -24 | 13.27 (mu .3: 16.9) | FAIL |

  Logs: l52dA/f_*.log.
- Trimming the lug to the oval (LUG_T[0] → -28.06) leaves the front half of each spring end-coil unsupported, because the spring is centred at -28.0. That is not viable.

**Status: OWNER (gate 6 → gate 3, REOPENED BY EVIDENCE).** No FS change is in A.diff.

**Owner question.** "The button as built can't be put into its carrier: its two spring tabs hook 3 mm under the collar skin. Which fix?"
- **(A) Recommended: springs 4 mm back (t' -24), fully inside the oval.** Press rises to 12.3-13.3 N against the 12 N target, within the 12.8 N already accepted at the button's front end (D-sp-016). Mu .3 rises to 15.8-16.9 against 15. Nothing changes that you can see.
- (B) Two small windows (about 8 x 3 mm) in the collar skin in front of the oval, so the tabs drop in straight. Forces stay as they are, but there are 2 extra openings in the skin.
- (C) A short S2-style sweep first (spring t' -24..-26 x bolt spring LB x installed length), looking for a layout that passes 12 N. ~20 min of local work; fall back to (A).
- **Default if there is no answer:** run (C), then build (A) and log it as an ACCEPTED DEVIATION candidate.

Secondary (1.3 mm³ per side, rear rim at t' -15): the cause was not located in the time-box (UNDETERMINED). The CAD lane should re-measure it after (A).
