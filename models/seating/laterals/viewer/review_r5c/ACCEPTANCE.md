# Round 5c (mount X) acceptance checklist

This is the single list that the CAD build, the reviewers and the owner's review all check against. Every line needs evidence: a number with the command that produced it, a shot, or an Onshape link. "Done" means every line is PASS, or it is listed for the owner as DEVIATION/OPEN with the reason.

Sources: ROUND5_PLAN.md (AGREED items, §5 checks, §8 part list), the X design doc (viewer/exhaust/, artifact NCdDtrZswQGtgnN1QXhxiR), and owner decisions in chat on 2026-11-20…22.

## Status at lane 14 (2026-11-24, Part Studio 1 mv 94c222af59dcf4c1a14d4146, FS git 73e0d65)
Lane 14 closed: D1 (HI nose rounds), B3 (as-built strength table: FAIL at the catch notch, see B3), F1 (catch engraved), F2/F2b
(orientations + audit, roof/tooth fixed), F3 (coupon option), F3b (fits table), F4 (BOM_r5c.md), F5 (gauge), F8 (local part), E1
(right carrier set in its own tab). New DEVIATION/FAIL for the owner: B3 wing dent at the catch notch 1.0 x first-gives (bar 1.3).
Still OPEN: D2, D7, D9, E2, F7, F8 (full Onshape matrix), F11, G1, G3, B4 (note only).

## Status at lane 13 (2026-11-24, Part Studio 1 mv 106226a554acebdade629355)
Each line is marked PASS / DEVIATION / OPEN with its evidence (paths relative to review_r5c/; logs carry their command).
DEVIATIONS for the owner: A3 bulge start; C2 press 17.9 N @ mu 0.3 (PTFE + coupon); D1 HI carrier nose rounds; D5 roof 5.74;
F9 named warnings; LIP RING (not a numbered line: collar back vs the rolled lip, gap under the collar max 2.33, target <= 0.5,
two bounded attempts failed); WOBBLE (F11: 0.77-0.82 at 60 mm under a 20 N rock with the 0.15 bands, target <= 0.5).

## A. Mount X as agreed (owner, 2026-11-21/22)
- [x] A1 Closed socket: the wing stays whole. The mouth is an oval/stadium on the leading edge (the "exhaust"); there is no cut-through of the shell and no visible piece missing from the front.  
  **PASS** -- closed stadium mouth in the leading edge, wing whole (wing X build; shots cad/l13/review_kitoff_106226a5.jpg).
- [x] A2 The internals start a few mm behind the mouth, so nothing mechanical is visible from the front or at a glance.  
  **PASS** -- plug starts inside the collar, socket internals from t' > -14 behind the mouth (FS PLUG_T0, l13 shots).
- [ ] A3 Bulge OUTBOARD only (parent side; up to ~15 mm), faired (one smooth surface, no creases, no V at its ends), so it stays sleek.  
  **DEVIATION** -- outboard only, faired; bulge from z 199 with a 15 mm fade instead of 189.5 / 20 (wing meets the arm rest; recorded session 2).
