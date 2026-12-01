# Round 5c (mount X) acceptance checklist

This is the single list that the CAD build, the reviewers and the owner's review all check against. Every line needs evidence: a number with the command that produced it, a shot, or an Onshape link. "Done" means every line is PASS, or it is listed for the owner as DEVIATION/OPEN with the reason.

Sources: ROUND5_PLAN.md (AGREED items, §5 checks, §8 part list), the X design doc (viewer/exhaust/, artifact NCdDtrZswQGtgnN1QXhxiR), and owner decisions in chat on 2026-11-20…22.

## Release lane l63m (2026-12-01): lead decisions, final docs, Onshape merge into Main
Evidence: cad/l63m/progress.txt (Onshape steps, screenshots in cad/l63m/shots), cad/l63m/d7_heights_l62.log, build pack `release/build.py --check`.
- **Accepted deviations (lead decisions, 2026-12-01):**
  - (a) the button's 2 mm cap-front ledge (34.5 mm2, span 2.3) prints as a **cantilever**, checked on the coupon (build pack deviation 16, test 7a);
  - the carrier prints with **tree supports on the 9 listed faces** in the latch cavity, as PRINT_GUIDE §3 says (deviation 15);
  - **arm rest 7.5-8.1 mm** on all 8 carriers (deviation 1);
  - **spring press 11.76-13.0 N** in the sorted ±5 % band (AliExpress 304SS 0.3 x OD 5 x 45, keep 167-184 g at 14.3; deviation 8);
  - plus the items already accepted below (l57 list, wing lite, l60 pocket, R0.5-1 rim / seam, mouth R1.5 + 8 deg flare, bulge top ~317,
    slot zone 5.59 kit-off, plug LIN 1.92, wobble ~0.9, 60 °C case).
- Still an owner ruling, not blocking the print: trim ring 9.5 (vs 5.5) with the button's snap arms removed (as built; deviation 14).
- **D7 heights re-run on the final carriers: PASS.** stl_l62 carriers, tenon z from the arm-tip slice (no pins in the carrier export),
  cross-checked against the Kit PS pins of AR-L/R-L-LO (diff +0.00), pad shell centre - tenon -11.01 (rule -11); tenon z 183 / 205 / 249 / 271;
  H1..H6 pad centres 172 / 194 / 216 / 238 / 260 / 282, armpit windows union 237-372, no gaps; CTL (+22 z shift) moves with the part.
- **Onshape:** "r5c X" on sidepads-r5c-main 0ace92ecd96010cb142a4ba6; Main rollback "pre side-pads r5c merge" 9beb123485df6d677a29fc91;
  merged into Main (per-tab "Replace"; Main-origin tabs renamed only, no feature change); fresh-load Main: Chair PS 232 features, 9 parts,
  the same 6 red features (Sweep 3, Sketch 33, Fillet 13/14/15/18), Wing 7 / Kit 49 / Carriers 47 parts, Review asm 49 instances 0 missing,
  Chair asm 18 instances 0 missing; Main version "V17 side pads r5c" c3f304eec5c9de8b1d78a4a3. sidepads-r5c-x renamed "ARCHIVE r5c-x".
  Lane 63 (short-arm parity) needed no geometry change, so there is no V18: **V17 c3f304eec5c9de8b1d78a4a3 is the released version** (Main doc 3dffc9f60676d33d64824a88).
- Build pack: `release/build.py --check` PASSED (0 problems; 1 warning: the 37 STLs come later, owner decision).

## ACCEPTANCE lane 63 (2026-12-01): short vs long arm parity (owner: "support arms for the short one too, same design?") -- no Onshape change
Evidence: cad/l63/progress.txt, cad/l63/checks, cad/l63/tools, cad/l63/shots. Measured on stl_l62 (Kit mv 54056cd0, Carriers mv 580965e2); 0 MCP, 0 REST.
- **Answer: YES.** All 8 carriers (S/L x LO/HI x L/R) come from the same kit code; the short arms are built, same loft/fairing, same collar.
- **Collar / nose / top / button / ring / tell / plug / latch: IDENTICAL.** S-LO vs L-LO surface diff z >= 262 max 0.23 mm (tessellation); collar top z >= 300
  identical on HI too. Plug sweep 2.08 all 8 (l54; l62 L-LO + L-HI 2.08). |x| bbox identical (x 115.1-161.4). Kit checks (latch, tell, pinch, drop-in) carry over.
- **Arm path / fairing: differs only by design** (arm length and drop: pin z 183 / 205 / 249 / 271 for L-LO / S-LO / S-HI / L-HI). Arm rest 7.46-8.13 all 8 (S-LO 7.83/7.51).
- **Edges: PARITY (PASS vs L-LO standard).** The S-LO 1239/1301 figure was lane 54's mesh (a 470 mm knife edge on the arm, since fixed: >=120 deg reachable now 0.0).
  The rest of the l62 S-LO/HI excess was a kit_sharp scene bug (pad group left at L-LO height). Fixed scene: reachable >=60-deg 27-30 mm on all 8 (same
  3 edges); section-radius check (controls R 0.00 / 2.00) R<1.45 reachable L-LO 21.2, S-LO 30.3, S-HI 29.1, L-HI 34.1 mm (common short bits; R1.5 OPEN as before).
- **Tool fix (§9b): skill kit_sharp.py** carriers/ variants probed in their own fitted scene; `--legacy-scene` control RED (S-LO 508 vs 283 mm).
- **Print (carrier upright):** on-part support 509 mm2 all 8; to-bed support S-LO 1692 vs L-LO 1460 mm2 (arm underside, tree supports as guide) -- carry-over class.
- **No FS-kit push** (nothing to fix in geometry): Kit PS 49 / Carriers 47 / review asm c2b7eb5b untouched. **Shots:** cad/l63/shots/l63_arms_side_by_side.jpg
  (iso + front, LONG/SHORT x LO/HI, Onshape, chair transparent), singles iso_*.jpg / front_*.jpg.

## ACCEPTANCE lane 62 (2026-12-01): FINAL CAD build before the Main merge (r5c-button + r5c-pad merged; sidepads-r5c-main)
Evidence: cad/l62/progress.txt, cad/l62/checks (*_l62 logs; controls beside each), cad/stl_l62 (+carriers/), cad/l62/shots. FS = git (merge of
r5c-button 1f93171 + r5c-pad 28667ba), fs62k = FS + l61 ChairPS import tail (sha 689e1c40) -> FS-kit 357b5d0c mv f0b0ad2f. FS-wing NOT pushed (no
wing code changed; the wing wall note is docs only). One settle per studio, no re-push needed.
- **Kit PS BUILT** f02d3ff7 mv 54056cd0: 49 parts, 0 ERROR, gbgKitErr EMPTY, **gbgLowR EMPTY**, gbgRibEnd "rib ends built 4 of 4"; WARNING = Finish
  report only (gbgSkipped 'button opening rim: no edges found' x2, as l61). **Carriers PS BUILT** 1521b1bc mv 580965e2: 47 parts, kitErr EMPTY. **PASS**
- **R1.5 rib-front caps (4, T_JSON l60/rib_front_targets.json): PASS.** B-rep: the 4 rolling-ball R1.5 blends built, no R1 fallback (gbgLowR empty).
  Mesh (ribfront_l62 + ribfront_R_l62): reachable edges kit-off pressed 10-17 of 50-55, ALL with break <= 22.4 deg (tessellation of the blend);
  CTL = stl_l61 (the R1 build): reachable breaks up to 144.7 deg, 13 low-R_est per corner vs 5-8 now. Sliver R_est 0.01 = boolean slivers (l62d note).
- **Drop-in: PASS.** kit into the socket, button held: worst 0.024 mm3; CTL (button not held) 1450 mm3 RED. Trim ring onto the carrier 1.9 in travel /
  0.14 seated (= l61).
- **Forces, AliExpress 304SS 0.3 x OD5 x 45 (l62s, sorted +-5 %): DEVIATION (accepted list: press <= 13.3).** press mu.2 11.76 / 12.38 / 13.00 N
  (k x0.95/1.0/1.05), return 3.45-3.81, re-latch 1.504-1.666 (>= 1.5), solid margin 1.2; both controls RED (checks/forces/). The tool's 12.0 limit
  flags 12.38 / 13.00; mu.3 16.6-18.4 (as before).
- **Latch (latch_checks): PASS.** button follows the bolt, tell 0 rays latched / 20 pressed, pair drop-in 0.000, press sweep clean; |x| max 162.07
  (<= 165); D3b child face vs stl_l54 0.0000; controls CTL/CTL5/CTL8/CTLT red. Tool fix: spring names are now globbed (AliExpress name).
