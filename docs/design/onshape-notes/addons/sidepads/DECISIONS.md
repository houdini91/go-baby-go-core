# Decisions: GoBabyGo side pads (laterals), round 5c "mount X"

<!-- Gate 7 log. Newest at the top. Read at gate 1; never re-ask a CLOSED item; re-open only with new evidence.
     Seeded 2026-11-26 from <worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/ACCEPTANCE.md (A-G + lane 13-31 blocks)
     and cad/STATE.md (lane 35). Earlier owner words are quoted where ACCEPTANCE quotes them; otherwise the source line is cited.
     Note: the older laterals research lives in docs/design/onshape-notes/addons/laterals/ (rounds v01-v05). -->

## D-sp-015 Static pin head shows past the plug tip (part D, CAD-found, gate 6)
- **Date:** 2026-11-26. **Status:** REOPENED BY EVIDENCE (was D-sp-004) -> RECOMMENDED (paper, ESTIMATE)
- **Evidence:** lane 32 moved the pins to t' +5; M5 DIN 7991 head r 4.95 reaches t' 10.0 = the tip, wall ~0.05 (CAD). t' -3.2 gave plug 1.71-1.88x; +5 gives 2.06x.
- **Recommended:** M3x20 DIN 7991 + M3 nut (home stock) on the same t' +5 axis: wall 10.0 - 5.0 - 3.0 = 2.0; nut s 5.5 at z 222/266 is 5.7 clear of the
  bolt channel (z 230.5-257.5); one axis per pin. Fallback: M5 at t' <= 3.05 (plug ~2.0x by linear estimate, borderline) or drop the optional pins.
  CAD must confirm with the plug sweep (>= 2.0). Constants: r5c-flush-oval/HANDOFF/constants.json STATIC_PIN.

## D-sp-014 TPU soft edge filling the neck
- **Date:** 2026-11-26. **Status:** REJECTED (paper; safety VETO PINCH-5 + small parts) unless the owner changes D-sp-011 (soft parts) and adds TPU.

## D-sp-013 Flush lap into a wing recess (A2)
- **Date:** 2026-11-26. **Status:** REJECTED (proof)
- **Why:** pinch.py PINCH-5 218.5 mm2 vs 0 (r5c-flush-oval/concepts/A2/PROOFS.md, control red). Not fixable: the lap edge must end >= 5 from the
  wing, so it stands >= 6.5 proud or needs a >= 6.5 recess (mech). Same root as lane 20.