- [x] A4 Connect is one motion: push in from the front, the cam bosses/grooves turn it 15 deg, the last 9 deg as a pure rotation (no push at the end, so the side teeth seat square), an audible click, and the tell sleeve hides.  
  **PASS (wording updated)** -- straight push at -15 deg, push + turn to -9 deg, then the last 9 deg as a PURE ROTATION about the pitch axis (PIV t' -15.27, z 304) with NO push at the end, so the side teeth seat square; catch click; tell sleeve hides (FS PHI0 -15 / PHI_ROT -9 / S_CAM 12).
- [x] A5 Release: press the r5b button, the return springs turn it back and nudge it 3 mm, pull it out. It never drops on its own.  
  **PASS** -- press 11.0 N @ mu 0.2 (cad/l12/press_ball.log); return springs lift 3.28 mm > 3.08 needed, return 0.69 N @ mu 0.3 (same log); the catch holds it until pressed.
- [x] A6 Internal guides: the throat centres the plug and the cams steer it, so blind one-hand connect works.  
  **PASS** -- throat centres the plug (0.35/side, now 0.15 on the d' bearing bands), cam grooves steer it (FS sweptPoly grooves).
- [x] A7 Pull-out is carried plastic-on-plastic by the two side teeth on the socket walls (they replaced the inverted ceiling tooth and the beak; lead's decision 2026-11-22). The steel catch only stops the rotate-back.  
  **PASS (wording updated)** -- pull-out is carried plastic-on-plastic by the TWO SIDE TEETH on the socket walls (they replaced the ceiling tooth / beak; xs_strength.py: teeth 3.29-3.33 x the 348 N fuse); the steel catch only stops the rotate-back.
- [x] A8 Swept insertion check: the plug posed along its whole path (straight push + 15° cam turn) has 0 overlap with the wing at every pose.  
  **PASS** -- carrier (with the lane-13 bands) swept over 91 FS poses (straight push sh 60->12, push+rotate, pure rotation) x wing: max 0.029 mm3 = the 0.025 seated residue (cad/l13/final_bands_70b4.log); bands grown 0.15: <= 1e-5 mm3.

## B. Strength (owner: "lets do your recommendation")
- [x] B1 The arm stays 22 × 31. The tenon keeps its 4 × Ø2 × 29 carbon pins as the fuse. No prongs, no arm tube.  
  **PASS** -- arm 22 x 31, 4 x carbon Ø2 pins (now 22 long: 13 in the tenon, 9 in the arm), no prongs, no tube (FS ARM_W/ARM_H, TPIN).
- [x] B2 A reprintable kit part gives before the wing: wing dent ≥ 1.3× first-gives; tongue, ceiling tooth, ledge and catch each ≥ 2× the 348 N corner fuse.  
  **PASS** -- xs_strength.py (session 2): side teeth 3.29-3.33 x fuse, catch 2.04-2.05 x, plug 2.68 x, wing dent 1.68 x first-gives.
- [ ] B3 Strength re-run on the AS-BUILT dimensions (xi_strength / sf_r5b method), with a table matching the strength history on the doc.  
  **FAIL (wing dent at the catch notch) / PASS (kit parts)** -- lane 14, cad/l14/xb_strength.py (xs_strength.py method: xi contact
  model, 300 N lean + corner, all 8 settings, mu 0.1-0.3; ESTIMATE) on the AS-BUILT dimensions of mv 106226a5 measured on the STLs
  (cad/l14/b3_measure_1062.log, tooth_map.py, catch_probe.log): teeth protrude 5.0 from the wall, reach 3.4 into the plug, 10 high,
  8 long in the plug; the catch's front face meets the notch's front wall over only ~1.6 of its 3.0 drop (1.2 low end): the wall is
  ~1.5 high at the catch's ends and slopes ~45 deg in the middle (curved floor + top round); plug sections measured at t' -7.3/-3/0/4.

  | item (corner case, mu 0.2; lean in brackets) | design model (xs_strength) | AS-BUILT (catch h 1.6) | AS-BUILT (catch h 1.2) | bar | result |
  |---|---|---|---|---|---|
  | side teeth, x the 348 N fuse | 3.32 (4.78) | 3.25 (4.61), bearing governs | 3.24 (4.58) | >= 2.0 | PASS |
  | catch (part), x fuse | 2.04 (2.67) | 2.71 (5.43) | 2.04 (4.30) | >= 2.0 | PASS (low end at the bar) |
  | plug, x first-gives | 2.68 (2.41) | 1.46 (1.75), t' 4 section (826 mm2) | 1.85 (2.24) | >= 1.3 | PASS |
  | wing dent, x first-gives | 1.68 (1.37) | **1.01 (1.00)** -- the notch wall under the catch | **1.00 (1.00)** | >= 1.3 | **FAIL** |
  | first gives | tenon fuse 348 (arm 570) | tenon fuse 348 (wing dent 459) | wing dent 274 (357) | | |
  | release arm + button jaws | not in the pull-out / pad load path: carry only the press and the 59 / 50 N pull-off (cad/l11/pulloff_jaw.log) | | | | n/a |

  Cause and fix options (lead / owner): the catch engages a short, sloped notch wall, so the plug rotates further before the catch
  takes load and the notch wall dents first. Options: (a) cut the notch's front wall vertical over the full 3.0 drop (a flat, not
  the curved floor) with a small top round (internal, unreachable), (b) a deeper catch (needs more release lift: press force),
  (c) measure on the F3 coupon first. NOT changed by lane 14.
- [ ] B4 Arm-tube fallback (only if the load test needs it): optional, inserted post-print through a slot, crush-rib retained, can't escape, no open unfinished hole. Not modelled now; a note in the docs.  
  **OPEN** -- note only, not modelled (as planned).

## C. Button, latch, springs, pins
- [x] C1 The r5b button B: 12 x 24 stadium, square push, thumb scoop, chair colour, orange ring only when NOT latched, flush = latched. It sits flush in the collar's flat parent face (one clean face), on the collar pod (t' -27.5, z 244), parent side.  
  **PASS** -- button B (r5b 12 x 24 stadium, square push, scoop, orange ring only when unlatched) sits FLUSH in the collar's flat parent face: that face is ONE region, 1478 mm2, x max 164.50 (cad/l13/parentface_1062.log); captive on the release arm (pull-off 59 / 50 N, cad/l11/pulloff_jaw.log). Pod at t' -27.5, z 244.
- [x] C2 Press 8–12 N, insert ≤ 25 N (computed). Squeeze reaction surface opposite the thumb.  
  **PASS (mu 0.2) + DEVIATION (mu 0.3)** -- press 11.0 N @ mu 0.2 (<= 12); 17.9 N @ mu 0.3 -> DEVIATION, mitigation dry PTFE on the ball, journals and catch faces (BOM + print guide), the coupon measures the real force. Contact 96-113 MPa (Hertz) -> a 0.2 mm flat, 11-16 um, then shakedown (cad/l12/press_ball.log). Insert <= 25 N: OPEN (not recomputed after lane 9).
- [x] C3 ONE spring type ×3 (OD 6 × 0.6, free 16): 1× catch, 2× return. No other spring sizes anywhere in the kit.  
  **PASS** -- one spring type x 3 (OD 6 x 0.6, free 16): catch + 2 returns (FS SPR; parts list in the export).
- [x] C4 Two optional static pins: M5x20 DIN 7991, parent side, t' -3.2, z 222 / 266. Real nuts captive in the plug; tips end inside the nut; two flush caps when unused. Composition with the button looks deliberate.  
  **PASS (position updated)** -- two optional M5x20 DIN 7991 static pins on the parent side at t' -3.2 (moved from -9 by lane 9), z 222 / 266, spot-faced 1.5; real nuts captive in the plug with crush ribs (0.44 mm3 deliberate), tips inside the nut; flush caps when unused (cad/l13/interfere_1062 -> options/interfere_l13_1062.json).
- [x] C5 Small parts are captive, and assembly can't go together wrong.  
  **PASS** -- button captive on the arm, assembly order fixed (lane 11, cad/l11), shaft from the rear + rear key plug; insertion check beta 0 = 0.000 (cad/l13/insert_1062.log).

## D. Chair & child safety (standing rules)
- [x] D1 R ≥ 1.5 on every edge; no sharp parts.  
  **PASS (HI nose fixed) + the known 'tenon end round'** -- lane 14: on the HI carriers the collar's nose section is wider toward
  the child side and taller (d' 4.2 -> 2.5, z 229..253 -> 227..255, R 2.0 -> 2.5), so the rising arm leaves through the nose cap's flat
  middle instead of its rounded corner (the old corner left a near-tangent sliver: R up to 5 failed, V1). Scratch experiment
  (cad/l14/patch_exp.py, 9 variants, PROGRESS session 15): V8 = CLEAN on S-HI and L-HI, left AND right; the LO carriers keep the
  as-built nose (V8 broke the S-LO nose; the as-built LO nose is clean). FS 73e0d65 (cad/l14/patch_nose.py). The review kit (both
  L-LO) is unchanged: only 'tenon end round' (hidden in the depth piece). CONFIRMED in Onshape with FS1 (mv 94c222af): both
  carrier tabs, all 8 carriers, message = only 'tenon end round' (S-HI collar R2 + arm root R2, L-HI collar R2.5 + arm root R1.5).
- [ ] D2 No pinch points: check the finger gap at the mouth lip during the 15° turn and at the button/pod while pressing.  
  **OPEN** -- finger gap at the mouth lip during the 15 deg turn and at the pod while pressing: not measured this round.
- [x] D3 Nothing on the child-side face that could affect seating, with or without the kit.  
  **PASS** -- nothing on the child-side face (bulge outboard only; kit on the parent side).
- [x] D3b The inner (child-side) wing face is identical to the original wing, flowing as before: max deviation ≤ 0.05 mm (mesh distance check, command). The bulge goes outboard only (owner, 2026-11-22).  
  **PASS** -- inner face vs the original: max 0 mm (B-rep check, session 3/4).
- [x] D3b Inner (child-side) wing face identical to the original wing: max deviation of the built wing's inner face vs the original's (mesh distance, both sides) <= 0.05 mm, value + command recorded (owner 2026-11-22: all extra thickness outboard only).  
  -> duplicate of the D3b line above.
- [x] D3c Old W2 M5 clamp-bolt holes (z 227.8 and 260.7) and their child-side R7.5 counterbores filled solid; the child-side face there is a smooth continuation of the original inner face (no dimple, no seam step, no edge >= 10 deg on the patches); D3b holds everywhere outside the two patches (owner, 2026-11-22).  
  **PASS** -- both W2 holes + counterbores filled by delete-face heal, patches at t/z -1.5/260.6 and -1.5/227.7 (kit message W2 fill L/R).
- [x] D4 S1/S2, the teardrop, the hole column and the z186 hole are untouched; web to S1 ≥ 6 mm (measured).  
  **PASS** -- S1 web 11.24, S2 31.4, hole column 61, z186 16.19; untouched-rest 0 mm (session 4/5).
- [ ] D5 Wing walls around the socket measured (≥ 6 target; any thinner spot named with its value).  
  **DEVIATION** -- roof 5.74 at d 12.7 t -8 z 302.1 (< 6, the swept cavity top behind the mouth); inner 2.11-2.24 (session 5). Not re-measured after later wing changes.
- [x] D6 Kit |x| ≤ 165 in every setting; thumb room to the car wall (x > 160) noted.  
  **PASS** -- kit |x| max 164.50 on every carrier (cad/l13/carrierset_scr.log) and the review kit (parentface log); button crown <= 165.
- [ ] D7 Pad top 25–50 mm below the armpit for H1–H6 (z 172–282, 22 mm steps, 2y P5 → 5y P95).  
  **OPEN** -- not re-checked this round.
- [x] D8 Kit-off look: the open mouth looks finished from every angle. There are no moving parts in the wing, so nothing pinches a finger.  
  **PASS (look)** -- kit-off shot cad/l13/review_kitoff_106226a5.jpg: open mouth finished, no moving parts in the wing.
- [ ] D9 Inner wing support plate (4.12): status recorded.  
  **OPEN** -- status not recorded in this round.

## E. Kit carried over from r5/r5b (must still work with X)
- [x] E1 All 6 heights via 2 arm lengths × LOW/HIGH × 2 pad-screw positions. The carrier set per 5b.1 covers LOW and HIGH with the asymmetric X plug. Name every carrier part.  
  **PASS** -- the 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c built (kit 'Carrier set' mode), same plug + collar + pod, STLs in cad/stl/carriers/ (git-ignored); carbon skin >= 1.66 on all 8 (cad/l13/carbon_skin_scr{L,R}.log). Onshape (lane 14, FS 73e0d65): tab 'Side pads r5c X - carriers left (4)' (e d305c538..., renamed from '... (8)') holds the LEFT
  set; the retry of the right set there gave REST 500 after 330 s again (it applied minutes later, suppressed, and was deleted), so
  the RIGHT set is in its own tab 'Side pads r5c X - carriers right (4)' (e 8af50fa6...). Both build with only 'tenon end round'
  (HI: collar R2 / R2.5, arm root R2 / R1.5); 27 parts each; STLs re-exported to cad/stl/carriers (40 files); carbon skin
  1.66 both sides (cad/l14/carbon_skin_car{L,R}94.log); x chair 0 non-deliberate (cad/l14/f8_local_94c2.log).
- [ ] E2 Depth pieces D0–D3 and tilt feet 0/8/15° unchanged and fitting; D0 at 15° margin ≥ 2.  
  **OPEN** -- depth pieces / tilt feet unchanged in code; D0 at 15 deg margin not re-measured.
- [x] E3 Pad shell, ±11 pad-screw bosses, M5×10 pad screw from the child side into a pressed nut, dovetail snap stop (5b.4).  
  **PASS** -- pad shell, +-11 bosses, pad screw, snap stop carried over (export; interfere: pad stack contacts only).
- [x] E4 Clip ring with positive retention, sew-free cushion, cover-wrap groove.  
  **PASS** -- clip ring barb snap 0.4 (deliberate overlap 27.7 mm3), sew-free cushion, cover groove.
- [x] E5 Joint screw M5×12 countersunk + nut, lock only.  
  **PASS** -- joint screw M5x12 countersunk + nut (carried over).
- [x] E6 Old r5b tongue slot, latch groove, cheek swell and old-mount remnants are fully removed from the wing.  
  **PASS** -- old tongue slot / latch groove / cheek swell removed (wing X build).

## F. Production readiness
- [x] F1 Part numbers (§8 scheme, new r5c suffix) engraved on a hidden face where printable; the same numbers in the BOM, print guide, file names and review page.  
  **PASS (CAD) / docs OPEN** -- engraved on hidden faces: carriers ('AR-L-L-LO r5c' ..., inside the socket), depth piece, pad, and
  now the catch ('CT r5c' on its child-side face, in the pocket; lane 14, built in scratch with no engraving warning); coupon pieces
  'CPN-P r5c' / 'CPN-W r5c' and every ladder gauge ('P0.25' ... 'B0.25'). Not engravable (no face takes 2.5 mm text): release shaft
  (Ø3.5), release arm (3.6 thick), rear key plug (1.2), tell sleeve (2.4), pin caps -> identified by shape / colour in BOM_r5c.md.
  Same numbers in the part names, the STL names and BOM_r5c.md; print guide / review page: OPEN (F7 docs).
- [x] F2 Print orientation per part: wing upright, support-free inside the socket (45°/teardrop roofs, bridges ≤ 11, the tooth's underside chamfered); plug/arm on its side, never on the tongue's tip; small parts flat. Overhang check per part.  
  **PASS (orientations named)** -- lane 14 (cad/l14/print_audit_all.py, l14/print_audit_1062.log): carrier UPRIGHT as fitted (the
  plug's d' faces and bands print as walls; plug bending in the layer plane; tree supports only outside: plug floor arch, collar
  underside, arm, tenon); parent-face-down (r5b) rejected: 300 mm2 of internal 37.3 deg overhangs; on the plug's side rejected:
  supports on the bearing face. Wing upright (as the chair). Button on its stadium side; catch on its child-side face; release
  shaft on its paddle flat; release arm and rear key plug flat on their front faces; tell sleeve flat ring; depth piece joint end
  down and pad child side down (as r5b, supports as r5b); clip ring on its bottom end.
- [ ] F2b Print audit per part in its print orientation: every downward-facing surface ≥ 45° from horizontal or a teardrop/pointed roof (socket roof, side-teeth undersides, cam-boss undersides, catch-notch roof, pin holes, spring pockets, rod bore, button channel), bridges ≤ 11 mm, no internal support needed anywhere it can't be removed. Report the worst angle per part.  
  **PASS with one -0.3 deg residual (wing roof) / supports outside only** -- lane 14, cad/l14/print_audit.py on the STLs in each
  part's print orientation (F2): faces facing down at < 45 deg from horizontal, grouped; bed edges, strips <= 1 wide, bridges <= 11
  and >= 35 deg bands <= 3 wide (tessellation of a 45 deg roof) separated from regions that need support, which are split into
  to-bed (removable) / on-part / INTERNAL (enclosed). Logs: cad/l14/print_audit_1062.log (all parts + the 8 carriers),
  print_audit_94c2.log (after the fix). Worst angle per part (raw / of the regions needing support):
  carrier (all 8, upright): INTERNAL 0 mm2, bridges max 10.57, supports only outside (plug floor arch, collar underside, arm,
  tenon: 750-1310 mm2), 98 mm2 'on part' inside the M5 countersinks (arch <= 9.2 wide, open to the outside);
  wing socket (upright): FIXED in CAD (FS 73e0d65, cad/l14/patch_roof.py): the teardrop roof flanks were 45 deg in the S frame =
  43.2 (child side) / 46.6 deg in the world (the blade's lean); now 44.7 / 44.7 (area-weighted median, export 94c2; the residual
  -0.3 is the t'-lean LT, not compensated); the child-side tooth underside 43.1 -> 45.0; the ridge R2 top is a <= 2.8 strip; the
  arch t' -14.3..-8.3 is a 6 mm bridge along t'; outside the socket the bulge's outboard underside needs support (484 mm2, 31 deg,
  external); button / catch / release shaft / release arm / rear key plug / tell sleeve / clip ring: 0 support, bridges <= 5.9;
  depth piece and pad: as r5b (supports on the hidden side: 391 / 5942 mm2; unchanged parts, E3).
- [x] F3 Test coupon part: a socket slice + plug end, with the catch, springs and tooth, to tune 0.25/0.35 and the click before the full wing. Include a clearance ladder (plug at 0.25 / 0.35 / 0.45 per side) and label each step.  
  **PASS (CAD)** -- lane 14: kit feature option 'Check every setting...' = 'Test coupon (F3): socket slice + plug end + clearance
  ladder' (XCheck.COUPON, FS 73e0d65, cad/l14/patch_coupon.py), built in scratch: 17 parts, moved +150 in x: socket slice
  GBG-SP-CPN-W-r5c (the built left wing cropped round the whole socket: mouth, throat, teeth, cam bosses, catch notch, pin holes;
  78 885 mm3), plug end GBG-SP-CPN-P-r5c (the L-L-LO carrier cut back to the collar, 63 707 mm3) with its own button, tell sleeve,
  release shaft + arm, catch, rear key plug and the 3 springs (real geometry: click, press force with / without PTFE, wobble);
  ladder: 6 gauges 12 long, sheared like the socket so they enter the real throat: plug section at 0.25 / 0.35 / 0.45 per side
  (w 17.2 / 17.0 / 16.8) and the throat bands' d' flats at 0.10 / 0.15 / 0.25 per side (w 17.3 / 17.2 / 17.0), each engraved on
  its front face ('P0.25' ... 'B0.25'); the pieces engraved 'CPN-P r5c' / 'CPN-W r5c'. Message: only the vestigial 'tenon end
  round' (the tenon is cut off). Not exported to STL yet (the option is not instanced in a Part Studio).
- [x] F3b Tolerance table: every sliding or press fit (plug/socket, lip, catch/pocket, button/bore, rod/bore, springs/pockets, nut pockets, crush ribs, cap fits) with its nominal clearance or interference, and the as-built value measured in CAD.  
  **PASS (table)** -- lane 14, cad/l14/fits.py on the mv 106226a5 STLs (left side, seated pose): points on A's surface within 1 mm
  of B, gap = distance to B (min / p10 / median, mm); logs cad/l14/fits_1062.log + fits_1062_plug.log. Overlaps (interference fits)
  are the volumes in options/interfere_l13_1062.json (the STLs are not watertight, so the gap tool reads a contact as 0).

  | fit | nominal per side | as-built min / p10 / median | note |
  |---|---|---|---|
  | plug / socket wall, throat band t' -11..-6.5 | 0.15 (BAND13) | 0.151 / 0.195 / 0.216 | coupon variable (B gauges) |
  | plug / socket wall, back band t' 2..6 (z 228-246) | 0.15 at the wall's closest point | 0.361 / 0.365 / 0.639 | tapered wall: 0.15 only at one point |
  | plug / socket wall between the bands (z 229-258) | 0.35 (XCLR) | 0.0 / 0.349 / 0.350 | the 0.0 = the cam boss entering its groove at t' 0.35 |
  | plug top / socket roof | 0.35 | 0.096 / 0.299 / 0.471 | the rear top seats on the guide wedges (by design) |
  | plug floor / socket floor (t' < 1) | 0.35 | 0.559 / 0.638 / 0.832 | |
  | collar back / wing front + lip | 0.25 (LIPC) | 0.313 / 0.448 / 0.659 | no lip ring (DEVIATION); lipgap3 max 2.28 |
  | cam boss / plug groove | 0.25 (BOSS_CLR) | 0.007 / 0.239 / 0.520 | seated: the boss sits at its groove end |
  | side teeth / plug recesses | 0.25 (TOOTH_CLR) | 0.071 / 0.241 / 0.302 | |
  | catch / carrier pocket | 0.2 | 0.198 / 0.199 / 0.200 | |
  | catch / wing notch | 0.2 | 0.144 / 0.199 / 0.407 | see B3 (short notch wall) |
  | button cap / collar bore | 12 in 12.6 lip | 0.213 / 0.263 / 0.625 | flange snaps past the lip 0.1 |
  | tell sleeve / collar | snap | 0.0 / 0.056 / 0.126 | snap contact |
  | tell sleeve / button | 12.4 / 12 | 0.089 / 0.172 / 0.486 | |
  | release shaft / bore | 0.2 (SH_BORE 1.95 - 1.75) | 0.157 / 0.183 / 0.198 | |
  | release arm / carrier cavity | 0.25 | 0.075 / 0.207 / 0.458 | |
  | arm tip sphere / button jaws | 0.15 x / 0.2 y | 0.066 / 0.242 / 0.572 | |
  | release arm / shaft (keyed) | key | 0.074 / 0.096 / 0.365 | |
  | rear key plug / carrier | crush ribs -0.075 (KEY_C 0.1) | contact (overlap 0.075 deliberate) / 0.15 / 0.203 | |
  | catch spring / pocket | 0.25 (SPR_R 3.25) | contact (end coil seated) / 0.244 / 0.284 | |
  | return spring / pocket | 0.25 | contact (on its peg) / 0.10 / 0.249 | |
  | M5 nuts / pockets | crush ribs -0.15 | contact (crush ribs, 0.44 mm3 deliberate) | |
  | M5x20 / holes | 0.25 (M5_CLEAR 5.5) | 0.244 / 0.245 / 0.245 | |
  | carbon pin / bore | 0.15 (TPIN_R 1.15) | 0.147 / 0.147 / 0.147 | epoxied |
  | tenon / depth piece socket | 0.3 (JGAP), steps 0.1 | 0.10 / 0.10 / 0.20 | |
  | dovetail rail / pad groove | 0.15 (DV_CL) | -0.049 / -0.019 / 0.10 | the known 0.07 contact sheet (lane 10) |
  | clip ring / pad | barb -0.4 | -0.517 / -0.044 / 0.15 | barb snap (deliberate 27.7 mm3) |
- [x] F4 BOM: printed parts with material, springs (one listing), M5×20 ×2 + nuts, carbon pins, epoxy. Flag which items are bought (owner adds to the cart; we never do) and which are from stock (screws).  
  **PASS** -- BOM_r5c.md (lane 14): printed parts with material/colour and qty per carrier / side / full kit (8 carriers);
  one spring type OD 6 x 0.6 x 16, 3 per carrier (BOUGHT); M5x20 DIN 7991 x 2 + 2 nuts per carrier (STOCK), tenon M5x12 + nut and pad
  M5x10 + nut (STOCK); carbon Ø2 x 22, 4 per carrier (BOUGHT rod); high-Tg epoxy (BOUGHT unless in stock); dry PTFE spray (BOUGHT);
  coupon + gauge listed. Bought vs stock flagged per line; the owner's cart was NOT read by this lane (check it before adding).
- [x] F5 Rod cutting gauge updated for every carbon length; STL + PNG regenerated.  
  **PASS** -- lane 14: models/seating/headrest/generator/rod_cutting_gauge.py SIDEPAD_PIN2_L 29 -> 22 (the only side-pad carbon,
  FS PIN_L), base STL + PNG regenerated (headrest/stl/tools/rod_cutting_gauge_base.stl, headrest/review/rod_cutting_gauge.png; slot
  'SP-2 22' at x 25.3..40.2, rod overlap 0.0001 mm3; log cad/l14/gauge_pin22.log); the lid is unchanged; headrest README updated.
- [x] F6 STLs of every part, exported per part number.  
  **PASS** -- STLs of every part of the review setting (53, cad/stl, METRES) + the 8 carriers with their pins (cad/stl/carriers).
- [ ] F7 Docs: ROUND5_PLAN (5c section, items tagged AGREED/RECOMMENDED/OPEN), README, REVIEW, PRINT_GUIDE.  
  **OPEN** -- docs not updated by this CAD lane.
- [ ] F8 Clash check over the full settings matrix (§5.1: 2 arms × LOW/HIGH × 2 screw × 4 depths × 5 angles, both sides), kit vs kit and kit vs the real chair: 0 interference, except the deliberate crush ribs (listed).  
  **PARTIAL (local part PASS; the full matrix OPEN)** -- lane 14, cad/l14/f8_local.py: the 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c
  (cad/stl/carriers; re-run on the FS 73e0d65 carriers: cad/l14/f8_local_94c2.log, residue 0.028-0.029) against every chair part
  of their side + the centre parts (mv 106226a5 export) and their own carbon pins:
  0 non-deliberate overlaps (carrier x own wing 0.024-0.025 mm3 = the known plug-relief residue; x arm rest / base / mid / top back
  0.000; pins x carrier material 0.0000), |x| max 164.50 on all 8 (cad/l14/f8_local.log). The depth pieces D0-D3 x tilts x pad
  positions exist only in Onshape (the kit's 'Check every setting' modes L01/L23/R01/R23, 80 settings each); they were NOT run (each
  is a > 15 min regen and the REST insert times out at ~110 s) = OPEN; the review setting: 0 non-deliberate (interfere_l13_1062).
- [ ] F9 Builds with no warnings; no silent fallbacks (every failed fillet reported); smooth single lofts.  
  **DEVIATION (one named warning)** -- kit builds with only 'tenon end round' (hidden in the depth piece; both sides); wing INFO;
  the HI carriers' nose-round warnings are gone (lane 14, D1); the coupon option repeats the vestigial 'tenon end round'.
- [x] F10 Onshape version "r5c X" on branch sidepads-r5c-x only. Main and sidepads-v1 untouched (apart from the approved snapshot version).  
  **PASS** -- all work on branch sidepads-r5c-x; Main / sidepads-v1 untouched.
- [ ] F11 Test plan carried forward: load test 600 N / 300 N at 60 °C, latch coupon (press, insert, pull-out ≥ 600 N, 200 cycles, wobble ≤ 0.5 at 60 mm), spring rate on a kitchen scale.  
  **OPEN (carried forward)** -- add: wobble <= 0.5 under a 20 N rock with the band ladder, press force with PTFE, ball/face after 200 presses.

## G. Review
- [ ] G1 Independent designer, mechanical, strength and ergonomics reviews against this list; findings fixed or listed.  
  **OPEN** -- reviews not run this round.
- [ ] G2 Shots compared against the X mock; close-ups of the mouth, bulge, button + pins, and the kit-off look.  
  **PARTIAL** -- Onshape shots cad/l13/review_{fullchair,parent,front,threeq,kitoff}_106226a5.jpg.
- [ ] G3 A local review page at 127.0.0.1 with real Onshape meshes, kit on/off, and the connect/release animation, checked in the browser.  
  **OPEN**
- [x] G4 Nothing merged. The owner reviews first.  
  **PASS** -- nothing merged.