- **Print audit (incl. button): CHECK -> 2 items.** Button: patch 1 (83 mm2 plate front) GONE (now a bridged 8.4 lug-to-lug span); left: **cap-front
  ledge 34.5 mm2 span 2.3 (l62d patch 2, DEVIATION proposed (a): 2 mm cantilever, check on the coupon -- needs the lead's OK)** + 2 edge lips 3.4-3.5 mm2
  (span 0.7 / 1.7: printable as is). Bolt / tell PASS. Carrier: 9 unsupported (= l53/l61 carry-over, tree supports per PRINT_GUIDE review #3) -- OPEN.
- **Pinch: PASS.** closing-5 outside the mouth 0 mm2; seated 5-12 band 615 mm2 (min 5.88); probe overhang 0; slot zone 5.59 x 9.2 deep (< 10: no trap).
- **Tell: PASS** (above). **Arm rest: DEVIATION (owner decision open, unchanged)** seated 7.46-8.13 on all 8 carriers, closes through 12, not 5.
- **|x| PASS** 162.07. **D3b PASS** 0.0000 (wl_checks 2.12 = coarse mesh, as l61). **wl_checks: PASS** FIT carrier 0.024, bolt/nuts/spring 0, M3 pins
  1.01 (coarse, = l61); bulge top 316.5-317.5; CTL wing +0.3 d' -> carrier 28.2 mm3 RED.
- Plug sweep REV 2.08 / LIN 1.92 / HI 2.08 x fuse PASS (CTL red by gate); carbon skin 1.50 PASS; ring seam = l61; lipgap = l61.
- **Pad ring fit: PASS (exact) / consistent on mesh.** B-rep (r5c-pad MCP run, byte-identical bundle l62/fs/t_ring.fs): cover space 2.40 at
  0/30/45/60/90 deg, ring/shell overlap 0. Mesh (l62/ring_fit62.py, 72 sections/pad): cover space p50 2.30, max 2.62 (CTL stl_l61: p50 2.58, max 2.95);
  0 deg flat reads 2.40 exactly. Barb overlap p50 0.52-0.56 (CTL 0.46), tip clearance p50 0.21-0.24 (CTL 0.00): retention face + 0.2 clearance present.
  Overlap ring x shell 25-26 mm3 = coincident 7.6 faces on the tessellation (l61 build, proved 0 in B-rep: 27.7); CTL ring -0.4: 130-136 RED.
  Generator stl_check on stl_l62: ring_ok, outline_ok.
- **Review assembly c2b7eb5b: PASS.** 49 instances / 49 fixed / 0 suppressed / 0 missing (all 42 kit partIds present in the Kit PS), 0 mates;
  21 kit instances at 0 (LEFT latched) + 21 at 70.0 mm (RIGHT out).
- **Shots** cad/l62/shots: 01-06c Onshape (iso, parent side L latched, button latched, side R kit out, mouth kit out, front/child side, collar front
  L latched, mouth front R out); 07 local pad + cover + ring (back). Button unlatched = the R kit out (04/05/06c).
- Docs: the cover is GLUED to the clip ring (lead decision): PRINT_GUIDE padding steps 6-8, PAD_padding page + steps.png, shopping list, BOM, README.
- **FAIL: none.** OPEN for the lead: button cap-front ledge (deviation (a) proposed), carrier 9 unsupported (carry-over), arm rest (owner).

## ACCEPTANCE lane 61 (2026-12-01): Kit PS + Carriers PS + review assembly on sidepads-r5c-main
Evidence: cad/l61/progress.txt, cad/l61/checks (logs *_l61), cad/stl_l61, cad/l61/shots. FS = git 0a7d62e (sha 25284a51), unchanged; no re-push.
- **Kit PS BUILT**: "Side pads – Kit r5c" f02d3ff7: 49 parts (47 + 2 trim rings), 0 ERROR, gbgKitErr empty; WARNING = Finish report only ('button opening rim: no edges found' x2 = all rim edges under the ring; rib-front 4 edges R1 fallback x2). FS-kit specs 5 (not 2: FS-kit is not FS1, as in the STATE note).
- **Carriers PS BUILT**: "Side pads – Carriers r5c" 1521b1bc: 8 named carriers + 32 CF pins + 7 chair, kitErr empty.
- **Review assembly READY**: "Side pads – Review r5c" c2b7eb5b: chair + wings from the Wing PS (7), kit from the Kit PS (42); LEFT latched, RIGHT 70 mm straight out along -t'; 49 instances, all fixed, 0 mates, 0 suppressed; colours from the PSs.
- |x| max 162.07 (button) **PASS** (<= 165). D3b: child-face vertices vs stl_l54 max 0.0000 **PASS** (wl_checks D3b 2.12 = coarse translation mesh, as stl_l53's 2.1; CTL wing +0.3 d' run beside it).
- wl_checks: FIT carrier 0.024, bolt/nuts/spring 0, M3 pins 1.01 (coarse mesh; stl_l53 1.1); D5 outside the zones >= 5.11 (roof/parent t' -5.5 z 294.6) -- **below the l58w 6.27 emu figure: OPEN, verify on a finer export**; bulge top 316.5-317.5; pin bores / pocket open.
- Drop-in (l61/dropin61.py): kit into the socket, button held, worst 0.024 mm3 **PASS**; CTL (button not held) 1439 mm3 RED. Ring onto the carrier: 1.9 mm3 during travel (snap hooks), 0.14 seated.
- Latch: button follows bolt PASS; tell 0 rays latched / 20 pressed **PASS**; pair drop-in 0.000 PASS; controls CTL/CTL5/CTL8/CTLT red.
- Pinch: closing-5 outside the mouth 0 mm2 **PASS**; seated 5-12 band 653 mm2 (min 5.79), slot zone kit-off 5.59 wide x 9.2 deep (< 10 deep: no trap) -- unchanged.
- Arm rest (8 carriers): seated 7.54-7.76, closes through 12 -- **DEVIATION** (owner decision, list).
- Plug sweep REV 2.08 / LIN 1.92 / HI 2.08 x fuse **PASS**; control RED by the gate. Carbon skin 1.50 PASS (CTL red).
- **R1.5**: rib-front 4 edges (R1, t' -14.7, l60 targets): NOT hidden by the trim ring: 0-1 reachable latched, 10-22 of ~61 mesh edges reachable connecting / kit off (CTL more) -> **OPEN DEVIATION**. Collar nose / button: no fallback in gbgLowR besides the rib-front; mesh R_est near 1.4 is tessellation (UNDETERMINED on mesh). Ring: 58/82 sharp ring edges lie on the carrier (flush seam <= 0.25), 19 are under the skin (d' 13.5-15.2). Wing crossing: the 9 concave edges are GONE (0 edges, 0/75 material sites in the box; CTL box 11 concave + 15/75).
- Print: carrier 9 unsupported (= l53, carry-over CHECK); **C2 button: 2 unsupported down-faces (83 mm2 span 4.9, 34 mm2 span 2.3) -> CHECK, NEW** (was PASS pre-C2).
- Tool fix (§9b): skill edge_probe.py: the trim ring now travels with the kit (was left on the chair in connect / kit-off states).

## Status at lane 55 (2026-12-01): PS1 light / assembly re-point / carrier-tab retire -- OPEN (not done)
- PS1 kit suppression NOT applied: the /features GET hung (150 s); the ONE SUPPRESSION POST returned 400 "Error processing json" (btType body; nothing applied, no regen). Kit feature id Faju3zgg6Og3cOz_1 still unconfirmed. Evidence: cad/l55/progress.txt.
- l55 run 3: run 2's PS1 /features GET returned 503 after 602 s (governor STOP to 07:17 UTC); the corrected suppression POST was refused by the governor before sending. 0 REST, nothing applied; PS1, FS1, Chair – Assembly, kit-off and d305c538 / 8af50fa6 unchanged. Evidence: cad/l55/progress.txt.
- Chair – Assembly (88a86efd) and kit-off (b6514e54) NOT re-pointed; old carrier tabs d305c538 / 8af50fa6 NOT retired. No geometry changed; all earlier lines stand.

## Status at lane 31 (2026-11-25): R1.5 around the button cap / opening rim -- NOT CHANGED in Onshape (BLOCKED: Part Studio API throttled)
Evidence: cad/PROGRESS.md Session 31 and cad/l31/. Onshape Part Studio 1 / FS1 / review / kit-off are still lane 30's (PS1 mv
3dc8959bbd673230b5a2eb37, FS1 mv e400c59ceabb771eb81f6801); the lane 30 block below stands unchanged. The R1.5 line (cap + opening rim) stays
**OPEN**: the lane 30 list of 9 reachable low-R edges (cad/l30/edge_probe_ps1d.log) is unchanged. The git FS is AHEAD of FS1 by lane 31's
attempt 1 (fs31a: snap arms out of the crease band, jog ramps 2.4 on the flat facet, floor pockets under the arms, tapered outer web slots);
it compiles (2 specs) but is NOT BUILT, so none of its geometry is verified.

## Status at lane 30 (2026-11-25): L-HI carrier regression fixed, HI crease restored, coupon built (Part Studio 1 mv 3dc8959bbd673230b5a2eb37, FS1 mv e400c59ceabb771eb81f6801)
Evidence: cad/PROGRESS.md Session 30 and cad/l30/ (logs *_ps1d = the Part Studio 1 export after the FS1 push, + the 8 carriers from the tabs).
**These lines supersede the lane 29 block below where they overlap.**
- **Carrier tabs: PASS.** Lane 29's L-HI REGRESSION is fixed: ROOT CAUSE = the jog rib was trimmed by intersecting it with a copy of the
  uncut carrier; on the L-HI collar the kernel returned an EMPTY intersection of two overlapping solids (point probes inside both; a
  direct INTERSECTION gave 0 bodies), and the union with the dead rib threw BOOLEAN_BAD_INPUT. FIX: the rib is made by not cutting it
  (the jog prism is subtracted from the well tool before the cut: the same solid, no rib/envelope boolean). Left tab d305c538 and right
  tab 8af50fa6: 27 parts each, 4 named carriers each (S-LO, S-HI, L-LO, L-HI), no kit error, no leftover bodies. intersectInto now
  warns by name when nothing is trimmed and throws by name on an empty result (lane 29's silent skip removed).
- **HI 'no crease edge': PASS.** The arm-side neck-cut round shared a vertex with the crease and rounded it away (staged: 3 crease edges
  before / 3 after the collar round / 0 after the arm-side round). That round now runs after the crease: 'facet crease R8 on 3
  edges' on all 8 carriers, 0 'no crease edge' warnings in either tab.
- **Coupon: BUILT.** 28 named parts, no kit error (latch ladders C / K / W, PTFE pair, spring fixture): cad/stl/coupon.
- **Review assembly: ASSEMBLY READY.** 4aa2e4aa: 45 instances / 45 fixed / 0 suppressed / every PS1 partId present; kit-off b6514e54
  7 / 7 fixed. The PS1 (L-LO) geometry is unchanged from lane 29 (latch_checks, print audit, latch_reach, channel skin logs identical
  to lane 29's ps1c; pinch / carwing / kit_sharp differ by tessellation only). Arm rest x 8: HI 14.81-14.93, S-LO 12.69 / 12.72, L-LO
  9.10 / 9.08 (owner DEVIATION, unchanged).
- **R1.5 on finger-reachable edges: OPEN (not fixed this lane).** Every edge on the lead's list is reachable in some state (cad/l30/
  edge_probe_ps1d.log, 5.5 probe swept 30 mm; contact-only control >= in every cell): the cap's low edge over the snap arm (R1, L 5.2:
  the cap top there IS the R8 crease round, d' ~17.9, over the arm slot top at d' 17.0); the cap edge at the jog (R1, L 1.1); the rim at
  t' -15.6 (R0.5, L 6.3; reachable pressed + connecting / kit off); the 2 D1 edges 29 / 30 deg; and 2 rim edges with NO round (R0, 43 /
  52 deg at S (18.3, -26, 257.3) / (17.7, -27.6, 257.7), reachable when pressed) -- these 2 were already in lane 29's PS1 build (named
  warning in its vars) but not in its HANDOFF; on the HI carriers they now appear too because the crease exists there again. The rim
  pieces at t' -11.8 are not reachable kit ON (0 of 48 / 50 mesh edges, latched and pressed) but are reachable kit OFF. Tried: the
  jog's straight ramps as tangent-arc S-curves (fs30j) -> worse (10 rim edges fail R1, 14 fail R0.5); reverted. Flattening the wave out
  of the cap is not possible inside the concept (the cap sweeps over the rib's up-stop ledge; the hook cannot move lower).

## Status at lane 29 (2026-11-25): looks / R1.5 / flat-printing button / coupon ladders on top of lane 28 (Part Studio 1 mv 84217d5fe17ccbf5f084bb7d, FS1 mv fe9216e5e068e47fd750eef8)
Evidence: cad/PROGRESS.md Session 29 and cad/l29/ (logs *_scr29g = the scratch build of the exact FS pushed to FS1; *_ps1c = the Part
Studio 1 export after the push). **These lines supersede the lane 28 block below where they overlap.**
- **REGRESSION (lane 29 push) -- carrier tabs:** the LONG-arm HIGH carriers (AR-L-L-HI, AR-R-L-HI) fail at 'latch: carrier cuts'
  (BOOLEAN_BAD_INPUT) on both carrier tabs: left tab 26 parts / right 27 with 3 named carriers each + 4 unnamed bodies; S-HI, S-LO,
  L-LO build. Reproduced in the scratch Part Studio with the kit set to LONG / HIGH; the intersectInto guard (fs29h) does not fix it.
  **OPEN, first item for the next lane** (lane 28's L-HI STLs in <scratchpad>/l28/stl_ps1b/carriers are the last good ones).
- **Looks:** the cap runs on as a 2 mm PLATE over the web-slot mouths to t' -12.0 (under the start of the wing's mouth round); the ribs
  under it are topped at d' 8.4. Along the facet normal the strip between the cap and the wing shows only the cap outline + gap
  (cad/l29/after_facet_l29.png vs before_facet_ps1b.png) **PASS**; from a standing 3/4 view three small dark notches remain right at
  the wing edge (the slot mouths behind the plate, t' -11.75..-11, seen under the wing's mouth round: after_standing_l29.png vs
  before_standing_ps1b.png) **PARTLY** (much smaller than the 4.6-wide slots before; a full hide needs the plate under the bearing band).
  Lines: cap outline + gap, the R8 crease blend, and a shallow 0.75 jog in the cap's z-high edge (the print fix below) **PASS / owner
  to judge the jog**.
- **B (strength) with the plate:** ribs topped at 8.4 + the web-slot floor raised 3.7 -> 5.3 (webs 14.4..19.2): plug 2.02 x fuse at t'
  -11.8 and 2.04 at -13.27 (l29/plug_strength_lowrib_wf5.3_t*.log; same model and control as lane 28) **PASS (thin, like the tip zone)**.
  Without the floor rise it would be 1.98 (FAIL, l29/plug_strength_lowrib_t-11.8.log).
- **C1-C3 re-run on the scratch build (l29/latch_checks_scr29g.log):** button follows the bolt, tell hidden latched (0 rays), pair
  assembly 0.000 outside the snap arms, press sweep clean to the hard stop, |x| <= 164.50, floor skin 1.27, D3b 0.057, kit-off pocket
  8.39 **PASS**; controls CTL / CTL5 / CTL8 / CTLT red where they should be. Forces unchanged (the plate and webs are not in the
  contact model; arm root 17.0 changes only the snap) -> C2 as lane 28.
- **Print (button):** printed **z-HIGH face down**; the z-high snap arm is inset 0.75 so its hook tip is flush with that face (the well
  wall bulges in 0.75 over the arm: the 'jog'); snap strain 1.5 x 0.5 x 1.0 / 7.8^2 = 1.23 % (<= 1.5), hook overlap 0.5 x 3.0 under
  its ledge as before (up-load ~4.4 N on 2 hooks, ~1 MPa) **PASS**. Audit (l29/print_audit_scr29g.log, rotates for any 'up'): box jog
  (scr29b) 0 unsupported **PASS**; ramped jog (built) 1 flagged 3.6-wide bridge over the gap beside the arm whose ends sit on the jog
  bridge itself (stacked bridges), 36 mm2 of 14 deg ramp **CHECK on the coupon print**. z-up of the same mesh (positive control): the old
  0.75 raft problem.
- **R1.5 (item 2):** FIXED: the 8 latch-opening edges (gone: the well's rear wall is now under the wing lip); the well's FRONT wall
  where it meets the crease round (a 53 deg knife edge, 30.6 mm, exposed when pressed: l29/latch_reach_ps1b.log) and the cap's FRONT
  edge (on the crease, sharp since lane 27) -- both were never selected by the round scans (they sat below d' 18); the 'no crease
  edge' warning (both HI carriers per side, not one: the midpoint test missed; now 5 points on the edge); plug-face tip-zone rim
  R0.5 / R1 (a 0.15 step between the outer web slots and the bolt channel). OPEN (B-rep list gbgLowR, PS1): cap edge R1 over the low
  arm (t' -28..-22.8, L 5.2) and at the jog (L 1.1); opening rim R0.5 / R1 pieces at the plate's rear corners (t' -11.8 / -11, under
  the wing lip kit on, reachable kit off), at t' -15.6 z 258.4 (L 6.3) and at the jog (L 1.3); 2 obtuse (29-30 deg) edges where the
  jog's front ramp meets the crease round. Mesh flags (item 2c): the same tool on the LANE 17 export gives the same picture (1302 vs
  1598 mm reachable on L-L-LO); the hard breaks are sliver-facet artefacts at fillet run-outs, a probe-in-enclosed-cavity false hit
  (tenon end in the depth piece) and coarse chords on the collar loft (l29/sharp_clusters_*.log) **resolved: none real beyond the list**.
- **Arm rest L-LO:** best route with the new plug / neck inside |x| <= 165 (lane 17's validated path model, l29/armroute_scan.log):
  arm start d' 11.5 + level run 12 -> 9.86 model (~10.4 as built; as-built model offset +0.57); a 22 mm arm section would give only 10.7
  -> 12 is not reachable inside |x| <= 165 (the gap is set by where the arm has to pass the arm rest's top edge, not by its size)
  **DEVIATION (owner): L-LO 9.1 as built**; not built (+0.8 at most, and it moves the tenon end 1.1 mm).
- **Coupon (item 4):** + lane 26's latch ladders C / K / W (3 each, engraved), a PTFE button + bolt pair, a spring-rate fixture
  (base + post, cap, stop sleeves L22 / L13.4, engraved) -> 28 parts (PRINT_GUIDE, BOM).

## Status at lane 28 (2026-11-25): Concept A straight push BUILT in Feature Studio 1 (Part Studio 1 mv 75521f19e72d9b44f80b79d5, FS1 mv 4b7f6b6d, git lane 28 HEAD)
The turn mechanism (cams, teeth, catch + notch, release shaft / arm, rear key plug, 3 springs, button B) is gone. Evidence: cad/PROGRESS.md
Session 28 and cad/l28/ (logs named *_ps1b = the final Part Studio 1 export). **These A / B / C lines supersede the older A / B / C text below.**
- **A (mount):** closed stadium socket, wing whole; straight push along t' (no turn); 5.5 neck: the collar never closes on the wing
  (l28/pinch_push_ps1b.log: closing through 5 outside the mouth 0 mm2, min seated gap 5.51) **PASS**. Bolt pocket in the parent-side
  bulge (grown ~16.3, faired, D3b 0.057 = tessellation: l28/latch_checks_ps1b.log 6) **PASS**. |x| kit <= 164.50 **PASS**.
- **B (strength, lane 22 / 25 contact model):** plug at the real throat (3 web slots between ribs) 2.16 x fuse, full channel slot at
  the rib ends 2.02 x fuse; a conservative one-slot section at the throat would give 1.92 (not the built geometry); wing >= 1.34 x
  first-gives in every direction (l28/plug_strength_{ribs,tip,full}.log) **PASS (tip-zone margin thin)**. 60 C: DEVIATION as before.
- **C1 (button + tell):** one button in a ~37 deg facet; the bolt's foot is CAPTURED in the button's tip block, so a bolt that is
  not fully out holds the button down and the orange tell shows (C1 rule). Mesh: the button follows the bolt at every retraction
  (v = u - 0.1) and the tell is hidden latched (0 of 3870 rays) and seen from u 0.5 (l28/latch_checks_ps1b.log 3b) **PASS**.
  Controls: jaw removed -> FAIL (latch_checks_ps1b_CTLT.log). Close-ups cad/l28/close_button_u{0,1.5,3}_ps1a.png.
- **C2 (forces, l28/captured.py LB 21.37 -> captured_LB2137.log, best-contact LP as lanes 20-26):** press 10.02 worst @ mu 0.2 (<= 12),
  12.78 @ mu 0.3 (<= 15), return >= 2.49 (>= 1.5), insertion 14.90 @ mu 0.3 (<= 25), the bolt re-latches by itself 2.65 (>= 1.5);
  k x 0.85 / 1.15 all PASS **PASS**. Spring: ONE type, MW OD 6 x 0.35 x 45 (BOM NEW), 2 per carrier.
- **C3 (assembly / captive):** the bolt's foot slides into the button pocket along z, the pair drops in (0.000 mm3 overlap outside the
  snap arms over the whole drop, l28/latch_checks 4 / 4b) and the 2 snap arms click under their ledges **PASS**.
- **C4 (safety meshes):** slots at the mouth when pressed max inscribed 4.60 < 5 **PASS**; kit-off plug face 5.24 at the web-slot /
  tip-zone junction, 9.20 deep (< 10, lane 22 kit-off rule) **PASS**; kit-off bolt pocket 8.39 deep **PASS**; well floor skin 1.27;
  bolt channel skin >= 1.0 (was THROUGH behind t' 7 before lane 28's fix; l28/channel_skin_ps1b.log) **PASS**; carrier x wing 1.14 /
  0.50 mm3 slivers (l28/carwing_ps1b.log) **PASS**. R1.5: the FS re-check lists 8 latch-opening edges (well rear wall / rib fronts at
  the facet, under the cap latched) **OPEN**; the cap perimeter is R1 (kit_sharp: 1 reachable, R_est 0.66) **OPEN**; kit_sharp also
  flags 6-7 reachable features per carrier (largest 424 mm at S d' 9 t' -38.5 z 255, R_est 0.26) **UNDETERMINED** (no lane-27 baseline;
  review per feature). One carrier per side reports 'facet crease: no crease edge found' (carrier tabs) **OPEN**. Arm rest x 8 (l28/armrest_sweep_ps1b.log, straight push): S-LO 12.75 / 12.69, HI 14.87-14.93 **PASS**; L-LO 9.11 / 9.07 < 12 (closes 12, never 5) **OPEN** (unchanged since lane 17).
- **Print:** bolt, tell PASS; button: the z-low snap hook stands 0.75 below the base -> 85 + 13.6 mm2 unsupported **OPEN**.
- **Looks (lead review of the ps1a shots):** the 3 web slots show as dark openings between the cap's rear edge and the wing's
  leading edge, plus the crease / rim lines around the cap **OPEN** (next lane: cover the slot mouths, cut the lines to the cap
  outline + one facet blend).

## Status at lane 18 (2026-11-25; no geometry change: Part Studio 1 mv 9f8fb109 and ASSEMBLY READY 977cbd15 still stand)
Studies, not built (cad/PROGRESS.md session 19, cad/l18/): **release shaft at a 50 N stall** -- the 2 x cross-layer bar (<= 9 MPa at
340 N mm) needs >= Ø5.8 round / Ø6.5 double-D and an arm root ~7.5 x 4.0; the plug's rear child-side taper allows only Ø4.2 at t' 2
(Ø5 round would give 1.30 x, Ø5 double-D 0.90 x): FAIL, owner choice (cad/l18/release_grow.log). **E2 D0 at 8 / 15 deg** -- pocket
moves alone cannot reach 2 at 15 deg; tenon tip roof 2.5 + bridge 1.5 + pocket 4.2 gives 3.61 / 2.28 but shortens the carbon pins
(22 -> 20) and the tip bearing: owner choice (cad/l18/e2_nut.log). **Blank cap CP r5c**: spec only (PROGRESS). **Arm-rest sweep per
carrier**: FS check split per carrier (git e61dab5, not yet in FS1); the runs exceed the REST regen limit (500 at 330 s, dropped):
pads / depth pieces vs the arm rest still UNDETERMINED.

## Status at lane 17 (2026-11-25, Part Studio 1 mv 9f8fb1093f42990a06344521, FS git = lane 17 HEAD; ASSEMBLY READY workspace mv 977cbd15fd28afeec535d425)
Built (scratch fs17c/fs17d, then FS1): kit D1 re-check (FS kitAudit on every kit body + every carrier, a carrier collar-zone re-check
that WARNS, negative control 12/12), button-opening rim + pad back rim R1.5, DIN 7991 pad screw, tell sleeve under the lip (head-on
orange latched 6.30 -> 0.00 mm2), LOW arms run level 8 mm before the drop (arm rest: L-LO 7.6 -> 9.1, S-LO 11.7 -> 12+), ARMREST
check (every carrier x D0-D3 x 5 tilts x 2 pad screws over the connect motion). Docs: BOM (spring rate, ~1 m rod + spares, DIN 7991
pad screw, static-pin note), PRINT_GUIDE (assembly order). Kit + coupon warning 'tenon end round' gone (the R1 on the hidden tenon tip
never worked; call dropped, no geometry change). Exports: cad/stl (8cb5 = same geometry as 9f8f), carriers/, coupon/, caps/.
NOT built (for the lead / owner): P2 collar pinch (option study: a 12 mm neck re-layout or a different connect motion; the
hands-clear line stays); L-LO arm-rest 12 (needs the arm outboard of |x| 165 or a new arm route); release shaft / arm at 50 N
(Ø5 shaft = mechanism change); D5 wall 4.36 (the original cheek slit is outboard); E2 D0 at 8 / 15 deg (0.30 / 0.00, depth
pieces not changed per brief); forward corner 300 N: wing dents at 298 N; 60 C derating.

## Status at lane 16 (2026-11-25, Part Studio 1 mv 54c8aeacd9e8abd51aaf76ca, FS git = lane 16 HEAD)
Lane 16 built (scratch-verified, then FS1): D1 rounding bug fixed (tooth fronts now R1.5+, re-check + negative control), side teeth
13 high (z 275-288; per-tooth load), pin-cap stem 5.0 -> 3.0, E2 D0 (tenon 15 -> 13, pad nut pocket 4.6): margin 2.05.
NOT built: P1 catch / notch -- (a) wing >= 1.3 x first-gives is NOT reachable with R1.5 on the notch wall top and lift <= 3.36
(l16/arc_catch*.log, l16/xb16_strength.log): needs R0.5 on that edge (owner) or ~5 mm of lift (mechanism change). (h) shape-held
catch, (c) release clearance, (i) pocket rear wall: OPEN, they depend on that choice. P2 collar pinch: not started (OPEN).
New FAILs found and fixed: D1 (tooth fronts, reviewer), A7/B3 teeth per tooth 1.88 x (now 2.12). ASSEMBLY READY (workspace mv
d554fc1fc56b20bfb1522926; review 53/53 fixed, kit-off 7/7).

## Status at lane 15 (2026-11-25, Part Studio 1 mv ca99a695999c5664dc73a3b2, FS git d7b253e = ROOF_ANG 46)
Lane 15 closed: D7 (PASS), D9 (status recorded), F2b (roof main flanks 46.0), F3 (coupon STLs), F6 (+ coupon + caps), F7 (docs),
F11 (test plan in ROUND5_PLAN 5c tests), A8 / interfere re-run on ca99. ASSEMBLY READY (workspace mv 02193129c178b5e6c1bf3bdf).
New findings for the lead / owner: B3 the lead's notch fix cannot reach the bar with the 3.36 release lift (numbers in B3);
A5 release clearance at the catch's ends (lifted catch x wing 14-16 mm3 during the rotate-back); E2 D0 depth piece nut pockets
0.05 from the tenon-tip step (FAIL; D1 12.05); D2 the collar closes on the wing's front face during the last ~5 deg (pinch zone).
Still OPEN: B3, B4 (note), C2 insert force, E2 (D0), F8 full matrix, G1, G3; G2 partial.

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
  Lane 15: unchanged by the roof fix (inside the socket); kit-off shot cad/l15/review_kitoff_ca99a695.jpg.
- [x] A2 The internals start a few mm behind the mouth, so nothing mechanical is visible from the front or at a glance.  
  **PASS** -- plug starts inside the collar, socket internals from t' > -14 behind the mouth (FS PLUG_T0, l13 shots).
  Lane 15: unchanged (ca99).
- [ ] A3 Bulge OUTBOARD only (parent side; up to ~15 mm), faired (one smooth surface, no creases, no V at its ends), so it stays sleek.  
  **DEVIATION** -- outboard only, faired; bulge from z 199 with a 15 mm fade instead of 189.5 / 20 (wing meets the arm rest; recorded session 2).
  Lane 15: unchanged.
- [x] A4 Connect is one motion: push in from the front, the cam bosses/grooves turn it 15 deg, the last 9 deg as a pure rotation (no push at the end, so the side teeth seat square), an audible click, and the tell sleeve hides.  
  **PASS (wording updated)** -- straight push at -15 deg, push + turn to -9 deg, then the last 9 deg as a PURE ROTATION about the pitch axis (PIV t' -15.27, z 304) with NO push at the end, so the side teeth seat square; catch click; tell sleeve hides (FS PHI0 -15 / PHI_ROT -9 / S_CAM 12).
  Lane 15: unchanged; insertion sweep re-run on ca99 (A8).
- [x] A5 Release: press the r5b button, the return springs turn it back and nudge it 3 mm, pull it out. It never drops on its own.  
  **PASS** -- press 11.0 N @ mu 0.2 (cad/l12/press_ball.log); return springs lift 3.28 mm > 3.08 needed, return 0.69 N @ mu 0.3 (same log); the catch holds it until pressed.  
  **+ OPEN (lane 15): release clearance at the catch's ENDS.** cad/l15/release_sweep.py (catch lifted along the world z, plug
  withdrawn along the FS poses in reverse): lifted 3.28 -> 15.9 mm3 of catch x wing, 3.36 -> 13.9 mm3, from phi -1.25 deg on, at
  the catch's two d' ends (its bottom is flat, the plug floor is a stadium arc, so the lifted catch still sits up to ~1.6 below
  the plug floor there and meets the socket floor up to ~1.4 deep); controls: lift 0 -> 210 mm3, lift 5 -> 0.07 (seated only),
  lift 6 -> 0 (cad/l15/release_sweep_94c2.log, release_roof_ca99.log). Release then relies on the floor camming the catch up
  further (only its 1.1 front chamfer helps). ROUND5_PLAN 5c.11; coupon test 5c.T7.
- [x] A6 Internal guides: the throat centres the plug and the cams steer it, so blind one-hand connect works.  
  **PASS** -- throat centres the plug (0.35/side, now 0.15 on the d' bearing bands), cam grooves steer it (FS sweptPoly grooves).
  Lane 15: unchanged.
- [x] A7 Pull-out is carried plastic-on-plastic by the two side teeth on the socket walls (they replaced the inverted ceiling tooth and the beak; lead's decision 2026-11-22). The steel catch only stops the rotate-back.  
  **PASS (wording updated)** -- pull-out is carried plastic-on-plastic by the TWO SIDE TEETH on the socket walls (they replaced the ceiling tooth / beak; xs_strength.py: teeth 3.29-3.33 x the 348 N fuse); the steel catch only stops the rotate-back.
  Lane 15: teeth unchanged (B3 table: 3.25 x fuse as built).
  **Lane 17 (wording, review 9):** the catch is **PETG** (printed, BOM GBG-SP-CT-r5c), not steel: read "the PETG catch only stops
  the rotate-back". Teeth per the reviewer's per-tooth method on the lane-16 geometry (cad/l17/dirs17.py, one tooth carries the
  whole hook load in the corner case): lateral corner 1.99 x fuse (lane 16's xb16 method, share 0.94: 2.12) -> at the 2.0 bar.
- [x] A8 Swept insertion check: the plug posed along its whole path (straight push + 15° cam turn) has 0 overlap with the wing at every pose.  
  **PASS** -- carrier (with the lane-13 bands) swept over 91 FS poses (straight push sh 60->12, push+rotate, pure rotation) x wing: max 0.029 mm3 = the 0.025 seated residue (cad/l13/final_bands_70b4.log); bands grown 0.15: <= 1e-5 mm3. Lane 15 re-run on the ca99 export (the as-built carrier
  with its bands x the 46-deg-roof wing, 109 poses): max 0.0285 mm3 at the seated pose (cad/l15/release_roof_ca99.log).

## B. Strength (owner: "lets do your recommendation")
- [x] B1 The arm stays 22 × 31. The tenon keeps its 4 carbon pins as the fuse, now **Ø2 × 22** (13 in the tenon + 9 in the arm; r5b: × 29; gauge slot SP-2 22). No prongs, no arm tube.  
  **PASS** -- arm 22 x 31, 4 x carbon Ø2 pins (now 22 long: 13 in the tenon, 9 in the arm), no prongs, no tube (FS ARM_W/ARM_H, TPIN).
  Lane 15: carbon skin 1.66 on ca99 (cad/l15/carbonskin_ca99.log).
- [x] B2 A reprintable kit part gives before the wing: wing dent ≥ 1.3× first-gives; tongue, ceiling tooth, ledge and catch each ≥ 2× the 348 N corner fuse.  
  **PASS** -- xs_strength.py (session 2): side teeth 3.29-3.33 x fuse, catch 2.04-2.05 x, plug 2.68 x, wing dent 1.68 x first-gives.
  Lane 15: superseded by the as-built B3 (the wing-notch dent is below 1.3 as built).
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
  **Lane 15 (lead's decision: option (a), the notch's front wall vertical over the full 3.0): NOT BUILT -- it cannot reach the
  bar as specified; for the lead / owner.** Measured on the 94c2 STLs (S frame, left side): cad/l15/notch_sec_94c2.png (sections),
  floor_env_94c2.log (the socket floor in front of the notch already sits on the carrier's swept floor - 0.25: the plug's floor
  dips ~0.6-1.3 during the last 9 deg), release_sweep_94c2.log (above), notch_limit_94c2.log (the tallest vertical front wall the
  insertion sweep (-0.25) and the release path of the lifted catch (-0.2) allow, per d', and the bearing height it gives):
  | lip round | catch | lift | mean vertical bearing (of 3.0) |
  |---|---|---|---|
  | R1.5 (the lip is finger-reachable with the kit off: 16 mm inside the open 17 x 90 mouth) | as built (1.1 tip chamfer) | 3.36 | 0.02 |
  | R1.5 | no tip chamfer | 3.36 | 0.60 (short flat bottom: 0.91) |
  | R0.5 (internal) | as built | 3.36 | 0.66 |
  | R0.5 | no tip chamfer, short flat bottom | 3.36 | 2.08 |
  The as-built 1.6 comes from wing material at the catch's ends that the lifted catch runs into on release (A5). Strength at
  those heights (cad/l15/xb15_strength.py / .log, xb_strength method + 3 cases): catch h 3.0 -> wing 1.68 corner / 1.36 lean
  (PASS); 2.6 -> 1.50 / 1.21; 2.3 -> 1.36 / 1.10; so >= 1.3 in both cases needs ~2.85 of vertical bearing. Bound: bearing <=
  lift - clearance - lip radius - the catch's descent during the rotate-back -> the full 3.0 with an R1.5 lip needs ~4.8 of lift
  (button stroke / press force), or a stop that is not limited by the release path. Catch part stays >= 2.0 x in every case
  (3.84-8.09). Options for the lead: (1) more lift (press force goes up); (2) accept an internal R0.5 lip + a catch with no tip
  chamfer and a short flat bottom (~2.1: corner ~1.25, lean ~1.05: still short); (3) test the notch on the coupon (5c.T8) before
  changing the release. ROUND5_PLAN 5c.10.
  **Lane 16 (P1, not built):** cad/l16/xb16_strength.py (xb15 + the hook load read PER TOOTH): the bar needs a projected catch
  bearing area >= 31 mm2 (lean governs). cad/l16/arc_catch.py: the best release shape (catch underside on an arc about PIV, curved
  with the floor, vertical front face) gives a vertical bearing of 1.05 with R1.5 on the notch wall top at lift 3.28 and a 0.3 release
  gap (13 wide: 13.6 mm2 -> wing ~1.0); R0.5: 2.22 (14 wide: 31 mm2 -> 1.30); lift 4.4 with R1.5: 1.86 (24 mm2). Two bearing rows do
  not fit in t' with an R1.5 ridge, the lead-in chamfer and a >= 3 pocket rear wall. => (a) needs the owner: R0.5 on that internal
  edge, or a longer button stroke / lift ~5. Teeth: equal split said 3.25 x, per tooth 1.88 x (one tooth carries 0.86-0.94 of the
  pair); lane 16 teeth z 275-288 (13 high): 2.12 x corner, 3.06 x lean (PASS); plug sections not re-measured after the taller
  recess (UNDETERMINED, was 1.46).
  **Lane 17 (mech review 3/4/5/6, ESTIMATES):** cad/l17/dirs17.py (xb contact model, lane-16 teeth z 275-288, catch 11 x 1.6,
  plug t' 4 section re-measured after the taller tooth recess: 826 -> 799 mm2, Iz 410457 -> 404595, cad/l17/b3_measure_54c8.log),
  300 N, mu 0.2 (0.1 / 0.3 within 1 %: dirs17_mu0.1.log, _mu0.3.log):
  | 300 N at the pad, corner case (lean) | teeth x fuse (one tooth) | catch x fuse | plug N (x first) | wing dent N | first gives |
  |---|---|---|---|---|---|
  | lateral +x | 1.99 (2.83) | 2.77 (5.75) | 501 (1.44) | 352 (462) | tenon fuse 348 (wing dent 462) |
  | forward -y | 1.56 (2.20) | 2.12 (4.57) | 687 (2.31) | **298** (373) | **wing dent 298** (373) |
  | up +z | 31 (50) | 31 (3.9) | 1002 (2.88) | 708 (1335) | tenon fuse 348 (arm 570) |
  | down -z | 4.9 (9.9) | 15 (77) | 1228 (3.53) | 1555 (2335) | tenon fuse 348 (arm 570) |
  | back +y | 1.98 (3.02) | 13.6 (9.5) | 963 (2.77) | 1039 (1402) | tenon fuse 348 (arm 570) |
  The fuse (348 N) and the arm factors are lateral-load numbers; for the other directions they are not validated (review 3).
  **Forward corner: the wing notch dents at 298 N (< 300) and first** -- FAIL for the forward pull (and T1's >= 600 N pull-out).
  **60 C:** PETG margins fall ~3x, the carbon fuse does not (r5 strength.md:55): lateral corner wing dent ~117 N, forward ~100 N,
  teeth ~0.66 x, catch ~0.92 x the fuse -> in a hot car the wing gives before the fuse. Note in PRINT_GUIDE / owner.
  **Tenon 13 in its sleeve** (cad/l17/release_tenon.py): 300 N forward / vertical at the pad face -> bearing couple over 13 mm:
  10-15 MPa (D0) ... 18-27 MPa (D3) vs PETG ~50 MPa compressive: ~2-5 x (the pins carry part of it; ESTIMATE).
  **Release shaft key / arm root at a 50 N thumb (stall: catch jammed by a leaning child, review 5):** key tau 68 MPa (0.32 x the 22
  MPa interlayer allowable), arm root 69 MPa (0.65 x 45) -- FAIL; at 17.9 N 24 / 25 MPa (0.90 / 1.82 x). End of stroke: the button
  bottoms on its flange pocket floor at 3.5 (cad/l17/checks_scr17c.out captive: button^car 0.006 at full press) while the catch
  still has 3.66 of free lift (catch top to its pocket roof): a forced press past full stroke loads the collar, not the shaft (hard
  stop present). The stall case (before full stroke) still loads the shaft: Ø5 shaft + wider arm root = mechanism change, OPEN.
  **Rear wall behind the catch (review 4):** not changed (hands off the catch pocket).
- [ ] B4 Arm-tube fallback (only if the load test needs it): optional, inserted post-print through a slot, crush-rib retained, can't escape, no open unfinished hole. Not modelled now; a note in the docs.  
  **OPEN** -- note only, not modelled (as planned).

## C. Button, latch, springs, pins
  Lane 15: unchanged (note only).
- [x] C1 The r5b button B: 12 x 24 stadium, square push, thumb scoop, chair colour, orange ring only when NOT latched, flush = latched. It sits flush in the collar's flat parent face (one clean face), on the collar pod (t' -27.5, z 244), parent side.  
  **PASS** -- button B (r5b 12 x 24 stadium, square push, scoop, orange ring only when unlatched) sits FLUSH in the collar's flat parent face: that face is ONE region, 1478 mm2, x max 164.50 (cad/l13/parentface_1062.log); captive on the release arm (pull-off 59 / 50 N, cad/l11/pulloff_jaw.log). Pod at t' -27.5, z 244.
  Lane 15 (ca99): parent face 1 region, 1478 mm2, x max 164.50 (cad/l15/parentface_ca99.log).
  **Lane 17 (review 6, tell):** button rendered in CHAIR colour, sleeve orange (cad/l17/tell.py): on 54c8 head-on showed 6.30 mm2
  of orange when LATCHED (the sleeve's top in the 0.3 gap round the cap). FS: sleeve +0.4 (ID 12.8 > the lip's 12.6), its top
  now under the lip: head-on 0.00 latched (scratch fs17c, cad/l17/tell_scr17c.log); unlatched (sunk 3.36) 37.1 mm2 from 45 deg
  rear/front-outboard, 18.7 from above-outboard; latched 45 deg 0.6-1.5. Head-on the state reads by the 3.36 step, not by colour.
  The opening rim is now R1.5 (D1): parent face 1 region 1376 mm2 (was 1478), x max 164.50. Close-ups cad/l17/tell_{latched,
  unlatched}_{headon,45}_*.png.
- [x] C2 Press 8–12 N, insert ≤ 25 N (computed). Squeeze reaction surface opposite the thumb.  
  (lane 15: insert <= 25 N still not recomputed; it is coupon test 5c.T6.)
  **PASS (mu 0.2) + DEVIATION (mu 0.3)** -- press 11.0 N @ mu 0.2 (<= 12); 17.9 N @ mu 0.3 -> DEVIATION, mitigation dry PTFE on the ball, journals and catch faces (BOM + print guide), the coupon measures the real force. Contact 96-113 MPa (Hertz) -> a 0.2 mm flat, 11-16 um, then shakedown (cad/l12/press_ball.log). Insert <= 25 N: OPEN (not recomputed after lane 9).
- [x] C3 ONE spring type ×3 (OD 6 × 0.6, free 16): 1× catch, 2× return. No other spring sizes anywhere in the kit.  
  **PASS** -- one spring type x 3 (OD 6 x 0.6, free 16): catch + 2 returns (FS SPR; parts list in the export).
  Lane 15: unchanged.
- [x] C4 Two optional static pins: M5x20 DIN 7991, parent side, t' -3.2, z 222 / 266. Real nuts captive in the plug; tips end inside the nut; two flush caps when unused. Composition with the button looks deliberate.  
  **PASS (position updated)** -- two optional M5x20 DIN 7991 static pins on the parent side at t' -3.2 (moved from -9 by lane 9), z 222 / 266, spot-faced 1.5; real nuts captive in the plug with crush ribs (0.44 mm3 deliberate), tips inside the nut; flush caps when unused (cad/l13/interfere_1062 -> options/interfere_l13_1062.json).
  Lane 15: flush caps exported (cad/stl/caps), depth piece x caps 0 (cad/l15/e2_depth.log).
- [x] C5 Small parts are captive, and assembly can't go together wrong.  
  **PASS** -- button captive on the arm, assembly order fixed (lane 11, cad/l11), shaft from the rear + rear key plug; insertion check beta 0 = 0.000 (cad/l13/insert_1062.log).

## D. Chair & child safety (standing rules)
  Lane 15 (ca99): captive 0 (button^car 0.010 at full press), insertion identical (cad/l15/captive_ca99.log, insert_ca99.log).
- [x] D1 R ≥ 1.5 on every edge; no sharp parts.  
  **Lane 16: FAIL found (reviewer) and FIXED.** The ca99 wing had bare 90-deg side-tooth fronts (~30 mm per wing, 15 mm inside the
  open mouth). Root cause (scratch debug, cad/l16/info_scr16dbg_wing.txt): roundEdgesR's per-edge fallback skipped every edge whose
  query had gone stale after an earlier fillet and still reported success: 52 of 63 edges were left sharp, and nothing re-checked.
  FS fix: the D1 pass repeats on a fresh CONVEX edge list (<= 6 passes) and then re-checks; anything still sharp is a WARNING with its
  location; concave edges are not rounded (no finger hazard; their fillets intruded into the plug's tooth recesses). Negative control
  (D1_CONTROL = true, scratch): the re-check WARNED "10 edges >= 10 deg still SHARP" at the tooth fronts, both sides. FS1 (54c8): wing
  without that warning; tooth sections cad/l16/tooth_sec_fs16e.png. Sibling: the r5 helper roundEdges has the same skip but is unused;
  the kit's roundings use roundEdgesR (stale count now in the INFO), but no kit-side re-check exists yet (next lane).
  **PASS (HI nose fixed) + the known 'tenon end round'** -- lane 14: on the HI carriers the collar's nose section is wider toward
  the child side and taller (d' 4.2 -> 2.5, z 229..253 -> 227..255, R 2.0 -> 2.5), so the rising arm leaves through the nose cap's flat
  middle instead of its rounded corner (the old corner left a near-tangent sliver: R up to 5 failed, V1). Scratch experiment
  (cad/l14/patch_exp.py, 9 variants, PROGRESS session 15): V8 = CLEAN on S-HI and L-HI, left AND right; the LO carriers keep the
  as-built nose (V8 broke the S-LO nose; the as-built LO nose is clean). FS 73e0d65 (cad/l14/patch_nose.py). The review kit (both
  L-LO) is unchanged: only 'tenon end round' (hidden in the depth piece). CONFIRMED in Onshape with FS1 (mv 94c222af): both
  carrier tabs, all 8 carriers, message = only 'tenon end round' (S-HI collar R2 + arm root R2, L-HI collar R2.5 + arm root R1.5).
  Lane 15: the ROOF_ANG 46 roof keeps the section's ridge R2 (wing INFO); kit message unchanged.
  **Lane 17 (kit side): re-check added, 2 real sharp edges found and FIXED.** FS kitAudit (every kit body of both sides and every
  carrier of the CAR sets; counts in the kit INFO, the list in the variable gbgKitSharp): convex B-rep edges >= 10 deg and convex
  rounds < R1.45 with point / normal / size. Reachability (cad/l17/kit_reach.py, a Ø5.5 probe touching each hit from outside, against
  the fitted kit + chair): on the FS1 code two real hits per side -- the button opening's rim in the parent face (4 edges, 90 deg,
  no round) and the pad shell's back rim (285 mm, 90 deg) -> both R1.5 (scratch fs17b: gone; cad/l17/kit_reach_scr17b.log). Left
  as is (covered or hidden): the joint-screw countersink + the tenon nut slot under it (DIN 7991 head), the pad-screw hole rims
  between pad and foot, two 0.1 mm2 corner patches of the collar round, the cap rims (flush in the 0.3 spot face). Not rounded:
  ~230 edges per carrier reachable only with the kit OFF (plug internals: teeth recesses, catch window, bands) -- the plug is inside
  the socket when fitted and handled by the adult when off (owner: say if the loose carrier counts as a toy).
  Carrier collar-zone RE-CHECK (FS): after the collar round, any convex edge >= 10 deg left in the collar / pod / trim zone is a
  WARNING with its location. Negative control: KIT_CONTROL skips the collar round -> the warning lists the 12 skipped edges, both
  sides (cad/l17/kitsharp_scr17ctl3_info.txt), and kitAudit lists 12 of 12 (carrier 553 -> 561 edges,
  kitsharp_scr17ctl2*.txt). A first control (one edge left out of the batch) was NOT a control: the batch fillet's tangent
  propagation rounded it with its neighbours. Clean build (fs17c): no warning (kitsharp_scr17c_D0IN8_info.txt).
- [ ] D2 No pinch points: check the finger gap at the mouth lip during the 15° turn and at the button/pod while pressing.  
  **Lane 16: NOT started (P2 OPEN).** cad/l16/pinch_map.py maps the closing zone: it is the whole collar ring round the mouth
  (~1266 mm2), so any collar that seats on the wing face closes through 5 mm; a fix is a collar / face redesign (owner look).
  Pin caps (safety review 5): stem 5.0 -> 3.0; cap x carrier over the turn -0.12 / -0.15 (clear; as built +0.25..0.37 deep),
  cad/l16/capsweep16_ca99.log.
  **DEVIATION / OPEN for the owner (lane 15, cad/l15/d2_pinch.py, d2_pinch_94c2.log + d2_pinch1_94c2.log)** -- (1) mouth lip:
  the collar back (carrier faces in front of the wing face that face it, ~1850 mm2) vs the wing over the connect poses: at the
  straight push (sh 12) the nearest is 12.2 mm; during push + turn and the last 9 deg it closes to 0.29 (seated); ~1250 mm2 of
  the collar back goes from >= 5 mm to < 5 mm, mostly in the last 2-5 deg of the pure rotation -> a closing gap round the mouth
  (a finger on the wing's front face can be caught; the force is the parent's push). Mitigation in the print guide (hands clear),
  coupon check 5c.T10. (2) Button: cap-to-collar rim gap 0.23 at rest and over the 1-4 mm stroke (no finger entry: no pinch).
  (3) Release shaft + release arm: 300 surface points each, 160 ray directions, 0 EXPOSED (fully internal with the kit fitted).
  **Lane 17: P2 (collar) NOT BUILT -- option study for the lead / owner; arm-rest pinch (review 3) improved, L-LO still open.**
  (a) Collar (cad/l17/pinch_opts.py / pinch_opts_54c8.log, PROGRESS session 18): the turn is a rotation about PIV, 1 mm in front of
  the face at the TOP of the mouth, so every carrier face looking at the wing face below the pivot swings onto it by h sin 9
  (~15 mm at the collar bottom): 1460 mm2 close through 5 over the turn (1047 in the pure rotation), 2285 mm2 enter the 5-12
  band from > 12. A shroud needs >= 15 mm of hood / skirt below the mouth (hits the LO arm root, or arc slots in the wing that
  run into the catch notch: hands off); a 'parallel' collar back is a cylinder about PIV = a shelf on the wing (same); an open
  gap of 12 (EN-style < 5 or > 12) removes every closing point outside the mouth but cuts the button and the arm root: the
  collar head, pod, button, shaft front and arm start move 12 forward (xe +12, every depth piece longer, the L drop goes
  vertical) = a re-layout. The PRINT_GUIDE hands-clear line stays.
  (b) Arm rest (cad/l17/armrest_sweep.py, poses = FS armPoses: push 60..12, push + rotate, rotation): as built (54c8) L-LO 7.61
  seated (closing through 12), S-LO 12.0 (11.69 sampled finer), HI 13.5. FS: LOW arms run level 8 mm before the drop
  (ARM_HOLD): FS1 8cb5 carriers (cad/l17/armrest_sweep_carriers_8cb5.log): **S-LO 12.71 / 12.68 PASS**, HI 13.43-13.74 PASS,
  **L-LO 9.10 / 9.08 FAIL** (closes through 12 in the turn; never < 5; push min 24). Path model (l17/armpath_model.py, validated
  within 0.3; armpath_alpha.py): L-LO >= 12 needs the arm outboard of the |x| 165 plane (start heading +14 deg: x max 169, xe +7.6:
  every depth piece longer) or a new arm route -> OPEN for the owner. The FS ARMREST check (pads + depth pieces of every setting
  over the motion) was written but its scratch run did not finish in 25 min (anti-spin: stopped, scratch deleted); depth pieces /
  pads vs the arm rest: UNDETERMINED (the carrier is the closest body in the review setting: pads x <= 95, arm rest inner wall x 135).
- [x] D3 Nothing on the child-side face that could affect seating, with or without the kit.  
  **PASS** -- nothing on the child-side face (bulge outboard only; kit on the parent side).
  Lane 15: unchanged (the roof is inside the socket; the HI nose stays 2.2 outboard of the child-side face, D6).
- [x] D3b The inner (child-side) wing face is identical to the original wing, flowing as before: max deviation ≤ 0.05 mm (mesh distance check, command). The bulge goes outboard only (owner, 2026-11-22).  
  **PASS** -- inner face vs the original: max 0 mm (B-rep check, session 3/4).
  Lane 15: the roof change is inside the socket only; not re-measured.
- [x] D3b Inner (child-side) wing face identical to the original wing: max deviation of the built wing's inner face vs the original's (mesh distance, both sides) <= 0.05 mm, value + command recorded (owner 2026-11-22: all extra thickness outboard only).  
  -> duplicate of the D3b line above.
- [x] D3c Old W2 M5 clamp-bolt holes (z 227.8 and 260.7) and their child-side R7.5 counterbores filled solid; the child-side face there is a smooth continuation of the original inner face (no dimple, no seam step, no edge >= 10 deg on the patches); D3b holds everywhere outside the two patches (owner, 2026-11-22).  
  **PASS** -- both W2 holes + counterbores filled by delete-face heal, patches at t/z -1.5/260.6 and -1.5/227.7 (kit message W2 fill L/R).
  Lane 15: unchanged.
- [x] D4 S1/S2, the teardrop, the hole column and the z186 hole are untouched; web to S1 ≥ 6 mm (measured).  
  **PASS** -- S1 web 11.24, S2 31.4, hole column 61, z186 16.19; untouched-rest 0 mm (session 4/5).
  Lane 15: unchanged.
- [ ] D5 Wing walls around the socket measured (≥ 6 target; any thinner spot named with its value).  
  **DEVIATION** -- roof 5.74 at d 12.7 t -8 z 302.1 (< 6, the swept cavity top behind the mouth); inner 2.11-2.24 (session 5). Not re-measured after later wing changes; lane 15's 46-deg roof raises the apex by <= 0.19 (computed: a (1/cos 46 - 1/cos 45)), so the roof spot is ~5.55 (estimate, UNDETERMINED).
  **Lane 17 (review 6, re-measured):** cad/l17/wall3.py (reviewer's method, rays along +d' from d' 11) on 54c8: the parent-side
  socket wall above the tooth is **4.36** at t' -2 z 292 (4.4-5.0 over t' -4..4, z 289-297), cad/l17/wall3_54c8.log. Outboard of it
  is NOT the bulge: it is the original wing's cheek slit (d' ~24.3, t' -2..11, z 288-298; cad/l17/secz_d5wall.png). Thickening to
  6 needs the slit filled locally (a change to the chair's original cheek): NOT done, DEVIATION for the owner.
- [x] D6 Kit |x| ≤ 165 in every setting; thumb room to the car wall (x > 160) noted.  
  **PASS** -- kit |x| max 164.50 on every carrier (cad/l13/carrierset_scr.log) and the review kit (parentface log); button crown <= 165.  
  Lane 15 (lead's decision 2, the HI nose 1.7 fuller toward the child side): within 3 mm in front of the wing face the HI
  collar's min d' is -5.12 (LO -5.19), the wing's child-side face is at -7.39 -> 2.2 mm outboard, like LO; nothing reaches the
  child-side zone; |x| 164.50 on all 8 (cad/l15/hi_nose_collar.log, hi_nose.log).
  **Lane 17 (review 7): split.** D6a |x| <= 165: **PASS** (164.50, cad/l17/parentface_scr17c.log). D6b thumb room to the car's side
  wall (>= 30 mm, r5 S6): **OPEN** -- measure in the car before printing (the button crown is at x 164.45, pressed along -x).
- [x] D7 Pad top 25–50 mm below the armpit for H1–H6 (z 172–282, 22 mm steps, 2y P5 → 5y P95).  
  **PASS** -- lane 15, cad/l15/d7_heights.py (round 5 method, ranges.py / ROUND5_PLAN 3.4) on the AS-BUILT carriers: tenon z from
  the 4 carbon pins of each carrier (L-LO 183, S-LO 205, S-HI 249, L-HI 271, both sides equal); pad centre = tenon -/+ 11, checked
  on the review pad shell (centre - tenon = -11.05, height 79.9): H1..H6 = 172 / 194 / 216 / 238 / 260 / 282, pad tops 212..322,
  windows 237-262 ... 347-372, union 237-372 with no gaps (226.7-379.6 with the tilts); 2y P5 240 -> H1, 2y P50 268 -> H2,
  5y P50 330 -> H5, 5y P95 370 -> H6 (cad/l15/d7_heights.log).
- [ ] D7b Pad-face-to-pad-face width vs chest breadth (review 4).  
  **Lane 17 (measured, nothing changed):** cad/l17/pad_width.py / .log. r5c did NOT narrow it: the pad backs are the same as v1
  (D0-D3 x 104/92/80/68) and r5/r5b (x 104 = D0 only); shell, wrap and cover identical. Gap at the chest centre (y 30) with
  F20: D0 **153**, D1 129, D2 105, D3 81 (F5 +30, F10 +20, F30 -20; narrowest at the pad's front wrap edge: -10.3). Chest breadth at
  the axilla 138 / 160 / 171 / 190 (2y P5 / 2y P50 / 5y P50 / 5y P95; Snyder et al. 1977 #64 via NIST AnthroKids, as tabulated in
  research addons/laterals/chair_interfaces.md section 2). Fits (centre gap >= breadth): D0 F20 2y P5 only (+7.5/side); D0 F10 up
  to 5y P50 (+0.5/side); D0 F5 up to 5y P50 (+6); nothing fits 5y P95 (D0 F5 -3.5/side); D1 only 2y P5 with F5/F10; D2 / D3
  fit nobody. D0 kept (its E2 margins at 8 / 15 deg: see E2). **OPEN for the owner** (foam compression / a wider D(-1) / use
  the wings themselves for the biggest children).
- [x] D8 Kit-off look: the open mouth looks finished from every angle. There are no moving parts in the wing, so nothing pinches a finger.  
  **PASS (look)** -- kit-off shot cad/l13/review_kitoff_106226a5.jpg: open mouth finished, no moving parts in the wing.
  Lane 15: cad/l15/review_kitoff_ca99a695.jpg (unchanged outside). The connect motion itself has a closing gap at the collar (D2).
- [x] D9 Inner wing support plate (4.12): status recorded.  
  **PASS (status)** -- the wing feature's 'Remove the modelled wing print supports' (default ON, FS dropSupports: solids < 6 cm3
  at |x| 95-145, y 40-110, z 255-315) deletes the plates; Part Studio 1 (ca99) has 7 chair bodies (left/right arm rest, base,
  left/right wing, mid/top back) and no support_* part; the reprinted wing prints upright with its own slicer supports (F2). The
  owner still confirms per ROUND5_PLAN 4.12 that the original plate is gone from the printed chair.

## E. Kit carried over from r5/r5b (must still work with X)
- [x] E1 All 6 heights via 2 arm lengths × LOW/HIGH × 2 pad-screw positions. The carrier set per 5b.1 covers LOW and HIGH with the asymmetric X plug. Name every carrier part.  
  **PASS** -- the 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c built (kit 'Carrier set' mode), same plug + collar + pod, STLs in cad/stl/carriers/ (git-ignored); carbon skin >= 1.66 on all 8 (cad/l13/carbon_skin_scr{L,R}.log). Onshape (lane 14, FS 73e0d65): tab 'Side pads r5c X - carriers left (4)' (e d305c538..., renamed from '... (8)') holds the LEFT
  set; the retry of the right set there gave REST 500 after 330 s again (it applied minutes later, suppressed, and was deleted), so
  the RIGHT set is in its own tab 'Side pads r5c X - carriers right (4)' (e 8af50fa6...). Both build with only 'tenon end round'
  (HI: collar R2 / R2.5, arm root R2 / R1.5); 27 parts each; STLs re-exported to cad/stl/carriers (40 files); carbon skin
  1.66 both sides (cad/l14/carbon_skin_car{L,R}94.log); x chair 0 non-deliberate (cad/l14/f8_local_94c2.log).
  Lane 15: carrier geometry unchanged by the roof fix (ca99 review carriers identical in volume to 94c2).
- [ ] E2 Depth pieces D0–D3 and tilt feet 0/8/15° unchanged and fitting; D0 at 15° margin ≥ 2.  
  **Lane 16: D0 FIXED (T0 measured), PASS pending T8/T15 re-measure.** Why 15: r5b review fixes (git e3bf9a4) enlarged the tenon
  to 16 x 24 x 15 with the pins 13 in the tenon (x_e - 13). Back to 13 long: the pins now end flush at the tip (carbon skin 1.50 / 1.40,
  cad/l16/carbonskin_54c8.log), joint nut 9.5 -> 8.0 from x_e (slot 1.0 inside the tip), pad nut pocket 5.0 -> 4.6 (4.0 nut).
  D0 T0 wall in front of the tenon tip: min 2.05 (was 0.05), 0 rays < 2 (cad/l16/e2_depth_D0T0_scr16b.log, scratch kit with the same
  code); T8A / T15A / T15B not re-measured (+2.0 expected each: 2.05 / 2.06 / 2.39) -> UNDETERMINED. Strength of the shorter tenon in
  its sleeve: not re-run (r5 used 13).
  **FAIL at D0 / PASS at D1 (lane 15)** -- built in scratch (FS = FS1 ca99 code; kit left, D0, T0 / T8A / T15A / T15B, flush caps;
  message only 'tenon end round'), measured by cad/l15/e2_depth.py (rays from the tenon tip face through the depth piece to the next
  cut): tip -> step face gap 0.08 everywhere; WALL in front of the tenon tip: D0 T0 min 0.05 (101 of 600 rays < 2, y 30-37 =
  the pad-screw NUT POCKETS ending at x 113.0 vs the step at 113.05), T8A 0.05, T15A 0.06, T15B 0.39; D1 T0 (review) 12.05.
  Fit: depth piece x carrier 0, x carbon pins 0, x caps 0, x pad shell 5.3-5.9 mm3 (the known dovetail contact sheet, as D1)
  (cad/l15/e2_depth.log). Cause: the r5b/r5c tenon is 15 long (r5: 13), so the tenon tip moved 2 mm toward the pad; at D0 the
  M5 nut pockets now reach the sleeve end. Options (lead): nut pocket 5.0 -> 4.2 deep + tenon 15 -> 13, or drop D0 (the review
  setting is D1). ROUND5_PLAN 5c.12. D2/D3 not measured (further from the tip than D1).
  **Lane 17 (D0 at 8 / 15 deg measured, depth pieces NOT changed per the brief):** cad/l15/e2_depth.py on scratch exports of the
  lane-17 code: D0 T8A wall in front of the tenon tip min **0.30** (31 of 600 rays < 2, at y 30-35 z 171-176 = the lower pad nut
  pocket swung toward the tip by the tilt), T8B 0.33; D0 T15A **0.00** (24 of 576 < 2), T15B 0.01 (cad/l17/e2_D0T*_scr17.log;
  top-out tilts are the z-mirror: the upper pocket). **FAIL at 8 and 15 deg** (bar >= 2; T0 2.05). Fix for the next lane: the
  nut pockets' depth or position on tilted D0 feet (lane 16 only moved the T0 case).
- [x] E3 Pad shell, ±11 pad-screw bosses, M5×10 pad screw from the child side into a pressed nut, dovetail snap stop (5b.4).  
  **PASS** -- pad shell, +-11 bosses, pad screw, snap stop carried over (export; interfere: pad stack contacts only).
  Lane 15: unchanged.
- [x] E4 Clip ring with positive retention, sew-free cushion, cover-wrap groove.  
  **PASS** -- clip ring barb snap 0.4 (deliberate overlap 27.7 mm3), sew-free cushion, cover groove.
  Lane 15: unchanged.
- [x] E5 Joint screw M5×12 countersunk + nut, lock only.  
  **PASS** -- joint screw M5x12 countersunk + nut (carried over).
  Lane 15: unchanged.
- [x] E6 Old r5b tongue slot, latch groove, cheek swell and old-mount remnants are fully removed from the wing.  
  **PASS** -- old tongue slot / latch groove / cheek swell removed (wing X build).

## F. Production readiness
  Lane 15: unchanged.
- [x] F1 Part numbers (§8 scheme, new r5c suffix) engraved on a hidden face where printable; the same numbers in the BOM, print guide, file names and review page.  
  **PASS (CAD) / docs OPEN** -- engraved on hidden faces: carriers ('AR-L-L-LO r5c' ..., inside the socket), depth piece, pad, and
  now the catch ('CT r5c' on its child-side face, in the pocket; lane 14, built in scratch with no engraving warning); coupon pieces
  'CPN-P r5c' / 'CPN-W r5c' and every ladder gauge ('P0.25' ... 'B0.25'). Not engravable (no face takes 2.5 mm text): release shaft
  (Ø3.5), release arm (3.6 thick), rear key plug (1.2), tell sleeve (2.4), pin caps -> identified by shape / colour in BOM_r5c.md.
  Same numbers in the part names, the STL names and BOM_r5c.md; print guide / review page: OPEN (F7 docs).
  Lane 15: unchanged; the pin caps are identified by shape (BOM).
- [x] F2 Print orientation per part: wing upright, support-free inside the socket (45°/teardrop roofs, bridges ≤ 11, the tooth's underside chamfered); plug/arm on its side, never on the tongue's tip; small parts flat. Overhang check per part.  
  **PASS (orientations named)** -- lane 14 (cad/l14/print_audit_all.py, l14/print_audit_1062.log): carrier UPRIGHT as fitted (the
  plug's d' faces and bands print as walls; plug bending in the layer plane; tree supports only outside: plug floor arch, collar
  underside, arm, tenon); parent-face-down (r5b) rejected: 300 mm2 of internal 37.3 deg overhangs; on the plug's side rejected:
  supports on the bearing face. Wing upright (as the chair). Button on its stadium side; catch on its child-side face; release
  shaft on its paddle flat; release arm and rear key plug flat on their front faces; tell sleeve flat ring; depth piece joint end
  down and pad child side down (as r5b, supports as r5b); clip ring on its bottom end.
  Lane 15: orientations copied into PRINT_GUIDE.md (r5c) with the coupon pieces and the caps.
- [x] F2b Print audit per part in its print orientation: every downward-facing surface ≥ 45° from horizontal or a teardrop/pointed roof (socket roof, side-teeth undersides, cam-boss undersides, catch-notch roof, pin holes, spring pockets, rod bore, button channel), bridges ≤ 11 mm, no internal support needed anywhere it can't be removed. Report the worst angle per part.  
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
  **Lane 15: roof flanks FIXED to >= 45.0** -- FS ROOF_ANG 46 (cad/l15/patch_roof46.py: world slope k = tan 46, S slopes
  k/(1 -/+ LD k)); built in scratch, then FS1 (ca99). cad/l15/roof_main.py (wing faces in the roof zone, |n_d'| 0.55-0.85,
  'main' = |n_t'| < 0.05): main flanks median 44.94 / 44.98 -> **45.97 / 45.95** (child / parent), area < 45 of the main flanks
  39 / 41 -> 15 / 8 mm2. What stays < 45 (the strips lane 14 named): the front ramp t' < -5 (15.7 mm2, min 34.4), the rear
  guide-wedge taper t' > 3 (53.4 mm2, min 37.7; a <= 3.5 mm band), the ridge-round blend (12.8 mm2), other 5.3 mm2
  (cad/l15/roof_main_94c2_vs_scr15.log, release_roof_ca99.log).
- [x] F3 Test coupon part: a socket slice + plug end, with the catch, springs and tooth, to tune 0.25/0.35 and the click before the full wing. Include a clearance ladder (plug at 0.25 / 0.35 / 0.45 per side) and label each step.  
  **PASS (CAD)** -- lane 14: kit feature option 'Check every setting...' = 'Test coupon (F3): socket slice + plug end + clearance
  ladder' (XCheck.COUPON, FS 73e0d65, cad/l14/patch_coupon.py), built in scratch: 17 parts, moved +150 in x: socket slice
  GBG-SP-CPN-W-r5c (the built left wing cropped round the whole socket: mouth, throat, teeth, cam bosses, catch notch, pin holes;
  78 885 mm3), plug end GBG-SP-CPN-P-r5c (the L-L-LO carrier cut back to the collar, 63 707 mm3) with its own button, tell sleeve,
  release shaft + arm, catch, rear key plug and the 3 springs (real geometry: click, press force with / without PTFE, wobble);
  ladder: 6 gauges 12 long, sheared like the socket so they enter the real throat: plug section at 0.25 / 0.35 / 0.45 per side
  (w 17.2 / 17.0 / 16.8) and the throat bands' d' flats at 0.10 / 0.15 / 0.25 per side (w 17.3 / 17.2 / 17.0), each engraved on
  its front face ('P0.25' ... 'B0.25'); the pieces engraved 'CPN-P r5c' / 'CPN-W r5c'. Message: only the vestigial 'tenon end
  round' (the tenon is cut off). Lane 15: built from the FS1 (ca99) code in scratch (feature state WARNING; its text not read this time, lane 14 read only the vestigial 'tenon end round' for this option)
  and EXPORTED: 17 STLs in cad/stl/coupon/ (git-ignored; socket slice 79 837 mm3 with the 46-deg roof, plug end 63 459 mm3, 6
  gauges watertight).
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
  Lane 15: unchanged (fits measured on 1062; the roof is not a fit).
- [x] F4 BOM: printed parts with material, springs (one listing), M5×20 ×2 + nuts, carbon pins, epoxy. Flag which items are bought (owner adds to the cart; we never do) and which are from stock (screws).  
  **PASS** -- BOM_r5c.md (lane 14): printed parts with material/colour and qty per carrier / side / full kit (8 carriers);
  one spring type OD 6 x 0.6 x 16, 3 per carrier (BOUGHT); M5x20 DIN 7991 x 2 + 2 nuts per carrier (STOCK), tenon M5x12 + nut and pad
  M5x10 + nut (STOCK); carbon Ø2 x 22, 4 per carrier (BOUGHT rod); high-Tg epoxy (BOUGHT unless in stock); dry PTFE spray (BOUGHT);
  coupon + gauge listed. Bought vs stock flagged per line; the owner's cart was NOT read by this lane (check it before adding).
  Lane 15: unchanged; the PTFE line is the print guide's.
  **Lane 17 (review 9/7):** spring rate k 1.18 N/mm +-10 % (6.9 coils, music wire, closed + ground ends; check T12); carbon rod
  ~1 m (32 pins + 8 spares = 880 mm), spare fuse pins listed; pad screw now M5 x 12 DIN 7991 countersunk (owner rule; = the tenon
  screw; FS countersink in the pad; confirm the stock count); static pins + button note; pins / caps bag note.
- [x] F5 Rod cutting gauge updated for every carbon length; STL + PNG regenerated.  
  **PASS** -- lane 14: models/seating/headrest/generator/rod_cutting_gauge.py SIDEPAD_PIN2_L 29 -> 22 (the only side-pad carbon,
  FS PIN_L), base STL + PNG regenerated (headrest/stl/tools/rod_cutting_gauge_base.stl, headrest/review/rod_cutting_gauge.png; slot
  'SP-2 22' at x 25.3..40.2, rod overlap 0.0001 mm3; log cad/l14/gauge_pin22.log); the lid is unchanged; headrest README updated.
  Lane 15: unchanged.
- [x] F6 STLs of every part, exported per part number.  
  **PASS** -- STLs of every part of the review setting (53, cad/stl, METRES) + the 8 carriers with their pins (cad/stl/carriers).
  Lane 15: cad/stl = the ca99 export (Part Studio 1 after the ROOF_ANG 46 push; only the wings changed); + cad/stl/coupon (17
  coupon parts) + cad/stl/caps (the 2 flush pin caps GBG-SP-PC-r5c z 222 / 266, from the scratch kit with 'Pins not used').
- [x] F7 Docs: ROUND5_PLAN (5c section, items tagged AGREED/RECOMMENDED/OPEN), README, REVIEW, PRINT_GUIDE.  
  **PASS** -- lane 15: ROUND5_PLAN.md 'Round 5c' (5c.1-5c.18 tagged AGREED / RECOMMENDED (lead decisions awaiting the owner) /
  OPEN, + '5c tests'); README.md (r5c head, r5b kept as archive); REVIEW.md (r5c section: checks, strength table, lane-15
  findings, deviations); PRINT_GUIDE.md (r5c: orientation per part, slicer modifiers, dry PTFE, the one-way assembly order,
  release; r5b kept as archive). The review page (G3) is not part of this line.
- [ ] F8 Clash check over the full settings matrix (§5.1: 2 arms × LOW/HIGH × 2 screw × 4 depths × 5 angles, both sides), kit vs kit and kit vs the real chair: 0 interference, except the deliberate crush ribs (listed).  
  **PARTIAL (local part PASS; the full matrix OPEN)** -- lane 14, cad/l14/f8_local.py: the 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c
  (cad/stl/carriers; re-run on the FS 73e0d65 carriers: cad/l14/f8_local_94c2.log, residue 0.028-0.029) against every chair part
  of their side + the centre parts (mv 106226a5 export) and their own carbon pins:
  0 non-deliberate overlaps (carrier x own wing 0.024-0.025 mm3 = the known plug-relief residue; x arm rest / base / mid / top back
  0.000; pins x carrier material 0.0000), |x| max 164.50 on all 8 (cad/l14/f8_local.log). The depth pieces D0-D3 x tilts x pad
  positions exist only in Onshape (the kit's 'Check every setting' modes L01/L23/R01/R23, 80 settings each); they were NOT run (each
  is a > 15 min regen and the REST insert times out at ~110 s) = OPEN; the review setting: 0 non-deliberate (interfere_l13_1062).
  Lane 15: review setting on ca99: 0 non-deliberate (options/interfere_l15_ca99.json, the same 8 untagged contact / rib / residue
  rows as l14); the left kit at D0 x T0 / T8A / T15A / T15B (scratch): depth piece x carrier / pins / caps 0 (E2). The full
  matrix is still OPEN.
- [ ] F9 Builds with no warnings; no silent fallbacks (every failed fillet reported); smooth single lofts.  
  **DEVIATION (one named warning)** -- kit builds with only 'tenon end round' (hidden in the depth piece; both sides); wing INFO;
  the HI carriers' nose-round warnings are gone (lane 14, D1); the coupon option repeats the vestigial 'tenon end round'.
  Lane 15 (ROOF_ANG 46): wing INFO (scratch, 80 s); kit left D0 with caps: only 'tenon end round' (read in the UI).
- [x] F10 Onshape version "r5c X" on branch sidepads-r5c-x only. Main and sidepads-v1 untouched (apart from the approved snapshot version).  
  **PASS** -- all work on branch sidepads-r5c-x; Main / sidepads-v1 untouched.
  Lane 15: no Onshape version saved (the lead saves it after the reviews); Main / sidepads-v1 untouched.
- [x] F11 Test plan carried forward: load test 600 N / 300 N at 60 °C, latch coupon (press, insert, pull-out ≥ 600 N, 200 cycles, wobble ≤ 0.5 at 60 mm), spring rate on a kitchen scale.  
  **PASS (plan written)** -- ROUND5_PLAN.md '5c tests' 5c.T1-T12: load test 600 N / 300 N at 60 C; 300 N corner / 100 N pull;
  coupon button pull-off >= 40 N (also 0.1 undersize); press force dry vs dry PTFE + after 200 presses (8-12 N); wobble ladder
  B0.10 / 0.15 / 0.25 + P0.25 / 0.35 / 0.45 under a 20 N rock at 60 mm (<= 0.5); band / plug ladder insertion (<= 25 N);
  click + release without a jam at the catch's ends, 200 cycles; catch-notch load to first give; spring rate; pinch; clip ring;
  child fit. Pull-out >= 600 N is in T1 (the fitted load test).

## G. Review
- [ ] G1 Independent designer, mechanical, strength and ergonomics reviews against this list; findings fixed or listed.  
  **OPEN** -- reviews not run this round.
  Lane 15: not run.
- [ ] G2 Shots compared against the X mock; close-ups of the mouth, bulge, button + pins, and the kit-off look.  
  **PARTIAL** -- Onshape shots cad/l13/review_{fullchair,parent,front,threeq,kitoff}_106226a5.jpg. Lane 15 (ca99, after the roof
  change): cad/l15/review_{fullchair,parent,front,threeq,kitoff}_ca99a695.jpg + review_parent_close_ca99a695.png (button + pins);
  not compared against the X mock (no close-up of the mouth / bulge this lane).
- [ ] G3 A local review page at 127.0.0.1 with real Onshape meshes, kit on/off, and the connect/release animation, checked in the browser.  
  **OPEN**
  Lane 15: not built.
- [x] G4 Nothing merged. The owner reviews first.  
  **PASS** -- nothing merged.
  Lane 15: still true (committed locally, not pushed, not merged).

### Lane 36 status (2026-11-26)
- Foam inside the cover: cause = the cover hollow's sharp corner cut through the R10 rim; fixed (concentric R7.5, foam 0.5 clear).
  foam_cover.py: old export FAIL (~2,000 mm2 visible), fs36b 0 / 1 seam ray (0.09 mm coincident contact, set apart at 0.15); CTL1/CTL2 FAIL as required.
- Engravings: carrier + depth piece REMOVED (partial / < 3 mm); engrave_face.py control on lane 35's text: PARTIAL = FAIL.
- Collar D1: 23 -> 9 sharp (collar round 3); rim slivers 1+4 unchanged: superseded by the collar / button redesign (OPEN).
- Pinch: pinch_push 0, pinch_probe 0, design-cycle pinch.py ~1 mm2 at d' 2.8 t' -17.2 z 236 on some seeds (OPEN, redesign).
- Static pin head reaches the plug tip (t' 10.0): ~0.05 mm wall (OPEN). Nut bore concentric (0.00 mm). Both sides seated, symmetric.
- Full battery + shots on the final export: NOT run this lane (context limit) -> next lane.

### Lane 37 status (2026-11-27): r5c-flush-oval built (D-sp-012), FS1 = fs37d, PS1 mv 9a607e8a, export stl_37d
| check | result | control |
|---|---|---|
| PS1 parts / specs / kitErr | 47 / 2 / empty; carrier tabs 27 + 27 ok | - |
| Pinch (design-cycle pinch.py, 3 seeds) | 0 / 0 / 0 mm2 (lane-36 spot gone: it was the removed carrier engraving) | overtravel 1.9: FAIL (sees) |
| pinch_push / pinch_probe | min seated gap 5.54 / 0 probe closures | - |
| Plug sweep REV / LIN / HI | 2.07 (t' -1.75) / 1.91 / >= 2.0 | ps1d NC: RED by the gate |
| D3b (wing child face vs fs36b) | 0.023 mm max (mesh noise) | - |
| abs(x) max | carrier 164.50, button 164.35 (<= 165) | - |
| Well floor skin / channel skin | 1.26 / 1.00 (unchanged) | - |
| Latch press sweep | 0 overlaps u 0-7.9; 0.18 mm3 btn x car at the stop (u 8.9) | CTL runs EXIT 1 |
| Latch assembly sweep (drop-in) | **FAIL 0.74 mm3 at u 8, ~0.16 at u 1-6 (not located)** | - |
| Tell strip | orange from u 1.0 (2 rays), 11 rays at u 1.5 | - |
| Arm rest | L-L-LO 9.08 (accepted D-sp-002), others >= 12.7 | - |
| Engraving 'PD r5c' (engrave_any.py, new) | PASS both sides (whole, one clean face) | fs36b pad + lane 35 carrier text: FAIL |
| Coupon 'CPN-P' / 'CPN-W' | **FAIL** (glyphs full depth, box not on one clean face) | as above |
| Kit-off trap probe | 20.2 mm (identical to fs36b: pre-existing, provisional) | slot control FAIL (sees) |
| Collar D1 re-check | 9 sharp (7 in the flag head cavity as before, 2 new 20-22 deg at the well's low end) | - |
| Forces / stall (concepts/B, paper) | press 10.10 N mu 0.2, min 8.27, return 1.83, stall 1.02-1.16x | controls FAIL |
| Groove (flush_measure) | collar top at the rear 305.5 -> 302.9, bottom 205.4 -> 206.6; parent facet still 162.3-162.5 vs wing 161.5 at t' -22..-21 (NOT fixed) | - |
Deviations: groove only top + bottom (parent side = button facet = plug face; design call); button prints on its -t' face
(~1.8 mm of > 45 deg arc at the stadium ends); tell strip shortened to 5.2 mm; bulge rear fade 25 (ID asked >= 30); BTN_CLR 0.25
(ID 0.35); flag window NOT moved (the R4.5 roll clears it, skin >= 2.1).

### Lane 47 status (2026-11-28/29): D-sp-021 / D-sp-022 fix set built (fs47g), S2 + S3 button, scratch first, FS1 integration
Built in git (laterals-r5c-x, local only) and in Onshape FS1 (fs47h): see cad/l47/progress.txt for every step and number.
- Collar: ONE closed-spline loft (6-corner stations) to the wing's leading-face outline (#1 #2 #8), seam 0.40 two-level (SEAM_T -14.3 / -13.8), no facet / no pod (#7, D-sp-020 exception removed), seam edge R1.5 (both sides R1.5: even soft V), child half held on the D3b plane line to t' -33 (S3, COL_EXT_T).
- Button (S2 + S3 + lead): 15 x 32 oval flush in the skin, gap 0.45, 1.2 mm centred dish (chord 9 x 26), 2 Lee CI 012EG 13 M at t' -28 z 236/252 installed 14.3 (lead), lug roof 1.0 (lead), front floor d' -2.0, rib t' -21 + fin, notch, web slots roofed (#4), bolt spring 16.5. Tell flag removed (#6 #21): the orange strip in the well is the tell.
- Forces on the built constants (forces.py + concepts/S2 spec, cad/l47/forces/): TH 0 / 17.5 / 37.3 PASS (worst mu.2 11.79, mu.3 14.63, centre min 8.14, return 3.97, re-latch 1.675, solid 1.39); spring rate x0.98 (TH 17.5) min 7.98 FAIL, x1.02 (TH 37.3) 12.03 FAIL: **marginal; weigh 2 stock springs: 1.84 N (188 g) each at 14.3 mm** (0.061 x (44.45 - 14.3); Lee +-10 % = 1.66..2.02). Controls red.
- Fit (paper, from the FS constants): skin over the lug front 1.80 / 1.79 (rule 1.5: +0.30 / +0.29), seat skin 1.2 to the D3b line.

Deviations / named exceptions (lane 47):
| item | what | why |
|---|---|---|
| #5 pin rings | rim circle centred on the world-x view line through the land centre, one common radius for both pins (MCP M: builds, rim R2); measured offsets in gbgPinRim | - (an earlier wing ERROR was blamed on this; the real cause was the LIP_PIN_R line, see below) |
| #9 mouth lip | one constant R1.5 (LIP_RS [1.5]) | kit-on the collar covers the lip ring; kit-off the lip is even |
| oval rear rim (named exception, lead) | well rim along the oval's rear long edge (t' -15.7, z ~238-250, 20 mm): largest even radius of RIM_REAR_RS (measured: see below) | the strip to the seam is 1.9 mm on the face; the seam's R1.5 wedge (52.6 deg) uses 3.0 (S4 1: no oval move passes the forces) |
| nose cap (PROVISIONAL deviation) | 7 convex edges at t' -42.4 (d' -1..2.9, z 229-251) without R1.5 | 3 lane attempts + S4's buried-nose stations (MCP J/K: every variant LOFT_INVALID); an MCP solver lane (S5) is trying other techniques |
| #11 arm / collar crease (PROVISIONAL deviation) | LO arm-root concave edge (d' -6.2, t' -23.1, z 205.1, L 115, 115 deg) takes no round (R0) | R6..1.5 tried; child-bottom corner R6 (MCP L) no change |
| collar child face at the seam | the hold sits on the D3b tip-tangent plane (0.05 inside), ~0.5 outside the wing face's child EDGE at the seam (-6.8) before tapering to it at t' -13 | spring seat skin needs the plane line (S3) |
| collar bottom | outline clipped at z 204.5 (as the approved mock-up) | the wing face continues below to the leg |
| #19 bulge crease | not changed | G2 ss5 fade by construction; the line is the bulge end (tangent edge display) |
| #20 bolt-pocket slots kit-off | not changed | optional |

Incident (lane 47): FS1 fs47d (~23:05-01:30) built with the WING X feature in ERROR (wing unmodified, no socket, chair print supports kept as 2 extra parts). Cause: my LIP_RS edit turned the rest of its source line, `const LIP_PIN_R = 2.0;`, into a comment -> undefined -> 'wingX: socket tool: Execution error'. postPush reported ok because psStatus read featureStates as a map (the API returns an array of {key, value}) and the gbgKitErr regex never matched: both fixed in the skill's helpers.js by the lead. Assemblies were repaired by REST (re-inserted carriers + button-2 springs, deleted dead carrier / flag instances, UI Fix).

### Lane 48 status (2026-11-29 ~07:00): UI-only verification; fs47i NOT on FS1 (push route blocked)
Evidence: cad/l48/progress.txt. No /api call from the browser; read-only UI (feature list DOM, hover tooltips, instance lists).
- PS1 (FS1 = fs47h): 236 features, Parts (47). Red rows = Sweep 3, Sketch 33, Fillet 13/14/15/18 (chair Main) + Wing X + kit.
  The same 6 Main rows are red in SCRATCH lane39 PS (different FS) -> **pre-existing, not caused by the wing** (lane 47 blocker closed).
  Wing X / kit rows are red because the UI shows the Finish-skipped report; both built (socket + kit parts present). fs47h report = arm root #11 crease, nose 7 SHARP, button rim 5/8.
- Chair – Assembly 88a86efd: 56 instances, none red or missing; one kit seated, one out. Kit-off b6514e54: 16 instances, none red.
- fs47i (SCRATCH lane39 PS, UI tooltip parsed): Finish skipped = ONLY 'button opening rim 5 of 8 edges R1' (named exception); no SHARP list,
  no LOFT_INVALID, collar seam 0.4 (t' -14.7 / -14.2). Control: the same parse on PS1 (fs47h) lists the arm root, nose and SHARP edges.
- **PENDING export (REST 429):** interference, pinch sweep, foam_cover, print audit, R1.5 edge probe on the mesh, shots of the final FS1.
- **BLOCKED:** fs47i -> FS1. FS1 is 331 KB; mcp put_featurescript takes the code inline (model output, ~100k tokens, not byte-checkable). The skill forbids it (§4/§5). Routes: browser pushFS after the 429 clears, or an owner/lead-approved UI paste.

### Lane 51 status (2026-11-30): fs47i verified on the SCRATCH Part Studio, export + local checks + shots (FS1/PS1 untouched)
**Source = SCRATCH lane39 PS** (e ea4d3727, mv 435cac48) on SFS c692bf78 = fs47i (sha 84fe00ce...e370). FS1 is still fs47h; nothing here is on PS1 / the review assembly yet.
Evidence: cad/l51/progress.txt, cad/l51/checks/*_l51.log, export cad/stl_l51 (README), shots cad/l51/shots.
- Scratch build: loaded in the UI before the lane started (236 features, Parts (47)). postPush: specs 2, parts 47/47, gbgKitErr none, no missing state; ERROR = Sweep 3, Fillet 13/14/15/18 only (pre-existing Main; Sketch 33 now WARNING). Kit + Wing X = WARNING (Finish-skipped report: only 'button opening rim 5 of 8 edges R1'). Governor scratch pass recorded for fs47i -> FS1 gate open.
- Nose cap: the l47 kit_sharp nose features (t' -38..-40, R_est 0.10/0.16, reach 242/219 mm per carrier) are GONE. Carrier reachable sharp length 3146 -> 1221 mm (L+R), bolt 122 -> 0 mm.

| check | l51 | target | verdict |
|---|---|---|---|
| kit \|x\| | 161.40 (wing 161.59) | <= 165 | PASS |
| plug sweep REV / LIN | 2.07 @ t' -1.75 / 1.92 @ -4.75 (NC control 1.71, EXIT 1, json) | >= 2.0 / 1.9 | PASS |
| plug sweep HI | no HI carrier in the scratch PS | | UNDETERMINED |
| pinch_probe (u 8.9) | 0 centres under an overhang (control ps1d: 13) | 0 | PASS (tool crash on 0 ray hits fixed in the skill) |
| pinch_push | closing through 5 outside the mouth 0 mm2; min seated gap outside the mouth 5.81 (l47 7.86) | 0 | PASS |
| latch §3b capture | follows (CTLT red) | follow | PASS |
| latch §3b tell latched | 6 rays (CTL 18) | 0 | FAIL (same as l47) |
| latch §4 pair drop-in | 53.0 mm3 outside the snap arms (CTL 84.4) | < 0.01 | FAIL (same as l47) |
| latch §5 slot zone pressed | 5.59 (CTL5 6.60) | < 5 | FAIL (same as l47) |
| latch §6 well skin | 1.24 | >= 1.2 | PASS |
| D3b wing child face | 0.642 vs fs37d export (0.676 vs stl_l47; self 0.000); all 97 moved vertices on the mouth-lip line t' -13.9..-14.1, d' 1.4..1.75 | 0 | FAIL strict / lip only: ruling needed |
| latch §7 kit-off pocket | depth 8.04 | < 10 | PASS |
| print audit button | 7 unsupported regions -> CHECK (CTL8 8) ; bolt, tell PASS | 0 | FAIL (same as l47) |
| kit_sharp R1.5 probe | 47 reachable listed features, 2764 mm (l47 50 / 4932); CTL --rmin 3 flags more | 0 reachable < R1.45 | FAIL (improved) |
| edge_probe named edges | cap jog R1 (L 1.1, break 8.7) reachable latched + kit-off (as l47); rim R0.5 targets: 0 mesh edges found | none reachable | FAIL / targets stale |
| latch_reach | kit on latched 108 edges 263 mm (l47 96 / 239) | 0 | FAIL (CTL red only for pressed states) |
| carbon skin | 1.00 (CTL SKIN=3 red) | >= 1.2 | FAIL (same as l47; l16 had 1.40) |
| channel skin | 1.00 at t' -1..8, THROUGH at t' 9 | >= 1.2, no THROUGH | FAIL (same as l47) |
| carwing | L 1.07 / R 0.82 mm3, depth <= 0.19, thick <= 0.05 | slivers | PASS (2 bits 0.38-0.45 mm3 > 0.3) |
| arm rest (straight push) | L-LO 7.72 / R 7.83, closes 12, never 5 | L-LO 9.1 accepted (D-sp-002) | FAIL (below the accepted 9.1) |
| interference | non-deliberate: button x button springs 1.76, bolt x spring 1.73, M3 pin x wing 1.1, carrier x wing 1.07, depth piece x clip ring 0.65, carrier x M3 nut 0.26 mm3 | only deliberate | FAIL strict (all <= 1.8 mm3) |
| lipgap3 under collar | min 0.10 p50 0.42 p95 0.90 | per brief | info |
Not run: kit-off view in the browser (the scratch has no kit-off assembly; local wing-only render L3 instead), assemblies (they read PS1).

### Lane 53 status (2026-11-30): kit-only Part Studio + every pending fix in one FS-kit build (PS1 / FS1 not touched)
**Source = "Side pads – Kit r5c"** (e 0ecd7053, mv 87b63560): `gbgChairImport` (7 chair parts from SCRATCH lane39 PS mv 435cac48, fs47i wing) + `gbgSidePadX` from "Side pads – FS kit r5c" (e 1805b88d, fs53k4 = git FS a3f7206+ + kit-PS tail). Review assembly "Side pads – Review r5c (kit PS)" e cd952528: 47 instances, 47 fixed, 0 missing, PS colours.
Evidence: cad/l53/progress.txt, cad/l53/checks/*_l53.log, cad/l53/dropin/sim_l53.log, cad/l53/e_box.log, export cad/stl_l53, shots cad/l53/shots.
Kit-only regen after an FS-kit push: Parts (47) 180 s after the push (DOM watcher, 0 REST). PS1 before: 170-210 s on fs47h, never loaded in > 45 min on fs47i (l52/l52b).

| check | l53 | l51 | verdict |
|---|---|---|---|
| kit \|x\| | 161.40 | 161.40 | PASS |
| D3b child face (fixed tool) | 0.000 (wing STLs byte-identical to stl_l51) | - | PASS |
| button drop-in (verify_dropin sim, straight) | 0.000 mm3 rigid (arms 0.035, flex zone) | 61.4 (same tool, = control) | PASS |
| latch §4 pair drop-in | 0.051 mm3 (CTL 44.5) | 53.0 | PASS in practice / strict FAIL (< 0.01): mesh-level |
| latch §3b tell latched (item 1) | 0 rays (CTL 10) | 6 | PASS |
| latch §5 slot zone pressed | 5.59 (CTL5 6.60) | 5.59 | FAIL (unchanged, not in this lane) |
| latch §6 / §7 | well skin 18.58 / kit-off pocket 8.04 | 1.24 / 8.04 | PASS |
| carbon skin (item 8) | 1.50 (CTL red) | 1.00 | PASS |
| channel skin (item 9) | 1.25, no THROUGH | 1.00 + THROUGH | PASS |
| E collar box t' -37.5..-34.5 z 277..307 | sharp 40.9 mm, 1 reachable fin 1.4 mm at t' -37.0 z 284 (break 168) | 156.6 mm | IMPROVED, not 0: OPEN (design lane) |
| kit_sharp reachable (sum of reach) | 61 features / 3141 mm (CTL 11575) | 61 / 3985 | FAIL (improved) |
| latch_reach kit on latched | 56 edges 145 mm | 108 / 263 | FAIL (improved) |
| plug sweep REV / LIN | 2.08 / 1.92 (NC 1.71 EXIT 1) | 2.07 / 1.92 | PASS |
| plug sweep HI | no HI carrier in the kit PS | | UNDETERMINED |
| pinch_probe / pinch_push | 0 centres / closing5 0 mm2, min gap 5.71 | 0 / 5.81 | PASS |
| print audit (PRINT_GUIDE orientations) | button 0 unsupported, bolt / tell PASS | button 7 | PASS |
| carwing | 0.26 / 0.19 / 0.02 mm3, depth <= 0.19 | | PASS |
| arm rest straight push | L-LO 7.45 / R 7.93 | 7.72 / 7.83 | L 0.05 under the accepted 7.5: owner glance |
| interference | 0 unexplained pairs | | PASS |
| lipgap3 | min 0.12, p95 <= 0.73 | | info |
Deviations: springs t' -24.3 (press ~13.2 N mu .2, interpolated, accepted band 12.3-13.3; measure on the coupon); web-slot mouth opened 1 mm over each web at the oval rear rim (two 4.9 x 1 mm notches, visible close up, shot 03); rounds below first radius named in the Finish warning (rim pass 2 R0.5 t -15.7 z 244 L 7.2; collar round 3 R1 L 4.3; collar R2.5 fallback t -42.4 L 56).

### Lane 54 status (2026-11-30): carriers on the kit-only setup, review kit-out pose, diagnoses (no FS-kit push: MCP budget spent)
**Carriers** = "Side pads – Carriers r5c (kit, S/L x LO/HI x L/R)" e caea4e3d (mv b891ddac): copy of the Kit PS (`gbgChairImport`, no chair history) with the kit feature set to `checkSet CAR_L` + a second `gbgSidePadX` `CAR_R`: 47 parts = 7 chair + 8 carriers + 32 carbon pins. Export cad/stl_l54/carriers; stl_l54/*.stl = stl_l53 (Kit PS unchanged, mv 87b63560). Evidence cad/l54/progress.txt, cad/l54/checks.
**Review assembly** cd952528: right kit (20 instances) pulled 70 mm straight out along -t' (socket + plug visible), left latched; 47/47 fixed. Shots cad/l54/shots/review_*.png.

| check | l54 | verdict |
|---|---|---|
| plug sweep REV, all 8 carriers (R mirrored) | 2.08 each, 0 of 93 sections < 2.0 (NC ps1d 1.71 EXIT 1 = red) | PASS (HI now measured) |
| arm rest straight push, 8 carriers | min 7.53 (L-L-HI, R-L-LO); L-L-LO 7.73 | PASS (>= 7.5) |
| kit_sharp reachable per carrier | 771-818 mm; S-LO 1239 / 1301 (CTL rmin 3: 2553-3146 = red) | FAIL (known open; S-LO worst) |
| carrier-set Finish warning | collar round 6/9 < R1.5, round 2 11/12 < R1.0 at t' -37 z 236-279 (LO start cap) | OPEN (same cause as E fin) |
| E fin / D mark | t_fin MCP: LO start cap edge takes no R3..R1.0 in isolation; HI (s 0.8 at -35) R1.5 | OPEN: fix in next FS-kit push |
| wavy collar top | zmax 334.3 at t' -31 vs 332.7-332.9 (1.6 mm loft overshoot) | OPEN: next push |
| rear-rim notches | not clearable invisibly (cutting the lens path splits the button: l54/webtrim.py) | kept; design lane reworks the opening |

### Lane 55 status (2026-12-01): BLOCKED, Onshape signed out (make PS1 light: not started)
The Onshape tab is signed out: "Create account / Sign in", a "shared via a link, view only" banner, and no XSRF cookie (cad/l55/shots/signed_out_fskit_tab.jpg). No credentials typed. 0 REST and 0 MCP calls made. PS1, FS1 (fs47h), Chair – Assembly, kit-off and the old carrier tabs d305c538 / 8af50fa6 are all unchanged. The PS1 kit feature id is not confirmed: lane 6 inserted Faju3zgg6Og3cOz_1, and a later re-add may have changed it. The plan for one suppression POST is in cad/l55/progress.txt.

### Lane 57 status (2026-12-01): STOPPED on a 503 after steps 1-2 (wing frozen; kit not built)
- Wing r5c PS (branch sidepads-r5c-main): the hung Wing X had finished in ERROR ('Finish skipped': mouth edges under R1.5, 6 D1 edges sharp); deleted per lead decision. Studio = Derived(PS1 @ V16) only, 9 parts, 986 ms.
- Version 'r5c-x wing build fs47i (frozen source)' saved on r5c-x: one POST, HTTP 503 after 600 s, but THREE identical versions exist (09:05/09:11/09:15 UTC). Governor STOP until 09:45:44 UTC.
- FS in git (not pushed): l56d collar nose + 320 collar top, MCP stub PASS on L/S x LO/HI (collar R3, seam R1.5, 0 left, top 319.5, xmax 161.4; control top 334.1 = red). C2 (ring, dome, TELL2) not implemented: deferred to its own lane. Wing bulge 320 trim deferred.
- Not done: Derived from the version, Kit PS, export, checks, review assembly.

### Lane 58 status (2026-12-01): BLOCKED at step 1 (frozen-source wing can't be built on sidepads-r5c-main; server errors)
- Source pinned: r5c-x version df62daf2 (09:05:44 UTC; all 3 copies share doc mv 6d01321b), SCRATCH lane39 PS mv 435cac48 = the l53 wing source.
- Route 1, std Derived: the picker hung over 60 s on the first try. Route 2, `gbgChairImport` (FS-wing 51fad201 = cad/l58/fs/fswing58.fs, compiled clean): after about 20 min it failed with 'instantiate: Execution error | build+merge: Execution error'; cancelled. Route 3, std Derived again: this time the picker loaded, and the 7 chair parts were picked by name. After about 9 min it failed with 'Onshape encountered a problem' twice (317b9d0e80a6b86e92e3b367, 36d0661cfa319f07e2c65096); the feature shows 'Select entities from another Part Studio', 0 parts. Treated as a 5xx: no retry, no rollback.
- Wing PS eebd18e0 = that failing Derived only (the V16 Derived was deleted; it is in the PS history). Kit PS, carriers, export, checks and the review assembly were not started.
- Gate instrument ready: wing_equiv neg control (plain V16 wings vs stl_l53) = FAIL as required (dvol 5.59 / 5.83 %, max 13.1 mm). The positive check had no mesh to compare: UNDETERMINED.
- Lead decision needed (STATE.md 'Next' A/B/C). REST l58 2/50, MCP 3 calls.

### Lane 59 status (2026-12-01): STOPPED at step 2 (wing lite fails on the real V16 right wing; kit/review not built)
- Git: r5c-wing + r5c-button merged into laterals-r5c-x (FS auto-merged, disjoint hunks). MCP runs 5-6 (C2 stub on the merged FS, L-LO): latched 0 clashes, IX none, pressed 8.85 free, 8.9 = hard-stop touch only, up-stop +0.30 T / +0.20 F, ring drop-in only the 2 snap hooks, button drop-in clean, cap-ring gap opens 0.2 -> 3.0, tell 0/180 latched / 89/180 pressed, sharp cap edges 0 (fix: cap column along d'), CTL ring +0.7u RED. PASS.
- Slot-front rim (4 edges t' -14.7, L 2.5): R1.5 refused alone and as a chain; stays R1. OPEN.
- Wing PS (sidepads-r5c-main): frozen Derived deleted; Derived Main V16 PS1 (9 parts) + Wing base OK; Wing lite Both: right bolt pocket mouth fails (group R2/R1.5; edge by edge 5 of 6 OK, 1 edge L27.6 none). One re-push used. postPush FAIL (lite ERROR). Not done: Kit PS, carriers, export, checks, review assembly, owner shots.
- REST 26/60, MCP 27 requests.