## D-sp-012 Flush collar / oval button / top bump (round r5c-flush-oval)
- **Date:** 2026-11-26. **Status:** CLOSED (owner directed): A1 (soft round groove) + B (12 x 24 stadium) + top bump = keep the bolt bulge with longer, softer fades; the collar-top ear rolls into the groove + D (M3 DIN 7991 static pins at t' +5, CAD plug sweep must confirm >= 2.0).
- **Owner's words (2026-11-26, after the groove proposal):** "if natural like for pommel nice round grove for the arm to rest in can give a feeling of a more seamless design (if is tame enough...)"; "so it look like something supposed to be ther but not effect the shape of the wing"; "just go for it"; "fix it all be redy for me in the morinig with final verision for review".
- **Evidence:** a hard flush lap fails the 5 mm pinch rule (218.5 mm2, D-sp-013), so 'flush' = the groove A1. The owner confirms at the morning review.
- **Owner feedback:** "on the side the connection should be flush ... It looks odd. Was that intentional?"; "did we also move away
  from a push button design that is nice and round oval-like shape we back then selected, was the most pretty"; the top bump:
  "if it's functional leave it, if not remove it". Lead relay: flush is "a big issue you must resolve cleanly".

## D-sp-011 Pinch rule: 5 mm
- **Date:** 2026-11-26. **Status:** CLOSED
- **Answer:** no finger-accessible gap may close through 5 mm during connect / release (the 5-12 band is information only).
  Pads go on BEFORE the child sits (build guide). Source: owner decision 2026-11-26 (pinch_rule explainer; rules.json PINCH-5).
- **Rules out:** any collar / lap that closes on the wing below 5 mm in a finger-reachable place (why the 5.5 neck exists).

## D-sp-010 Button on its own angled patch (facet)
- **Date:** 2026-11-25. **Status:** CLOSED (owner chose the angled patch; lead brief 2026-11-26)
- **Answer:** the release button sits on its own ~37 deg facet of the collar (d' 19.5 plane), parent side.
- **Rules out:** a button in the |x| 164.5 face; "a button on a ledge" (rejected earlier).

## D-sp-009 Straight push + sliding bolt (concept A, "two-part button + bolt")
- **Date:** 2026-11-25. **Status:** CLOSED (built lane 28; ACCEPTANCE lane 28 block)
- **Answer:** no turn in the connect; a bolt 8 x 27 slides square to the wing wall into a pocket in the parent-side bulge; the
  button's tip block captures the bolt foot. Press 10.02 N worst mu 0.2, return >= 2.49, insert 14.90, re-latch 2.65 (l28/captured_LB2137.log).
- **Rules out:** the 15 deg turn-in, cams, side teeth, PETG catch, release shaft (REJECTED by evidence, lanes 14-22: catch notch
  14 mm2 vs 31 needed, wing dent 298 N < 300, shaft 0.32x at a 50 N stall, turn pinch 1,460 mm2).

## D-sp-008 Wing parent-side bulge for the bolt pocket
- **Date:** 2026-11-25. **Status:** CLOSED (built lane 28: "grown ~16.3, faired, D3b 0.057"); bulge outboard only, <= ~15 mm
  intent; started at z 199 with a 15 mm fade = ACCEPTED DEVIATION (A3, session 2).

## D-sp-007 Mount X as agreed
- **Date:** 2026-11-21/22. **Status:** CLOSED (ACCEPTANCE A1-A2)
- **Answer:** closed socket, the wing stays whole; an oval/stadium mouth on the leading edge ("the exhaust"); internals start a few
  mm behind the mouth; bulge outboard only (parent side, up to ~15 mm), faired.

## D-sp-006 Strength: "lets do your recommendation"
- **Date:** 2026-11-21/22. **Status:** CLOSED (ACCEPTANCE B)
- **Answer:** arm 22 x 31; tenon with 4 x carbon Ø2 pins as the fuse (348 N); latch parts >= 2x fuse; wing >= 1.3x first-gives.

## D-sp-005 The r5b button look (owner-selected)
- **Date:** r5b (re-stated ACCEPTANCE C1). **Status:** CLOSED as the look reference
- **Answer:** button B: 12 x 24 stadium, square push, thumb scoop, chair colour, orange only when NOT latched, flush = latched,
  in one clean parent face. (r5c lane 28 replaced it by a 14 x 27 rectangular cap on the facet: flagged by the owner 2026-11-26.)

## D-sp-004 Static pins
- **Date:** r5c session 2 / lane 9. **Status:** CLOSED (ACCEPTANCE C4)
- **Answer:** two optional M5x20 DIN 7991 static pins, parent side, z 222 / 266; real nuts captive; flush caps when unused.

## D-sp-003 Standing-view tell on the collar top
- **Date:** 2026-11-26 (owner, lane 33). **Status:** CLOSED (the tell); its housing size is OPEN (D-sp-012)
- **Answer:** an orange flag in a window on the collar top (window 8 x 3.2, collar dome t' -24..-20.8, top z 302.3..305.9).

## D-sp-002 ACCEPTED DEVIATION: L-LO arm rest 9.1 mm
- **Date:** 2026-11-25. **Status:** ACCEPTED DEVIATION (owner; ACCEPTANCE lane 29): L-LO carrier 9.10 / 9.08 mm to the arm rest vs 12.

## D-sp-001 ACCEPTED DEVIATIONS: wobble and heat
- **Status:** ACCEPTED DEVIATION. Wobble ~0.9 mm at 60 mm (vs 0.5 target); at 60 C PETG margins fall ~3x and the wing gives
  before the carbon fuse (note in PRINT_GUIDE). Also: press 17.9 N at mu 0.3 on the old turn latch (moot since D-sp-009);
  60 C below the fuse.

## Open items carried from lane 35 (not decisions)
- R1.5 around the cap / opening rim: OPEN (l30/edge_probe_ps1d.log, 9 edges). Pin stowage: OPEN. Review assembly: probably partial.

## D-sp-016 Flush skin: accept 12.8 N press at the button's front end
- **Date:** 2026-11-27. **Status:** CLOSED (the lead decided under the owner's "just go for it" / "flushness ... must resolve cleanly"; the owner confirms at the morning review).
- **Answer:** cut the collar and button to the wing skin (x <= 161.4, step -0.1..-0.4 mm along the joint, R8 blend). This costs press at the front end of the button: 12.1-12.8 N at mu 0.2 (target 12). Centre press is 8.5 N and return 2.67 N. Recorded as an ACCEPTED DEVIATION. The button spring stack moves 2.05 mm deeper and the low snap arm moves so the cap keeps >= 1.2 mm.
- **Evidence:** lane 38 l38/press_vs_step.log, sec_plan_*.png. Pinch 0 on 3 seeds.

## D-sp-017 Collar-top tell flag: lowered 2.0 mm in d'
- **Date:** 2026-11-27. **Status:** CLOSED (lead's call, lane 41 brief; the owner confirms at the morning review)
- **Question:** the flush skin (D-sp-016) leaves the flag channel at d' 15 under a -0.7..1.45 mm skin (breaks through). Lower the flag 2.0 or drop it?
- **Answer (lead):** "Tell flag: lower it 2.0 mm." Window / head / stem / socket all 2.0 lower in d' (TF_WIN [5, 13]). Wall over the channel >= 1.3
  over t' -24..-20.8 (lane 40 l40/flag_wall.log). Lane 39's fs39d 'Execution error' was an edit bug (TF_G / TF_L after a //), not the move:
  the consts now sit on their own lines (lane 41, git only; NOT built yet).
- **Rules out:** dropping the collar-top flag; moving it in t' (needs t' >= -21.3, past the collar rear).

## D-sp-018 Rear roll x collar loft x skin blend: sharp corner edges (gate 6 -> gate 3)
- **Date:** 2026-11-27. **Status:** REOPENED BY EVIDENCE (lanes 41 + 42): no candidate passed; FS1 not pushed
- **Problem:** with the flush skin, the collar round leaves sharp edges at the rear corners (lane 39 fs39c; lane 40).
- **Evidence (lane 41, MCP stub with the REAL stadium plug, real skin cutter, real trims; cad/l41/progress.txt, l41_closest_result.png):**
  - (i) roll only outside the R8 blend: REJECTED on paper. The blend reaches d' 17.86, so stopping the roll there leaves a 4.1-4.5 mm step on a
    1.64 mm strip at the parent rear corner (a ledge).
  - (ii) level loft end (extra section at -21.8) + roll R2.5: 10 corner edges before rounding (roll x loft top 60 deg / bottom 52 deg, roll x rear
    plane 35-37, facet x rear plane 101-104, roll x facet 71-75); batched collar round R0.
  - (iii) loft carries the roll (sections -21.0 / -19.9 / -18.5 lowered 0.6 / 1.9 / 4.3, no roll cutters): NO roll x loft edges (only 4 corner
    edges before rounding). The crest matches the R4.5 roll within 0.06 mm (t' -21: 303.90 vs 303.92, so the flag skin is unchanged). BUT 3-6 edges
    stay < R1.5, depending on the fillet order, ALL at the parent-side rear corner, d' 18.8-19.4, t' -24.3..-19.4: there the facet (d' 19.5)
    coincides with the plug face, the rear ring goes to width 0, and the R8 blend reaches the rear plane.
  - Control (lane 39 roll cutters): red in the real scratch build fs39c (3 edges R0); not re-run in this stub (budget).
- **Next (design, not CAD):** keep (iii) for the crest; fix the parent-side rear corner itself. Options to prove: (a) a cut vertex blend (a sphere
  / R8 torus on the skin cutter's rear end) so the facet, the blend and the rear face meet in one cut surface; (b) end the skin blend >= 2 mm
  before the rear plane (SKIN_T or the crease line); (c) a facet 0.5-1 mm proud of the plug face near the rear, so the ring never reaches
  width 0 (touches D-sp-010, the owner's call).

  - **Lane 42 (2026-11-27, MCP stub, real plug, cad/l42/progress.txt, l42_closest_result.png):**
    - (b) REJECTED on paper: the crease (x 161.4 x d' 19.5) sits at t' -20.3..-20.8, only 1.0-1.3 in front of the rear plane (-19.4..-19.5).
      An R8 blend ending >= 2 before the rear plane needs the crease <= -24.1 (even R0 needs <= -21.45). Only SKIN_X (flush) or PATCH_D
      (facet) move it. So (a)+(b) = (a).
    - Root cause (section): the plug's r 8.5 arc is TANGENT to the facet plane at z 218.5 / 291.5, so the rear face is a crescent whose
      width goes 0.75 (z 295) -> 0.13 (293) -> 0.01 (292) -> 0: a tangent cusp. No fillet of the rear x facet edge can run out there.
    - (a') the "vertex blend where it has room": skin-cut the collar and the plug separately, round the collar ALONE (no cusp yet), then
      union. Call 1: the rear x facet cusp edges vanish, and a plug-alone round fixes the new 17.8 deg scallop x arc edge (R3). BUT on the
      collar alone 5 of 6 edges fail every radius 3..1.5 (child rim L119 a90, x-plane x loft a50-54, blend x loft a68-75). Cause: (iii)'s
      roll turns vertical at t' -19.3, about the rear plane, so the top / bottom meet the rear face nearly TANGENT. The rim is one chain
      whose dihedral goes to 0, and every chain that propagates into it fails. REJECTED.
    - Control (case 2 = lane 41 iii) re-run: RED, the same 4 rear-corner edges as lane 41 call 6.
    - Untested candidates (design, not CAD): (a'') = (a') with the loft's roll ending at >= 30 deg to the rear face (no tangency), so the
      collar-alone rim keeps a dihedral >= 30 deg everywhere. It changes the approved crest roll slightly (owner/lead), ~1 MCP call.
      (c) facet proud near the rear (D-sp-010, the owner's call).
  - **Lane 43 (2026-11-27, MCP stub, real plug, cad/l43/progress.txt, stub43.fs case 4, l43_owner_choice.png):**
    - Lead decision: try (a''). Crest change APPROVED by the lead: loft sections -21.0/0.6 and -19.9/1.9 kept, -18.5/3.6 and -14.0/9.0 (was
      -18.5/4.3 flat), so the roll runs straight (~50 deg) through the rear plane and meets the rear face at ~40 deg. Crest at t' <= -20 unchanged.
    - Result: REJECTED. The collar-alone rim now has large dihedrals (52-104 deg) but the SAME 5 edges still fail every radius 3..1.5 (child rim
      d' -2 t' -20 L119; x-plane x loft t' -30/-35; blend x loft d' 17 t' -21.1 z 206.5 / 303.7). After union 6 real edges stay sharp. So lane 42's
      'vanishing dihedral' cause is refuted: the collar-alone order is what breaks them. The approved crest change is NOT carried into git.
    - Status after lane 43: no flush candidate passes R1.5. Owner choice needed: keep today's FS1 (collar proud), (c) facet ~1.6 mm proud near
      the rear corner only (paper estimate, unproven), or the closest flush ((iii), 4 sharp rear-corner edges). Render: l43_owner_choice.png.

## D-sp-019 Flush collar: option B (flush skin + 1.6 mm rise near the rear corner)
- **Date:** 2026-11-27. **Status:** CLOSED (owner, AskUserQuestion).
- **Question:** a fully flush collar can't round 4 rear-corner edges to R1.5 (lanes 40-43). Pick B (flush + 1.6 mm facet rise near the rear corner only, tapering out by t' -24), C (fully flush, 4 edges below R1.5) or A (today's, proud).
- **Answer:** "B: flush, small rise (Recommended)".
- **Rules out:** C (breaks R1.5) and A. The 1.6 mm is a paper estimate; prove it, then build.
- **Lane 44 (2026-11-27, MCP stub, real plug, cad/l44/progress.txt + stub44.fs): REOPENED BY EVIDENCE - B fails R1.5 at every rise tried.**
  - Built as: the WHOLE finished skin (x plane + R8 crease blend + facet) raised delta x smoothstep(t' -24 -> -19.5) along +d' (one cutter,
    spline through the zone, exact outside); lane 41 (iii) loft, union-first; x / facet trims kept out of the zone. Step at the joint: 0 at t' <= -24,
    rising to +0.70 (1.6) / +1.33 (2.5) / +1.66 (3.0) at t' -19.7 (so B is NOT flush near the rear: the rise shows on the x side too).
  - delta 1.6: 7 rear-zone edges sharp (rear strip only 1.3-1.4 wide < the 1.85 set-back). delta 2.5: strip 2.3, delta 3.0: strip 2.8 (both wide
    enough), yet 5 rear-zone edges stay sharp even with the rear zone batched first / per half: the corner edges where the loft's top / bottom
    roll meets the raised skin in front of the rear plane (d' 19.4-20.5, t' -21.1..-22, z ~207 / ~302, 87-95 deg, L 7-10) and the rear strip chain.
  - Control (delta 0, same code): RED, lane 41's rear-corner set (7 edges). Common to all runs (not the rise): x plane x loft edges at t' -33 / -29
    (a 53-56) + stub nose (no arm) - not yet seen rounded in any union-first stub; check in the real build.
  - Rules out: a d'-rise alone (any height to 3 mm). Next (design, gate 3): the corner itself - e.g. end the loft's top/bottom roll before it meets
    the skin crease zone, or a cut vertex blend (ball) at the 2 rear corners, or owner choice between A (proud, built) and C (4 sharp). Owner/lead.

## D-sp-020 Oval button on a smooth raised pod; flush collar; rear-corner edges R0.5-1
- **Date:** 2026-11-27. **Status:** CLOSED (owner, AskUserQuestion after the sketch page https://claude.ai/artifact/7PtjEeJCiwGbEP595NsCxB).
- **Answer:** "Oval on a smooth pod (Recommended)". The 12x24 oval sits on a smooth raised pod (about 2.5 mm, sloped sides, no shelf edge) with about 8 mm travel. The rest of the collar is flush with the soft groove. The 4 back-corner edges (7-8 mm each, top/bottom parent side) are rounded as far as they go (R0.5-1): an owner-accepted exception to R1.5. Supersedes D-sp-019 B.
- **Owner's words:** "not sure a bit of sharp corners is that bad if we can round them a bit"; "i want a clean button like we had originally oval and clean with hopefully enough travel".
- **Open:** the pinch spot at the mouth lip (fix in CAD); the 2 forward edges at t' -33/-29 (check in the real build).

## D-sp-021 Truly flush collar (hairline seam) + one clean 15x32 oval button
- **Date:** 2026-11-28. **Status:** CLOSED (owner, AskUserQuestion after the page https://claude.ai/artifact/N1zUshFZXnRfMQZgYeswf6).
- **Question:** the 5.5 mm neck exists only because of the 5 mm pinch rule (D-sp pinch). S: collar meets the wing with a hairline seam that closes only during adult fitting (child out of seat), vs G: keep the rule, make the gap a round groove. Button: one 15x32 oval (ESTIMATE) in the collar's smooth face, one outline, no pod/rim/pocket, bolt hidden, same latch and springs.
- **Answer:** "S: truly flush (Recommended)"; button "Yes, go (Recommended)".
- **Owner's words (context):** "there is still a obvious looking gap between the top of the mount and the wing mount that does not look good"; "the button has all these surfaces and odd shape is not clean ... so small"; "why is not fully flush with the side of the wing like we discussed many times".
- **Changes the rules:** PINCH-5 no longer applies to the collar-to-wing seam (adult-only fitting step, before the child sits; hand force; no spring snap). It stays for every other moving gap. Build guide: "fit pads with the child out of the seat".
- **Supersedes:** D-sp-020 pod (no pod, no rim) and its R0.5-1 rear-corner exception (corners should vanish with the neck). NECK 5.5 -> hairline (~0.3-0.5 seated, value to be proved).
- **Owner condition:** "confirmation that you found all the issues ... a clean plan how to fix them with a visualized result for me to greenlight" BEFORE the full Onshape modelling.

## D-sp-022 Build the D-sp-021 fix set in Onshape now (owner go)
- **Date:** 2026-11-28. **Status:** CLOSED (owner, chat, after the audit (21 issues), the proofs and the before/after mock-ups).
- **Owner's words:** "do it all on the onshape version already i want a full review of the fixed model ready to merge."
- **Lead decisions under this go (owner reviews them in the built model):**
  - seam = an even soft V (mouth lip one constant R1.5, collar rear edge small break), not a hairline;
  - the collar follows the wing's leading-face outline on all sides;
  - the collar-top tell flag is dropped, and the orange tell moves to the button well;
  - travel stays at the current bolt pocket unless S2 says otherwise;
  - pin spot-face rings are made concentric as seen from the parent side;
  - the bolt bulge (#10) stays as accepted before;
  - the button layout is S2's recommended one; if S2 finds none passing, it gets the best layout and is reported as a deviation.
- **Update 2026-11-28 (S2):**
  - Button layout S2-rec (2 springs at t' -28, rib t' -21, bolt spring 16.5) PASSES all force rules on paper, but is marginal: it holds only within -1.5..+2 % of the spring rate. Weigh 2 stock springs before printing: 1.82 N (186 g) each at 14.6 mm.
  - Seam: both edges R1.5, an even soft V (1.9 mm wide on the parent side, 3.4 mm elsewhere). No new R1.5 exception (lead).
- **Update 2026-11-28 (S3, lead):**
  - The collar's child side holds the wing outline straight forward to t' -33 (D3b 0.000, no clash).
  - The spring fit was short by 0.55 on the LO upper spring. Closed by an internal lug roof of 1.0 (was 1.5) and the springs installed at 14.3 (was 14.6); forces are proven to pass from 13.91 to 14.6.
  - Cost the owner sees: the collar looks taller from the parent side.
- **Update 2026-11-28 (S4, lead):**
  - Nose cap: the collar loft ends inside the arm (COL_NOSE_LO stations, colBlendC2).
  - #11 crease: corner R2.5 -> R6 and/or reorder the arm-root round; otherwise a deviation.
  - Strip behind the oval (1.6 thick in t'): every oval move or shortening breaks PRESS (12.6-14.3 N vs 12). So the oval stays. The seam-side edge is R1.5 and the well rim is about R0.5-0.75: a named R1.5 exception like the D-sp-020 corners. The owner reviews it in the build.
- **Update 2026-11-29 (S5, lead):**
  - The collar loft starts at blend station t' -37 (LO) / -35 (HI); the nose stations are removed.
  - The nose then has 0 sharp edges and the #11 crease takes R6 (MCP, 4 cases, control red).
  - Visible change: the collar front is a rounded face with the arm leaving through it, not a thin fin. The owner reviews it in the shots.

## D-sp-023 Clean centred button (l55d design lane)
- **Owner decision (2026-11-30): ring yes, domed cap (pillow), no inner oval.** Owner's words: "I think it's nicer if it's a bulge, not one with an odd oval in the non-centre of it." Status: CLOSED for the look (ring + pillow cap); OPEN: ring width (below).
- **l55e update (2026-12-01, design lane, local):** C2 = cap face is a smooth pillow, crown +1.30 above the ring at the cap centre (rim +0.2, R1.5 roll-off, rise 1.1), no dish/scoop. Ring 1.8 thick. Press mu .2 axial 12.26 N, return >= 4.07, |x| 162.7, ring drop-in after the button 0.000 (ctl 4.70), ring gap never closes (0.40 -> 4.00), tell hidden latched (<= 1/150 rays) and shown unlatched (7-39 %).
- **REOPENED BY EVIDENCE (ring width):** the l55d 5.5 ring did NOT cover the spring-lug pockets at t' -29.5 (8.51 face-mm past the aperture). Options: ring offset 9.5 (recommended, 12.26 N, ends 0.9 from the face's front edge) or keep 5.5 with springs at -26.4 (13.65 N, over target). Owner to pick. Evidence: l55d/index.html, HANDOFF.md, proofs/l55e, patches/l55e_C2_constants.diff (l55d_C_constants.diff superseded: it commented out BTN_Z / BSP_Z / LUG_ROOF lines).
- **Date (original):** 2026-11-30. **Status (original):** OPEN (lead pick under "decide like an expert modeller"; owner to confirm from the renders).
- **Owner's words:** "the button is uncentered and odd looking IMHO, we can make it a cleaner looking button."
- **Pick:** C, a trim ring. Cap 11 x 27 stadium, centred, 5 deg parallel to the wing edge, 0.5 gap, R1.5 rim, +0.2 proud. Springs at t' -29.5 under the ring. Press 12.51 N worst at mu .2 (today 13.16).
- **Rejected:** A, a bridge clip (press 15.0 N). No new part at all is impossible: any skin over the webs or lugs blocks the straight drop-in (l52d + l55d sim).
- **Evidence:** gbg-wt/r5c-design .../cad/l55d (index.html, proofs/, HANDOFF.md).

## D-sp-024 Collar nose redesign + flat top at 320 (l56d design lane)
- **Date:** 2026-12-01. **Status:** OPEN. This is the lead's pick under "as an expert modeller, redesign the geometry instead of fighting the rounds". The owner sees it in the CAD shots.
- **Problem (lane 54):**
  - The LO collar's start cap at t' -37, z 236-284 took no round from R3 down to R1.0. Three loft-side fixes all failed (MCP t_fin A-D).
  - The owner flagged: (a) a wavy top, z 334.3 at t' -31; (b) a sliver near the button; (c) a V-notch on the upper outer collar; and the D mark.
- **Pick:** no blend stations.
  - The hold section runs straight forward.
  - The front is CUT by a nose former: the face at t' -37 (LO and HI), with R12 top and bottom shoulders about d'.
  - Top 320: COL_OUT 304/320/317.1. Wing BULGE_Z[1] 320 with a 15 mm top fade (the approved height study).
- **Evidence:** cad/l56d/PROOFS.md.
  - Old cap dihedral min 3.0 deg (RED, at the fin spot). New edges ≥ 48 deg everywhere. Top flat within 0.01 (emulated).
  - (b) is located at the oval aperture's front tip (a 52-deg wedge). The l55e trim ring covers it.
- **Not done:** the MCP stub (sign-in expired, 0 calls). It is the CAD lane's first step: cad/l56d/proofs/t_l56d.fs.
- **Rules out:** start-cap rounds; extra blend stations; start tangents; front trims (lane 54).
- **Visible changes for the owner:**
  - the HI front becomes a full-height face at -37 (it was a narrower blend from -35);
  - the LO nose is a flat face with soft shoulders, not a flare.

## D-sp-025 Padding: foam stack + sew-free cover (r5c-pad design lane, 2026-12-01)
- **Question (owner):** "What about the other material for the padding itself? Is the fabric enough? How do we fill it in, cut it and shape it?"
- **Lead pick (OPEN, owner to confirm):** 10 mm HD EVA (shell side) + 10 mm SOFT closed-cell foam (puzzle mat / XPE, child side), soft
  layer bevelled 45 deg x 5 mm with a printed guide; layers contact-cemented in the curve; foam NOT glued to the shell (pad screw under it);
  3 mm neoprene fabric-side-out, one flat pattern (148.7 x 145.8), 8 darts glued shut (wetsuit butt seams), edge 2.0 mm into the groove under the ring.
- **Fallback:** 2 x HD EVA (firmer; same templates). 12 mm soft layer -> PDF page 3 (22 mm stack).
- **Evidence:** worktree r5c-pad: models/seating/laterals/padding/padding_numbers.json (STL cross-check vs stl_l61: outline, ring inset 5.6,
  groove 3.3-8.0, child-face arc 76.64 vs 76.65), docs/sidepads/PAD_padding/index.html.
- **Rules out:** hook-and-loop dots, sewn/elastic hems, spray adhesive, unglued darts (gape), 15 x 45 neoprene (pattern 146 mm).
- **Untested:** the dart pattern on real neoprene (cut one test cover first).

## D-sp-025 update: padding decisions (lead) + ring_fit (r5c-pad design/CAD-code lane, 2026-12-01)
- **Lead decisions (CLOSED for this lane):** firm EVA (~A 50) back + soft EVA (A 25-35, formamide-free) front, NOT glued; only the soft layer
  bevelled. 3 mm neoprene (grey), darts glued with wetsuit cement. Cover + clip ring come off as ONE unit; only the cover is washed.
- **Finding:** the FS bands shrank the semi-axes, so the cover space was 2.85 at the corners (5 % squeeze), not 2.4. The stl_l61 sections read
  2.7-2.9. A doubled 6 mm cover needs 60-70 %: it does not fit. The butt darts already prevent doubling.
- **Fixes (§9b, hidden, look unchanged):**
  - true-offset bands (padOffsetYZ);
  - BARB 0.6 / UNDERCUT 8.4, self-locking square face;
  - 45 deg lead-in;
  - 2 tool notches in the ring;
  - pattern: dart ends open 1.5 mm in the groove.
  MCP stub: cover space 2.40 all round, control 2.85 RED, overlap 0.
- **Pull-off (ESTIMATE):** >= 40 N for any grip >= 2 mm; a point hook 33-43 N, but none exists (flush ring).
- **OPEN:** the cover can be pinched out of the groove at about 3-16 N (ESTIMATE); option: glue the tail to the ring.
- **Evidence:** r5c-padding/ring_fit/, worktree padding/HANDOFF_ring_fit.md.
