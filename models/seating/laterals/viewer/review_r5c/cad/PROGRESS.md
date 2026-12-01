# Round 5c X (closed exhaust socket): CAD progress log

Lane: CAD team lead, branch `laterals-r5c-x` (worktree ~/gbg-wt/r5c-x), base laterals-v1 @ aed84ab.
Onshape: doc 3dffc9f60676d33d64824a88, branch `sidepads-r5c-x` (to be created from latest sidepads-v1). Browser only, no MCP.
Spec: viewer/exhaust/ (index.html, gen_xi.py, xi_strength.py, xi.json, check_features.py) @ aed84ab; spec changes (a) springs, (b) M5 pins, (c) print rules pending a mock commit.

## Status
| Step | What | State |
|---|---|---|
| 0 | Progress file, read spec + r5/r5b PROGRESS | done |
| 1 | FS fork gbg_sidepad_r5c.fs: socket, plug, cams, hook/ledge, catch | todo |
| 2 | Onshape branch sidepads-r5c-x, paste FS, build | BLOCKED: browser logged out of Onshape |
| 3 | Spring pockets + M5 pins (after spec commit) | blocked on mock commit |
| 4 | Coupon part, overhang check | todo |
| 5 | Clash L/R all settings, strength re-run, walls/S1 web | todo |
| 6 | Gauge, docs, STLs + shots, version "r5c X" | todo |

## Log
- 2026-11-22: lane started; progress file written first.
- 2026-11-22: read spec @ aed84ab: exhaust/index.html, gen_xi.py, xi.json, xi_strength.py, check_features.py; r5/r5b log (review_r5/cad/PROGRESS.md).
- 2026-11-22: BLOCKED. Chrome (extension tab group) opened doc 3dffc9f60676d33d64824a88: it loads the sidepads-v1 workspace as
  'This document was shared via a link and is view only', top bar shows 'Create account / Sign in'. Not logged in.
  Per brief: no credentials entered, Onshape work stopped, reported to the epic manager. No Onshape branch created.
- 2026-11-22 (after owner sign-in): doc opens EDITABLE (signed in as the owner, full toolbar, no view-only banner).
- BLOCKED again, on branching: Onshape branches only from a VERSION. Versions & history shows the sidepads-v1 workspace head
  (10:12 PM) with NO version of its own on that branch (it forks from the Main 'V16 Mai...' 1:29 PM node). To branch from the
  latest sidepads-v1 a version has to be saved ON sidepads-v1 first. I opened 'Create version from sidepads-v1' (name typed:
  'sidepads-v1 head (base for sidepads-r5c-x)'); the Create click was DENIED by the permission system (sidepads-v1 must stay
  untouched). Dialog cancelled, nothing created. Options for the manager/owner: (1) approve saving that one snapshot version on
  sidepads-v1 (no geometry change), or (2) the owner saves it, or (3) branch from the older V16 Main node (loses all r5 tabs).
- 2026-11-22 15:20 (owner approval relayed by the manager): version 'sidepads-v1 head (base for sidepads-r5c-x)' saved on
  sidepads-v1 (snapshot only). 15:21 branch 'sidepads-r5c-x' created from it: workspace
  https://cad.onshape.com/documents/3dffc9f60676d33d64824a88/w/87ff4ead6b299bf583000662 . Main / sidepads-v1 otherwise untouched.
- BEAK PATH CHECK (beak_path.py, beak_path.json; mock meshes xi_kit.stl / xi_wing.stl of 2026-11-22 12:19-12:22 in the main
  checkout, mock mid-edit, gen_xi.py uncommitted). Phase A (tilted -15, slid in) the beak hits the socket ceiling at the mouth:
  sh 35: 65 mm3, sh 30: 357, sh 25: 380, sh 20: 284, sh 16: 159 (all of it beak; plug body 0-2 mm3). Beak top along phase A
  rises from z 302.0 (sh 12) to 307.7 (sh 34) against a ceiling at ~300.3: up to ~7 mm too high. The mock's tool only swept the
  sh = 12 pose, so its wing shows no path. Phase B (cam) is clean for the beak. Seated pose: 38 mm3 plug-wing overlap in these
  meshes (not the beak; the mock reports 0, so likely a mid-edit mesh mismatch, to recheck at the mock's commit).
- Fix candidate (beak_fix_tooth.py, beak_fix_tooth.json): no beak; a 13-wide tooth hanging 3-5 mm from the ceiling at t' 3-9,
  the plug top gets the tooth's swept recess. Phase A: 0.0 mm3 at every sh for 3, 4 and 5 mm teeth; phase B overlap starts at
  phi -6 (3 mm) / -7.5 (4 mm) / -10.5 (5 mm) and reaches 108 / 178 / 252 mm3 at the seat = the recess to cut.
- ACCEPTANCE.md (2b236ee, manager) now replaces the done list; my commits are below it on laterals-r5c-x (no rebase needed).
- TOOTH STRENGTH (xt_strength.py -> xt_strength.json, log xt_strength.log; xi_strength.py contact model with the pull-out patch
  moved to the tooth's catching face t' 9, z 300.3-h..300.3; baseline xi_strength.py reproduces 570 / 348 N, hook 190 / 292 N).
  Wing tooth root = a layer plane (wing upright) -> bending across layers. Corner margin vs the 348 N fuse (target >= 2.0):
    w x h      across-layer 20 MPa (assumed 0.5 x 40)   along-layer 40 MPa (method value, optimistic)
    13 x 4     0.89                                     1.77
    13 x 5     1.04                                     2.08
    15 x 4     0.99                                     1.97
    15 x 5     1.14                                     2.27
    17 x 4     1.07                                     2.14
    17 x 5     1.21                                     2.42   (17 = the full socket width: not buildable in the rounded plug top)
  Lean margins are higher (1.31-1.85 / 2.62-3.70). Does NOT reach 2x under an across-layer allowable -> STOP per manager (a).
- Kinematics finding: any rotate-in hook gets its pull-out face from the SWEPT path, not a square face. For the ceiling tooth the
  tooth moves down-forward in the plug frame at ~22 deg at the seat, so the material behind its catching face is swept away:
  straight pull-out rides a ~22 deg incline (normal ~2.7 F, mostly into the ceiling and the plug onto the floor). The mock's
  beak/ledge has the same property (~29 deg). A truly square catch needs the cam to END with a pure rotation (no push).
- OPTION 1 (real wedge contact, xw_strength.py -> xw_strength.json): ceiling tooth on the 22 deg swept flank with friction as a
  tilted normal, mu 0.1/0.2/0.3, 20 MPa across layers. Corner tooth margin 0.92-1.75 x fuse (w15 h5 mu0.1 best 1.75); wing dent
  drops to 1.20-1.29 x first-gives (B2 needs 1.3). FAILS -> option 2 + 3 per the manager's standing decision.
- OPTION 2 + 3 (xs_strength.py -> xs_strength.json): two side teeth on the socket walls (roots along the layers), cam ending with
  pure rotation (flank 25 deg off square at the teeth, escape = rotation, held by the catch). p 3.5 x hz 10 x Lt 8 at z 283:
  corner teeth 3.29-3.33 x fuse, catch 2.04-2.05 x, plug 2.68 x, wing dent 1.68 x first-gives (lean 1.36-1.37); mu 0.1-0.3.
  p 3 x 8 x 6: teeth 2.38-2.42 x. -> building p 3.5 x hz 10 x Lt 8.
- Onshape build loop: local FS served to the Feature Studio tab by a loopback CORS server (fetch + Ace setValue + Commit);
  Feature Studio 1 on sidepads-r5c-x holds gbg_sidepad_r5c.fs; Part Studio 1: r5 'GbG Side Pad Wing (chair) 1' and
  'GbG Side Pad v1 1' SUPPRESSED, 'GbG Side Pad Wing X (chair) 1' added at the end.
- Wing X debugging, fixed: (1) section prism below its plane (EXTRUDE_FAILED) -> section at z 198; (2) socket tool union of
  poses 0.75 deg / 1.5 mm apart -> BOOLEAN_INVALID -> poses 3 deg / 6 mm apart (NB1 2, NB2 3; rotation scallops < 0.05 mm,
  the seated pose is exact); (3) probe point inside the tools -> the wing tracked by query; (4) remove-L + loft union left
  slivers -> no removal, loft inset 0.4 where the bulge fades (clean crossing, rounded after); (5) loft stations below z 199 have
  no plain inner face (the wing meets the arm rest) -> bulge from z 199, 15 mm fade (spec: 189.5 / 20 mm) = DEVIATION, further
  from the z186 hole; (6) UNION with 'targets' failed -> plain tools union.
- Debug stops (left side): after bulge 398258 mm3, after socket 349567, after notch + teeth + bosses 349871: all booleans pass.
  Full build: 'Error regenerating' in the rounds (lip / bulge crossing) -> next.
- Socket rebuilt (lead review point 1): no pose unions. The socket is ONE loft of stadium sections through the exact 2D side
  envelope of the moving plug (+0.35), sampled over 60 poses (straight push sh 60 -> 12 in 4 mm steps along the plug's OWN tilted
  axis = no ridges in phase A; push+rotate 24 steps; pure rotation 18 steps), stations every 2 mm in t'; teardrop roof loft from
  5 mm behind the mouth (the mouth stays a plain stadium). Push direction = the plug axis in phase A (slide along
  (cos phi, sin phi)), so the phase-A envelope is exact; phases B are sampled at 0.25 deg / 0.5 mm. A8 on the built mesh: todo.
- Wing X full build, both sides, NO warnings (2026-11-22 ~17:40): cheek cut back to the plain blade (d' >= 17, t' < 16, z 207-276),
  bulge union, bulge crossing rounded R4 (10 edges/side), socket, catch notch, side teeth + bosses, mouth lip rounded (7 edges,
  R1.5 as a group: below the spec R3 -> per-edge R3 next). Fixed on the way: sideL() missing (part-number helpers added).
- Lip: per-edge rounding (group only at R3, then edge by edge R3 > 2.5 > 2 > 1.5): all mouth-lip edges round; some only R1.5
  -> visible warning 'mouth lip round only R1.5 on some edges' (both sides). Bulge bottom station inset 1.0 (spline overshoot at the
  inner front corner made a 2.6 mm sliver at z 198.8). Current Part Studio 1 state: Wing X feature, Full build, both sides,
  1 warning (lip R1.5 on some edges). Everything else clean.

## HANDOFF / NEXT (state at the end of this session)
Built and committed: gbg_sidepad_r5c.fs = helpers + arm path (from r5) + part-number helpers + WING X feature (plain-blade
reference, bulge loft z 199-350, cheek cut, R4 crossing, envelope-loft socket + teardrop roof, catch notch, side teeth 3.5 x 10 x 8
on both walls at t' 1-9 z 278-288, Ø6 teardrop cam bosses at t' 6 z 255, rolled lip). Onshape: branch sidepads-r5c-x,
'Feature Studio 1' (rename to 'GbG Side Pads r5c' still to do) holds the FS; Part Studio 1 has the r5 wing + kit features
SUPPRESSED and 'GbG Side Pad Wing X (chair) 1' at the end.
How to iterate: run the loopback server (scratchpad/fsserve/serve.py, port 4399, serves this worktree's .fs), then in the
Feature Studio tab: fetch('http://127.0.0.1:4399/fs') -> ace.edit(...).setValue(text) -> click the 'Commit' tool; read feature
notices from document.body.innerText while the feature dialog is open (debug 'Build' selector + round toggles in the dialog).
NOT YET DONE (ACCEPTANCE.md lines):
- Kit / carrier r5c (plug with cam grooves + tooth recesses as 2D envelopes via sweptPoly(..., fwd=false), collar on the lip
  (wing shifted 0.25), button pod t' -27.5 z 244 crown d' 14, catch 11 x 6 + spring, Ø4 rod, 2x return springs z 240/254 Ø6.5,
  M5x20 DIN 7991 x2 t' -9 z 222/266 + captive nuts + flush cone caps, r5b arm/tenon/depth/pad reused: copy r5 lines 925-1135
  (tzPolyS, tenonCuts, pad, depth) and buildSide/nameSide/check/layouts, replace buildCarrier). 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c
  with the identical plug + collar (HIGH = arm up from z 227); check the HIGH arm vs the button pod.
- A8 posed-plug check at <= 1 mm / <= 1 deg (FS evCollision loop over finePoses + exported-mesh check).
- D5 walls incl. the socket's lower third + S1 web there (lead point 2); D4 S1/z186 open; F8 full matrix (2 x LO/HI x 2 x 4 depths x
  5 angles x 2 sides) as split check features; B3 strength re-run on as-built (xs_strength.py with built numbers; catch must stay >= 2.0).
- Coupon part, overhang check, gauge, STLs, shots, docs (5c sections), version 'r5c X'.
Deviations so far: bulge starts z 199 (spec 189.5); lip R1.5 on some edges (spec R~3); ceiling tooth -> 2 side teeth + pure-rotation
end of the cam (lead decision; A4/A7 wording in ACCEPTANCE.md to update when the kit is built).

## Session 3 (CAD lane, continuing the handoff) 2026-11-22
- Started: read ACCEPTANCE.md + this log. Plan in order: kit/carriers -> A8 posed-plug on the built wing -> D4/D5 walls ->
  F8 matrix -> B3 as-built -> coupon/overhang/part numbers -> gauge/STLs/shots/docs -> rename FS -> version 'r5c X'.
- Kit design pass (mock gen_xi.py read): mock's button stem reaches z 212 below the 12.6 x 24.6 bore and its flange sits inside
  the lip, so the mock button cannot go in from the pod face (r5b used a drop-in channel); mock cams are one-way (rod lifts the
  catch; the catch lifted by the floor does NOT pull the button in), so 'orange only when not latched' is not delivered by the
  mock geometry. Modelling the mock's mechanism in place now; both points go to the owner as OPEN with options.
  Rod raised to z 214.5 (mock 212.5 left 0.3 skin to the plug floor). r5 pad/depth/tenon copied; depth piece takes xs (D0-D3).
- Kit draft committed (300b3a1), compiles in Onshape (lint only); Part Studio regen pending. OWNER PRIORITY CORRECTION received:
  bulge must not touch the inner (child-side) face; inner face = original wing at every z; extra thickness outboard only (<= ~15).
  Stopping kit work; measuring the original wing's section to re-place the socket outboard.
- Outboard-only plan (wing_full.stl section, S frame): inner face d' max -3.9 over the socket depth (t' -14..10), -6.4..-7.5 at the
  front; plain outer 12.9 (t' -12) .. 16 (t' 10). Socket +4.0 outboard (plug d' 2.5..19.5, socket 2.15..19.85: inner wall >= 6.05);
  outboard bulge E 13.5 (<= 15) as a +d' translation of the front/outer side (weight 0 for d' < 3, so the front-face stretch and the
  crossing sit inside the mouth / above-below it), fade t' 16..36 and z 199..214 / 305..350. Bulge is UNION ONLY (no L-region
  removal): the inner face is never re-lofted, so it stays the original surface exactly. Collar front T_FRONT - 9 (no forward bulge).
- Outboard-only wing BUILDS both sides (commits 3518244..HEAD): bulge loft 16 stations z 199-338 (z 350 dropped: the wing narrows,
  2 sketch regions there), union only, closing path through the blade at d' 7/5/5 (t' 30/10/-10; >= 3.5 in front of S1).
  Fixes on the way: inset normal sign; closing point (13, 34) was outside the skin (outer face at t' 34-36 is d' ~10.5).
  Feature notice now (both sides identical):
    bulge crossing round: 2 of 5 edges cannot take R1.5: (d 12.1 t 32.7 z 266 L 212) = the rear fade crossing on the outer face,
      (d 11 t -13.8 z 312.5 L 24.5) = the front-face crossing above the mouth. Both are near-tangent crossings (fade ends with inset 0.4).
    mouth lip round: 3 of 9 edges cannot take R1.5: (d 2.1 t -14.3 z 253 L 102) inner mouth side, (d 19.9 t -13.9 z 255 L 101) outer
      mouth side, (d 10.1 t -14.1 z 300.3 L 1.8). (Before the outboard change the lip took R1.5 as one group, no warning.)

## HANDOFF (session 3 end, context limit) -- read this first
State: branch laterals-r5c-x; Onshape sidepads-r5c-x 'Feature Studio 1' = gbg_sidepad_r5c.fs at HEAD (committed in Onshape);
Part Studio 1: 'GbG Side Pad Wing X (chair) 1' builds both sides with the warnings above (red in the list = warning, not failure).
The kit feature 'GbG Side Pad X kit (r5c)' is written (buildCarrierX/buildSideX/checkAllX/gbgSidePadX) and compiles, but has NOT
been inserted in Part Studio 1 yet and has never run: expect a debug round (stage() names every step; errors carry the stage).
Owner correction (2026-11-22, PRIORITY, implemented in the FS): inner face untouched, extra thickness outboard only (<= ~15).
  Geometry now: socket/plug/catch/rod shifted +4.0 (XD 2.5..19.5, XDC 11, CATCH d' 5.5..16.5, ROD d' 11); bulge E 13.5 along +d',
  weight ss5((d'-3)/5) * ss5((36-t')/20), z fade 199-214 / 305-338; collar front T_FRONT - 9; button pod unchanged (t' -27.5, z 244,
  face d' 13.2, crown 14 -> x ~164.8 est.), collar trimmed at x 164.5. Estimated (from wing_full.stl sections): inner wall >= 6.05,
  outer wall >= 6.5 from t' -12 back (thinner only at the lip corner), wing x <= ~163, S1 web increases (socket moved away).
  ALL OF THIS IS UNMEASURED ON THE BUILT WING -> next steps 2-4.
NEXT, in order:
 1 Resolve the 2 warning groups: (a) crossing: end the fade with a steeper inset (e.g. inset 0.8 and a shorter final fade) or
   accept a G1 join by REMOVING an outer-only region (d' >= 7 box, t' <= 36) and lofting to zero offset at the box faces; the inner
   face must stay out of any removal. (b) lip: find why the long mouth side edges refuse R1.5 now (look at the faces next to them:
   likely the 0.4-inset bulge front meeting the original front face near d' 2-4 / 18-20); try lip before the crossing round.
 2 D3b proof: export the ORIGINAL left/right wing (roll back above the Wing X feature or a copy) and the built wing as STL
   (fine), distance of every original inner-face vertex (S d' < -2, t' -16..60, z 180-360) to the built mesh -> max <= 0.05.
 3 D4/D5 on the built wing: walls round the socket (incl. the lower third + S1 web there), z186 hole untouched; kit x.
 4 Insert 'GbG Side Pad X kit (r5c)' after the wing feature; debug the build (collar grown-wing offset may fall back -> warning).
   Known OPEN items to put to the owner (do not invent): (i) the mock's button stem reaches z 212 below the 12.6 x 24.6 bore and the
   flange sits inside the lip, so the button cannot go in from the pod face (r5b used a drop-in channel) -> options: drop-in channel
   from the collar underside closed by a crush-rib plug / short-stem button + L-rod / button on the arm; (ii) the mock's cams are
   one-way: the catch lifted by the floor does not pull the button in, so 'orange only when NOT latched' (C1) is only shown while
   pressing -> needs a two-way coupling (slanted-slot paddle) or a separate tell; (iii) rod at z 214.5 (mock 212.5 left 0.3 skin).
 5 Then the original order: A8 posed plug on the built wing, F8 (gbgSidePadX check modes L01/L23/R01/R23 = 4 x 80 settings),
   B3 (xs_strength.py with as-built numbers; catch must stay >= 2.0), coupon, overhang, engraving, gauge, STLs, shots, docs,
   rename the Feature Studio 'GbG Side Pads r5c', version 'r5c X'. Remove unused FS declarations (lint list: XS, unshearS, circleD,
   edgesAtT, sPoly, roundEdges, poseT, motionPoses, NB1/NB2, SidePadMode/View/Check enums) = superseded geometry rule.
Loop: python3 scratchpad/fsserve/serve.py (port 4399) -> Feature Studio tab: ace setValue(fetch) -> click Commit (top bar,
x~364 y~43 at 1288 wide) -> check the Commit tool has class 'disabled' (= committed; an '*' on the tab = not committed) ->
Part Studio tab -> wait ~90 s -> hover the feature row for the notice. Each wing regen takes ~1.5 min.

## Session 4 (CAD lane 3) 2026-11-22
- Lead decisions received: drop-in button channel + crush-rib plug; two-way rod/catch coupling for the tell; rod z 214.5 ok;
  lip as geometry (~R3, never < R1.5); near-tangent seams: dihedral < 10 deg = not an edge (record), >= 10 must round.
- Lip as geometry: the socket loft's sections are now closed splines (48 pts per station, same arc-length fraction) grown by a
  circle R (per point) that crosses the measured front face at 5 deg and runs on in front; stations 0.25 apart through the lip.
  edgeDihedral() (5 samples, face normals) + realEdges(): edges < 10 deg are recorded with their angle and not rounded.
  First run (uniform R3, 6 deg): crossing warnings gone (recorded as seams); mouth: outer long edge (d 22.8, on the bulged nose
  corner where the face turns rearward) >= 10 deg and would not round; pin-hole edges (L, t' -11.7) failed R1.5.
  -> per-point radius: largest of 3/2.5/2/1.5 where the face tilt <= 3.5 deg, smoothed round the perimeter.
- D3b check added to the Wing X feature (toggle): samples the original wing's inner faces (S d' < -2, t' -16..60, z 180..360,
  15 x 15 uv per face, trimmed points dropped), exact B-rep distance to the built wing's faces.
- Run 2 (per-point lip R, 0.25 stations): mouth lip clean on L (R 2..3 per point); R inner long edge >= 10 deg. Pin-hole socket
  edges excluded from the lip set and rounded on their own: fail R1.5 on BOTH sides (dihedral 93 deg, hole wall 4.6-4.7 after
  the countersink; not the lip: R side holes are clear of it). Note: on R these were silently unrounded before (not selected).
- Run 3: lip stations 0.15 apart; pin-hole entry as geometry too (R1.5 trumpet loft of circles on the hole axis, crossing the wall
  at 5 deg, from 0.2 inside the socket to tangency 1.5 into the wall). Remaining 'only R x' (all >= 1.5) are notes, not warnings.
- Run 4/5 (pin holes, 3 attempts -> stop iterating): plain fillet R1.5 fails (dihedral 93); loft-of-circles trumpet on a
  horizontal axis crosses the leaned (3.2 deg) wall at up to 47 deg; revolve (hole + R1.5 entry arc + 3 deg run-out) on the
  WALL-NORMAL axis: the rear/sides now blend as seams; ONE edge per hole stays (t' -12.6, dihedral 46-49, both sides): the
  entry (reach t' -13.2 at the wall) overlaps the lip run-out (lip ends t' ~ -12.1 near the pins). Cannot pass at t' -9 without
  changing an agreed item -> OPEN for the owner: (1) pins at t' -7 (2 mm rearward; entry clears the lip), (2) keep -9 and
  accept the 46 deg crossing without a round (D1 deviation, inside the socket mouth, 3 mm behind the face).
  NB kit TODO: the pin axis is now the wall normal (3.2 deg off horizontal): the kit's pin/nut features must follow.
- Mouth lip: clean on both sides (lip R 2..3 per point; seams only). Bulge crossing: seams only (recorded).
- LEAD DECISION (pins): option 1, pins at t' -7 (z 222/266 kept), countersink wall >= 3, clearances to rod/springs/catch kept,
  kit pin/nut features on the wall-normal axis. Done in the FS: PIN_T -7; kit uses pinAxisF() = unshear(pinAxis) and PQ()/PQt()
  points on that axis (plug hole, nut ribs, nut pocket, caps). To check in the kit build: nut hex corner (r 4.6) at z 222 vs
  the Ø4 rod at z 214.5 (est. 0.9 gap).
- Checks added (Wing X 'D3b check' toggle): D3b inner face; D4 'rest of the wing' (all original faces at z 175..365 outside the
  intended change zone d' > 1.5 & t' < 37 & z 195..345) = S1/S2/teardrop/hole column/z186 untouched; D5 socket walls by zone
  (ray from each socket-face sample into the material); wing |x| max.
- MILESTONE (2026-11-22, Part Studio 1 @ sidepads-r5c-x, Wing X full build both sides, D3b toggle on): NO warnings (row not red).
  Feature info: bulge crossing 4 real edges R4 per side; mouth: lip = loft, R 2..3 per point (tf -14.3..-13.8), 4 real mouth
  edges R1.5..3, seams recorded (L/R identical): inner long (d -0.4) 8.1 deg, outer long (d 22.3) 5.7 deg, (d 19.8 t -11.5 z 222)
  3.6 deg; pin entries at z266: 3.0 / 0 deg seams. Pins: wall 7.2/7.1 along the axis, 4.8/4.6 after the countersink (>= 3).
  D3b (exact B-rep distance, FS faceDeviation 'inner', 15x15 uv per face): L 135 faces 8297 pts max 0 mm; R same -> PASS.
  Wing |x| max 161.6 (both). D4 first pass flagged 0.1485 at d 0.3 t -14.3 z 221.5 = the lip (zone limit was d' > 1.5; lip
  reaches d' -0.85) -> zone fixed to d' > -1.2, re-run. D5 first pass gave 0.1-0.27 = corner artefacts (ray exiting through the
  neighbour face) -> neighbour faces skipped, re-run. D1 audit (edges >= 10 deg in the change zone) added.
- CHECK RUN (pins at t' -7, guarded checks; ~12 min regen with the toggle on), Wing X row NOT red = no warnings:
  D3b L/R: 135 faces, 8297 pts, max 0 mm (PASS). D4 'rest' L/R: 245 faces, ~25.9k pts, max 0 mm (S1/S2, teardrop, hole column,
  z186 hole untouched; PASS). Wing |x| max 161.6. Pin entries: no real edges left (seams only).
  D5 raw (both sides): inner 1.55 (d 2.6 t 1.5 z 278.6), outer 1.72 (d 18.2 t 6.1 z 278.2), floor 4.92 (d 15.9 t 2.5 z 206.5),
  roof 4.49 (d 14.9 t 3.3 z 287.5), rear 7.62, lower third 2.11 (d 2.2 t 3.3 z 222.4). The 1.55/1.72 sit ON the side teeth
  (t' 1-9, z 278-288): the ray crosses the tooth, not the wall -> the sampler must skip tooth/boss/notch faces. The 2.11 at
  (d 2.2 t 3.3 z 222.4) is on the inner wall in the lower third: UNEXPLAINED (inner face should be ~6 away) -> either a ray into
  a hole/slit of the original wing (hole column / S1?) = a real thin web, or an artefact. MUST be resolved before D5/D4-web.
  D1 audit raw: 173 edges in the zone, 110 >= 10 deg, e.g. (d 9.7/10.7 t 36.9 z 236.9, 60 deg, L 68), many 90-deg edges at d' ~0
  (t' -7.6..7.9, z 224-261, L 2.6-35). These are most likely ORIGINAL wing edges (D4 = 0 says the original is untouched there)
  -> the audit must exclude edges lying on the original wing's edges (evDistance(mid, orig edges) < 1e-4) before it means anything.
  'D3b check' toggle switched OFF again afterwards (keeps the regen ~2 min).

## HANDOFF (session 4 end, context limit) -- read this first
State: branch laterals-r5c-x @ HEAD (all committed). Onshape sidepads-r5c-x 'Feature Studio 1' = this FS (committed);
Part Studio 1 'GbG Side Pad Wing X (chair) 1' builds both sides with NO warnings (toggle 'D3b check' off).
Done this session: (1) wing warnings -> 0 (lip as loft geometry with per-point R 2..3 from the measured face tilt; seam rule
<10 deg recorded; pin holes = revolve on the wall-normal axis with an R1.5 entry run-out; pins moved to t' -7 by the lead).
(2) D3b PASS 0 mm both sides (B-rep, not mesh). D4 untouched-rest PASS 0 mm. |x| wing 161.6.
Browser loop notes: page coordinates = CSS px x 0.74 (innerWidth 1689 vs screenshot 1250). The FIRST click on Commit after
setValue often does not commit: click again until the Commit tool has class 'disabled', and verify with
ace.edit(...).getValue().includes('<new token>') after a reload. Feature list row: scroll the list container to the bottom by JS,
row at screen ~(100, 590); hover -> tooltip (warnings/errors); double-click -> dialog, info text in document.body.innerText
(replace [=&;?] before returning it, or the tool blocks the output).
NEXT, in order:
 1 D5 sampler: skip faces of the teeth/bosses/notch (qCreatedBy(sid + "x" + "ins"...) or by S box t' 0.5..9.5 z 277..289 and
   the bosses at t' 6 z 255 r 3) and re-run; explain the 2.11 at (d 2.2 t 3.3 z 222.4) (ray direction + hit face position).
   S1 web: report the min distance socket-tool -> S1 faces explicitly (evDistance between the socket faces and the S1 slit faces).
 2 D1 audit: exclude edges lying on the original wing's edges; then every remaining edge >= 10 deg must be rounded (expect: catch
   notch edges in the floor, teeth/boss edges, countersink rims on the outer face -- the rims are filled by the DIN 7991 head/cap).
 3 Kit (unchanged plan from session 3) + lead decisions not yet built: button drop-in channel under the collar closed by a printed
   crush-rib plug; two-way rod<->catch coupling (rod tip in an inclined slot / captured 45 deg T-cam in the catch) so the catch
   lifted by the floor pushes the button in (orange) and the notch drop returns it flush, press 8-12 N; rod z 214.5 accepted.
   Kit pin/nut features already follow pinAxisF()/PQ() (wall normal). Check nut hex (z 222, corner r 4.6) vs rod (z 214.5, Ø4).
 4.. A8, F8, B3, coupon/overhang/F1/gauge/STLs/shots/docs, remove unused FS code, rename FS 'GbG Side Pads r5c', version 'r5c X'.

## Session 5 (CAD lane 4) 2026-11-22 -- D5 / D1 only
- FS: new toggle 'D5/D1/web checks (no D3b/D4)' (fast check run). D5 sampler skips teeth/boss/notch faces (created by
  x.ins / x.cn + their S boxes) and reports, per zone minimum, the ray direction (S) + the face it hit (type + S box).
  webChecks: exact evDistance socket-cavity faces (x.sock + x.cn) -> S1 / S2 / hole column / z186 + every cylinder r < 9.
  D1 audit excludes edges whose midpoint lies on an original-wing edge (< 1e-4). Check run started.
- RUN 1 (D5 toggle, both sides identical): inner 2.11 at (d 2.2 t 3.3 z 222.4), ray S [-1, 0, 0.06] (straight inboard along
  -d'), exits at (d 0 t 3.3 z 222.5) on a PLANE spanning z 220.1..235.1 (= 2 x 7.5 round z 227.6) = the floor of the original
  wing's lower W2 M5 counterbore (axis S (0, 0, 227.8), R7.5, opened from the child side). D1 list also shows the W2 M5 Ø5.5
  holes breaking into the socket's inner wall (edges at d 2.1, t +-2.75, z 226-228 and z 259-261). -> REAL thin web (2.1),
  an original inner-face feature. outer 4.01 (d 21.4 t -9.7 z 265.9) = pin-hole countersink to the front face (pin rule >= 3).
  roof 5.82 (d 12 t -8 z 302.9, ray -t to the front face above the mouth top). floor 21.67, rear 7.62. Webs: cavity by
  createdBy came back empty -> re-done by geometry (non-original faces in the socket box). Run 2 started.
- RUN 2 (both sides): inner by z (min per 10 mm band): 220: 2.11 | 230: 6.37 | 250: 2.23 | 260: 32.5 (ray through the hole) |
  270: 6.48 | 280: 6.51. Both W2 M5 counterbores (z 227.8 and z 260.7, R7.5, from the CHILD side) leave 2.1-2.2 webs, and their
  Ø5.3 holes (cyl r2.65) reach the socket (cavity distance 0). gen_r5.py calls them "the dead M5 clamp bolt(s)" (old mount).
  -> REAL problem, not fixable without touching the inner face / the 4.0 shift / the bulge -> owner decision (see report).
  outer ex-pins 6.98 (d 19.6 t -10.8 z 214.2); pin-hole wall to the front face 4.01 (d 21.4 t -9.7 z 265.9; pin rule >= 3);
  roof 5.82 (d 12 t -8 z 302.9, front wall just above the mouth top); floor 21.67; rear 7.62.
  Webs (exact evDistance, cavity = 41 non-original faces in the socket box): S1 11.24 (socket rear corner d 3.6 t 10.3 z 220.3
  -> S1 at d -4.7 t 17.8 z 220.2) PASS; S2 31.4; hole column 61.0; z186 hole 16.19 (cavity d 13.5 t -11.3 z 200.2).
  D1 (original edges excluded): 90 edges >= 10 deg per side: teeth/boss convex + junction edges, catch-notch edges (z 206-210),
  socket back-end loop (t 10.3, L 182), roof/mouth-top edges (t -8, z 300-304), M5-hole break-through edges (d 2.1).
  -> FS: D1 rounds pass (all those edges, R2 -> R1.5, countersink edges excluded = covered by the DIN 7991 head/cap). Run 3.
- RUN 3 (D1 rounds pass, R2/R1.5): WARNING "D1 rounds: 20 of 82 edges could not take R1.5": socket back-end loop (t 10.3,
  L 182; the teeth/bosses end at t' 9, only 1.35 in front of the back wall -> no room for R1.5 there), boss junction/end
  edges (t 6 z 258), tooth edges (t 6.4 / 9, z 283; 158 deg = tooth meets the wedge-tapered wall), knife edges 166-177 deg
  (notch top plane vs the curved floor at z 210.2; outer wall d 19.6 t -6 z 213-215).
- Lead additions (mid-run): roof 5.82 -> fix without the inner face; F2b print audit (wing upright) + F3b wing clearances;
  W2 counterbores = owner's, report only. ACCEPTANCE.md (lead's F2b/F3b edit) committed with this.
- FS for run 4: ROOF_T0 5 -> 6 (teardrop roof starts 1 mm further back: roof-front wall +1); notch box top +3 above the floor
  (no knife edge); teeth embedded 3 (not 1) into the wall; pin bores teardropped (point up); countersink zone = d' > wall + 4;
  printAudit (F2b) + fitReport (F3b) in the check run.
- RUN 4: D1 rounds 17 of 87 could not take R1.5 (notch knife + tooth/wedge 158-deg edges GONE). Left: socket back-end loop
  (t 10.3, L 182) + boss junction/end edges (t 6, z 252-258) + tooth back edges (t 9, z 283): ROOT CAUSE = teeth (t' 1-9) and
  bosses (t' 3-9) end 1.35 in front of the socket back wall (t' 10.35): no room for two R1.5 rounds -> needs a decision.
  Pin-bore teardrop end caps (d 21.4 t -7.2 z 224.7/268.7, 90 deg) -> teardrop now starts inside the socket (x0). Knife edges
  at the outer wall d 19.6 t -6 z 213-218 (166-177 deg) still open. The check info was hidden by the warning -> warning now
  carries the info too. Run 5 started (W2 counterbore report added).
- RUN 5 (L, same R): roof 5.74 at (d 12.7 t -8 z 302.1) -> ROOF_T0 6 did NOT help (the thin spot is the swept cavity top
  just behind the mouth, not the roof start) = OPEN. inner by z 220/230/250/260: 2.11/2.13/2.22/2.24 (W2). Webs unchanged
  (S1 11.24, S2 31.4, hole column 61, z186 16.19). F2b: roof 0 deg at (d 2.2 t -1 z 278) = tooth front-end round; teeth 0 deg
  (d 3.3 t 7.1 z 278) = the tooth's embedded flat bottom exposed by the wedge taper; bosses 43.1 (d 3 t 7 z 251.8); notch 0 deg
  (d 5.5 t 8.6 z 212.7) = notch box top below the curved floor; pin holes 3.2 (d 24.7 t -7.2 z 268.8, countersink/teardrop).
- Lead/owner decisions: teeth/bosses gap = my call; OWNER: fill both W2 holes + counterbores (D3c). FS for run 6: fillW2 =
  delete-face HEAL of the 2 hole + 2 counterbore + floor faces on the real wing before anything else (orig copy taken first);
  D3b/D4 skip the patch samples (within 9 of each centre, counted), w2Fair = patch edges >= 10 deg; TEETH run into the back
  wall (TOOTH t' 1 -> 11.35, merged; stronger, plug recess follows from TOOTH), BOSSES moved to t' 3.35 (end 4.0 short of the
  back wall: a merged boss would become a rib and change the cam; the plug's cam groove is generated from BOSS -> kit lane
  re-runs A8); tooth underside 45 deg carried into the wall; notch box top at XZ0 + 8 (no ceiling).
- 23:36 RUN 6 (W2 fill + teeth/boss/notch changes, D3b + D5 toggles ON) regenerating for ~20 min, no result yet.

## HANDOFF (session 5 end, lane 4) -- SUPERSEDED by the lane-5 handoff at the end
State: branch laterals-r5c-x @ HEAD (all committed). Onshape sidepads-r5c-x 'Feature Studio 1' = this FS (run-6 code).
Wing X dialog has TWO check toggles now: 'D3b check' (D3b + D4, slow) and 'D5/D1/web checks' (D1 audit, D5 walls with ray +
hit face, webs, F2b printAudit, F3b fitReport, W2 patch fairness). Leave both OFF except for a check run.
Warnings now carry the full info after '|INFO|' (hover the row). Window was 1288 wide: page coords = CSS px x 0.763.
Settled this session (numbers in the RUN 1-5 lines above):
- The 2.11 'inner lower third' = the original W2 M5 counterbore floor (R7.5, child side, z 227.8; the z 260.7 one gives 2.2);
  their Ø5.3 holes broke into the socket. OWNER 2026-11-22: fill both (D3c) -> FS fillW2 (delete-face heal, before all else).
- Webs: S1 11.24 (PASS >= 6), S2 31.4, hole column 61.0, z186 16.19.
- D5 (pre-fill): outer ex-pins 6.98, floor 21.67, rear 7.62, pin-bore to front face 4.01 (pin rule >= 3); ROOF 5.74 at
  (d 12.7 t -8 z 302.1) OPEN (ROOF_T0 5 -> 6 did not help; the thin spot is the swept cavity top just behind the mouth,
  ray -t to the front face at t -13.7). Next: thicken the front locally above the mouth (z 298-308, d 6-18) or cut the
  pose envelope top there; do not touch the inner face.
- D1: teeth merged into the back wall (TOOTH t' 1 -> 11.35), bosses moved to t' 3.35 (4.0 short of the back wall): why =
  a merged boss turns the cam pin into a rib (changes the cam); a merged tooth is stronger than a 1.35 gap; both feed the
  plug recesses/grooves through TOOTH/BOSS -> kit lane MUST re-run A8 and the teeth >= 2x fuse strength check.
  Rounds pass = roundEdgesR [2, 1.5] on every non-original >= 10 deg edge in the change zone (countersink cone edges
  d' > wall + 4 excluded = covered by the DIN 7991 head/cap).
NEXT (in order): 1 read run 6 (or re-run with both toggles): W2 fill ok? D3b max outside patches = 0, patch edges < 10 deg,
  D4 rest 0, D5 inner lower third >= 6, D1 failures left (expected: knife edges at the outer wall d 19.6 t -6 z 213-218 =
  unexplained, look at them in a screenshot), F2b worst angles, F3b widths. 2 roof wall >= 6. 3 zero warnings. 4 kit.
- 23:41 RUN 6 hung > 25 min with both check toggles on -> toggles switched OFF (D3b OFF). Plain build then failed: 'W2 fill: delete-face heal failed (10 faces) DIRECT_EDIT_DELETE_FACE_FAILED'. Attempt 2: per hole a R7.7 plug split by the UNTRIMMED surface of the surrounding child-side face (original face continued) + r2.9 hole filler, unioned. Run 7 (no checks) started.

## Session 6 (CAD lane 5) 2026-11-22 -- wing finish
- Synced to 68bdc02 (lane 4's attempt-2 plug fill). Onshape FS = HEAD; plain build ERROR 'Error regenerating' (no message).
  Loopback server was dead -> restarted. FS push now by REST from the page (POST /api/featurestudios/.../e/7b16bad691ee16741c16ac96
  with X-XSRF-TOKEN from the cookie, contents fetched from :4399) -> no Ace/Commit quirk. Status by GET .../partstudios/.../features.
- FS: W2 fill toggle kept (default ON, for debugging), fill wrapped in try -> regenError with stage trail (W2 plug/split/union).
- W2 fill debugging (screenshots time out in this Chrome; all reads by JS/REST): lane-4 attempt 2 = runtime error (length vs
  number compare), then SPLIT_FAILED / FILL_SURFACE_OPEN_LOOP: each counterbore is NOT a plain cylinder: R7.5 arc (~270 deg)
  + a V channel (2 planes, t 3..13) + a tilted floor plane; pocket z 260.7 = 4 faces, pocket z 227.8 = 6 faces (rim chamfer?).
  New fillW2: per pocket a fresh scan, flood fill from the counterbore bounded by an S box round it (stops at the child face and
  the hole), route 1 delete-face HEAL of pocket + hole faces, route 2 enclose (pocket sheets + fill patch on the opening, G1
  else G0 reported) + r2.9 hole filler. Pocket 0 (z 260.7) HEALS. Roof: ROOF_T0 6 did nothing because the roof sections sit
  on the 2-mm t grid (first roof section t -8 for ROOF_T0 5 and 6 alike) = a vertical step face (the D5 5.74 spot) -> roof
  ramp: 4 pentagon sections f 0.5 -> 1 at 1-mm steps from T_FRONT+ROOF_T0 (crown rises > 55 deg, no step).
- W2 FILL WORKS (both sides): pocket z 260.7 = 6 faces + hole, pocket z 227.8 = 12 faces (cbore, rim round, floor, V channel
  planes + rounds, a cone + 2 V planes at the hole) + hole: both HEAL (delete-face). Plain build then WARNING only: D1 rounds 7 of
  70 per side failed: roof ridge (d 11 t 0.3 z 304, 90 deg: the ridge now dies into the ramp), back-wall corners above the
  teeth (d 3.8 / 18.2, t 10.3, z 292.7, 90 deg), outer-wall knife edges (d 19.6-19.9, t -5.6..-6.5, z 213-218, 177/166/16/10 deg).
  Knife-edge cause found: the pin-bore trumpet's run-out (3 deg off the wall plane, r0 ~9 at x0 -0.25) cut a 0.25-deep disk
  into the socket's curved bottom round (round starts z 218.5; pin z 222). Fixes pushed: ridge rounded R2 in the roof sections;
  socket tool back-end loop R1.5 on the tool; pin bore plain (no trumpet), entry edge R1.5 by the pin-edge rounds pass.
- Plain build after ridge/back-loop/trumpet fixes: 3 of 63 left (short ~2.5 arcs where the tooth top/bottom meet the tool-rounded
  back corner, t 10, z 278.5 / 288). roundEdgesR per-edge fallback now fillets with tangentPropagation (the chain wall -> corner
  round -> back wall). Plain build: status INFO, NO WARNINGS (F9 at plain build). Check run (D5 toggle) started via REST param edit.
- Check run (D5 toggle ON, set in the dialog; the REST param POST hung without applying): > 60 min, server requests for this
  Part Studio block (same hang as lane 4's run 6). FS: socketWalls / printAudit now skip faces whose S box misses the socket
  box (the big child face etc. were sampled 169x with full raycasts) -> pushed when the queue clears.
- Onshape Part Studio requests stayed BLOCKED for > 3.5 h after the D5 check run was started from the dialog (features GET,
  FS POST and param POST all hang; the param REST POST returned 500 after ~40 min; tab reload did not help). Lane stopped.

## HANDOFF (session 6 end, lane 5) -- read this first
State: git laterals-r5c-x @ HEAD, all committed. Onshape 'Feature Studio 1' = commit 15fd669 code (W2 heal, roof ramp + ridge
R2, back-loop R1.5 on the tool, plain pin bore, tangent-propagated D1 rounds). NOT yet in Onshape: 7644867 (cleanup) and
fcb739e (D5/F2b samplers skip faces outside the socket box = speed). The wing feature's 'D5/D1/web checks' toggle is ON in
Onshape (set in the dialog for the check run that hung) -> FIRST turn it OFF once the Part Studio answers again, then push HEAD.
Push without Ace/Commit: from the Part Studio tab, fetch :4399/fs, GET /api/featurestudios/d/<did>/w/<wid>/e/7b16bad691ee16741c16ac96
for serializationVersion + sourceMicroversion, POST {contents, ...} there with header X-XSRF-TOKEN = cookie XSRF-TOKEN
(200 in ~1 s when nothing regenerates). Feature status: GET .../partstudios/.../features -> featureStates[FvqOQ2joLEdjXpX_2].
Message: scroll the feature list to the bottom, hover the row (~(110, 585) at width 1288), read document.body.innerText.
Screenshots of the Onshape tab time out in this Chrome (renderer busy): work by text.
RESULTS (plain build, both sides, commit 15fd669): status INFO = ZERO WARNINGS (F9 at plain build). D1: all 63 edges/side
rounded R2/R1.5 (the outer-wall knife edges, the roof ridge, the back-wall corners above the teeth and the tooth/back-corner
arcs are all gone). W2 (D3c): both pockets per side filled by delete-face HEAL (pocket z 260.7: 6 faces + hole; z 227.8:
12 faces + hole; each = R7.5 arc + V channel + floor (+ rounds, cone at the hole)), patches at t/z -1.5/260.6 and -1.5/227.7.
NOT MEASURED (check runs never finished): D3b/D4, W2 patch fairness, D5 (roof after the ramp, inner lower third after the
fill), webs, F2b per feature, F3b. Expected: roof >= 6 (the 5.74 spot was the vertical cap of the first roof section at t -8;
the ramp removes it); inner lower third ~6+ (the 2.1 webs were the counterbore floors, now filled).
Changed for the kit lane: TOOTH/BOSS changed in lane 4 (teeth t' 1 -> 11.35 merged into the back wall, bosses t' 3.35) ->
re-run A8 and the teeth >= 2x fuse check. Pin bores are now plain Ø5.5 + teardrop (no trumpet; PIN_ER/PIN_ANG removed).
The socket back-end corner is now R1.5 (concave) in the cavity -> the plug's rear edge round (R3) still clears it.
NEXT: 1 toggle OFF + push HEAD; 2 D5 check run alone (should be much faster now), then D3b alone; 3 F2b: tooth front-end
spot, tooth embedded bottom, notch top, pin countersink (positions from the run-5 list) re-measured; 4 kit.

## Session 7 (CAD lane 6) 2026-11-24 -- unfreeze, kit, review assembly
- 07:33 UNFROZEN: Part Studio 1 answered GET features in ~1.5 s; wing feature d5 -> false (d3b already false) via
  POST .../features/featureid/FvqOQ2joLEdjXpX_2 (status INFO after). NOTE: X-XSRF-TOKEN must be the RAW cookie value
  (decodeURIComponent breaks it -> 401). REST works from the lighter Feature Studio tab (no Part Studio UI needed).
- HEAD FS pushed (200). Kit feature inserted by REST: 'GbG Side Pad X kit (r5c) 1' (Faju3zgg6Og3cOz_1), both sides LONG/LOW/
  LOWER/D1/T0, pins PINS (all params must be given, else ERROR). Kit build failures now go to variable gbgKitErr + warning
  (readable via POST .../featurescript getVariable) instead of throwing.
- 07:50 kit debug: (1) pinFace() ray along d' went down the already drilled pin hole and hit the socket's inner wall (d' 2.2,
  nut pocket h -14 -> EXTRUDE_FAILED) -> mean of two rays at z +-6.5; (2) tzPrismF drops duplicate points; (3) name/paint and
  pin/cap delete tolerate empty queries (recorded as warnings); whole build carrier..rod+catch now passes. Loop per change
  ~3 min (wing regen dominates).
- 08:07 KIT BUILDS (both sides, LONG/LOW/LOWER/D1/T0, pins fitted): 49 parts in Part Studio 1 = 7 chair + 2 x 21 kit
  (carrier AR-L-L-LO-r5c / AR-R-L-LO-r5c, button, tell sleeve, rod, catch, 3 springs, 2 M5x20 + 2 nuts, 4 carbon pins,
  depth D1-T0, pad shell, clip ring, foam 20, cover). Fixes: depth piece zero-volume crumbs (joint-screw cone, y 49) dropped
  and the body re-found (its name/engraving had failed). Collar clearance is now cutGrownWing(): offset / thicken / shifted
  copies, each with its subtraction inside an attempt (a united thicken gave BOOLEAN_INVALID later).
  REMAINING WARNINGS (kit): (a) collar clearance: face offset AND thicken fail -> 5 shifted copies (gap >= 0.18 on 45 deg
  faces) both sides; (b) arm root round: 5 of 25 concave root edges cannot take R1.5 (left; stepped faces from (a)).
  NOT YET MODELLED (agreed items): button drop-in channel + crush-rib plug; two-way rod<->catch coupling.
- Review assembly 'Side pads r5c X (review)' created (e 4aa2e4aa2a8d336ffd14fe73); old tabs renamed '(r5, outdated) ...'
  via POST /api/metadata/d/../w/../e/.. (Name property 57f3fb8efa3416c06701d60d).
- 08:25 MEASURED (FS evaluate on the built kit): button x 152.99..164.15 (crown <= 165 OK, both sides); kit max |x| 164.5 (the
  KIT_XMAX trim); nut z222 -> rod body 1.99 mm => wall nut pocket -> rod channel (r + 0.2) ~1.8 >= 1.0 OK (the 0.9 estimate
  assumed a corner down; the hex has flats top/bottom on the pin axis). Nut z266 -> rod 46.
- Review assembly filled: 49 instances (7 chair parts incl. the built left_wing/right_wing + 2 x 21 kit parts), all at their
  Part Studio positions (= seated). NOT fixed: no REST route found (BTMMateGroup POST -> 400 'Error processing json' in both
  JSON formats); one click in the UI: select all instances -> Fix. Kit-off look = a second tab 'Side pads r5c X (review, kit
  off)' (e b6514e54144ba781186d0873, the 7 chair parts only) instead of a configuration / display state (no REST for those).
  NOTE: the first assembly insert after an FS push waits minutes (assembly regen); later inserts ~2 s each.

## HANDOFF (session 7 end, lane 6) -- read this first
State: git laterals-r5c-x @ HEAD = the FS in Onshape 'Feature Studio 1' (pushed by REST, see session 6 handoff; XSRF header =
RAW cookie value). Part Studio 1 (branch sidepads-r5c-x): wing X INFO (d5/d3b OFF -- never start a check run with them ON),
kit 'GbG Side Pad X kit (r5c) 1' (Faju3zgg6Og3cOz_1) WARNING, both sides LONG / LOW / LOWER / D1 / T0, pins fitted.
Reading kit status: POST .../partstudios/.../featurescript with getVariable(context, "gbgKitErr") (build error, caught) and
"gbgKitInfo" (= "WARN[...] INFO[...]"); the stage trail is in "gbgStage".
Kit warnings left: (a) collar clearance: opOffsetFace AND opThicken (+ subtraction) fail on the cropped wing copy -> 5 shifted
copies united (gap >= 0.18 on 45 deg faces), both sides; (b) arm root round: 5 of 25 concave root edges cannot take R1.5
(d 16.3 t -23.3 z 222.4 L 31.5; d 5 t -28.9 z 239.9; d 7.5 t -22.2 z 206.9; d 2.2 t -18.4 z 209; d -0.4 t -15.7 z 213),
probably the stepped faces from (a). Next idea for (a): offset/thicken only the faces within ~6 mm of the collar (box
filter) instead of the whole cropped copy.
NOT BUILT (agreed items, need geometry decisions -> to the lead/owner): button drop-in channel under the collar + crush-rib plug;
TWO-WAY coupling. Finding: two-way needs a capture at BOTH ends. Catch end: rod tip as a 45 deg paddle (2nd parallel face
z = 215.1 - t') in a parallel inclined slot in the catch (floor z = 214.8 - t'), rod enters along t' with the catch held up.
Button end: a single 45 deg wedge can only push the button OUT when the rod moves +t', so the foot must hold the rod's front
end in a 45 deg T-slot (d'-t' profile, through in z, open at the top) = consistent with a button that enters from BELOW
through the drop-in channel (its foot slides up over the rod's T-head); the crush-rib plug then closes the channel below
the foot's lowest (pressed) position. Open: T-head size on a Ø4 rod, plug shape, assembly order (catch + spring, rod from the
front, button up the channel, plug).
Also not done: 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c, A8 posed-plug clash, press-force check (8-12 N), D5/D3b/F2b runs.
Review: https://cad.onshape.com/documents/3dffc9f60676d33d64824a88/w/87ff4ead6b299bf583000662/e/4aa2e4aa2a8d336ffd14fe73
Old tabs on this branch renamed '(r5, outdated) ...' (assembly, all parts, kit print layout); nothing deleted.

## Session 8 (CAD lane 7) 2026-11-24 -- clearance, review fixes
- Start: kit WARNING: collar clearance 5 shifted copies (both sides), arm root 5/25 edges, collar round 13/32 edges (right).
- cutGrownWing: new FIRST route = exact face offset of only the wing region in a box round the collar (+7 / +5), rest of
  the cropped wing cuts ungrown. Pushed (200); regen pending (tab renderer busy during regen).
- Coupling design notes (paused by owner review): fully printed rod (shank Ø4 + 45 deg paddle c2/c1 = z+t' 212.6/216.1,
  catch slot band 212.3..216.38) works at the catch end ONLY if the rod enters from below (paddle > Ø4.4 channel); lead's
  order (rod first, button up onto the T-head) collides: the button cap (d' 8.6-14, t' -33.5..-21.5) passes the rod's d' band.
- Owner review relayed (interferences, surface quality, pin crescents, button placement facts; STL export approved).
- Pin spot-face (wing): flat land R5.6 normal to the pin axis, 0.3 below the lowest bulge point on the R6 circle, 45 deg flare.
  MEASURED: the bulge falls 3.1-3.2 mm across the R6 circle (s 5.5..8.7 along the axis: the face is steep to the axis,
  7 mm from the leading edge) -> land 2.4 deep, wall under the countersink 2.8 / 2.6 (was 5.2 / 5.1). Rim R2 at z266, z222
  rim R2/R1.5 fail (1 edge). Needs an owner choice (see report).
- Clearance route 'cf' (cut by the collar-box wing copy, move those collar faces back by g, then the ungrown rest): first try
  found no faces (cut order); fixed. Kit currently FAILS at the shifted-copies fallback (BOOLEAN_INVALID) after the wing changed.
- Appearances: button + tell sleeve orange (1.0, 0.42, 0.16); printed kit (carrier, rod, catch, depth, pad, ring, caps)
  light blue-grey (0.70, 0.76, 0.84); hardware steel grey; springs grey; carbon pins near-black; foam/cover reference colours.
- Clearance: 3 exact routes tried and FAILED (anti-spin stop): (1) offset all faces of a collar-box crop of the wing,
  (2) cut with the box crop then opOffsetFace(-0.25) on the collar faces it left = DIRECT_EDIT_OFFSET_FACE_FAILED,
  (3) shifted copies subtracted one by one = BOOLEAN_INVALID. Kit back to the lane-6 build (5 shifted copies, united).
  Failure reasons now recorded in gbgStage ("gw route cf failed: ..."). NEXT idea: rebuild the collar itself as one loft
  whose inner face is the socket-mouth stadium + lip envelope + 0.25 (no boolean with the wing at all).
- REST evaluate with ops (pairwise intersections) times out server-side (500 after ~5 min) -> clash pass moved INTO the
  kit feature (CLASH_REPORT const, this setting only) -> variable gbgClash.
- evCollision (REST, no ops) INTERFERE pairs, review setting (both sides alike): wing x carrier, wing x catch, wing x return
  springs 1/2, wing x M5 screws z222/z266; carrier x rod, x springs (peg screw-on = deliberate), x M5 nuts (crush ribs =
  deliberate), x depth piece; button x tell sleeve. Carbon pins / foam / cover / pad: no interference listed.
- Found + fixed: rod t' -26.2..-23.3 ran through solid collar (plug channel started at PLUG_T0-1, button foot channel ended
  at -26.2) -> Ø4.4 bore added through the collar front.
- In-feature clash pass (CLASH_REPORT) made the kit regen run > 12 min (REST features GET timed out) -> switched OFF and
  pushed. Do the exact clash volumes LOCALLY from the STLs (pairs listed above) -- never in Onshape.

## HANDOFF (session 8 end, lane 7) -- read this first
State: git laterals-r5c-x HEAD = Feature Studio 1 (REST push, raw XSRF cookie). Part Studio 1: wing INFO, kit WARNING
(lane-6 geometry + review appearances + rod bore through the collar front). Work from a tab on a plain /api/... JSON URL
(the Feature Studio tab froze while a regen ran); long REST calls must run in the background (window var + poll), the
Chrome CDP call limit is 45 s. A regen takes 2-4 min (wing changes ~3 min, kit ~2 min).
Clearance (owner 2): NOT fixed. Three exact routes fail in Onshape (box offset, collar-face offset, separate copies); the
fallback (5 shifted copies, united) is still used -> stepped collar faces, arm root 5/25 + collar round 13/32 edges without
R1.5 (right side). Recommended next: build the collar as ONE loft whose inner surface is a parametric envelope (socket-mouth
stadium + lip + 0.25) so no boolean with the wing is needed; pod lofted out of it (depends on the button decision).
Pin crescents (owner 3): spot-face code is in (SF_ON=false). Measured: the bulge falls 3.1-3.2 mm across the R6 circle
round each pin axis -> a flat land normal to the axis is 2.4 deep (wall under the countersink 2.8 vs 5.2 now). Owner must
choose: (a) recessed land 2.4 deep (full circle, thinner wall), (b) a small raised faired boss so the land is flush on the
high side, (c) keep the countersink but blend its rim with a variable R into the bulge (no full circle).
Interferences (owner 1): pair list above (evCollision); volumes NOT measured in Onshape (REST eval with ops = 500 timeout).
Fixed: rod through the collar front. Deliberate: spring end coils on the pegs, M5 nut crush ribs. To check locally from
STLs: wing x carrier (131 face pairs: plug in socket / lip seat / teeth), wing x catch (catch in the notch), wing x return
springs (0.02 short of XT_END + XCLR?), wing x M5 heads (kit pinFace = mean of rays z +-6.5 on a convex bulge -> head may
sit 0.x deep in the countersink: next fix = seat from the cone, ray at r 4.0 inside the countersink + 1.2), carrier x depth
piece (tenon), button x tell sleeve.
Coupling / channel (lead 1-2): paused by the owner (button placement may change). Design notes in this session's entries.
Carriers (lead 4): not started.
- STL EXPORT (owner-approved): all 49 parts of Part Studio 1, branch sidepads-r5c-x, workspace microversion
  43a901a25353ff9b02077e52 (= git 'CLASH_REPORT off' commit, review setting LONG/LOW/LOWER/D1/T0, pins fitted) ->
  models/seating/laterals/viewer/review_r5c/cad/stl/ (git-ignored, 18 MB, + the source zip). One ASCII STL per part,
  named by part name; the right-side copy of a same-named part carries ' (1)' etc. (tell sides by the sign of x).
  UNITS ARE METRES (the translation ignored units=millimeter): multiply by 1000.
  Route: POST /api/partstudios/.../translations {formatName STL, grouping false, all partIds} -> poll -> GET
  /api/documents/d/../externaldata/<id> (zip) -> POST to a loopback sink (scratchpad fsserve/stlsink.py, port 4398).
  The direct /stl endpoint redirects cross-origin (fetch fails); per-part translations hit 429 after 10.
- Measured from the STLs (mm): button x 153.0..164.1, z 212.2..256.4; carrier L x 113.1..164.5; rod x 138.2..159.7;
  carbon pins x 115.1..144.1 (y 32.5..43.5, z 173..193) -> candidate for the 'pipe out of the arm': check pins vs the
  carrier/depth surfaces locally.

## Session 9 (CAD lane 8) 2026-11-24 -- interferences (not collar/pod/button placement), press force
- Local clash (STL export 43a901a2, manifold3d, left side; right side mirrors): carrier x rod 100.6 (rod ran through the collar
  t' -21.3..-13.1), carrier x depth 43.6 (arm-root R1.5 fillet round the tenon root, 1.6 into the depth piece), wing x M5
  head 1.1 / 1.8, button x sleeve 6.1 (the STEM runs through the sleeve's bottom end, not the cap), wing x catch 0.64 (catch
  bearing-edge corner in the notch floor round, R~2.2 fitted), wing x return springs 0.30 (wall at t' 10.29, spring to 10.33).
- e584051 pushed (200, no notices): pinFace from the countersink cone (rays at r 3.2, axial -> d'), return springs end at the
  raycast wall - 0.02, catch 1.1 x 45 chamfer on the bearing face's bottom edge, rod bore rb to t' CATCH[2], sleeve split
  moved to the stem slot (stem +-2.5 + 0.3), arm-root round skips the tenon edges, CATCH_SPR_L 14.5 -> 14.7 (1.53 N at rest).
- Carbon pins (local, STL 43a901a2): pin y-4.5/z-9 (lower inboard, both sides) has NO skin from x_e+12.7 (void even at r1.6 =
  0.6 skin) -> the 'pipe' out of the curved LONG/LOW arm. Fix: PIN_L 29 -> 22, bore TPIN_IN 16.5 -> 9.5 (in-arm 9).
- Pad stack (local): ring barb 0.45 into the pad (deliberate snap, BARB 0.4), cover 1.1 (3 mm neoprene modelled unsqueezed in
  the groove), foam 0.19 (contact), depth 0.04 (contact). Nothing crosses the pad's front face. Pad screw not modelled.
- PRESS FORCE (press_x.py: statics per body, ALL sliding faces at mu incl. catch guide faces loaded by the 2 return springs,
  rod pressed onto its channel, button foot on its channel; catch lift 3.08 = 3.36 rod travel - 0.28 ceiling gap):
  | mu | as built start / full lift (N) | Lc 14.7: start / full | Lc 14.7, return springs unloaded |
  | 0.1 | 7.8 / 16.0 | 7.2 / 15.5 | 11.7 |
  | 0.15 | 15.1 / 28.0 | 14.3 / 27.2 | 18.4 |
  | 0.2 | 29.9 / 51.4 | 28.6 / 50.0 | 30.5 |
  | 0.3 | 160 / 246 (near self-lock) | 154 / 241 | 123 |
  Lane 7's 20 N = Fs 5.9 x ((1+mu)/(1-mu))^2, no guide friction. Target (<= 12 N at mu 0.2) is NOT reachable with the
  preload / lube / angle levers: catch preload can only drop 0.24 (>= 1.5 N at rest -> Lc <= 14.73); shallower rod/catch angle:
  lift >= 3.0 needed from 3.08 -> >= 44 deg (no gain); two cascaded 45 deg wedges + guide friction self-lock near mu 0.4.
- b76387a pushed + regen (mv 0fce541f): wing INFO, kit WARNING = only the known collar clearance / collar round / arm-root
  entries (arm-root edge count 25 -> 17 L / 15 R because the tenon edges are out; the failing edges are all collar-side,
  t' -15..-36). Export of all 49 parts -> stl/ (old set moved out of the repo). Local re-check: carrier x rod,
  carrier x depth, catch, return springs, button x sleeve (0.002 = contact): GONE both sides. Carbon pins: void 0 at r 2.2.
  M5 heads STILL 1.7 mm3: the overlap is on the low-z side only -> the head cone was built in F and sheared (tilted seat,
  ~0.3 deep at the bottom). 14e2a5f: screws + caps built on the true axis (PW = sheared PQ point), nuts stay sheared
  with their sheared pockets. Pushed; regen pending.
- 497b7da pushed + regen (~13 min, REST features 503 while it ran): plug side clearance cut + foam rim round.

## HANDOFF (session 9 end, lane 8) -- read this first
State: git laterals-r5c-x HEAD = Onshape 'Feature Studio 1' (pushed 497b7da code), Part Studio microversion
68ab69464d797843c48046cc: wing INFO, kit WARNING with ONLY the known entries (collar clearance shifted copies x2,
arm root round 5 of 17 edges x2; collar round no longer warns). No new warnings. All 49 parts exported to stl/ from
68ab6946 (METRES, x1000; names as lane 7; carbon pins now 'Ø2 x 22'). Tab closed, loopback servers stopped.
Interferences (local manifold3d, review setting, both sides alike), before (43a901a2) -> after (68ab6946), mm3:
  carrier x rod 100.6 -> 0 (rod bore rb through the collar to t' CATCH[2])
  carrier x depth piece 43.6 -> 0 (arm-root round no longer runs round the tenon root; tenon root now sharp, hidden)
  wing x M5 head z222/z266 1.1/1.8 -> 0 (seat from the countersink cone + screws/caps built on the TRUE pin axis, PW())
  wing x return springs 0.30 -> 0 (seated on the raycast back wall: 12.5 long)
  wing x catch 0.64 -> 0 (1.1 x 45 chamfer on the bearing face's bottom edge; notch floor round fits R~2.2)
  button x tell sleeve 6.1 -> 0.002 contact (it was the STEM through the sleeve's bottom: sleeve split = stem slot +0.3)
  foam outside the cover 166.5 -> 0 (foam rim R = cover rim R - 3)
  deliberate: spring end coils on pegs 4.5, nut crush ribs 0.43, nut x screw 1.5 (thread; nut stays sheared with its pocket)
  pad stack: ring barb 0.45 (snap), cover 1.1 (unsqueezed neoprene in the groove), foam 0.19 contact; nothing through the
  pad's front face. Pad screw is not modelled (cannot check its tip).
Carbon pins: were 29 (16 into the curved LONG/LOW arm): the lower inboard pin broke out from x_e+12.7 (the owner's 'pipe').
  Now 22 (13 tenon + 9 arm, bore to x_e+9.5): void 0 at r 2.2 (skin >= 1.2) for all 8. Only this setting checked;
  SHORT/HIGH arms curve less (drop 22) - recheck when those carriers exist. BOM/review pages that say 'Ø2 x 29' need updating.
Press force: see the table above (press_x.py). Done within the rules: catch spring 14.7 (1.53 N at rest), dry PTFE.
  NOT met: 50 N at mu 0.2, 27 N at 0.15; needs mu <= 0.08 for 12 N. Lane 7's 20 N ignored guide friction. Options for
  the owner (mechanism changes, not done): (1) one wedge stage instead of two (button B may allow the button to lift the
  catch directly); (2) take the return-spring load off the catch while pressing (the 8.3 N on the catch costs ~2 x mu x
  8.3 at the catch, x ~5 at the button); (3) catch as a pivoting rocker (pin friction instead of a guided slider);
  (4) shallower rod/catch angle is not possible: lift 3.0 needed from 3.36 travel -> >= 44 deg.
OPEN (lead items 2026-11-24):
  1. carrier x wing 177 mm3 (plug sides vs socket walls, t' -1..9, z 212-297, 0.4-0.65 proud of XA+XCLR at z 214-246
     and 259-276 measured by point probes; not 2.8 mm deep - 2.8 is the wall's d' coordinate). Tried: cut the plug by a
     crop of `wing` + copies shifted +-XCLR in d' right after the plug cuts (497b7da) -> removed only 0.04 mm3, so the
     `wing` handed to buildCarrierX does NOT have that wall material (the exported left_wing does). Next: find which wing
     state the kit sees (W2 fill pockets z 219.8-235.8 / 253-268 heal AFTER?), or cut with the final wing body; then
     delete or fix the no-op 'plug side clearance' block.
  2. stem foot outside the arm: NOT done - button B (owner choice) replaces the button/stem; lane 9.
  3. Collar clearance / collar + arm-root rounds: collar rework (lane 9). M5 pin positions move to (b2) t' -3.2 in lane 9:
     pinFace + PW() already follow PIN_T / PIN_Z.

## Session 10 (CAD lane 9) 2026-11-24 -- button B, release mechanism, pins (b2), carriers
Lane 9 started (base bac8d71). Order: (1) press-force decision by calculation, (2) collar loft + button B + new release,
(3) pins (b2) + nut tilt, (4) carrier x wing 177, (5) carbon skin all settings, (6) 8 carriers, (7) STL + local clash + review asm.
- started; progress section written first.
- STEP 1 DONE: PRESS-FORCE DECISION (press_b.py, python 3.12.3 stdlib, `python3 press_b.py > press_b.log`; EXIT=0).
  Correction to lane 8's load: the cam's last 9 deg is PURE ROTATION about PIV (t' -15.27, z 304), so the catch reacts the
  return springs' MOMENT: 4.13 N x (64 + 50) / 95.5 = 4.93 N on the catch face, not 8.26. (The present two-wedge design is
  still 14.0 / 42.1 / 193 N at mu 0.1 / 0.2 / 0.3 with that load.)
  Candidates, peak button force N at mu 0.1 / 0.15 / 0.2 / 0.3 (all sliding faces at mu, 2 mu Fr on the catch):
  | (i) one 45 deg wedge, button foot -> catch | 12.3 / 16.5 / 22.8 / 51.7 | also needs 4.2 stroke > 3.5 -> REJECT |
  | (ii-a) catch = rocker on a pin, t' rod | 20.8 / 25.1 / 30.4 / 45.0 | the pin carries the ~800 N fuse-x2 load -> REJECT |
  | (iii) bearing-face 'unloading' angle 5-15 deg | n/a | at the 348 N fuse the face pushes the catch UP 35-104 N vs 1.53 N spring -> UNSAFE, REJECT |
  | (ii-b) bell-crank SHAFT, foot face normal to d' | 8.8 / 11.4 / 14.7 / 25.0 | fails |
  | (ii-b') CHOSEN: bell-crank shaft, foot face normal to the press, tuned angles | 7.0 / 8.4 / 10.1 / 14.6 | MEETS <= 12 / <= 15 |
  CHOSEN MECHANISM (ii-b'): the release rod becomes a printed SHAFT that TURNS (no wedge anywhere):
   - shaft along t' at d' 6.7, z 235.8, Ø3.5 journals in Ø3.9 bores, rounded rear end as the thrust face (r ~0.75);
   - front ARM 8.79 long, leaning 30 deg toward +d' at rest, vertical at full press; its tip meets the button foot at z ~244
     (on the button's own axis: no tilt moment) on a foot face NORMAL TO THE PRESS (-x);
   - rear PADDLE r 6.5, 15 deg below horizontal at rest, +15 at full press: lift 3.36 (3.08 clear + 0.28 gap) for the 30 deg turn;
   - the CATCH keeps its block, pocket and bearing face (11 x 3.0) -> catch strength unchanged: catch x fuse 2.05 (xs_strength
     corner case; CATCH_A unchanged, nothing new in the load path); it gains a Ø4.4 STEM (one part) rising through the catch
     spring and a Ø5 hole in the pocket ceiling to a C-slot head (open toward -d', through in t') that takes the paddle tip
     both ways (two-way coupling: button <- paddle <- catch spring). Stem at d' 13 (2 off the catch centre; the spring sits on
     the same line, so only the face friction tilts the catch).
   - ONE spring type (unchanged), catch 1.53 N at rest; button return force left over the stroke >= 0.72 N at mu 0.3.
   - parts: shaft replaces the rod, stem is part of the catch -> no new loose parts; all moving parts internal (no pinch).
   - RETURN SPRINGS must move up out of the head's path: RET_Z 240/254 -> 245/259 (return moment -8.8%: 104 vs 114 N.mm/N).
   - Assembly: catch + spring from below (head passes through spring ID 4.8 and the Ø5 hole); button into the drop-in
     channel under the collar; shaft in along t' with the paddle sliding axially into the C-slot; crush-rib plug closes.
  Margin at mu 0.3 is thin (14.6 vs 15): dry PTFE on the catch faces stays in the BOM.
- Design detail settled while coding (lane 9):
  * collar + button lobe = ONE loft of 6 rounded-rect sections (t' -41 nose .. -14), trimmed by the REAR PLANE
    t' = -14.770 + 0.023 d' + 0.0005 z (l9/rearplane.py on the exported left wing: min gap 0.25, mean 0.55 on the flat front,
    max 1.5 where the lip starts to roll) and by the |x| 164.5 plane. No boolean with the wing, no shifted copies. The collar
    no longer fills the rolled lip (an R3 shadow groove round the plug at the mouth) - DEVIATION from lane 6-8 (lip seat).
  * button: r5b cap/flange/sleeve built along world x, crown 164.4 (Q) -> <= 164.5 after the shear. The cap's back has a pocket
    whose floor is the press face for the shaft arm's tip sphere (R1.8), so the arm tip sits on the button axis (no tilt).
    Fitted from OUTSIDE: split sleeve squeezed past the lip, flange snaps past the lip (0.1/side).
  * shaft + arm + paddle go in from the FRONT through a nose channel (d' 3.8.., z 234.5..248.9, t' -51..tArm+2) closed by the
    printed NOSE PLUG (= the lobe material inside the channel, 0.15 gap). The channel reaches the parent face in front of the
    button (t' < ~-32): the plug's face is flush (same trim plane) but there is a seam line there. OPEN for the owner.
  * catch: block unchanged + Ø4.4 stem at d' 13.5 with a C-slot head; catch spring round the stem; spring seat plate 1.3.
  * return springs RET_Z 240/254 -> 246/258 (head cavity top 241.9 + 0.85).
  * nut pockets + nuts on the true pin axis (PW / pinAxis), not sheared.
  * pins (b2): PIN_T -7 -> -3.2, SF_ON true. Wing regen (8e22679c): spot-face 1.5 deep both pins, full-circle land, rim R2 both.
- Onshape: kit builds both sides from mv 1e0e3c20 on; mv fa051ea2 / 62d34675: kit WARNING = ONLY 'tenon end round' (R1.0 on
  the tenon's end edges, hidden inside the depth piece; it was in the skip list before as well). Arm root R1.5 on all edges once
  the root round runs BEFORE the rear/parent trims. Collar R1.5 (12 edges). No shifted copies, no wing boolean on the collar.
- Local clash, export fa051ea2 (options/interfere.py fa051ea2 ../cad/stl; venv python, manifold3d; left side):
  carrier x release shaft 63.8 (shaft bore stopped at PLUG_T0+1 in the collar) -> fixed (bore + keyway to T_FRONT+1);
  catch x shaft 0.48 (sloped paddle plate under the C-head ceiling) -> fixed (paddle top level with the tip inside the head);
  nut x screw 1.5 -> 0.01 (nut on the true axis: FIXED); nut crush ribs 0.44 / 0.45 (deliberate); return spring coils 4.5 (deliberate);
  carrier x wing 152.8 = the plug's straight sides vs the socket walls that taper in over t' -1..9 (l9/sockwall.py: inner wall
  d' 2.15 -> 3.5, outer 19.85 -> 18.5; pieces l9/carwing.py: 68.2 inner z 214-247, 51.6 outer z 212-246, 10.2 outer z 260-276, ...).
  Lane 8's cut targeted `plug`, which after the peg union no longer held the plug body -> 0.04 removed. Now the cut runs on the
  united carrier (crop of the wing behind the collar + copies +-XCLR in d'). Result pending (push after 6bd769f).
- Low pin nut vs catch: nut z222 corners pointed at the catch pocket (t' gap 0.4 at the nut, less at the pocket) -> the z222
  nut + pocket turned 30 deg (flat toward the catch: gap ~1.0 to the catch pocket). The catch was not moved.
- ANTI-SPIN: the wing-crop boolean on the united carrier (c0db1ff push) was still regenerating after 15.5 min -> approach
  dropped. Replaced by an analytic taper of the plug sides (K + 'ti' / 'to': inner face d' >= 2.85 + 0.11 (t'+1), outer
  <= 18.98 - 0.135 (t'+1), z XZ +- 2, t' -2..10.5), cut from the plug with the other pockets.

## HANDOFF (session 10 end, lane 9) -- read this first
State: git laterals-r5c-x HEAD (local commits, NOT pushed) = Onshape 'Feature Studio 1'. Part Studio mv d335e382 (= FS of
6233dd3): wing INFO; kit WARNING with ONE entry, 'tenon end round' (R1.0 on the tenon's end edges, hidden in the depth piece;
it was in the skip list before too). The c0db1ff wing-boolean push regenerated for over 15 min and was dropped (anti-spin).
cad/stl = the full export of d335e382 (51 parts, METRES, names fixed: no 'Part Studio 1 - ' prefix, 'Ø' restored). Tab
closed, loopback servers (:4398 / :4399) stopped.
DONE:
  1 Press force (press_b.py / press_b.log): bell-crank SHAFT (it turns, no wedge anywhere). 10.1 N at mu 0.2, 14.6 N at mu 0.3
    (targets 12 / 15). Catch 1.53 N at rest. The catch block and its bearing face are unchanged, so catch x fuse stays 2.05
    (xs_strength corner case). ONE spring type. No new loose parts. Lane 8's catch load was corrected: 4.93 N (moment about PIV),
    not 8.26.
  2 Collar + button lobe are ONE loft, cut by the rear plane (>= 0.25 to the wing, l9/rearplane.py) and the |x| 164.5 face.
    No wing boolean and no shifted copies. Collar R1.5 on 12 edges; arm root R1.5 on all edges (the root round now runs before
    the trims). Button B sits flush: x 159.01..164.45, pressing -x. Shaft + arm + paddle, catch stem + C-head, nose plug.
  3 Pins (b2) at t' -3.2: spot-face 1.5 deep, full circle, rim R2 on both pins. Nuts and pockets are on the true axis (nut x
    screw 1.5 -> 0.01). The z222 nut + pocket are turned 30 deg so a flat faces the catch: nut pocket -> catch pocket ~0.9
    (bbox t' 0.9 vs 1.8). I moved the nut pocket, not the catch.
  4 Carrier x wing 152.8 -> 5.1 mm3 (l9/carwing.py). Cause: the socket walls taper in over t' -1..9 while the plug's sides were
    straight. Lane 8's cut aimed at `plug`, which no longer held the plug body after the peg union. Fix: an analytic taper on the
    plug sides. Remaining pieces: 2.36 floor-round corner (d' 16.7-18.7, z 212-215), 1.13 + 0.38 tooth tops at the back wall
    (t' 9.2-10, z 280-288; these were there before), and <= 0.44 each at the top round / bosses. NEXT: extend the taper into
    the floor and top rounds; add tooth-recess clearance at the back wall.
  Local clash, d335e382 (options/interfere.py d335e382 ../cad/stl, venv python + manifold3d; left side; right side kit-chair
  total 8.79): carrier x shaft 0, catch x shaft 0, button / sleeve / nose plug x anything 0. Deliberate: return spring coils
  4.53 x2, nut crush ribs 0.44 x2, nut x screw 0.01. Pad stack as in lane 8 (foam / cover / ring). Depth x pad 5.58 is a
  0.07-thin contact. Foam 18.7 % exposed, the same as before.
NEXT (in order):
  a. Carrier x wing remainder (see 4).
  b. Nose plug: crush ribs not modelled. Round the seam where the plug meets the parent face (that seam is OPEN for the owner).
  c. Carbon skin >= 1.2 on S/L x LO/HI and the 8 carriers. Set the kit feature's arm and LOW/HIGH per side (4 regens of about
     8 min each), export each one, run the lane-8 void check at r 2.2 round each carbon pin, plus carrier x wing per setting.
  d. Review assembly e/4aa2e4aa2a8d336ffd14fe73: NOT updated. It still has the old instances (rod; no nose plugs). Re-insert by
     REST (lane 6 method), then Fix in the UI. Colours come from the Part Studio.
  e. Repeat a full local clash after a-c; the STLs above are the baseline.
OPEN for the owner: (1) nose-plug seam on the parent face in front of the button (t' < ~-33.8); (2) the collar no longer fills
the rolled lip (an R3 shadow groove round the plug at the mouth); (3) return springs at z 246/257: return moment -8% (105 vs
114); (4) mu 0.3 margin 14.6 vs 15 N; (5) the button is fitted from outside (split sleeve squeezed in, flange snaps 0.1 per
side); (6) plug sides narrowed by the taper (up to 1.5 per side at t' 10).

## Session 11 (CAD lane 10) 2026-11-24 -- lead decisions 1-5 on lane 9's changes, finish a-e
Lane 10 started (base 219d612). Order: (1) nose-plug channel off the parent face + crush ribs + seam rounds, (2) collar to the
rolled lip (gap 0.25..0.5), (3) button pull-off >= 40 N (compute), (4) return lift 3 mm @ mu 0.3 (compute), (5) wobble @60,
then a carrier x wing 0, b carbon skin S/L x LO/HI, c 8 carriers, d export + interfere, e review assembly + 3 shots.
- started; progress section written first.
- DECISION 4 (return, springs z 246/257): l10/ret_wobble.py (venv python 3.12 + trimesh/scipy, on cad/stl = d335e382; log
  l10/ret_wobble.log, EXIT=0). Kit (left, review setting) 205 g (PETG solid), CG S t' -19.8 (4.5 in front of PIV -> gravity
  -9 N.mm). 3 mm nudge at the catch (z 212.75) = 1.88 deg about PIV. Springs 4.13 -> 1.88/2.31 N over the nudge; spring
  moment 434 N.mm at rest (was 471 at 240/254, -8 %). Friction at mu on every reaction at its worst lever from PIV:
  worst net return moment over the nudge +110 N.mm @ mu 0.2, +61 N.mm @ mu 0.3 -> RETURNS and clears the catch at mu 0.3.
- DECISION 5 (wobble @ 60 mm with the plug-side taper): same script, linearised 6-dof play LP over 16.5k carrier samples within
  1.5 of the wing (samples with gap < 0.05 = the open overlap pieces left out; catch not in the set). Free travel of a point
  60 mm from the mouth centre toward the pad, as built d335e382 (taper) vs fa051ea2 (straight sides), mm:
  one-sided max 0.889 (-t') vs 0.867; play (sum of opposite) d' 1.070 vs 0.730, t' 1.623 vs 1.475, z 0.969 vs 0.870.
  NOT <= 0.5 in free play, and it was not before the taper either (XCLR 0.35/side gives ~0.7-1.5 at 60 mm). The taper adds
  +0.34 d', +0.15 t', +0.10 z. In use the return springs preload the plug (8.3 N); the 0.5 target is the latch-coupon test's.
  RECORDED for the owner (lead: "if it doesn't, record the value").
- DECISION 3 (button pull-off): l10/pulloff.py (python3 stdlib; log l10/pulloff.log, EXIT=0). As built the 'snap' is a 0.1/side
  interference ledge: the flange rim (0.4 wide x 0.6) can't flex (56 % strain for 0.1), the split sleeve opens with 0.006 N, so
  retention = shaving the 0.1 ledge: ~318 N nominal but 0 N with a 0.1/side print error, and the same ledge must be shaved going
  in. NOT reliably >= 40 N -> REJECTED. Next: drop-in from under the collar (flange 13.4 behind a 12.4 sleeve rim, sleeve 13.4
  behind the 12.6 lip, no split): flange-rim shear ~1145 N.
- DECISION 1 analysis (nose channel): front insertion of the shaft can never keep the parent face clean: the collar's parent
  face (|x| 164.5) reaches d' 7.9 at t' -41 (fx = 39.22 + 0.764 t' in Q) while the bare shaft bore needs d' up to 8.65 and the
  arm/paddle d' 13-14.6. Rear insertion of the one-piece shaft leaves a < 0.5 wall to the child-side plug face (arm path).
  CHOSEN: (i) the ARM becomes its own small part (hub + arm + tip) placed in its cavity from the under-collar chimney (the same
  one the button drops in by); (ii) the SHAFT (Ø3.5 + paddle) goes in from the plug's REAR face (inside the mouth, hidden when
  seated) through the hub (double-D key), paddle sliding axially into the catch's C-slot; its rear keyway is cut at paddle
  -22 deg (7 deg past rest), so once the button holds the arm at rest the shaft can't back out; front end in a blind bore;
  (iii) no nose channel, no nose plug: the parent face is ONE flat face with only the button; (iv) the chimney is closed by an
  UNDER PLUG (seam on the collar underside, crush ribs, R1.5 seam edges).
- DECISION 3 follow-up: the drop-in channel from under the collar is NOT usable for button B: a chimney under the button (world
  x 155.5-162, y +-7.2) reaches d' 3.8 at t' -33 where the LOW arm root runs down to z 188-200 (l10/chim.py probes) -> it would
  cut the 22 x 31 arm root. "Deepen the snap" has no flexing member (rigid lip, 0.006 N sleeve). OPEN, recommendation for the
  lead: button captive ON THE ARM (tip pin along world y held in two jaws on the cap's back + an arm rest stop); not built.
- 3dcab5a pushed by REST (Feature Studio 1 mv 76171158..., no notices): rear shaft insertion + rear key plug (crush ribs) +
  arm part (GBG-SP-RA-r5c release arm, double-D key KEY_F 1.25, KEY_C 0.1) + blind front bore; nose channel + nose plug gone.
  Button unchanged (lane 9's, fitted from outside, after the arm part goes in through the button opening). Regen pending.
- DECISION 2 baseline (instrument for the lip fill): l10/lipgap.py on cad/stl d335e382: wing lip-zone samples (t' -14.8..-10.5,
  0..6 outside the plug stadium) to the carrier: min 0.21, p50 0.71, p95 2.31, max 3.40 mm; 64-83 % of samples > 0.5 in every
  45-deg sector -> the R3 shadow groove is all round the mouth. Target after the fill: max <= 0.5, min >= 0.25.
- 8925cf3 pushed (200) -> Part Studio 1 mv 18362330695c2b602de6d42f: wing INFO; kit WARNING with ONE entry 'tenon end round'
  (the known lane-9 one, R1.0 on the tenon end edges hidden in the depth piece). gbgCarrier: collar R1.5 (12 edges), arm root
  R1.5, return springs seated 12.5/12.5. First push (3dcab5a) failed 'rear key plug: expected 1 solid, found 3' (the carrier copy
  was already hollow there) -> key plug = box inside a fresh plug envelope.
- Export of all 53 parts (translation 6b05aa4b..., METRES) -> cad/stl (zip r5c_x_parts_18362330...zip; 'Ø' restored; the
  d335e382 STLs moved to the scratchpad). New parts: GBG-SP-RA-r5c release arm, GBG-SP-RK-r5c rear key plug; nose plug gone.
- Checks on 18362330 (venv python 3.12, trimesh/manifold3d):
  * l10/parentface.py: the carrier's +x flat face at x 164.5 = ONE connected region (1468 mm2), no other part on that plane;
    the button crown x 164.45 sits in it. DECISION 1 MET (no seam, no slot, no hole on the parent face).
  * options/interfere.py 18362330 ../cad/stl (EXIT=0, 802 s, options/interfere_18362330.json): release arm / release shaft x
    anything = 0 both sides; rear key plug x carrier 0.075 = its crush ribs (deliberate); carrier x left wing 5.12 (unchanged,
    step a), carrier x right wing 7.87; return-spring coils 4.53 x 4, nut crush ribs 0.44 x 4, nut x screw 0.01 (deliberate);
    pad stack as lane 8/9 (foam/cover/ring/depth contacts).

## HANDOFF (session 11 end, lane 10) -- read this first
State: git laterals-r5c-x HEAD (local, NOT pushed) = Onshape 'Feature Studio 1'; Part Studio 1 mv 18362330695c2b602de6d42f
(wing INFO, kit WARNING = only 'tenon end round'). cad/stl = full export of 18362330. Tab closed, :4398/:4399 stopped.
Local python: the old venv was gone; a new one is at <scratchpad>/l10venv (numpy trimesh manifold3d scipy rtree networkx).
DONE (lead decisions):
  1 Parent face clean: shaft now enters from the plug's REAR face (bore + paddle keyway, closed by the rear key plug with 2 crush
    ribs, hidden in the socket); the ARM is a separate part keyed on a double-D (flats +-1.25, +0.1) and goes into its cavity
    through the button opening before the button; front bore blind. Nose channel + nose plug removed. Assembly order: catch +
    spring from below (hold it at rest height) -> arm part through the button opening -> shaft from the rear (paddle slides into
    the C-slot, front through the hub) -> rear key plug -> sleeve + button from outside. The rear key plug is what keeps the
    shaft from backing out when the kit is off the chair (seated, the socket back wall does it too).
  3 Pull-off (l10/pulloff.py): as built 0..318 N (0.1/side ledge; 0 N with a 0.1 print error) -> REJECTED. The drop-in
    chimney under the collar would cut the LOW arm root (l10/chim.py) and there is no flexing member for a deeper snap.
    NOT FIXED: needs the lead's call. Proposal: button captive ON THE ARM (tip pin along world y in two jaws on the cap's back +
    an arm rest stop; jaws need clearance behind the cap, check the child-side wall near x 151 at full press).
  4 Return at z 246/257 (l10/ret_wobble.py): +61 N.mm net at mu 0.3 over the 3 mm (1.88 deg) nudge -> returns, clears the catch.
  5 Wobble @60 (same script): as built one-sided max 0.889, play d'/t'/z 1.07/1.62/0.97 vs 0.73/1.48/0.87 straight sides.
    > 0.5 before and after the taper: RECORDED.
NOT DONE (next lane starts here, in this order):
  2 Lip fill (collar to the rolled lip, gap 0.25..0.5): baseline l10/lipgap.py = max 3.40, p50 0.71. Build a fitted loft from
    sections measured on the exported wing (offset 0.35), union as a RING outside the plug (don't refill the plug's grooves),
    then check it over the motion poses (A8: the band near PIV moves diagonally).
  3 Button retention (above) once the lead decides.
  a carrier x wing 5.12 L (2.36 floor round d' 16.7-18.7 z 212-215; 1.13 + 0.38 tooth tops t' 9.2-10 z 280-288; <= 0.44 rest,
    l9/carwing.py) and 7.87 R: not touched by lane 10.
  b-c carbon skin S/L x LO/HI + the 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c; d full export + interfere; e review assembly
    e/4aa2e4aa2a8d336ffd14fe73 (still the OLD instances: rod + nose plug; insert release arm + rear key plug, drop the nose plug
    and the old rod, Fix, colours from the Part Studio; kit-off tab), 3 shots to review_r5c/cad/l10/. None started.

## Session 12 (CAD lane 11) 2026-11-24 -- button captive on the arm, lip gap, carrier x wing, REVIEW ASSEMBLY
Lane 11 started (base 6eaabde). Order: (1) button captive on the release arm (jaws + rest stop, pull-off >= 40 N incl. 0.1 print
error, wall near x 151 >= 1.2 at full press, delete the 0.1 ledge, assembly order), (2) lip gap 0.25-0.5 (l10/lipgap.py),
(3) carrier x wing 5.12 L / 7.87 R -> 0 or named, (4) REVIEW ASSEMBLY e/4aa2e4aa2a8d336ffd14fe73 + kit-off tab, 3 shots in
cad/l11/, "ASSEMBLY READY", (5) wobble bands 0.15/side, (6) carbon skin + 8 carriers, (7) final export + interfere.
- started; progress section written first.
- STEP 1 design (button captive on the release arm), FS commit f6e3560 + fixes:
  * button: no flange (the 0.1/side ledge is deleted). JAWS on the cap back: back bar 1.5 thick behind the arm's tip pin (0.15
    gap), two walls 1.2, roof; slot open BELOW only (z >= 244.9, pin slides up into it). Block clipped at d' >= 6.29 and the slot
    at d' >= 7.49 so the jaw's travel cavity stays >= 1.2 from the lobe's child skin at full press (skin at d' ~1.97 near x 151,
    z 250: l11 wall check on the 18362330 STLs said a plain box jaw left 0.25 mm there).
  * release arm: tip pin up 3 (was 2); bar 2.8 -> 3.6 wide and t' half-thickness 1.5 -> 1.75 (pull-off); REST-STOP LUG under
    the hub (3 wide, to 4.5 below the shaft axis) against the carrier's stop wall at d' 5.1 (0.1 gap at rest; also the insertion
    stop that lines the hub up with the shaft bore).
  * carrier: jaw travel cavity (rest..full press + 0.3, clipped), hub sweep (cylinders along +x, s 0.5..5), lug sweep + lug
    pocket (turn to full press). Pull-off (l11/pulloff_jaw.py, python3 stdlib, EXIT=0): weakest = shaft double-D 73 N nominal,
    67 N with every printed section 0.1 smaller; arm bar 89/81, jaw back bar 128/105, pin 143/132, lug 146-152 (target >= 40).
  * FS gotcha (cost 3 regen cycles): an op on `id + "bjc"` after KB = `id + "bc"` was in use made every later KB op fail with a
    bare 'Execution error' -> sibling ids must not be reopened; all cut tools now live under KB.
  * ASSEMBLY ORDER (one way only): 1 catch + spring from below; 2 tell sleeve squeezed in from outside; 3 hook the arm's tip pin
    up into the button's jaws (open only at the bottom; the arm hangs below the button, hub toward the child side); 4 push
    button + arm in through the sleeve until the arm's lug meets the stop wall (button flush); 5 shaft from the rear (paddle into
    the catch's C-slot, front through the hub's double-D); 6 rear key plug. Once the shaft is in, the pin can only leave the jaws
    downward = the arm turning ~28 deg past rest, which the lug stops at ~1.5 deg.
- STEP 1 iterations after f6e3560 (all local checks on full exports; venv python 3.12 + trimesh/manifold3d):
  * l11/captive_check.py (static / insertion along +x / press 25..100 % with the arm turned about the shaft axis / past rest):
    the vertical tip PIN tilted 30 deg with the arm and hit the jaws at full press (17-29 mm3) -> tip = SPHERE R1.8 (opSphere;
    fSphere is not exported by common.fs: bare 'Execution error'); the bar is 3.6 -> 2.0 wide (tapered) x 2.4 thick so it fits
    inside the sphere.
  * PRE-EXISTING (lane 9/10): the button cap ran into the arm HUB at full press (7.0 mm3 on the 18362330 export, so the stroke
    stopped short of 3.5) -> relief pocket in the cap back for hub + lug.
  * lug at 180 deg (straight down) could not pass the lip/sleeve stadium during insertion (l11/insert_check.py, 0.74 mm3) and hit
    the cap at full press -> lug = hub SECTOR 120..150 deg, r 3.6; stop wall = carrier at > 151.5 deg below the raised 'as'
    floor (234.5 -> 236).
  * 'sb' (KB shaft bore) stopped cutting in mv 23f2c0d9 (shaft x carrier 83.5 mm3 at t' -23..-14.5; cause not found) -> the bore
    is cut again on its own after the KB cut (id "bsb").
  * wall to the lobe's child skin near x 151 (l11/wall_skin.py, x <= 154.8): 1.18 on b175e096 -> 'as' d' min 3.95 -> 4.1 and
    jaw clip 6.99 -> 7.14 (pending). Baseline 18362330 (lane 10): 1.03 (the old 'as' box).
- STEP 1 DONE on Part Studio mv b897958d617925272ca1a2d3 (kit WARNING = only the known 'tenon end round'; export 53 parts):
  l11/captive_check.log: static 0 everywhere (sleeve^carrier 0.001 = contact); insertion of arm + button along x 0 to 8 mm;
  press 25/50/75/100 % 0 (button^carrier 0.010 at 100 % = the full-press stop face); 1.5 deg past rest 0, 3 deg 0.073 (the
  stop wall works). l11/insert_check.log: straight insertion (beta 0) 0.000 over s 0..16. l11/wall_skin.log: skin wall near
  x 151 = 1.31 (>= 1.2; lane 10 baseline 1.03), button at full press 1.58 from the skin. l11/parentface.log: parent face ONE
  region (1468 mm2). l11/pulloff_jaw.log (python3 stdlib): pull-off 59 N nominal / 50 N with every section 0.1 smaller
  (weakest: lug bearing, then arm bar at the hub); target >= 40.

ASSEMBLY READY -- workspace microversion 8d6ef6671bd6ba70295cc5f7 (Part Studio 1 mv b897958d617925272ca1a2d3)
- STEP 4 (done BEFORE steps 2-3, because the owner is waiting; the assembly is re-pointed in step 7 if parts change):
  Review assembly 'Side pads r5c X (review)' e/4aa2e4aa2a8d336ffd14fe73: all 49 old instances deleted (old rod / nose plug /
  broken carrier, button and sleeve references gone), all 53 current parts of Part Studio 1 inserted by REST at their Part Studio
  positions (release shaft, release arm, rear key plug, captive button with jaws, ... both sides), then ALL 53 FIXED in the UI
  (REST: 53/53 occurrences fixed; Onshape shows the info icon 'More than one part is fixed' on each, expected). Colours come from
  the Part Studio appearances (button + tell sleeve orange, printed kit light blue-grey, hardware steel, springs grey, carbon
  near-black, foam pale yellow, cover navy). Kit-off tab e/b6514e54144ba781186d0873: the 7 chair parts (current wing ids), fixed
  7/7. Checked in the browser: parent side (Right view: the parent face is one clean face with only the button), front, iso;
  nothing pokes through. Shots (headless render of the b897958d STLs, l11/render.py, venv python): l11/review_parent_b897958d.png,
  l11/review_front_b897958d.png, l11/review_threeq_b897958d.png, + l11/review_threeq_kitoff_b897958d.png.

## HANDOFF (session 12 end, lane 11) -- read this first
State: git laterals-r5c-x HEAD (local, NOT pushed) = Onshape 'Feature Studio 1'; Part Studio 1 mv b897958d617925272ca1a2d3
(wing INFO, kit WARNING = only the known 'tenon end round'). cad/stl = full export of b897958d (53 parts, names fixed, METRES).
Review assembly + kit-off tab current and fixed (ASSEMBLY READY above, workspace mv 8d6ef6671bd6ba70295cc5f7). Tab closed,
loopback servers :4398/:4399 stopped. Lane 10's d335e382/18362330 STLs are in <scratchpad>/stl_1836 (baseline).
DONE: step 1 (button captive on the release arm; numbers in the STEP 1 DONE entry), step 4 (review assembly + shots).
NOT DONE (next lane, in this order):
  2 Lip gap: unchanged, l11/lipgap_b897.log = min 0.21 p50 0.71 p95 2.33 max 3.40 (target 0.25..0.5; accept <= 1.0 after two
    failed tries). Plan from lane 10 stands: fitted loft from sections measured on the exported wing at offset 0.35, union as a
    RING outside the plug, no boolean with the wing; re-run A8 (the band near PIV moves diagonally).
  3 Carrier x wing: unchanged, l11/carwing_b897.log = 5.12 (L) / 7.87 (R) mm3 (pieces: l9/carwing.py; lane 9 list).
  5 Wobble bands (0.15/side at the throat + near the back, 0.35 elsewhere; check vs the swept path; l10/ret_wobble.py; coupon var).
  6 Carbon skin >= 1.2 on S/L x LO/HI + the 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c + STLs.
  7 Final export + options/interfere.py; re-point the review assembly (l11 method: delete all instances, insert all parts by
    REST, select all -> Fix in the UI; the Fix only lands once the assembly has finished loading -- reload the tab first).
Gotchas found this session:
  * FS ids: once an op used a sibling id (id + "bjc") after KB = id + "bc" was in use, every later KB op failed with a bare
    'Execution error'. Keep all ops of a group under one id prefix, created contiguously.
  * fSphere is not exported by common.fs (bare 'Execution error'); use opSphere.
  * The KB 'sb' shaft-bore stopped cutting in mv 23f2c0d9 (cause not found) -> it is cut again on its own (id "bsb").
  * The partstudio /featurescript endpoint returns 429 after many polls: poll /features in the background, read variables
    sparingly.
  * Button cap vs arm hub at full press was a lane 9/10 defect (7.0 mm3 on 18362330): now a relief pocket in the cap back.
Open for the owner / lead: the jaw back bar is supported by the +y wall and the roof only (no wall on the -d' side, to keep
1.2 to the lobe skin); pull-off 59 N nominal / 50 N at -0.1 is computed, not tested -> add the pull-off to the F11 coupon test.
The button-to-arm contact is now a sphere (point contact on the press face) instead of lane 9's vertical pin; the press-force
numbers of press_b.py assumed the same contact point, so they stand, but they are not re-run.

## Session 13 (CAD lane 12) 2026-11-24 -- press force re-run, lip gap, carrier x wing, wobble bands, carbon skin + carriers, final
Lane 12 started (base 6fbf9da, Part Studio mv b897958d, assembly mv 8d6ef667). Order (lead's LANE 12 UPDATE): (1) re-run
press_b.py for the ball-tip point contact (<= 12 N @ mu 0.2, <= 15 N @ mu 0.3) + contact stress on ball and press face,
(2) lip gap, (3) carrier x wing to 0, (4) wobble bands, (5) carbon skin + 8 carriers, (6) final export + interfere, re-point the
review assembly + kit-off tab, ASSEMBLY READY, shots in cad/l12/. The assembly is NOT touched before (6).
- started; progress section written first.
- STEP 1 (press force, ball tip), python3 3.12 stdlib, on the FS constants checked against the b897958d export
  (l12/geo_ball.py, venv: sphere centre S (11.10, -25.36, 245.12) R 1.799 = ARM_B; press face 0.09 from the ball at rest):
  l12/press_ball.py (log l12/press_ball.log, EXIT=0): exact rigid-body virtual work, contact at the ball surface, face slip in
  the arm's torque balance (N = T / (ds - mu |slip|), not lane 9's first-order T/ds (1 + mu slip/ds)), hub-face thrust rt 2.2
  (the arm is its own part since lane 10, so its t' push now goes to the hub face, not the shaft's sphere end).
  AS BUILT: max 11.0 N @ mu 0.2 (<= 12 PASS), 17.9 N @ mu 0.3 (<= 15 FAIL); start 6.9 / 14.5; mu 0.1: 7.2.
  Where the 17.9 comes from (same script): lane 9's own pin design under the exact friction form = 16.3 @ 0.3 (press_b.py's
  14.6 is the first-order form); the ball vs a point contact at the ball centre = +0.2; hub-face thrust 2.2 vs 0.75 = +1.4.
  Tried: (a) tilting the press face (l12/press_face.py, stroke held 3.4-3.6): best 16.3 @ 0.3; (b) bell-crank geometry search
  (r 5.5-8, paddle -20..30, lean, turn 20-44, arm <= 10.5): best 17.0; (c) thrust to the shaft's sphere end + journal necks
  (l12/press_options.log): rj 1.0 + rt 0.4 = 15.0 (needs a Ø2 journal: too weak in PETG), rj 1.25 + rt 0.75 = 15.7.
  -> <= 15 @ mu 0.3 is NOT reachable with this bell crank; needs the lead's call (accept 17.9 @ 0.3 / test on the coupon,
  silicone grease on the ball + journals (mu 0.1 -> 7.2 N), or rework the release).
  Return (plug out, button pushed back by the catch spring through the linkage): min 0.69 N @ mu 0.3 (> 0, returns).
  Stroke: the 0.09 rest gap is free travel -> turn 29.3 deg, catch lift 3.28 (clears at 3.08).
  CONTACT STRESS (Hertz, PETG E 2.0 GPa nu 0.38, ball R1.8 on the flat press face, both PETG): 11.0 N -> a 0.23 mm,
  p0 96 MPa; 17.9 N -> a 0.27, p0 113 MPa, max shear 35 MPa at 0.13 below. Elastic only up to 1.5 N (p0 = 50 MPa), so the
  first presses yield a spot on BOTH the ball and the face: fully plastic flat at 17.9 N r 0.20-0.24 mm, 11-16 um deep
  (hardness 100-150 MPa), then shakedown. Stroke loss <= 0.03 vs 0.20 lift margin: OK. Over-press is taken by the button's
  full-press stop face (captive_check 100 %), not by the ball. Note for F11: check the ball/face after 200 presses.
- STEP 2 (lip gap) design: the gap is the collar's flat back (COL_REAR plane) against the wing's ROLLED lip round (R~2-3 from the
  front face into the socket wall), plus on the parent (+d') side the collar's R3 back-outer round against the bulge's lip. The
  socket wall itself sits 0.35 from the plug from t' -11 on (l12 probes), so no sweep widening at the mouth.
  Method (no boolean with the wing): l12/lipring.py measures, on the exported left wing (S frame), the 0.375 offset of the lip in
  46 radial section planes round the plug stadium (each profile = the most forward offset over its half-spacing to both
  neighbours, so the loft between profiles cannot come closer); FS 'lipRing' = two smooth lofts (bottom / top end) of those
  planar profiles (lines + one fitted spline), clipped by the collar loft (now extended to t' -9) and the parent-face plane;
  the collar's rear trim moves to t' -15.0 inside the ring. Local prediction (ring mesh from the same profiles, l12/lipring.log):
  lip inside the collar's flat back (dd < 3): now min 0.21 p50 0.57 p95 1.39 max 2.31 -> min 0.21 p50 0.38 p95 0.52 max 0.77
  (the 0.21 is the plug top vs the socket roof at t' -11..-10, not the ring); swept ring x wing over 62 FS-motion poses = 0.000.
  lipgap.py's dd < 6 zone also counts the wing's front face beyond the collar's outline (no collar there): max 2.0 by geometry.
- INCIDENT: the first ring push (3f404fd) made the kit feature fail (Part Studio left 11 bodies, mv 58524f4e) for ~20 min, so the
  review assembly's kit instances were unresolved meanwhile. Reverted by pushing the b897958d FS (mv 900e79cd, 53 parts again).
  The partstudio /featurescript endpoint answered 429 for > 20 min, so the error text could not be read. The ring is now
  GUARDED (any failure -> named warning, carrier built without it) so a ring failure can no longer break the kit.
- STEP 3 (carrier x wing) design: l12/carwing_depth.py: the pieces are real (0.1-0.5 deep, not tessellation). l12/relief.py:
  8 plug RELIEF cuts, each a box round one piece (+0.8) beyond the plane fitted to the facing wing faces, moved 0.35 off them
  (floor +d/-d corners, roof -d/+d corners, block rear corners at the teeth, tooth-slot and boss-groove edges on -d'). Locally:
  L 5.12 -> 0.025 mm3, R 7.87 -> 0.024 (residue < 0.013 per piece); 146 mm3 of plug removed in total.
- STEP 5 (wobble bands) PREDICTION before CAD (l12/bands.py on the b897958d export, venv python 3.12 + scipy LP = lane 10's
  ret_wobble.py model; log l12/bands_b897.log, EXIT=0): bands only on the plug's d' sides (the whole insertion motion is in the
  t'-z plane, so a d' face slides in its own plane at every pose = no new overlap by construction; z bands WOULD hit the socket
  during the pitch). No bands: max one-sided 0.951 (+d' 0.525, -d' 0.526, +t' 0.742, -t' 0.951, +z 0.398, -z 0.611).
  Throat t' -11..-5 + back t' 4..9.5 at 0.15/side: +d' 0.160, -d' 0.001, +t' 0.392, -t' 0.818, +z 0.317, -z 0.564.
  -> the d' wobble goes, but the worst direction is -t' (0.82: the 60 mm point moving out of the socket = axial play + pitch,
  set by the tooth / cam clearances; the catch is not in the LP set, as lane 10) and -z 0.56. d' bands cannot reach <= 0.5;
  NOT BUILT: needs the lead's call (bands still worth it for d'; -t' needs tooth/catch clearance or the catch counted).
  Side gaps measured: 0.35 at t' -12..-6, 0.64-0.86 at t' -3..9 (the lane 9 taper).
- Onshape pushes (REST, 'Feature Studio 1'): 59faa3b fixed a compile error I introduced (RELIEF const: the ',' after a '//'
  comment -> featurespecs 0 -> the Part Studio had 0 parts for ~15 min, mv 495cdd82); 814e59f: 'carrier: pockets: Execution
  error' = the relief half-space ops used a sibling id between K ops (lane 11's gotcha) -> moved under K; f2fd554 = current.
  How to read the kit's message without the (throttled, 429 for > 1 h) /featurescript endpoint: open Part Studio 1 in a tab,
  scroll the feature list to the bottom, hover 'GbG Side Pad X kit (r5c) 1', read document.body.innerText ('Finish skipped' /
  'did not regenerate properly' ... the last stage before ': <error>').
- STEP 3 DONE on workspace mv 70b4c457e2862b7984780c51 (FS f2fd554, export of all 53 parts in
  <scratchpad>/r5c_x_parts_70b4c457.zip -> <scratchpad>/stl_70b4; checks l12/checks.sh -> l12/*_70b4.log, venv python 3.12):
  carrier x wing L 0.03 / R 0.00 mm3 (l12/carwing_70b4.log; was 5.12 / 7.87 on b897958d, l12/carwing_b897.log). Unchanged
  vs b897958d: parent face ONE region (1478 mm2), captive static/insert/press 0 (button^car 0.010 = full-press stop), straight
  arm insertion 0.000, skin wall near x 151 1.31 (>= 1.2).
- STEP 2 NOT DONE: the ring lofts do not union in Onshape: face-to-face (A|B at z 255) -> BOOLEAN_NON_MANIFOLD_RESULT; 4 mm
  overlap -> BOOLEAN_INVALID (suspect: the 23-profile lofts twist = automatic vertex matching between the 5-edge profiles, or
  near-coincident overlap faces). The guard works: kit WARNING 'lip ring failed at lofts (...): carrier built WITHOUT the
  ring' + the old rear plane (COL_REAR_NORING) -> lip gap as before (collar zone dd < 3: min 0.21 p50 0.59 p95 1.41 max 2.31;
  lipgap.py zone max 3.48). A single swept envelope profile is NOT an option (l12 estimate: +0.4 p50, up to +5 at the bottom).
  Next try: per-profile explicit loft vertex matching (opLoft connections), or lofts between neighbouring stations only with
  their own overlap, test them first in a scratch Part Studio (not Part Studio 1: every failed push breaks the review assembly).

ASSEMBLY READY -- workspace microversion 70b4c457e2862b7984780c51 (FS f2fd554: plug reliefs in, lip ring NOT in)
- The review assembly e/4aa2e4aa2a8d336ffd14fe73 and the kit-off tab e/b6514e54144ba781186d0873 were NOT deleted or re-pointed:
  they follow Part Studio 1 in the same workspace, and REST says all 53 / 7 instances resolve to current part ids (0 missing,
  0 suppressed). Their fixed state is lane 11's (not re-clicked; not re-checked in the UI). Shots (headless, l11/render.py on
  the 70b4c457 export): l12/review_parent_70b4c457.png, l12/review_front_70b4c457.png, l12/review_threeq_70b4c457.png,
  l12/review_threeq_kitoff_70b4c457.png. cad/stl = the 70b4c457 export (53 parts, METRES).

## HANDOFF (session 13 end, lane 12) -- read this first
State: git laterals-r5c-x HEAD (local, NOT pushed) = Onshape 'Feature Studio 1'; workspace mv 70b4c457 (wing INFO; kit WARNING =
'lip ring failed at lofts (BOOLEAN_INVALID): carrier built WITHOUT the ring' + the known 'tenon end round'). cad/stl = 70b4c457.
Tab closed; loopback servers :4398/:4399 stopped (scratchpad/fsserve/serve.py now also serves /old = fs_b897.fs for a revert,
and /eval). Local checks: bash l12/checks.sh <stl dir> <tag> (carwing depth, lip gap, parent face, captive, insert, skin wall).
DONE:
  1 press force with the ball tip (l12/press_ball.py): 11.0 N @ mu 0.2 PASS; 17.9 N @ mu 0.3 FAIL (<= 15). Lane 9's 14.6 used a
    first-order friction form (exact: 16.3); the ball adds +0.2, the separate arm's hub-face thrust +1.4. Three fixes tried
    (face tilt 16.3, crank geometry 17.0, journal/thrust radii 15.0 only with a too-thin journal). LEAD'S CALL. Contact:
    Hertz p0 96-113 MPa > PETG yield -> a 0.2 mm flat, 11-16 um, then shakedown; return 0.69 N @ 0.3; lift 3.28 > 3.08.
  3 carrier x wing: L 0.03 / R 0.00 mm3 (8 plug reliefs, l12/relief.py, on mv 70b4c457).
NOT DONE (next lane, in this order):
  2 Lip gap: lip ring designed + measured (l12/lipring.py; local prediction collar zone p95 0.52 max 0.77, sweep 0) but the
    Onshape lofts do not union (non-manifold face-to-face, invalid with a 4 mm overlap). Try explicit loft vertex matching or
    short neighbour-to-neighbour lofts, in a SCRATCH Part Studio first. Two tries failed -> the lead allows <= 1.0: today the
    collar zone max is 2.31.
  5 Wobble bands: predicted only (l12/bands.py): d' bands 0.15 take d' 0.53 -> 0.16, but the worst direction is -t' 0.82
    (axial/pitch play from tooth/cam clearances, catch not in the LP): bands alone cannot reach 0.5. Lead's call; not built.
  6 Carbon skin + the 8 carriers AR-{L,R}-{S,L}-{LO,HI}-r5c + STLs: not started.
  7 Final export + options/interfere.py on the final parts; the assembly then needs only a check (instances follow Part Studio 1).
Gotchas this session:
  * A comma after a '//' comment in a generated const array = Feature Studio compile failure = 0 parts in Part Studio 1 and a
    broken review assembly. Check GET .../featurestudios/.../featurespecs (2 specs) right after every push.
  * Any op on an id outside K between K ops -> 'carrier: pockets: Execution error' (keep helper ops under the K sub-id).
  * The /partstudios/.../featurescript endpoint stayed 429 for > 1 h after ~6 calls; poll /parts instead, read messages in the UI.

## Session 14 (CAD lane 13) 2026-11-24 -- lip ring (one bounded try, scratch), wobble bands + preload, carbon skin, 8 carriers, final
Lane 13 started (base 627ba4c, Part Studio mv 70b4c457). Order (lane 13 brief): (1) lip ring ONE bounded try in a SCRATCH
Feature Studio + Part Studio ('SCRATCH lane13', deleted at the end), 45 min / 2 failures, then DEVIATION; lipgap zone fix;
(2) wobble bands 0.15 + wobble with return-spring preload (pass <= 0.5 under 20 N rock); (3) carbon skin >= 1.2; (4) 8 carriers;
(5) final export + l12/checks.sh; (6) assembly check + shots in cad/l13/, ASSEMBLY READY; (7) ACCEPTANCE.md.
Lead's decision 1 (recorded): press 11.0 N @ mu 0.2 ACCEPTED (C2 PASS); 17.9 N @ mu 0.3 = DEVIATION, mitigation dry PTFE on the
ball, journals, catch faces (BOM + print guide), coupon measures the real force; contact 96-113 MPa + wear-in as recorded above.
HARD RULE: Feature Studio 1 only gets code that already built in scratch; after every push: featurespecs == 2 and Part Studio 1
full part count (53), else revert within 2 min.
- started; progress section written first.
- STEP 2 (wobble, decision 2) LOCAL DESIGN + preload model (venv python 3.12 + trimesh/manifold3d/scipy, on the 70b4c457 export):
  l13/wobble_preload.py = l10/ret_wobble.py's contact LP + the catch as an obstacle + constant loads: 2 return springs 4.13 N
  each (k 1.18 x (16 - 12.5)) along -t' through (d' 11, z 246/257), and a 20 N rock at the 60 mm point; the rest = max work
  of the loads over the contact-feasible twists; seated rest = springs only (closest to nominal where the springs do no work).
  Bands: l13/bands13.py + l13/_final_bands.py: flat d' faces (a d' face rotating about the d' pitch axis stays in its plane;
  a tilted face does not -> the first try with a plane fitted to the tapered back wall swept 28-35 mm3 into the wing at the
  pure-rotation start, rejected), ramped 1.5 at the ends. Throat t' -11..-6.5 faces d' 2.396 / 19.641 (= wall 2.246 / 19.791
  -/+ 0.15); back t' 2..6 faces d' 3.35 / 18.60 (the widest flat face whose 0.15-grown band sweeps 0 into the wing over 91
  poses with the plug's groove/recess prisms removed; the back wall is the swept envelope + the wedge taper, so the back band
  can only be 0.15 off at its closest point). Locally: bands x wing seated <= 0.002 mm3, grown 0.15 swept <= 1e-5 mm3;
  carrier+bands swept x wing 0.029 vs 0.025 without (l13/final_bands_70b4.log).
  WOBBLE at 60 mm (l13/wobble_preload_*_s{0,1}.log, two sample seeds; the spread is the sampling):
    no bands: free play max 0.71-0.76; PRELOADED + 20 N rock 1.21-1.37 (-t'), peak-to-peak t' 1.35-1.39
    bands 0.15: free play max 0.52-0.63; PRELOADED + 20 N rock 0.77-0.82, peak-to-peak d' 0.82-0.91, t' 0.93-1.18, z 0.57-0.65
  The preload does NOT take up the play under a 20 N rock: the springs give 8.3 N / ~430 N.mm about the pitch axis, the rock
  1200 N.mm; the preload holds only up to a ~1-3 N rock (same log, 'rock x N' rows). -> FAIL vs <= 0.5: DEVIATION for the
  owner; the band clearance (BAND13 in the FS) is a coupon variable (F3 ladder: 0.10 / 0.15 / 0.25).
- SCRATCH: Feature Studio 'SCRATCH lane13' (e 074059e50c42f56a65156a43) + Part Studio 'SCRATCH lane13' (e e454fb1d15df0ce449a68929,
  a UI duplicate of Part Studio 1 with its FS1 kit SUPPRESSED and a kit instance from the scratch FS added by REST,
  'SCRATCH kit lane13', same params as the review setting). Feature Studio 1 / Part Studio 1 untouched (53 parts, 2 specs).
  Edits are generated by l13/patch_fs.py from the git FS (so FS1 gets exactly what built in scratch).
- STEP 1 LIP RING: ONE bounded attempt (offset/thicken of the mouth faces, lead's option 3; ~35 min, 2 failures) -> STOPPED.
  lipRing13: copy of the wing cropped to the mouth box (S d' -3..25, t' -18..-9.3, z 203..307), its 16-17 wing faces ->
  try 1 (opExtractSurface offset 0.375 + opThicken 2.5): both signs fail: DIRECT_EDIT_OFFSET_FACE_FAILED (left; and the
  right's -), THICKEN_FAILED (right's +). try 2 (same build, route B: opThicken of the faces themselves 2.875 and 0.375,
  subtract): THICKEN_FAILED both signs, both sides. Likely cause: the mouth faces include rounds smaller than the offset
  (R1.5/R2 lip/wall rounds, concave from the air side) -> the offset surface self-intersects. Guarded: the kit built without it.
  -> DEVIATION for the owner: no lip ring; gap left as built. lipgap zone FIXED (l13/lipgap3.py: only wing lip samples whose
  ray out of the mouth (-t') hits the carrier within 6 mm, i.e. really under the collar): on 70b4c457 under the collar
  n 8840, min 0.21 p50 0.66 p95 1.60 MAX 2.28 (> 0.5 on 71 %); the excluded bare-face samples (old zone) were 1.44..3.45.
  The FS now drops lane 12's always-failing lofted ring (and its 50 rows of profile data): no 'lip ring failed' warning.
- STEP 2 BUILT (scratch first): FS bands (BANDS13 / BAND13 = 0.15, RAMP13 1.5) built in 'SCRATCH lane13' with only the known
  'tenon end round' warning; local battery on that export (l13/*_scr.log) = 70b4c457 values (carwing 0.03/0.00, parent face 1
  region 1478 mm2, captive/press 0, arm insertion beta 0 = 0.000 identical, wall skin 1.31) + lipgap3 min 0.15 = the throat
  band at its design 0.15 from the socket wall inside the lip zone.
- STEP 3 CARBON SKIN (l13/carbon_skin.py: points on r = 1.15 + 1.2 round each pin axis must be inside the carrier; negative
  control SKIN=2.0 -> FAIL 1.84 / 7.5 % outside, l13/carbon_skin_70b4_negctl.log): all 8 settings both sides (carrier-set
  exports l13/carbon_skin_scr{L,R}.log, 24 pins each) WORST 1.66 -> PASS (>= 1.2).
- STEP 4 CARRIERS: kit checkSet 'Carrier set, left/right' (CAR_L / CAR_R) builds only AR-{L|R}-{S,L}-{LO,HI}-r5c + their carbon
  pins (named with the code), engraved. Scratch: l13/carrierset_scr.log: all |x| max 164.50, x own wing 0.024-0.025 mm3
  (the same residue as the review carrier). Kit message (both sides): LO carriers clean; HI carriers: 'arm root round: 1 of 4
  edges could not take R1.5' at the collar NOSE (S d 3.6 t -41.8 z 233.6 for S-HI; d 3.9 t -42.1 z 243.7 for L-HI) and
  'collar round: 1 of 9 edges could not take R1.5' (L-HI, d 4.2 t -42.4 z 241, dihedral 44.9) -> D1 OPEN for the HI carriers
  (named, not fixed: where the rising arm leaves the collar's nose).
- FEATURE STUDIO 1 PUSH (24841cd code = the scratch-built file, cmp identical): POST 200, featurespecs 2, Part Studio 1 53 parts
  (after a 200 s regen), element mv 106226a554acebdade629355. Export of the 53 parts -> <scratchpad>/r5c_x_parts_106226a5.zip
  -> <scratchpad>/stl_1062. l13/checks.sh -> l13/*_1062.log (same values as the scratch export) and options/interfere.py ->
  options/interfere_l13_1062.json: every overlap is deliberate (springs on pegs, nut crush ribs, thread, clip-ring barb,
  neoprene/foam squeeze, rear key plug crush ribs 0.075) or a contact sheet (depth x pad 0.07 thick 5.58, depth x clip ring
  0.05 thick 0.645, unchanged since lane 10) or the carrier x wing residue 0.025/0.024 -> 0 non-deliberate overlaps.
- Carriers Part Studio 'Side pads r5c X - carriers AR-{L,R}-{S,L}-{LO,HI} (8)' (e d305c538e4409422fdf714b4) = a duplicate of
  Part Studio 1 with its review kit suppressed + 'Carrier set left' + 'Carrier set right' (FS1).
- CARRIERS: the 'Carrier set right' feature would not insert in the carriers Part Studio (REST POST 409 'feature list becoming
  invalid', then 500 after 330 s; the same code built the right set in scratch by editing the left feature) -> stopped after 2
  (anti-spin). The tab holds the LEFT set (27 parts, its export identical to the scratch left set: volumes/bounds equal to 0.1
  mm3 / 0.0 mm). cad/stl/carriers/ = left set from that tab + right set from the scratch export of the SAME FS (git-ignored, METRES).
  To get the right set in the tab: edit 'Carrier set left' -> Check = 'Carrier set, right' in a second copy, or retry the insert.

ASSEMBLY READY -- workspace microversion 52e8b57662c358a224d05bd0 (Part Studio 1 element mv 106226a554acebdade629355;
review assembly mv 61c0a8456fd4aebb582b4273; kit-off mv 9d9831abd7c3223bb7deabf0)
- REST: review 53 instances, kit-off 7, all from Part Studio 1, 0 missing part ids, 0 suppressed, ALL FIXED (53 / 7). In the
  browser every instance shows the expected 'More than one part is fixed' note (everything is fixed by design).
- Looked at in Onshape: full chair zoom-to-fit, parent side (Right view), front, 3/4, kit-off tab. Shots:
  l13/review_fullchair_106226a5.jpg, l13/review_parent_106226a5.jpg, l13/review_front_106226a5.jpg,
  l13/review_threeq_106226a5.jpg, l13/review_kitoff_106226a5.jpg.
- ACCEPTANCE.md: every line marked PASS / DEVIATION / OPEN with evidence; A4/A7/C1/C4 wording updated.

## HANDOFF (session 14 end, lane 13) -- read this first
State: git laterals-r5c-x HEAD (local, NOT pushed) = Onshape 'Feature Studio 1' (24841cd code); Part Studio 1 53 parts, kit
WARNING = only 'tenon end round'. cad/stl = the 106226a5 export + cad/stl/carriers (8 carriers + pins).
DONE: wobble bands (d' only, 0.15) built + preload wobble model; carbon skin all 8 settings (1.66); the 8 carriers (kit
'Carrier set' mode); final export + battery + interfere (0 non-deliberate); assembly checked + shots; ACCEPTANCE marked.
DEVIATIONS for the owner: (1) lip ring not built (2 bounded attempts failed), gap under the collar max 2.33 / p95 1.61
(l13/lipgap3_1062.log); (2) wobble 0.77-0.82 at 60 mm under a 20 N rock with preload + bands (target 0.5; the 8.3 N spring
preload only holds a 1-3 N rock) -> coupon variable BAND13; (3) press 17.9 N @ mu 0.3 (PTFE, coupon); (4) HI carriers: one
nose edge each not R1.5.
OPEN: carriers tab right set; D1 HI nose rounds; B3 re-run; D2, D7, D9, E2, F2/F2b/F3/F3b/F4/F5/F7/F8, G1/G3 (see ACCEPTANCE).
Scratch elements SCRATCH lane13 (Feature Studio + Part Studio): DELETED (REST 200 x2); after it Part Studio 1 = 53 parts, 2 specs. Tab closed, loopback server :4413 stopped. The local carrier+bands mesh is <scratchpad>/l13/carrier_bands_0.15.stl.
Gotchas: (a) POST /features blocks until the regen ends; on a fresh duplicate it times out (500) but may still apply -> read
the list before retrying; (b) GET /partstudios/.../features stayed 429 all session; (c) a CAR_R insert next to CAR_L gave 409.

## Session 15 (CAD lane 14) 2026-11-24 -- close the OPEN acceptance items
Lane 14 started (base 049e858, Part Studio 1 mv 106226a5). Order (lane 14 brief): (1) HI carrier nose rounds R1.5 (scratch first,
then FS1; PS1 53 parts / 2 specs); (2) right carrier set into the carriers tab (one retry, else its own tab 'Side pads r5c X -
carriers right (4)'); (3) list stray scratch/test tabs (no delete); (4) B3 strength on as-built dims; (5) F2b print audit on
STLs per print orientation; (6) F3b tolerance table; (7) F3 coupon part (feature option); (8) F4 BOM; (9) F5 rod gauge + F1
hidden-face part numbers; (10) F8 settings-matrix clash locally; (11) ACCEPTANCE.md.
HARD RULE: experiments only in 'SCRATCH lane14' Feature Studio + Part Studio (deleted at the end); FS1 only gets code that built
in scratch; after every FS1 push featurespecs == 2 and PS1 53 parts, else revert in 2 min.
- started; progress section written first.
- SCRATCH: Feature Studio 'SCRATCH lane14' (e 58d6b046cb1ac5e4c07297aa) + Part Studio 'SCRATCH lane14' (e d8fb3167c6a6eb3210e8194a,
  REST copy of the carriers tab; its FS1 'Carrier set left' and FS1 wing feature deleted IN THE SCRATCH COPY ONLY, wing re-added
  from the scratch FS). REST notes: POST /features blocks until the regen ends and answers 409 'feature list becoming invalid'
  when that regen runs past ~110 s (one carrier ~30 s); GET /features + /featurescript 429 all session (Retry-After 40447 s);
  feature ids readable from the UI DOM (div.os-list-item[feature-id]); /documenthistory returns only the last 50 entries.
- STEP 1 (D1 HI nose) in scratch, experiment feature 'L14 nose exp' (l14/patch_exp.py: variants of the nose section + radii):
  V0 as built = the known 3 failures; V1 radii up to R5: same edges fail; V2 nose cap fwd -43.6: arm roots clean, collar
  outline fails; V3 nose d' 2.5 R2.5: L-HI clean, S-HI nose-cap edges fail; V4 cap -44.5: collar outline fails; V5/V6 loft
  fails; V8 = V3 + z 227..255: S-HI + L-HI CLEAN on BOTH sides, but on S-LO it breaks the LO nose -> FIX = V8 for HI only
  (l14/patch_nose.py), LO keeps the as-built nose (clean).
- B3 (l14/xb_strength.py, as-built dims l14/b3_measure, tooth_map, catch_probe): teeth 3.21-3.26 x fuse PASS; catch part
  2.68-2.74 x (h 1.6) / 2.02-2.07 x (h 1.2) PASS; plug 1.45 x fuse = 1.46 x first-gives (t' 4 section) PASS (>= 1.3);
  WING DENT at the catch notch = 1.0 x first-gives FAIL (>= 1.3): the notch's front wall is only ~1.5 high at the catch's ends
  and slopes ~45 deg in the middle (curved floor + top round), so the catch bears on ~1.6 of its 3.0 drop (l14/catch_probe.log).
- F2b (l14/print_audit.py / print_audit_all.py): carrier UPRIGHT as fitted = 0 internal supports (parent-face-down: 300 mm2
  internal at 37.3 deg); small parts flat, 0 support; wing socket: teardrop flanks 45 deg in S = 43.4 deg in the world (lean),
  child-side tooth underside 43.1 -> fix l14/patch_roof.py (S slopes 1/(1-LD) so both print at 45.0 in the world).
- F3 coupon = kit option XCheck.COUPON (l14/patch_coupon.py); F1 catch engraved 'CT r5c' (l14/patch_f1.py); F5 gauge SP-2 22.
- STEP 3 STRAY TABS (branch workspace, listed, NOT deleted; the lead asks the owner). Onshape records every edit under the owner's
  account (all CAD agents work signed in as the owner), and /documenthistory returns only the last 50 entries (17:24 onward
  today), so "who" = the account + the content match below:
  * 'SP review test (scratch)' (Feature Studio, e b3bc87...): 111 754 chars of the ROUND 5 / r5b side-pad FeatureScript (features
    'GbG Side Pad Wing (chair)', 'GbG Side Pad r5', 'GbG Side Pad latch coupon (r5)'). It matches git e3bf9a4 (laterals r5b review
    fixes, 2026-11-19) except 39 diff lines: ROOT_R 3.5 + radii [3.5, 3.0, 2.5, 2.0], an older bar channel / spring seat /
    snap-notch box, 'Show carbon rod + pins', the older button print turn -> an r5b-session experiment on the arm-root round
    (2026-11-19, before e3bf9a4 landed). Copy: cad/l14/sp_review_test_scratch_contents.fs.
  * 'SP review (scratch)' (Part Studio, e 9272d0...): 0 parts (/parts returns []); its feature list is unreadable by REST (429);
    by name and tab position it is the Part Studio that went with the FS above (r5b session, 2026-11-19).
  * Other tabs that are NOT this lane's and NOT scratch by name: 'Assembly 1' + 'BOM : Assembly 1' (the document's original
    assembly), the headrest / pommel tabs, and the '(r5, outdated) ...' tabs (renamed by lane 6). 'SCRATCH lane14' x2 = mine,
    deleted at the end.
- SCRATCH verification of the FS1 candidate (= git 73e0d65, the exact file): wing feature from the scratch FS: INFO (83 s);
  review kit (both L-L-LO): 53 parts, only 'tenon end round' x2; coupon: 17 parts, only the vestigial 'tenon end round'
  (first try: gauge engraving targeted solids(gid) which included the text tools -> fixed by a transient body query).
  Carrier sets L + R in the same scratch studio as wing + kit + coupon: 'Part Studio failed to regenerate' (0 parts; too much in
  one studio) -> carriers verified via the experiment hook instead (V8 = the same section values; S-HI + L-HI both sides CLEAN).
  Scratch Part Studio deleted 21:32 (REST 200).
- FEATURE STUDIO 1 PUSH 21:23 UTC (73e0d65 code, cmp identical to the scratch-built file; the old FS1 == git 2bb4f31^ file,
  kept as <scratchpad>/l14/serve/fs1_049e.fs for a revert): featurespecs 2; Part Studio 1 53 parts after ~3.5 min regen; element
  mv 94c222af59dcf4c1a14d4146. Export (translation 6b060111..., METRES) -> <scratchpad>/stl_94c2 -> cad/stl (53). l14/checks.sh
  -> l14/*_94c2.log: carwing 0.03/0.00, lipgap3 under the collar max 2.31, carbon skin 1.66, parent face 1 region 1478 mm2,
  captive 0 (button^car 0.010 at full press), insertion identical to 1062, wall skin 1.31 / 1.57; options/interfere.py ->
  options/interfere_l14_94c2.json: same 8 non-'deliberate'-tagged rows as l13 (contact sheets, key plug ribs, carrier x wing
  residue 0.029/0.028 vs 0.025/0.024: the child-side tooth root 0.2 lower) -> 0 non-deliberate.
- STEP 2 (right carrier set): retry in the carriers tab = REST insert of 'Carrier set right' (suppressed) -> 500 after 330 s
  (lane 13's result again), but it APPLIED 4 min later (history 21:41, suppressed). -> fallback per brief: new tab 'Side pads r5c
  X - carriers right (4)' (e 8af50fa60aa433174d1d8ca5) = REST copy of the carriers tab, its 'Carrier set left' deleted, 'Carrier
  set right' (FS1) inserted suppressed (1 s) and unsuppressed in the UI (no REST timeout).
- Right tab 'carriers right (4)' after the UI unsuppress: 27 parts, message only 'tenon end round' (AR-R-S-HI collar R2 / arm
  root R2, AR-R-L-HI collar R2.5 / arm root R1.5). Left tab (renamed 'Side pads r5c X - carriers left (4)'): the late-applied
  suppressed right-set feature deleted; 'Carrier set left' with FS1 73e0d65: only 'tenon end round' (L-HI/S-HI same radii).
  Both re-exported (translations 6b0605dc...28/27) -> cad/stl/carriers (40 files); f8_local 0 non-deliberate; carbon skin 1.66.
- Review assembly (REST): 53 instances / kit-off 7, 0 suppressed, 0 missing part ids; assembly mv 5ae4ee0f..., kit-off fe3b4323...
  (instances follow Part Studio 1; not re-shot this lane: the review parts' outside is unchanged -- the roof/tooth are inside the
  socket, the catch text is in its pocket).
- CLEANUP: Scratch Part Studio deleted 21:32, scratch Feature Studio deleted (REST 200); after it Feature Studio 1 = 2 specs,
  Part Studio 1 = 53 parts. Tab closed; loopback server :4414 (PID 2958794) stopped.

## HANDOFF (session 15 end, lane 14) -- read this first
State: git laterals-r5c-x (local, NOT pushed) = Onshape 'Feature Studio 1' (73e0d65 code); Part Studio 1 mv 94c222af (53 parts,
kit WARNING = only 'tenon end round', wing INFO). cad/stl = the 94c2 export; cad/stl/carriers = both carrier tabs (FS 73e0d65).
DONE: D1 HI nose (V8 for HI only); right carrier set in its own tab; stray tabs listed (not deleted); B3 as-built table; F2/F2b
audit + roof/tooth lean fix; F3b fits table; F3 coupon option (XCheck.COUPON); F4 BOM_r5c.md; F5 gauge SP-2 22; F1 catch text;
F8 local (carriers x chair).
FOR THE OWNER / LEAD:
  (1) B3 FAIL: the wing's catch-notch wall dents at 1.0 x first-gives (bar 1.3): the catch bears on ~1.6 of its 3.0 drop (short,
      sloped notch front wall in the curved floor). Options in ACCEPTANCE B3 (vertical notch wall / deeper catch / coupon first).
  (2) F2b: the roof flanks print at 44.7 deg (t'-lean residual), the ridge R2 is a 2.8 strip.
  (3) The HI carriers' nose is 1.7 mm fuller toward the child side and 2 mm taller than the LO nose (D1 fix).
  (4) Stray tabs 'SP review test (scratch)' (r5b FS experiment, 2026-11-19) and 'SP review (scratch)' (0 parts): delete or keep?
OPEN: F8 full Onshape matrix (L01/L23/R01/R23 > 15 min each), coupon STL export (the option is not instanced in a tab), D2, D7,
D9, E2, F7 docs, F11, G1, G3.
Gotchas: (a) REST POST/DELETE /features block until the regen ends; > ~110 s -> 409, > ~330 s -> 500, and the change may still
apply minutes later: insert features SUPPRESSED (1 s) and unsuppress in the UI; (b) GET /features and /featurescript 429 all
session (Retry-After 40447 s); feature ids from the UI DOM (div.os-list-item[feature-id]); (c) a studio holding wing + kit + coupon
+ 8 carriers fails to regenerate (0 parts): one carrier set per tab; (d) /documenthistory = last 50 entries only; (e) exports:
POST .../translations {formatName STL, grouping false, partIds} -> /api/translations/<id> -> /documents/d/<d>/externaldata/<fid>.

## Session 16 (CAD lane 15) 2026-11-24 -- catch-notch strength fix + the last ACCEPTANCE lines
Lane 15 started (base c03b8f7, Part Studio 1 mv 94c222af). Order (lane 15 brief): (1) B3 notch front wall vertical over the full
3.0 catch drop (scratch first), re-run B3 (wing >= 1.3x, catch >= 2.0x), release lift 3.36 > drop + gap, insertion sweep 0;
(2) roof flanks >= 45.0 (t'-lean compensated); (3) coupon STLs (F3) + pin caps; (4) D2 pinch; (5) D7 pad-top vs armpit H1-H6;
(6) D9 status; (7) E2 depth pieces / tilt feet, D0 @15 margin >= 2; (8) F7 docs; (9) F11 test plan; (10) final export, l12/checks.sh,
assembly in the browser, shots cad/l15/, ASSEMBLY READY; (11) ACCEPTANCE every line. Lead decisions: HI nose fuller accepted
(confirm clear of child zone, |x| <= 165); stray tabs left; NO Onshape version save.
HARD RULE: experiments only in 'SCRATCH lane15' Feature Studio + Part Studio (deleted at the end); FS1 only gets code built in
scratch; after every FS1 push featurespecs == 2 and PS1 53 parts, else revert in 2 min.
- started; progress section written first.
- B3 investigation (local, on the 94c2 STLs): l15/notch_sec.py (sections, l15/notch_sec_94c2.png), l15/floor_env.py, l15/release_sweep.py,
  l15/notch_limit.py, l15/xb15_strength.py -> see the B3 block below (written when closed).
- SCRATCH: Feature Studio 'SCRATCH lane15' e 9d613a1f088f7317cac39a04 (fs15 = FS1 + ROOF_ANG 46, l15/patch_roof46.py): 2 specs.
- SCRATCH Part Studio 'SCRATCH lane15' e 1e0bc220d3c8b9d3f789dbff (REST copy of PS1; its FS1 kit + wing X deleted IN THE COPY;
  wing X + kit re-inserted from the scratch FS, suppressed, then unsuppressed by REST: wing 80 s INFO; kit ~38-56 s WARNING).
  REST notes: GET /features still 429; POST /features works in the legacy {feature:{type:134,typeName:'BTMFeature',message:{...}}}
  format with namespace e<fs>::m<ELEMENT microversion> (not the document microversion); copy = POST /api/elements/copyelement/
  <did>/workspace/<wid>; rename = POST /api/metadata/d/w/e {properties:[{propertyId of 'Name', value}]}.
- Scratch results: roof main flanks 44.9 -> 46.0 (l15/roof_main_94c2_vs_scr15.log); coupon 17 parts exported (cad/stl/coupon,
  git-ignored); kit L D0 + T0 / T8A / T15A / T15B with flush caps: message only 'tenon end round'; caps exported; E2 D0 FAIL
  (l15/e2_depth.log: the pad-screw nut pockets end 0.05 from the tenon-tip step at D0 T0).
- FS1 PUSH (fs15 = git d7b253e FS, cmp-identical to the scratch-built file): featurespecs 2; PS1 regen running.
- PS1 after the FS1 push: 53 parts (regen ~170 s), featurespecs 2, element mv ca99a695999c5664dc73a3b2. Export (translation,
  METRES, binary) -> <scratchpad>/stl_ca99 -> cad/stl (53, same names; geometry changed only in the wings: left wing -33.5 mm3 =
  the steeper roof). l15/checks.sh -> l15/*_ca99.log: carwing 0.03/0.00, lipgap3 under the collar max 2.30, carbon skin 1.66,
  parent face 1 region 1478 mm2 x max 164.50, captive 0 (button^car 0.010 at full press), insertion identical, wall skin 1.30 /
  1.57; options/interfere.py -> options/interfere_l15_ca99.json: the same 8 untagged rows as l14 (contact sheets, key-plug ribs,
  carrier x wing 0.028) -> 0 non-deliberate; insertion sweep carrier x wing over 109 poses max 0.0285 (= the seated residue);
  roof main flanks 45.97 / 45.95 (l15/release_roof_ca99.log).
- Review assembly (REST): 53 instances, kit-off 7, 0 suppressed, 0 missing / foreign part ids, all occurrences fixed (53/53, 7/7);
  checked in the browser (full chair, parent side, front, 3/4, kit-off): all parts resolve; shots cad/l15/review_*_ca99a695.*
  Assembly mv 18838bcd2a7d7fcea915f715, kit-off 86383861801c7007a2ede7ce; workspace mv 02193129c178b5e6c1bf3bdf.
  ASSEMBLY READY (workspace mv 02193129c178b5e6c1bf3bdf, Part Studio 1 mv ca99a695999c5664dc73a3b2).
- CLEANUP: scratch Part Studio + Feature Studio 'SCRATCH lane15' deleted (REST 200 x2); after it 0 SCRATCH elements, Feature
  Studio 1 = 2 specs, Part Studio 1 = 53 parts. Tab closed; loopback server :4415 stopped.
- B3 (closed as a finding, not built): the lead's option (a) cannot reach the bar. l15/notch_limit_94c2.log: the tallest vertical
  notch front wall allowed by the insertion sweep (-0.25) and the release path of the lifted catch (-0.2) gives a mean vertical
  bearing of 0.02 (R1.5 lip, as-built catch) / 0.60 (R1.5, no tip chamfer) / 0.66 (R0.5, as built) / 2.08 (R0.5, no chamfer,
  short flat bottom) of the 3.0 drop; l15/xb15_strength.log: >= 1.3 x first-gives in both load cases needs ~2.85. The lip is
  finger-reachable with the kit off (16 mm inside the open mouth), so R1.5 stays. The as-built 1.6 bearing comes from wing
  material at the catch's ends that the lifted catch runs into on release (l15/release_sweep: 13.9 / 15.9 mm3 at lift 3.36 /
  3.28; 0 at lift 6). Options listed in ACCEPTANCE B3 / ROUND5_PLAN 5c.10-5c.11.
- D2 / D7 / D9 / E2 / F7 / F11 / ACCEPTANCE: see ACCEPTANCE (lane-15 status block) and ROUND5_PLAN 'Round 5c'.

## HANDOFF (session 16 end, lane 15) -- read this first
State: git laterals-r5c-x (local, NOT pushed) = Onshape 'Feature Studio 1' (FS = git d7b253e: ROOF_ANG 46); Part Studio 1 mv
ca99a695999c5664dc73a3b2 (53 parts, 2 specs; wing INFO, kit only 'tenon end round'). cad/stl = the ca99 export; cad/stl/carriers =
FS 73e0d65 (geometry unchanged by the roof); cad/stl/coupon (17) + cad/stl/caps (2) = scratch builds of the ca99 code.
ASSEMBLY READY: workspace mv 02193129c178b5e6c1bf3bdf (review 53/53 fixed, kit-off 7/7, shots cad/l15/review_*_ca99a695.*).
No Onshape version saved (the lead does it after the reviews). Scratch FS + PS deleted; tab closed; :4415 stopped.
DONE: roof flanks 46.0 (F2b); coupon + caps STLs; D2 measured (pinch at the collar); D7 PASS; D9 status; E2 measured (D0 FAIL);
F7 docs (ROUND5_PLAN 5c, README, REVIEW, PRINT_GUIDE); F11 plan; ACCEPTANCE every line.
FOR THE LEAD / OWNER: (1) B3 option (a) not buildable to the bar (numbers above); (2) release clearance at the catch's ends
(5c.11); (3) D0 depth piece nut pockets 0.05 from the tenon tip (5c.12); (4) pinch at the collar during connect (5c.13);
(5) as before: lip ring, wobble, press at mu 0.3, stray tabs.
OPEN: B3, B4 (note), C2 insert force, E2 D0, F8 full matrix, G1, G2 (mock comparison), G3.
Gotchas (new): GET /features still 429; POST /features works in the LEGACY format {feature:{type:134,typeName:'BTMFeature',
message:{featureType, name, namespace:'e<fsid>::m<ELEMENT mv>', suppressed, parameters:[{type:145,typeName:'BTMParameterEnum',
message:{enumName, value, namespace, parameterId}}]}}}; update = POST .../features/featureid/<id> {feature} (blocks for the regen:
wing 80 s, kit 38-56 s); copy element = POST /api/elements/copyelement/<did>/workspace/<wid>; rename = POST /api/metadata/d/w/e
with the 'Name' propertyId; a timed-out page eval leaves its fetches hanging -> reload the tab before the next translation.

## Session 17 (CAD lane 16) 2026-11-25 -- P1 latch (catch/notch strength + release), P2 collar pinch, P3 E2 D0
Lane 16 started (base 0addfdb, Part Studio 1 mv ca99a695). Order (lane 16 brief): P1 (a) wing at notch >= 1.3x first-gives both
cases, (b) catch >= 2.0x fuse, (c) lifted catch clears wing + floor >= 0.3 every pose, (d) R >= 1.5 finger edges, (e) insertion
sweep 0, (f) press <= 12 N @ mu 0.2 and <= 17.9 @ 0.3, (g) one spring; P2 collar pinch (no gap closing through 5 mm); P3 E2 D0 nut
margin >= 2 at 0/8/15; then D5 roof wall, coupon warning, export + l15/checks.sh, assembly ASSEMBLY READY, ACCEPTANCE.
HARD RULE: experiments only in 'SCRATCH lane16' FS + PS (deleted at the end); FS1 only gets scratch-built code; after every FS1
push featurespecs == 2 and PS1 53 parts, else revert in 2 min. No Onshape version save.
- started; progress section written first.
- P1 lever space (local, ca99 STLs). l16/xb16_strength.py (xb15 + the tooth load read PER TOOTH + CATCH_A as a parameter):
  wing dent >= 1.3 x first-gives in BOTH cases needs a projected catch bearing area >= 31 mm2 (lean governs: 25 -> 1.09, 28 -> 1.19,
  31 -> 1.30, 33 -> 1.36; corner 31 -> 1.60). Teeth per tooth: one tooth carries 0.86 of the pair in the corner cases -> 1.88 x fuse
  (equal split said 3.25; reviewer 1.51-1.62); teeth 13 high -> 2.14 (l16/xb16_strength.log).
  l16/arc_catch.py: best catch shape for the release = underside on an arc about PIV, curved with the floor (rho_w(d') + DELTA),
  vertical front face. Release gap >= 0.3 at lift 3.28 needs DELTA <= 2.8 -> vertical bearing h 1.05 with the R1.5 wall-top round
  (13 wide: 13.6 mm2 -> wing ~1.0 lean); R0.5: h 2.22 (13 wide 28.9, 14 wide 31.1); lift 4.4: R1.5 h 1.86 (24 mm2). Two bearing
  rows do not fit in t' (R1.5 ridge + lead-in chamfer + the >= 3 pocket rear wall of review item (i)).
  => (a) is NOT reachable with R1.5 on the notch wall top and lift <= 3.36 (or even 4.4). Not built (brief: stop and report).
- SCRATCH: Feature Studio 'SCRATCH lane16' e fb59d5cbc3a9936336f010fa (fs16a = FS1 + teeth z 277-290, caps stem -1.3, tooth-front
  debug in sharpEdges): 2 specs. Part Studio 'SCRATCH lane16' e fe0018aebde94311d5937089 (REST copy of PS1). Server :4416 (scratchpad l16/).
- (k) VERIFIED + ROOT CAUSE: the ca99 left wing has bare 90-deg tooth-front edges (l16 section at z 283). Scratch run of the FS1 code +
  a debug dump (l16/info_scr16dbg_wing.txt): pre-D1 sharpEdges DID list the tooth-front edges (dihedral 86-93, in the zone, not on the
  original); the batch R2 fillet failed, the per-edge fallback in roundEdgesR then SKIPPED every edge whose query had gone stale after
  an earlier fillet (`if (size(evaluateQuery(e)) == 0) continue;`) and still reported "63 edges R1.5 (all >= R1.5)": a re-check right
  after the pass found 52 edges >= 10 deg still sharp (both sides). The INFO said PASS because nothing re-checked. Fix (FS): D1 pass
  repeated on a fresh edge list until none is left (<= 6 passes), then re-checked: anything still sharp is a WARNING with locations;
  roundEdgesR counts stale edges instead of skipping silently. Negative control: D1_CONTROL = true (scratch only) leaves the tooth
  fronts unrounded -> the re-check must WARN.
- (j) teeth z 278-288 -> 277-290 (13 high); (l) cap stem 5.0 -> 3.7; P3 tenon 15 -> 13 (+ joint nut 9.5 -> 8.0 from x_e, its slot 1.0
  inside the tip) and the pad nut pocket 5.0 -> 4.6 (same start): FS edits, scratch build running (fs16b).
- Scratch runs: fs16b (D1 multi-pass): wing INFO "D1 rounds 63 edges in 3 passes, 0 left sharp"; tooth fronts rounded
  (l16/tooth_sec_fs16b.png); battery l16/checks_scr16b.out: carwing L 1.02 mm3 (NEW: the 13-high teeth z 277-290 + the now-applied
  fillets at the tooth / back-wall corner, z 288-291, depth 0.5); E2 D0 T0 wall in front of the tenon tip 2.05 (was 0.05)
  (l16/e2_depth_D0T0_scr16b.log); carbon skin 1.40 (right side = S arm in the scratch kit) / 1.50; parent face 1 region 1478;
  captive / insert unchanged; wall skin 1.30.
  fs16d (teeth z 275-288): carwing L 1.14 / R 0.27 at the tooth TIP x back-wall corner z 277-280 (concave D1 fillets) -> D1 rounds
  convex edges only (fs16e). Caps: l16/capsweep16.py (reviewer method): as built z266 up to 0.25-0.37 into the plug at phi -3;
  stem cut 1.3 still 0.14; cut 2.0 clears (-0.12 / -0.15) -> FS stem 5.0 -> 3.0 (crush ribs 2.5 long; retention = coupon item).
  Teeth strength (l16/xb16_strength.log, per tooth): z 275-288 -> corner 2.12 x fuse (one tooth 0.94 of the pair), lean 3.06.
- fs16e (D1 convex only) + fs16f (plug tooth recess bottom 0.6 lower): carwing L 0.00 / R 0.00 (l16/carwing_scr16f.log; ca99 had 0.03);
  carrier x wing over the full FS insertion / withdrawal poses 0.0000 (l16/release_sweep_scr16f.log; lifted catch x wing still
  15.87 mm3 at lift 3.28 = P1 (c) unchanged, not built). Teeth fronts rounded (l16/tooth_sec_fs16e.png).
- FS1 PUSH 2026-11-25 00:28 UTC (git file = fs16f, cmp-identical to the scratch-built file; previous FS1 == scratchpad l16/serve/
  fs1_prev.fs for a revert): featurespecs 2; Part Studio 1 53 parts after ~194 s; element mv 54c8aeacd9e8abd51aaf76ca. Export ->
  <scratchpad>/stl_54c8 -> cad/stl (53, same names). l16/checks.sh -> l16/*_54c8.log: carwing 0.00 / 0.00 (ca99 0.03), lipgap3 under
  the collar max 2.33, carbon skin 1.50, parent face 1 region 1478 x max 164.50, captive / insertion identical, wall skin 1.31 / 1.57;
  options/interfere.py -> options/interfere_l16_54c8.json: the l15 rows minus the carrier x wing residue (0 non-deliberate).
  Review assembly (REST): 53 instances, 0 suppressed, 0 missing part ids, 53/53 fixed; kit-off 7/7; full-chair shot
  l16/review_fullchair_54c8aeac.jpg (all resolve). Assembly mv edfbbe90cccbdcad2b22e063, kit-off 6fdd0e3326639b2488e3a53f.
  ASSEMBLY READY (workspace mv d554fc1fc56b20bfb1522926, Part Studio 1 mv 54c8aeacd9e8abd51aaf76ca).
- CLEANUP: scratch Part Studio + Feature Studio 'SCRATCH lane16' deleted (REST 200 x2; 0 SCRATCH elements after); tab closed;
  loopback server :4416 stopped. No Onshape version saved.

## HANDOFF (session 17 end, lane 16) -- read this first
State: git laterals-r5c-x (local, NOT pushed) = Onshape 'Feature Studio 1'; Part Studio 1 mv 54c8aeac (53 parts, 2 specs);
cad/stl = the 54c8 export (carriers/, coupon/, caps/ subdirs NOT re-exported: still the old code). ASSEMBLY READY (above).
DONE: (k) D1 rounding bug (stale-edge skip) fixed + re-check + negative control; (j) teeth 13 high (2.12 x per tooth);
(l) cap stem 3.0 (clear over the turn); P3 E2 D0 T0 2.05; PTFE removed from the catch (PRINT_GUIDE, BOM); P1 lever space.
NOT DONE / FOR THE LEAD: P1 (a) unreachable with R1.5 on the notch wall top and lift <= 3.36 -> owner: R0.5 on that internal edge
(then: arc-underside catch 14 wide, vertical faces, h 2.2, 31 mm2) or a lift ~5 mm mechanism; (h) shape-held catch, (c) release
gap, (i) pocket rear wall depend on that choice (the catch is still the as-built one: friction-held per the reviewer, lifted
catch x wing 15.9 mm3 on release). P2 collar pinch: not started (l16/pinch_map.py). D5 roof wall re-measure, coupon warning text,
E2 T8/T15 re-measure, carriers tabs + coupon + caps re-export with the new code, plug section re-measure (taller tooth recess),
kit-side D1 re-check, tenon-in-sleeve strength at 13: OPEN.
Gotchas: (a) the wing feature's INFO/WARNING text is readable only from the open feature dialog (it re-runs, ~3 min) or the
feature-list hover tooltip; (b) a REST translation POST can hang > 2 min when PS1 is open in the tab: open a Feature Studio tab
first; (c) the kit feature in a scratch copy must be re-pointed (namespace) after every FS push, else it keeps the old code.

## Session 18 (CAD lane 17) 2026-11-25 -- safety fixes (kit rounds audit, collar pinch, arm-rest pinch) + reviewer items
Lane 17 started (base 7e62cec, Part Studio 1 mv 54c8aeac). Order (lane 17 brief): (1) kit rounds audit (lane 16 re-check on every
kit body + carrier, negative control, R >= 1.5 on finger-reachable convex edges); (2) P2 collar pinch (no finger gap closing
> 5 -> < 5 in the connect turn; parent face one region, |x| <= 165, insertion sweep 0; then drop the PRINT_GUIDE hands-clear line);
(3) arm-rest pinch (>= 12 seated, never 12 -> 5 in the turn; arm rest in pinch + insertion sweeps, 8 carriers x D0-D3 x tilt 0/8/15);
(4) pad spacing verify only (r5c vs r5/r5b vs v1, chest widths + source, D0 margins at 8/15, ACCEPTANCE D7b);
(5) strength items (plug sections, tenon 13, fwd/up 300 N, 60 C note, release shaft/arm @ 50 N + end stop, D5 wall, B3 table);
(6) docs/BOM; (7) tell visibility renders cad/l17/; (8) re-export carriers/coupon/caps, coupon warning, l15/checks.sh, assembly,
ASSEMBLY READY; (9) ACCEPTANCE. HANDS OFF the catch, the notch and the catch pocket. No Onshape version save.
HARD RULE: experiments only in 'SCRATCH lane17' FS + PS (deleted at the end); FS1 only gets scratch-built code; after every FS1
push featurespecs == 2 and PS1 53 parts, else revert in 2 min.
- started; progress section written first.
- SCRATCH: Feature Studio 'SCRATCH lane17' e 5c1dba6ea473cdc676ea4cdf, Part Studio 'SCRATCH lane17' e 7c0f504a11ace484dbdd50d1 (REST copies
  of FS1 / PS1). Loopback server :4417 (scratchpad l17/srv17.py, pid in l17/srv17.pid). fs17a = FS + kit D1 re-check (kitAudit) with
  report parts on: 2 specs.
- (1) KIT ROUNDS AUDIT. FS kitAudit (KIT_AUDIT, every kit body of both sides + every carrier of the CAR sets): convex B-rep edges
  >= 10 deg + convex faces with a curvature radius < 1.45, listed with point / normal / size (scratch: report parts). Local
  classification l17/kit_reach.py (Ø5.5 probe touching each hit from outside: KIT-ON = clear of the fitted kit + chair, LOOSE = clear
  of the part alone). scr17a (= FS1 code): KIT-ON reachable per side: the button opening rim in the parent face (4 edges, 90 deg,
  R0) and the pad shell's back rim (285 mm, 90 deg) = real; the rest hidden or covered (joint-screw countersink + tenon nut slot under
  the DIN 7991 head, pad-screw hole rims between pad and foot, 0.1 mm2 corner patches, cap rims flush in the 0.3 spot face).
  FS: both rims R1.5 (scr17b: carrier 557 -> 553 edges, pad 84 -> 83, both gone from the KIT-ON list, l17/kit_reach_scr17b.log).
  Negative control 1 (one collar edge left out of the batch): NOT a control -- the batch fillet's tangent propagation rounded it
  anyway (l17/kitsharp_scr17ctl_info.txt). Control 2 (KIT_CONTROL skips the whole collar round): 12 of 12 skipped edges listed by
  the re-check, carrier 553 -> 561 edges (l17/kitsharp_scr17ctl2*.txt). Added a carrier collar-zone re-check that WARNS (fs17ctl3).
  LOOSE-only hits (the carrier plug's internal edges etc., 233 edges / 983 mm per carrier) are reported, not rounded: the plug is
  inside the socket when fitted and handled by the adult when off.
- (4) PAD WIDTH: l17/pad_width.py/.log: r5c pad backs = v1 (104/92/80/68) = r5 (104 only); centre gap D0 F20 153, D1 129, D2 105,
  D3 81 (F5 +30, F10 +20, F30 -20); chest breadth 138/160/171/190 (Snyder 1977 #64 via NIST AnthroKids, chair_interfaces.md 2).
- (5) STRENGTH: l17/dirs17.py (+ plug t' 4 section re-measured 826 -> 799 mm2, l17/b3_measure_54c8.log), l17/release_tenon.py,
  wall3 (D5 4.36 at t' -2 z 292: outboard is the wing's original cheek slit at d' ~24.3, not the bulge).
- (6) BOM / PRINT_GUIDE: spring rate, ~1 m rod + 8 spares, DIN 7991 pad screw (FS: countersink, M5 x 12 = the tenon screw),
  static pins + button note, assembly order (catch after the button).
- (7) TELL: l17/tell.py on 54c8 (button chair colour): head-on 6.30 mm2 orange LATCHED (the sleeve top in the 0.3 gap) -> FS sleeve
  +0.4 (ID 12.8 > lip 12.6): hidden under the lip; re-measure on the new export.
- (3) ARM REST: l17/armrest_sweep.py on 54c8: L-LO 7.61 seated (closes through 12), S-LO 12.0 (sampled 11.69), HI 13.5. Path model
  l17/armpath_model.py (validated within 0.3): 12 for L-LO needs the arm outboard of x 165 (start heading +14 deg: x max 169) or
  a different arm; FS: LOW arms hold their height 8 mm (ARM_HOLD) -> S-LO ~12.5, L-LO ~8.8. FS ARMREST check (all settings) added.
- (2) P2 COLLAR PINCH: NOT BUILT (option study, numbers in l17/pinch_opts_54c8.log, l17/sec_overview.png, l17/secz_overview.png).
  The turn is a rotation about PIV (t' -15.27, z 304: 1 mm in front of the face at the TOP of the mouth), so every carrier surface
  facing the wing face below the pivot swings onto it by h sin 9 (~15 mm at the collar bottom). On 54c8 (L-L-LO): 1460 mm2 close
  through 5 over the whole turn (1047 in the pure rotation), 2285 mm2 enter the 5-12 band from > 12. Options tried on paper:
  (a) shroud: a wing hood round the collar needs >= 15 mm of hood in front of the face at the bottom -> it hits the LO arm root
      (the arm leaves the collar's lower front at d' -20..24); carrier skirts would have to enter arc slots in the wing below the
      mouth (z ~200-206, 16 deep), which run into the catch notch (t' 2-8, z ~207; hands off) and the arm rest top (z 197).
  (b) a collar back that turns 'parallel': a surface that maps onto itself in the rotation is a cylinder about PIV; at the mouth
      bottom that is a horizontal shelf, so the wing face below the mouth would need a 15 mm shelf (same conflicts as (a)).
  (c) an open gap: a rear trim at TF - G removes every closing point outside the mouth projection (the plug neck stays): G 5.5
      leaves 933 mm2 in the 5-12 band (a finger squeezed to 5.5), G 12 leaves 0 outside the mouth (150 mm2 left = plug points
      inside the mouth projection). But G 12 cuts the button (cap t' -33.5..-21.5) and the arm root (the L-LO arm passes 3.7 mm in
      front of the wing face at d' -5): the collar head, pod, button, shaft front and the arm start must move 12 forward; the
      single-arc arm path then ends 12.3 further outboard (xe 128.4 -> 140.7: every depth piece 12 longer) and the L drop (44)
      over L 43.9 turns vertical. That is a re-layout, not a lane fix.
  => for the lead / owner: G 12 neck re-layout (look: the collar floats 12 off the wing on the plug; strength: plug section at
     the mouth unchanged), or a different connect motion (pivot lower / a straight push), which touches the catch and teeth.
     The PRINT_GUIDE hands-clear line stays.
- FS1 PUSH 2026-11-25 (git d7b5900 FS = fs1_l17.fs, = scratch fs17f with the report parts off; the main kit path is the scratch-built
  fs17c code; previous FS1 = scratchpad l17/serve/fs1_prev.fs for a revert): featurespecs 2. PS1 regen pending.
- Scratch fs17c (D0 IN8) / fs17ctl3 (D0 IN15, control): kit clean (only 'tenon end round'), control WARNS 12 edges both sides;
  E2 D0 T8A/B 0.30/0.33, T15A/B 0.00/0.01 (lower nut pocket swung to the tenon tip; NOT changed per brief); l17/checks_scr17c.out.
- ARMREST FS check: two failed starts (an Id with '-', then the arm rest not found by NAME: part names are not visible to the
  feature -> found by its box); the third run did not finish in ~25 min (anti-spin) -> scratch PS deleted mid-regen. Carrier
  results come from the local sweep instead (l17/armrest_sweep_carriers_8cb5.log); pads / depth pieces vs the arm rest UNDETERMINED.
- FS1 PUSH 1 (git d7b5900): PS1 53 parts (~250 s), mv 8cb501647222d595275fdd10. Export -> cad/stl (53, same names): l17/checks.sh
  -> l17/*_8cb5.log: carwing 0 / 0, lipgap3 under the collar max 2.32, carbon skin 1.50, parent face 1 region 1376 mm2 x max 164.50,
  captive (button^car 0.006 at full press), insert beta 0 = 0, wall skin 1.30 / 1.56; options/interfere.py -> options/
  interfere_l17_8cb5.json: the same 26 rows as l16 (cover x pad 140 -> 158 mm3: the new back-rim round; reference soft parts);
  carrier tabs -> cad/stl/carriers (40): carbon skin 1.40 (l17/carbonskin_carriers_8cb5.log), arm rest L-LO 9.10/9.08, S-LO
  12.71/12.68, HI 13.43-13.74; tell head-on latched 0.00 (l17/tell_8cb5.log, close-ups l17/tell_*_8cb5.png).
- Coupon + caps from a second scratch copy of PS1 ('SCRATCH lane17b', e 79d8d75f12c4e8d942a8e9a8, FS1 namespace) -> cad/stl/coupon
  (17) + cad/stl/caps (2); caps over the turn -1.63..-1.77 (clear, l17/capsweep_8cb5.log). Coupon warning (feature tooltip):
  'COUPON: tenon end round' = the same never-working R1 on the tenon tip as the kit's -> call dropped (FS), coupon re-built with it
  from the scratch FS: WARN[] empty, plug end 62742.3 mm3 (identical). FS1 PUSH 2 (git = fs1_l17b): PS1 53 parts (~300 s).
- Review assembly (REST): 53 instances, 0 suppressed, 0 missing part ids, 53/53 fixed; kit-off 7/7. Browser: full chair, all parts
  resolve (l17/review_fullchair_9f8fb109.jpg, l17/review_button_close_9f8fb109.png). Assembly mv 3be7e1a7ac65d5603c63b3e1, kit-off
  124f5434d11c16b660227909. ASSEMBLY READY (workspace mv 977cbd15fd28afeec535d425, Part Studio 1 mv 9f8fb1093f42990a06344521).
- CLEANUP: 'SCRATCH lane17' PS + FS and 'SCRATCH lane17b' PS deleted (REST 200; 0 SCRATCH elements after); tab closed; :4417
  stopped. No Onshape version saved.

## HANDOFF (session 18 end, lane 17) -- read this first
State: git laterals-r5c-x (local, NOT pushed) = Onshape 'Feature Studio 1'; Part Studio 1 mv 9f8fb109 (53 parts, 2 specs; kit message:
INFO only, no 'tenon end round'); cad/stl = the 8cb5 export (geometry identical to 9f8f), carriers/ coupon/ caps/ re-exported with
the lane-17 code. ASSEMBLY READY (above).
DONE: (1) kit D1 re-check (FS kitAudit + collar-zone WARN re-check, control 12/12), button opening rim + pad back rim R1.5;
(3) LOW arms ARM_HOLD 8 (S-LO 12.7 PASS, L-LO 9.1); (4) pad width measured (D7b); (5) dirs17 fwd/up/down/back 300 N, plug t' 4
section, release key / arm at 50 N, tenon bearing, 60 C note, D5 wall 4.36 recorded, end stop checked; (6) BOM / PRINT_GUIDE;
(7) tell: sleeve under the lip (head-on latched 6.30 -> 0.00), close-ups; (8) exports + checks + assembly; (9) ACCEPTANCE.
NOT DONE / FOR THE LEAD: P2 collar pinch (option study: 12 mm neck re-layout or another connect motion; hands-clear line stays);
L-LO arm rest 9.1 < 12 (arm outboard of |x| 165 or a new arm route); E2 D0 at 8 / 15 deg 0.30 / 0.00 (nut pockets on tilted D0
feet); forward 300 N corner: wing dents at 298 N first; 60 C: wing below the fuse; release shaft / arm at 50 N stall (Ø5 shaft);
D5 wall 4.36 (cheek slit outboard); pads / depth pieces vs the arm rest UNDETERMINED (FS ARMREST check exists, ~25+ min: run it
alone in a scratch PS, or split it per carrier); D6b thumb room in the car; the catch / notch (owner's R0.5 vs lift choice).
Gotchas (new): part names are not visible inside a feature (find chair bodies by box); an Id component cannot contain '-'; a
batch fillet's tangent propagation rounds an edge you left out (use 'skip the whole round' as the negative control); the Onshape
UI session in the tab times out during long regens (REST then hangs: reload the tab); translations queue behind a long scratch
regen in the same document; trStart's zip names carry the element name prefix and a mangled Ø (l17 norm.sh fixes both).

## Session 19 (CAD lane 18) 2026-11-25 -- release shaft strength, E2 D0 at 8/15, blank cap CP r5c, arm-rest sweep per carrier
Lane 18 started (base c2b018d, Part Studio 1 mv 9f8fb109). Order (lane 18 brief): (1) release shaft Ø5 -> key + arm root >= 2x PETG
cross-layer allowable at 50 N thumb force with the catch jammed (grow shaft / journals / key / arm root; keep press <= 12 N @ mu 0.2,
one spring, captive pull-off >= 40 N, wall skin >= 1.2, parent face one region, insertion 0); (2) E2 D0 at 8 / 15 deg nut-pocket to
tenon-tip margin >= 2 (pocket position/orientation or short-arm local relief; depth piece outer shape unchanged); (3) blank cap
'CP r5c' (kit off: flush, wing-matched, hairline seams, clicks into the existing teeth / catch notch, nothing new on the child face,
parent-removable without tools, child pull-out >= 40 N computed, R >= 1.5, support-free, part number engraved; in the review assembly);
(4) arm-rest sweep split per carrier (pads, D0-D3, tilt 0/8/15 vs the arm rest, 8 carriers, each run alone <= 15 min); (5) export,
l15/checks.sh, browser check, ASSEMBLY READY, ACCEPTANCE. HANDS OFF: catch / notch / catch pocket, collar shape / collar back (P2),
carrier arm route.
HARD RULE: experiments only in 'SCRATCH lane18' FS + PS (deleted at the end); FS1 only gets scratch-built code; after every FS1
push featurespecs == 2 and PS1 53 parts, else revert in 2 min. No Onshape version save.
- started; progress section written first.
- (1) RELEASE SHAFT: study, NOT BUILT (l18/release_grow.py/.log, room l18/shaft_room*.py, sections l18/shaft_sec_9f8f_{a,b}.png on the
  8cb5 export = 9f8f geometry). Bar: tau / sigma <= 9 MPa (2 x the 18 MPa cross-layer / interlayer allowable) at T = 340 N mm (6.8 x 50 N;
  geometric 303). Needed: shaft >= Ø5.8 round or Ø6.5 double-D (Ø5 round 1.30 x, Ø5 double-D 0.90 x); arm root 7.5 x 4.0 (Kt 1.2) = 2.35 x.
  Room (ray casts from the axis toward -d', skin 1.2 + journal gap 0.2): the plug's child-side face tapers toward its rear end, so the
  shaft fits Ø5.6-5.8 at t' -14..-4 but only Ø4.7 at t' 0, Ø4.2 at t' 2, Ø3.8 at t' 4 -- and the torque must reach the paddle at t' 3.5;
  at t' -23.4..-20.1 the button-travel cavity wall (d' 10.1) limits it to Ø4.0. The axis cannot move: the paddle r 6.5 x 30 deg gives the
  3.36 lift and its tip must stay in the catch's C-slot (d' <= 14.5, axis shift <= +0.5); the 30 deg turn is fixed by the 3.5 button
  travel at the arm tip (z 245.1); a forward paddle extension (keel) runs into the catch pocket's front wall at t' 2..3.1 (hands off).
  Press with journal r 2.5: +0.46 N (press_b shaft_gen, mu 0.2: 10.06 -> 10.52) -- not the limit. => the 2 x bar is not reachable by
  growing a printed shaft inside the plug; options for the owner: a steel shaft (coupling bearing in the 3.5-long PETG hub is then the
  limit, ~0.7 x), a local thickening of the plug's rear child-side face (plug outer shape = socket fit), or accepting ~1.3 x at Ø5 in the
  middle with Ø4.2 at the rear (the rear station governs: ~0.9 x).
- (2) E2 D0 at 8 / 15: study, NOT BUILT (l18/e2_nut.py/.log, 2D section through the swung pocket; the model reproduces the scratch-17
  measurement: 0.39 / -0.02 vs 0.30 / 0.00). At 15 deg the pocket's outer flat ends up alongside the sleeve's bottom face past the tip,
  so pocket depth / bridge alone cannot reach 2 (bridge 1.5 + depth 4.2: 3.40 / 1.59 / -0.02 at 0/8/15; a DIN 439 thin nut: 4.70 / 2.89 /
  1.16). A tip relief that works = a shallow ROOF on the tenon tip (tip face back 2.5 at the top/bottom edges, full length at the centre)
  + bridge 1.5 + pocket 4.2: 4.71 / 3.61 / 2.28. It cascades: the carbon pins (w +-9, flush at the tip) would stand 1.8 proud -> pins
  20 long starting x_e - 11 (gauge lane SP-2 22 -> 20, BOM), the tenon's z-load bearing area at the tip end -2.5 of 13 (D3 vertical
  bearing ~27 -> ~33 MPa est.), all 8 carriers + every depth piece change. Owner choice (or drop D0 at 15 deg).
- (3) BLANK CAP 'CP r5c': NOT BUILT this lane (context budget went to (1), (2) and the per-carrier arm-rest runs). Spec for the next
  lane, from the socket as built (17 x 90 stadium, mouth t' -14.27 -> back t' 10, pitch axis PIV t' -15.27 z 304, side teeth z 277-290,
  catch notch t' 2-8, 3.0 deep under the plug floor): the cap = plugBody() (the carrier's own plug, so it goes in on the same
  push + rotate path and the side teeth hold it in every direction except the rotate-back) cut at t' ~ -1 (behind the teeth) +
  a face skin that closes the mouth. The face cannot come from the kit feature's wing (the socket is already cut): rebuild it
  in the WING X feature (it still has the original wing surface before the socket cut: copy that surface patch over the stadium
  + LIPC, thicken inward 2.0) and hand it to the kit, or export it as a named body. Retention: a printed cantilever finger
  in place of the catch drops into the existing catch notch (rotate-back blocked); parent release = pressing the finger's tab through
  a flush slot in the cap's PARENT-side face (nothing on the child face), the same direction a parent presses button B. 40 N
  pull-out = finger shear in the notch (finger 10 x 3 section in PETG at 18 MPa interlayer = 540 N; the notch's 1.6 bearing
  from B3 governs: compute with l16/xb16_strength.py). R >= 1.5 on the face edges; print face down (no support: the plug end is a
  stadium prism). Engrave 'CP-L/R r5c' on the plug's rear face (hidden). Assembly: a 'kit-off with cap' tab = the kit-off tab + the
  cap instance.
- (4) ARM-REST SWEEP per carrier: FS check split (git e61dab5: XCheck.ARMREST + new enum parameter 'arCar' XArmCar, one carrier per
  run; right = mirrored right wing + mirrored right_arm_rest found by box). Scratch FS 'SCRATCH lane18' (e 890bb04c..., fs18a = git FS,
  compiled: 2 specs); scratch PS 'SCRATCH lane18' (e 7a9974af..., REST copy of PS1). Updating the copied kit feature to the scratch
  namespace fails ('Feature does not match': a feature cannot change namespace by update) -> inserted a new feature 'AR check'
  (suppressed, 200 in < 30 s: FcZ50RQ2pOyZ4JX_2) and unsuppressed it by REST with arCar L-S-LO: the POST returned 500 at 330 s
  (twice, once by insert, once by unsuppress) and the change did NOT apply (parts list 53, no RPT parts, 2 more minutes of polls).
  => a single-carrier run is longer than the REST regen limit; it must be started from the feature dialog in the UI (no REST
  timeout) and read by its RPT parts. NO RESULTS this lane: pads / depth pieces vs the arm rest stay UNDETERMINED; carrier
  numbers stand as lane 17 (l17/armrest_sweep_carriers_8cb5.log).
- CLEANUP: scratch FS + PS deleted (REST 200 x2; 0 SCRATCH elements after); FS1 featurespecs 2, PS1 53 parts; tab closed; :4418 stopped.
  FS1 NOT pushed this lane (nothing was built): Onshape Part Studio 1 = mv 9f8fb109 = lane 17's ASSEMBLY READY state, unchanged.

## HANDOFF (session 19 end, lane 18) -- read this first
State: git laterals-r5c-x (local, NOT pushed). git FS = Onshape 'Feature Studio 1' + ONLY the check-only change of e61dab5 (arm-rest
check per carrier; compiled in scratch, never run to the end; builds nothing in normal mode) -> push it to FS1 with the next built
change. Part Studio 1 mv 9f8fb109 (53 parts), review assembly unchanged since lane 17: ASSEMBLY READY still = workspace mv
977cbd15fd28afeec535d425 (no re-export, no checks re-run: no geometry changed).
DONE: (1) release shaft study (2 x not reachable by growing a printed shaft in the plug's room: sizes + room numbers above);
(2) E2 D0 8/15 study (tip roof 2.5 + bridge 1.5 + pocket 4.2 = 2.28 at 15 deg, with a pin / gauge / bearing cascade); (3) cap spec;
(4) FS split of the arm-rest check.
NOT DONE / FOR THE LEAD: (1) and (2) need owner choices (steel shaft or plug rear thickening; tenon tip roof + 20 mm pins, or drop
D0 at 15 deg); (3) cap not built (spec above); (4) per-carrier arm-rest runs: start each from the UI dialog; (5) export / checks /
ACCEPTANCE: nothing changed to re-check.
Gotchas (new): a REST update cannot re-point a copied feature to another Feature Studio ('Feature does not match'): insert a new
feature instead; any REST insert/update whose regen passes ~330 s returns 500 AND is dropped (not applied later); deleting the
element shown in the tab navigates the tab to another element (here Part Studio 1: open a Feature Studio first).

## Session 20 (CAD lane 19) 2026-11-25 -- static-pin holes: 'outer hole not aligned with the inner one', 'odd shape'
- MEASURED (l19/pinalign.py -> l19/pinalign_before.log, on the 9f8f/8cb5 export in cad/stl): the AXES are NOT misaligned. Wing bore,
  countersink, land, carrier Ø5.5 hole, screw, nut and cap cone share one axis on both sides at z 222 / 266: lateral offset at the
  outer face <= 0.03 mm (cap stem 0.12: crush rib in the fit), axis angle 0.00 deg countersink-to-nominal (0.3-0.4 deg on the short
  bore fit = fit noise). Screw head flush on the land, tip inside the nut (sections l19/pinsec_before.png).
- WHAT THE OWNER SEES (square to the axis, l19/pinview_before.png; l19/rimshape.py -> l19/rimshape_before.log):
  (1) the bore's TEARDROP ROOF runs out through the countersink: a point at 12 o'clock to r 3.90 (bore 2.75) -> a keyhole, the bore
      looks shifted up inside the countersink;
  (2) the OUTER RIM (45 deg flare + R1.5) is off-centre 0.77-1.03 mm toward the REAR on all 4 holes: the flat land is normal to the
      pin axis, the face round the hole is tilted ~9 deg to it, so a constant 45 deg flare meets the face further out on the high
      (rear) side (rim r ~6.0 front .. 8.0-8.3 rear).
- CAUSE in the FS: pinHoles() -- tdHole(... to so + 0.5) runs the teardrop to the outer face; the spot-face flare fCone 'sf' is a
  45 deg cone about the pin axis.
- FIX (written, NOT BUILT): l19/fs_l19_pinholes.patch (git FS left = FS1): teardrop ends at the countersink bottom (land - CSK_H);
  flare = ONE smooth 3-profile loft: land circle r SF_R 5.6 (normal to the axis) -> circle r SF_RO 6.9 in the plane fitted to the
  uncut face at r 6.9 (24 rays, centred on the pin axis) -> parallel circle SF_H3 2.5 above. Land, countersink, bore, screw, nut,
  caps unchanged (pinFace reads the cone at r 3.2: same d'), so only left_wing / right_wing change.
  Local prediction (l19/rimpredict.py -> l19/rimpredict.log, face rebuilt from the untouched face by ray casting; reproduces the old
  offset 0.99-1.02): new rim centre off 0.04 (z 222) / 0.09 (z 266), loft slope 10..62 deg. RISK: at z 266 a steep face feature at
  r 7.3 (300 deg, lower front) is 0.4 outside the new rim -- the R1.5 rim round must be checked there in the build.
- BLOCKED: no Onshape session -- the claude-in-chrome profile is logged out (doc 'view only', Sign in), Browser MCP not connected;
  Onshape MCP tools are off-limits (standing rule). No scratch FS/PS created, nothing pushed, Part Studio 1 / review assembly untouched
  (still 9f8fb109 / ASSEMBLY READY 977cbd15). Loopback :4419 stopped, tab closed.
- TO FINISH (next lane, once logged in): scratch 'SCRATCH lane19' FS (git FS + the patch) + PS copy -> wing + kit; read gbgPins INFO
  (face plane tilt, rim round R); export; l19/pinalign.py, l19/rimshape.py, l19/pinview.py <dir> after (rim offset target <= 0.1,
  bore notch r 2.75); l15/checks.sh + l17 capsweep; push FS1 (2 specs, 53 parts); export cad/stl; assembly check + square shots.

## Session 21 (CAD lane 20) 2026-11-25 -- Concept A: straight push + one sliding bolt into the bulge (owner's pick)
Lane 20 started (base f294ea4, Part Studio 1 mv 9f8fb109). Brief: lane20_brief.md (scratchpad). Phase 1 local design + checks
(cad/l20/), then Phase 2 CAD (scratch 'SCRATCH lane20' first; FS1 only with scratch-built code; review assembly never breaks).
- started; progress section written first.
- ONSHAPE CHECK (before Phase 1, read only): the claude-in-chrome tab shows the doc 'view only' + 'Sign in' (REST elements 404) ->
  signed out. Phase 2 goes the BLOCKED route (FS changes into the git FS, unbuilt, committed, not pushed). Tab closed.
- PHASE 1 (local, cad/l20/; numbers on the lane-17 8cb5 export = 9f8f geometry; S frame, left side; ESTIMATES):
  Spec numbers in l20/spec_a.py (single source). Key geometry fact: the button presses along world -x, which in the S frame is
  U = (-0.796 d', +0.608 t'): a one-piece slider retracting along -x moves its bolt INBOARD and 0.61 mm REARWARD per mm, and a
  bearing face that holds by shape must contain U, so the wing edge at the pocket mouth is 52.6 deg (R1.5 setback 3.04, not 1.5)
  and the bolt load is 1/0.796 = 1.26 x the pull.
  | check (target) | Concept A as specified (U1: one slider, bolt along -x) | command / log |
  |---|---|---|
  | fit: bolt swept over its stroke inside the plug (rear wall >= 1.2), pocket skin >= 2.5 (+1.5 bulge), opening >= 3.7 behind the mouth | e 7: only t_f -5.25..-3.0 (skin 2.67-2.82 WITH the +1.5 bulge); e 8: NONE | l20/sweep_fit.py -> sweep_fit.log |
  | bearing flat (after R1.5 wall edge + bolt tip R1.5), z 232-256 | 51.8 mm2 (mech's 73 assumed 1.5 setbacks + 28 tall) | spec_a.py |
  | bolt >= 2 x fuse (348 N), 300 N, mu 0.2 | **forward corner 1.18 x, forward lean 1.54, lateral corner 1.55** -- FAIL | l20/strength_a.py (A_VARIANT=U1) -> strength_a_U1.log |
  | wing >= 1.3 x first-gives | **forward corner: wing dents FIRST at 283 N (< 300, < fuse), 1.00 x**; forward lean 366 N first; lateral lean 468 first -- FAIL | same |
  | plug | 2.08-4.21 x fuse (PASS) | same |
  | 60 C (PETG / 3, carbon fuse unchanged) | bolt 0.39-0.68 x fuse lateral/forward, wing dent 94-156 N -- FAIL (as today's X) | same |
  | spring (one type, 15 latched, along the travel) | no room: 15 along -x = 11.9 of d' + bar 4.5 + seat wall 1.2 = 17.6 > the 17 plug; not inside a 6-wide bolt (bore 6.5) | spec arithmetic |
  | press <= 12 @ mu 0.2 (<= 15 @ 0.3) | 10.3 / 10.5 N (PASS, if a spring place is found) | l20/press_a.py -> press_a.log |
  | insert <= 25 | 9.6-11.4 N peak at the lip, 3.5-4.7 riding the wall (PASS) | same |
  | held by shape at mu 0.05 | face // travel: 0 N along the travel (PASS) | same |
  | 50 N press on a hard stop | cap stop on the collar, spring L 7.10 (solid 5.35) (PASS by spec) | same |
  | pinch: no gap closes through 5 (straight push) | today's carriers: 1326-1404 mm2 close through 5 (collar 0.3 off the face); a 5.5 neck (collar zone + arm root up to d' -6) -> 0 mm2 outside the mouth (min seated gap 5.45-5.49); 120-125 mm2 inside the mouth projection (plug, same as lane 17's metric) | l20/pinch_push.py -> pinch_push_8cb5.log; neck volume l20/armcut.py -> armcut_8cb5.log |
  Not run (stopped by the FAIL above): wobble LP, kit-off trap / R1.5 / |x| / D3b / arm-rest / print meshes, coupon spec.
  => **STOP (brief): Concept A as specified fails the strength hard rule (latch >= 2 x fuse, wing >= 1.3 x first-gives) and has no
  spring place; the bolt fit window is 2.25 mm wide.**
  Smallest changes tried in the same model:
  - U2: a second bolt tongue z 272-296 on the same slider: NO fix -- the forward pull pitches the plug and the upper tongue carries
    0 N in the governing cases (band split 579/0, 655/0 N; strength_a_U2.log).
  - D1 / D1T: the bolt travels SQUARE to the socket wall (-d'): 90 deg wall edge, no 1.26 face factor, no rearward sweep
    (fit: many positions, sweep_fit.log 'D'); D1T (27 tall, flat 4.0 x 24 = 96 mm2): forward corner wing 522 N = 1.50 x first,
    bolt 2.66 x fuse; lateral corner 1.73 / 3.46; every case >= 1.3 / 2.0 EXCEPT forward lean: wing 668 N = 1.17 x the arm's 570 N
    (the arm factor is a lateral-load number, not validated forward: lane 17 review 3). 60 C still FAIL (bolt 0.89 x).
    COST: the bolt no longer moves along the button's -x. Either the button presses along -d' (a cap face square to the wing
    flank: a second facet on the collar's parent side, ~37 deg to the |x| 164.5 face -- the owner's 'one clean face' / look), or
    a two-part slider (button bar along -x driving the bolt along -d' through a face // t': press ~12.3 N + friction > 12, FAIL).
    Both are concept decisions for the lead / owner (brief: 'don't redesign the concept on your own').
- STOPPED at Phase 1 (brief rule). Nothing built; FS1 / Part Studio 1 / review assembly untouched (9f8fb109 / ASSEMBLY READY
  977cbd15); Onshape signed out anyway. Lane-19 pin-hole patch NOT applied (Phase 2).

## Session 22 (CAD lane 21) 2026-11-25 -- Concept A, bolt square to the wall (D1T, 27 tall, 96 mm2) + internal link from the flat-face button
Lane 21 started (base 5458378). Brief: lane21_brief.md (+ lane20_brief.md). Owner decisions fixed: straight push, bolt slides square
to the socket wall (-d', D1T), button flush in the |x| 164.5 face pressing -x, one extra captive internal link part (no wrong assembly).
- started; progress section written first.
- PHASE 1 (local, cad/l21/; numbers on the lane-17 8cb5 export = 9f8f geometry; S frame, left side; ESTIMATES; py = viewer .venv 3.12.3):
  1. ARM FORWARD FIRST-GIVES (l21/armfwd.py -> armfwd.log/json): the r5b method itself (review_r5/cad/strength_r5b/sf_r5b.py arm_sf +
     tenon_sf, all 8 configs), with the load turned to each direction. Method check: lateral reproduces 1.90 / 1.24 (571 / 371 N) and
     fuse 2.87 / 1.16. FORWARD (-y): arm 1.90 = 569 N at the pad centre (arm L root u 0.3) -- the same as sideways; at the corners arm
     1.57 = 470 N, tenon fuse 1.48 = 445 N (tenon root). Up/down: arm 2.43 / 1.87, fuse 2.40 / 1.27.
  2. STRENGTH, D1T with arm AND fuse per direction (l21/strength_d.py -> strength_d_D1T.log; DIRFUSE=0 reproduces l20 strength_a_D1T
     line for line except the arm constant): every case wing >= 1.3 x first, bolt >= 2 x fuse, plug >= 2 x fuse EXCEPT
     **forward lean: wing 668 N / arm 569 N = 1.17 x (FAIL)** and **forward corner: wing 522 N / fuse 445 N = 1.17 x (FAIL)**
     (with the old 348 N lateral constant it read 1.50; the fuse is stronger forward, so the wing must be stronger too).
     Up/down first gives = fuse 721 / 381 -> 2.9 / 2.7-2.9 x; lateral 1.42 / 1.73; inward 2.08 / 2.21; back 1.98 / 1.74. Bolt 2.66-11.2 x.
  3. SMALLEST FIX scan (same model, TAG logs strength_d_<tag>.log): forward needs ~+11% bolt flat. 27 tall, e 7.5 (108 mm2): 1.26/1.27;
     30 tall e 7 (108): 1.25; e 8 (120): 1.34/1.35 PASS; e 7.5 + 30 tall (121.5): 1.34/1.35 PASS; e 8 + 30 tall (135): 1.42/1.43.
     Moving the 27 band: z 229-256 1.22, z 232-259 1.13 (lower is better; the z 222 pin spot face stops it at ~229).
     COST (l21/pocket_skin.py -> pocket_skin.log, ray cast to the wing's outer face): the pocket's front corner (t' -2.2) leaves raw skin
     0.89 at e 7 (D1T itself: 2.39 with the +1.5 bulge, < 2.5: needs bulge +1.61 = 15.1), 0.39 at e 7.5, -0.11 at e 8; a 30-tall band
     runs into the z 266 pin's spot face (raw 0.18 at z 259.2). So a PASS needs bulge growth ~+2.6 (13.5 -> ~16.1, over the ~15 limit)
     AND/OR a larger flat than the owner's 96 mm2 variant -> both outside the decisions => **STOP (brief).**
  4. LINK TYPE (decided, l21/link_press.py -> link_press.log): **ROCKER**, printed, about a z pin, arm ratio r = bolt/button travel 1.0
     (button travel 7.3 to release, 7.9 to the stop). Press 11.7 N @ mu 0.2 (<= 12 PASS, 0.3 margin), 12.8 @ 0.3 (<= 15); RAMP at the
     same stroke: 13.0 / 15.4 (FAIL) -- a ramp only passes at r 0.8 (button 9.9 mm): 10.3 / 11.8. Why the rocker: rolling tips + a pin
     whose reaction is only 0.64 F (the two travels are 142.6 deg apart) -> ~5 % loss vs ~25-35 % for a wedge, and it back-drives
     reliably. Return push at the latch with the spring on the bolt (L 15, preload 1.18 N): ~1.0 N (rocker) -- small; coupon variable
     (r 0.9 -> ~10.6 / 11.5 N, button 8.8). Spring: ONE, on the bolt along its own axis (bolt seat to the plug inner wall d' 3.7:
     latched 15.0, at the stop 7.10, solid 5.35, margin 1.75). Captive chain: spring -> bolt lug -> rocker -> button; the button's snap
     shoulder on the collar is the only outward stop. No wrong assembly: trunnions Ø4 top / Ø5 bottom + unequal arm thickness.
     50 N press with the bolt JAMMED (child load, bolt friction >> 50 N): all 50 N in the rocker: arm 10 long, section 10 (z) x 7,
     sigma 6.1 MPa; trunnion Ø4 stub 2 (bending across layers) 2.5 MPa, shear 1.7; tip bearing ~5 MPa -> all <= 9 MPa (2 x the 18 MPa
     cross-layer allowable) PASS. Bolt held by shape: face normal t' _|_ travel d' -> 0 N along the travel at any mu (0.05 holds), and
     the pull load goes into the bolt channel walls, not the rocker/button. Free bolt end stop 8.5 > button stop 7.9.
  5. 60 C (PETG / 3, carbon fuse unchanged) DEVIATION: D1T bolt 0.89-3.75 x fuse (forward corner 0.89), wing dent 174-701 N (forward
     corner 174, lateral corner 201); TODAY's as-built X (ACCEPTANCE B3 table / line 157): wing dent 274 / 357 N -> 91 / 119 N at 60 C
     (ACCEPTANCE: lateral corner ~117, forward ~100). A is ~1.5-1.9 x today at 60 C, both below the fuse: F11 hot load test settles it.
  NOT RUN (stopped): wobble, pinch / kit-off trap / R1.5 / |x| / D3b / arm-rest meshes, print audit, coupon spec, Phase 2 (Onshape
  sign-in not checked; nothing built; FS1 / Part Studio 1 / review assembly untouched: 9f8fb109 / ASSEMBLY READY 977cbd15).

## Session 23 (CAD lane 22) 2026-11-25 -- Concept A D1T + rocker, owner decisions: bulge ~16 local (parent side, faired, D3b 0), bolt ~120 mm2, |x| <= 165 + thumb room, rocker r 0.9/1.0 coupon variable
Lane 22 started (base 4f58419). Brief: lane22 task (lead message) + lane20_brief.md + lane21_brief.md. Phase 1 = strength with the
bigger bolt + pocket skin >= 2.5 every direction, then wobble, safety meshes, print audit, coupon spec; Phase 2 = Onshape (sign-in first).
- started; progress section written first.
- ONSHAPE CHECK (first, read only, 2026-11-25): claude-in-chrome tab on the doc shows the banner 'This document was shared via a link
  and is view only' + a 'Sign in' button (page text test: view only = true, Sign in = true) -> SIGNED OUT. Phase 2 = BLOCKED route
  (FS changes into the git FS, unbuilt, committed, not pushed). No credentials typed. Tab closed.
- PHASE 1 (local, cad/l22/; 8cb5 export = 9f8f geometry; S frame, left side; ESTIMATES; py = ~/go-baby-go-core/models/seating/
  laterals/viewer/.venv/bin/python 3.12.3, trimesh + shapely 2.2.0 + scipy):
  | check (target) | result | command -> log |
  |---|---|---|
  | bolt choice | **E8 = 8 deep x 27 tall (z 230.5-257.5), flat 120 mm2, pocket t' -2.2..9.3**. 7.5 x 30 rejected: the 30 band meets the z 266 pin's spot face (raw skin -0.32 at z 259.2, needs bulge 16.42 AND cuts the spot-face rim); t' -2.2 is pinned by the plug rear wall (bolt rear <= 8.8 for a 1.2 wall) | l22/pocket_all.py -> pocket_all.log |
  | strength, every direction (wing >= 1.3 x first, bolt / plug >= 2 x fuse) | reproduces lane 21 E8 line for line: forward lean 1.34, forward corner 1.35, lateral 1.59 / 1.93, inward 2.27 / 2.43, back 2.20 / 1.96, up 3.38 / 3.44, down 3.25 / 3.10; bolt 3.34-13.6 x, plug 2.06-4.14 x: **PASS** | TAG=E8_l22 E=8 l22/strength_d.py -> strength_d_E8_l22.log (diff vs l21/strength_d_E8.log: identical) |
  | pocket skin >= 2.5 in EVERY direction (rays from the 5 closed faces + closest distance, grown wing) | GP 2.72 (bulge 16.22): faces tip 2.61 / top 3.79 / bottom 4.52 / front 6.37 / rear 9.90, closest any direction 2.44 at the sharp tip-top-front corner (FAIL by 0.06); **GP 2.82 (bulge 16.32): tip 2.71, closest 2.52 -> PASS** (with an R1.5 pocket tip-edge round = the bolt's own tip R1.5, GP 2.72 would do: est. +0.44 at the corner) | l22/bulge_grow.py 2.72 / 2.82 -> bulge_grow_2.72.log / _2.82.log |
  | growth faired, parent side only | plateau t' -3.2..10.3, z 229.25..258.75 + C2 quintic fades 10 (front, ends t' -13.2, 1 mm behind the wing front face) / 12 (rear) / 12 (z): max fade slope 27.9 deg; a +d' stretch of the parent wall only (weight 0 at d' <= 20.3) | same |
  | D3b = 0 | max child-side (d' < 0) vertex displacement 0.0000 (local mesh, by construction; the FS build must re-measure) | same |
  | |x| <= 165, thumb room | grown region world x 161.48 -> 161.49 (PASS); the button crown 164.45-164.50 stays the outermost point: thumb room = x_car_wall - 164.5, UNCHANGED by the growth (D6b still OPEN: measure the car) | same |
  | press <= 12 @ mu 0.2 (<= 15 @ 0.3 DEVIATION) | rocker E8 (stroke 8.3 release / 8.9 stop, spring L at the stop 6.10, solid margin 0.75): **r 0.9: 11.9 / 13.0 N (PASS, 0.1 margin; button 9.2 / 9.9 mm); r 1.0: 13.1 / 14.3 N (FAIL at mu 0.2)**; L0 15.5: r 1.0 12.4 (still FAIL), return push 0.4-0.5 N | E=8 L0=15 l22/link_press.py -> link_press.log |
  | wobble <= 0.5 at 60 mm (else record + coupon variable) | **0.90 / 0.94 (two seeds), -t' (pull-out) worst; peak-to-peak t' 1.41-1.57, d' 0.93-0.96, z 0.70-0.75 -> FAIL / DEVIATION** (no preload now; the bolt's 0.2 front + 0.15 channel clearance opens -t'). Coupon variables: pocket front clearance, bolt channel clearance, BAND13 (F3 ladder), the proposal's nose crush rib | l22/wobble_a.py 0/1 -> wobble_a_s0/s1.log (l13 method, deleted turn features left out, bolt-in-pocket contacts added) |
  | **the rocker FITS in the carrier** (lane 21's link, owner: 'the link is the rocker') | **FAIL. 2D layout search at the cap's level (z 244): real carrier room (outline - 1.2), both rolling-contact arrangements (A: pin in front of both tips; B: pin behind both -- the 142.6-deg pair drives the bolt OUTWARD), L1 6..16, r 0.9 / 1.0, every point of the cap's push face: 0 of 1562 collision-free per case, E8 AND lane 21's E7; best layouts 4-7.5 mm outside the room. Control: unlimited room -> 179-215 fits at E8, 408-414 at E 2 (instrument CAN see a fit); the E8 unlimited-room fits put the pin at t' -37.5, d' -7 (outside the carrier, child side).** Why: with rolling arms the button-side tip sits 0.61 L1 outboard of the bolt-side tip, and the bolt-side tip sweeps the full 8.9 bolt stroke: >= ~19 of d' vs the throat's 14.6 (3.7..18.3); in the head the cap's own 9.9 mm sweep along -x fills the room. NOT searched: a 3D z-stacked rocker (rocker above/below the cap, bolt bar under the hub): UNDETERMINED (hand layout: the static-pin nuts at z 217.9-227.4 / 262.5-270.7, t' -7.9..1.4 and the sloping parent face block the obvious stacks) | l22/rocker_fit.py [E] (CONTROL=1 = unlimited room) -> rocker_fit_E8.0 / _E7.0 / _ctl_E8.0 / _ctl_E2.0.log; sections l22/sec_carrier_8cb5.png |
  | 60 C DEVIATION (E8) | forward corner bolt 1.11 x fuse, wing dent 200 N (lean 254); today's as-built X 91 / 119 N (lane 21) | strength_d_E8_l22.log |
  | kit-off trap | pocket 8.35 deep (< 10) x 11.5 x 28 in a 17 mm mouth (> 12 probe), no teeth: PASS by the proposal's rule (spec arithmetic) | - |
  Instrument faults found and fixed in my own checks (not relayed as results): pocket rays started inside the void (0.01 = own wall);
  coarse wing mesh under-moved the growth (360 vertices -> refined to 0.7, 29521); rocker search v1 could not see a fit (arm-end
  vs tip radius artefact; caught by the negative control: 0 fits with unlimited room).
  Options for the lead / owner (NOT chosen, brief: don't improvise a concept): (a) a 3D z-stacked rocker layout study (UNDETERMINED);
  (b) no link part: a bar on the button pushes the bolt's d' face directly (a sliding 'ramp' at r 0.796): 11.5 / 13.1 N @ mu 0.2 / 0.3,
  button 10.4 / 11.2 mm (l22/direct_push_E8.log), its own fit not checked; (c) lane 20's D1 alternative: the button presses along
  -d' from a second facet on the collar (no link; the owner's 'one clean face' look).
  => **STOP (brief): the decided link (rocker) does not fit at E8 (nor at E7) in the carrier; r 1.0 also fails press at E8.**
  Not run (stopped, they depend on the link layout): pinch with the link, R1.5 / print audit of the new internal parts, 50 N jam on
  the laid-out rocker, arm-rest x 8 (unchanged by this lane: lane 17/18 L-LO 9.1 OPEN), coupon spec, Phase 2 FS changes.
- PHASE 2: BLOCKED: Onshape signed out (see above), and Phase 1 stopped -> no FS changes written; the lane-19 pin-hole patch is still
  only a patch (cad/l19/fs_l19_pinholes.patch). FS1 / Part Studio 1 / review assembly untouched (9f8fb109 / ASSEMBLY READY 977cbd15).
  Generated, not committed: l22/left_wing_grown_E8.stl (7.5 MB; regenerate with l22/bulge_grow.py 2.82).

## Session 24 (CAD lane 23) 2026-11-25 -- Concept A E8, option (b): no link part, a bar/ramp on the button drives the bolt through one sliding angled contact
Lane 23 started (base ebb33a9). Brief: lead message (lane 23) + lane20_brief.md + lane21_brief.md. Parts: button (+ bar/ramp) + bolt + one
spring. Phase 1 = 3D fit search with control, press / 50 N stop / held-by-shape / spring / captive / return; then pinch, R1.5, print, coupon.
Fallback (a) stacked 3D rocker. Phase 2 = Onshape sign-in check, else BLOCKED route (FS changes in git, unpushed).
- started; progress section written first.
- (b) RESULT 1, return force (l23/cam.py, one sliding contact, Coulomb mu at contact + bolt channel + button guide): with the spring on
  the bolt (lane 22's (b)) the latched preload is <= 0.885 N (L0 >= 6.35 + 8.9 = 15.25 for 1 mm to solid), and the return factor
  R/Fs peaks at ~1.06 at mu 0.3 for ANY contact angle (r 2-3; press self-locks there at mu 0.3 from r ~1.75) -> return <= 0.94 N
  < 1.5 target. Physics bound: one spring type, spring on the bolt, cannot pass. Spring on the BUTTON (B ~7.1, r 1.26, preload 3.0 N)
  passes press/return but needs a two-sided cam.
- (b) RESULT 2, ASSEMBLY (l23/shadow.py -> shadow.log; control shadow_ctl.log): a one-piece button+bar can only be inserted along
  U through its flat-face opening, so it lies in the face's U-shadow; the bolt enters only through its slot (t' >= -2.15, d' 12.9..18
  latched). Whole-face shadow, every z 230-260: max reach t' -8.4 at usable d'; overlap with the bolt 0.0 mm2 at every z; with a
  hidden assembly window cut forward to the throat: 5.7-6.3 mm2 (t' -14..-11, d' 12.9..16.9) vs >= 5.4 mm of contact slide needed.
  Control (bolt region over the whole head): 28-82 mm2 at every z (instrument sees overlaps). => (b) cannot be assembled.
- (a) stacked 3D rocker search running (l23/rocker3d.py P1|P2, CONTROL=1): plunger into the shadow, z-stacked arms, rocker through the
  bolt slot. Instrument faults fixed before reading: room collapsed at z 236 (deleted release-shaft tunnel split the section) -> room
  levels 231/244/252/258; 2D cross crash in the control.
- (a) stacked rocker (l23/rocker3d.py; py = viewer .venv 3.12.3, shapely 2.2; 8cb5 export; room = filled carrier outline at z 231/244/252/
  258 minus 1.2; forces calibrated to l21/link_press.py's rocker model). Results at base ebb33a9 + this lane's scripts:
  | run | layouts | pass force targets | collision-free + assembly-ok | log |
  |---|---|---|---|---|
  | P1 real (spring on the bolt) | 186200 | 0 | 0 | rocker3d_P1.log |
  | P1 CONTROL (unlimited room) | 220500 | 0 | 0 | rocker3d_ctl_P1.log -> the return/press bound (same physics as (b)): no rocker passes with the spring on the bolt |
  | P2 real, 2 mm grid (spring on the button) | 39200 | 10464 | 0 | rocker3d_P2_s2.log |
  | P2 CONTROL, 2 mm grid | 220500 | 58860 | 0 | rocker3d_ctl_P2.log |
  CONTROL STATUS: NOT PROVEN. Instrument faults found by the control (fixed, in order): Ø4 trunnion on a 4.5 stub rejected every
  P2 layout -> two Ø6 trunnions, stub 2 (hub R 4.5); tip R 1.5 < arm half-width 3.5 -> full-round ends (RHO 3.5; did NOT change the
  control); 'plunger x rocker' 0.3 on every control row = the arm body tangent to the face at the rolling contact -> contact
  neighbourhood 2 mm excluded (THE one fix the lead allowed). After it the control still finds 0: every row now shows
  'plunger x rocker' 6.43 = my plunger model (a fixed 40 mm strip along -U behind the contact) runs through the rocker's own hub.
  That is a remaining instrument fault, not a finding. Stopped there (lead). => (a) is UNDETERMINED; the real-room zeros are not evidence.
  Best real P2 near-miss (rocker3d_P2_s2.log, pre-fix instrument; the 0.3 term is the fault above): pivot t' -12, d' 11, L1 5, L2 8,
  sweep 68 deg, button 4.66 mm, press 11.4 N (mu 0.2 and 0.3), return 5.5 N, jam 3.4 MPa (all force targets PASS) but: rocker outside
  the room 2.2, tip 2 short of the bolt 4.2, window floor 1.8 short of 1.5 mm skin, rocker 1.6 too long to turn in the plug after
  insertion through the bolt slot, plunger face 1.0 outside the face shadow. Same in the full-grid run before the RHO change
  (rocker3d_P2.log: pivot t' -11, d' 11: outside room 2.3, tip 2 short 3.2, turn 1.6).

## HANDOFF (session 24 end, lane 23) -- read this first
STATE: Phase 1 STOPPED (brief: neither (b) nor (a) fits/proven). No CAD, no FS changes, Phase 2 not started (lead: decision goes
to the owner). Onshape not touched; FS1 / Part Studio 1 / review assembly untouched (9f8fb109 / ASSEMBLY READY 977cbd15). The l19
pin-hole patch is still only a patch.
(b) no-link direct drive (button bar/ramp -> bolt), two independent blockers, both with numbers + controls:
  1. RETURN >= 1.5 N @ mu 0.3 is impossible with the spring on the bolt (lane 22's (b)): preload <= 0.885 N, best return factor
     1.06 -> <= 0.94 N for any contact angle (l23/cam.py). Moving the spring onto the button (r 1.26, B 7.1, preload 3.0 N) passes
     press ~10.9 N / return ~3 N but needs a two-sided cam.
  2. ASSEMBLY: a one-piece button+bar entering through the flat face lives in the face's U-shadow (reach t' <= -8.4 at usable
     heights); the bolt enters through its slot (t' >= -2.15): overlap 0.0 mm2 at every z 230-260 (control 28-82 mm2). Only with a
     hidden window cut in the plug's parent-side wall to the throat is there a 3 x 4 mm zone (t' -14..-11, d' 12.9..16.9), smaller
     than the >= 5.4 mm contact slide. Section: l23/sec_shadow_8cb5.png.
(a) stacked rocker: UNDETERMINED (control not proven, see above). Force side is fine with the spring on the button (P2); the
  geometry near-misses are 2-4 mm each.
OPTIONS for the owner/lead (not chosen): (i) 2-piece button (cap from the face + bar dropped in through a hidden window in the plug's
  parent-side wall, snapped together inside) with the spring on the button -> 4 parts; (ii) rocker with the spring on the button,
  after fixing the plunger model (plunger = its actual swept body, not a fixed 40 mm strip) and re-running the control; (iii) lane
  20's D1: button on a second facet pressing along -d' (no link).
Files: l23/cam.py, shadow.py (+ .log, _ctl.log), rocker3d.py (+ rocker3d_*.log), _secz.py, secz_8cb5.png, _sec_shadow.py,
  sec_shadow_8cb5.png. Instrument version per log: rocker3d_P1 / _ctl_P1 / _P2_s2 = RHO 3.5, BEFORE the contact-exclusion fix;
  rocker3d_ctl_P2 = AFTER it (current rocker3d.py); rocker3d_P2.log = killed (EXIT=143).

## Session 25 (CAD lane 25) 2026-11-25 -- Concept A E8, DIRECT press: button on a ~37 deg angled patch, coaxial with the bolt (-d'), no link
Lane 25 started (base 1f0a622). Brief: lane25_brief.md (+ lane20/21). Owner decisions fixed: straight push, E8 bolt 8 x 27 (z 230.5-257.5,
120 mm2) square to the wall into the 16.3 bulge pocket; button presses the bolt directly along the bolt axis (-d'), flush in its own
faired ~37 deg patch on the collar; captive, no wrong assembly, one spring. Phase 1 local (cad/l25/), Phase 2 Onshape.
- started; progress section written first.
- ONSHAPE CHECK (read only, 2026-11-25): the claude-in-chrome tab on the doc ('GbG_chair_forth | Side pads r5c X (review)') shows
  no 'view only' banner and no 'Sign in' (page-text test: viewOnly false, signIn false) -> SIGNED IN. Not used (Phase 1 stopped).
  No credentials typed. Tab closed. FS1 / Part Studio 1 / review assembly untouched (9f8fb109 / ASSEMBLY READY 977cbd15).
- PHASE 1 (local, cad/l25/; 8cb5 export = 9f8f geometry; S frame, left side; ESTIMATES; py = ~/go-baby-go-core/models/seating/
  laterals/viewer/.venv/bin/python 3.12.3, scipy linprog 'highs'):
  LAYOUT FACT (l25/measure.py -> measure_8cb5.log): the patch is the plane d' 19.5 (= the plug's parent face; normal +d' = 37 deg to
  the |x| 164.5 face). x = 165 meets it at t' -26.5 (z 231-257); the neck is t' -19.77, the mouth -14.27 -> cap t' ~-29..-15
  (flush, the forward part on the fairing), centre t' ~-22. The bolt is t' -2.0..8.8 (pocket -2.2..9.3), centre 3.4.
  => the thumb line and the bolt line are PARALLEL but ~25 mm apart in t'. The guide length along the travel (d') is only 7-9 mm
  (the slider's lowest latched point = seat floor + 8.9; plug floor 3.7 in the throat). A rigid slider loaded at one line and
  sprung at the other RACKS (drawer effect). Model: l25/direct.py, design.py, design2.py (rigid slider in (t', d'), guide contacts
  on the t'-facing end faces, Coulomb friction, LP = the MOST favourable contact set, so every number below is a best case).
  Controls: mu 0 with the thumb on the spring line -> press = spring, return = spring (10.00 / 1.00); thumb on the spring line,
  mu 0.2 -> press = spring (no couple).
  LEAD'S QUESTION ('the spring on the bolt returns both directly'): NO, two independent reasons:
  (1) spring arithmetic, ANY layout (l25/direct.log PART A): the 0.6 x 16 spring (k 1.18, solid 5.35) over an 8.9 stroke with 1 mm
      to solid must sit at L >= 15.25 -> preload <= 0.885 N (at release 10.68). Return can never exceed 0.885 N < 1.5, direct or
      linked. 2 in parallel: preload 1.77 but 21.4 N at release; 2 in series: needs L >= 20.6 (fits only in the bolt, L 22.6:
      preload 5.55, release 10.44).
  (2) racking: with the spring on the bolt axis the press needs 19.6 N @ mu 0.2 / 24.1 @ 0.3 and the RETURN SELF-LOCKS at mu 0.3
      (2 x 0.6x16 in series in the bolt: 19.2 / 23.6 N, return 5.55 @ mu 0, 3.23 @ 0.1, 0.91 @ 0.2, JAM @ 0.3; l25/direct.log).
  | layout (all rigid, no link) | press mu.2 (<= 12) | press mu.3 (<= 15) | return mu.3 (>= 1.5) | insert mu.2 / mu.3 (<= 25) | log |
  |---|---|---|---|---|---|
  | A1 one-piece, 1 x 0.6x16 on the bolt axis | 19.6 | 24.1 | JAM | 11.4 / 16.6 | direct.log |
  | A2 one-piece, 2 x 0.6x16 in series in the bolt | 19.2 | 23.6 | JAM | 11.1 / 16.3 | direct.log |
  | A3 one-piece, 1 x 0.6x16 under the cap (L 15.25) | 11.6-13.6 (thumb -22 / -27 / -17) | 14.6 | 0.54 | 30.5 / 96.7 | design.log |
  | A4 one-piece, NEW spring OD 6 x 0.5 x 25 (k ~0.46, est.) under the cap, L 16.5 | 8.4-9.9 | 10.6 | 2.40 | 22.1 / **70.0** | design.log |
  | A4, k -30 % / +30 % | 5.9-6.9 / 10.9-12.8 | 7.4 / 13.8 | 1.68 / 3.12 | 15.4 / 49.0 ; 28.7 / 91.0 | design.log |
  | A5 one-piece, NEW type under the cap AND in the bolt | 23.9 | 30.6 | 3.26 | 25.5 / 71.8 | design2.log |
  | B two-part lost motion (bolt + own coaxial spring, NEW type L 22; button pushes a bolt ledge) | 10.2 (8.2-13.5) | 12.2 (9.1-18.4) | JAM (button pushed back through the ledge racks) | ~3.0 + band friction | design2.log |
  | B + its own spring under the cap for the return | ~17.9 | - | ok | ok | design2.log (sum) |
  No rigid layout passes press <= 12 @ 0.2 + return >= 1.5 @ 0.3 + insertion <= 25: the spring that serves the thumb must sit on
  the thumb line, the spring that serves the lip must sit on the bolt line, and the two lines are 25 mm apart with 7-9 mm of guide.
  Other checks (same E8 bolt + pocket, layout-independent):
  | check | result | command -> log |
  |---|---|---|
  | strength, every direction (E8 bolt + 16.32 bulge pocket, unchanged) | identical to lane 22 line for line (forward lean 1.34, corner 1.35 ... bolt 3.34-13.6 x, plug 2.06-4.14 x): PASS | TAG=E8_l25 E=8 l25/strength_d.py -> strength_d_E8_l25.log (diff vs l22/strength_d_E8_l22.log: only the tag line) |
  | held by shape @ mu 0.05 | bolt faces normal t' / z, travel d': 0 N along the travel (PASS); slider top recessed 0.3 below the plug face so a +d' load never presses it | design.log |
  | 50 N forced press (A4) | free: skirt bottom lands on the seat floor at 8.9, 0.31 MPa; bolt jammed: the bar is a 20 mm cantilever, 5.6 MPa (<= 9, in the layer plane if printed on a z face): PASS | design.log |
  | spring margin to solid | A4 2.6 mm (L at the stop 7.6, solid ~5.0 est.) PASS; 0.6x16 1.0 by construction | design.log |
  | crown |x| | flush in the patch: x <= 164.5 + 0.3 x 0.61 = 164.68 at the cap's forward edge (PASS by layout) | measure_8cb5.log |
  Sketch: l25/sec_layout_8cb5.png (z 244: patch, one-piece slider latched / at the stop, spring under the cap, the 25 mm offset).
  New-spring caveat: OD 6 x 0.5 x 25 rate is an ESTIMATE (k = G d^4 / 8 D^3 n, 8 active coils); a new BOUGHT item (one type kept
  if it replaces the 0.6 x 16 everywhere, which this concept allows since the 3 old springs go with the turn mechanism).
  Also found (A4 / any one-piece slider dropped in through an open slot): the slot must be open over the throat (a bridge there
  blocks assembly: the bolt end is 14.95-15.25 tall vs 14.6 under a bridge); with the button held down, the slot under the mouth
  edge is 9.5 deep and closes to 0.65 on release -- reachable only from inside the pressed cap hole; not in the brief's pinch
  check (connect motion), recorded.
  => **STOP (brief): with no link, a hard rule fails in every layout (table). Smallest changes, for the lead / owner:**
     (i) A4 + accept insertion at mu 0.3 as a DEVIATION settled on the coupon (22 N @ 0.2, near-jam 70 N @ 0.3), new spring type;
     (ii) A4 with 'press to connect' (hold the button while pushing in: insertion = band friction only; press 8.4-9.9, return 2.4);
     (iii) allow a link again (lane 21/22 rocker: did not fit; lane 23 (a) UNDETERMINED).
  NOT RUN (stopped): wobble (lane 22: 0.90/0.94, the open slot also removes the +d' band over z 230.5-257.5: coupon variable),
  pinch / kit-off trap / R1.5 / D3b / arm-rest meshes, print audit, coupon spec, 3/4 render, Phase 2.

## HANDOFF (session 25 end, lane 25) -- read this first
STATE: Phase 1 STOPPED (brief rule: a hard rule fails with no fix inside the decisions). Onshape SIGNED IN (checked, read only) but
untouched: FS1 / Part Studio 1 / review assembly 9f8fb109 / ASSEMBLY READY 977cbd15; no scratch elements; no FS changes; the l19
pin-hole patch is still only a patch. Commits local, NOT pushed.
WHY: the patch puts the thumb at t' ~-22; the bolt is at t' 3.4: same direction, 25 mm apart; guide length along the travel 7-9 mm.
A rigid button+bolt racks: spring on the bolt -> press 19-20 N and the return jams at mu 0.3; spring under the cap -> insertion
70 N at mu 0.3 (22 at 0.2). Separately, the 0.6 x 16 spring cannot give 1.5 N return in ANY layout (preload <= 0.885 N).
FILES: l25/measure.py (+ measure_8cb5.log), direct.py (+ direct.log), design.py (+ design.log), design2.py (+ design2.log),
strength_d.py (+ strength_d_E8_l25.log), _sec0.py / sec0_8cb5.png, _sec_layout.py / sec_layout_8cb5.png.
NEXT (if the owner picks (i) or (ii)): Phase 1 rest (meshes, print audit, coupon: add a mu / lube ladder for insertion), then Phase 2.

## Session 26 (CAD lane 26) 2026-11-25 -- Concept A E8 direct press, TWO-PART layout (bolt + own spring; button + own spring; same spring type)
Lane 26 started (base c8fe46e). Brief: lane 26 (lead message) + lane25_brief.md (+ lane20/21). Lead decisions: two-part lost motion,
spring on the bolt (latch + click) + spring on the button (return, no side load), ONE spring type (may change), targets per brief;
model validated against lane 25 first; Phase 1 time-boxed 45 min, STOP with numbers on a hard-rule fail. Files: cad/l26/.
- started; progress section written first.
- MODEL VALIDATED FIRST (l26/twopart.py -> validate.log; py = ~/go-baby-go-core/models/seating/laterals/viewer/.venv/bin/python 3.12.3,
  scipy linprog 'highs'; same LP method as l25, best contact set; the two parts solved JOINTLY, ledge force a shared unknown):
  controls mu 0, thumb on the spring line: press 10.00 = spring 10, return 1.00 = spring 1; mu 0.2 on the spring line: 10.00 (no couple);
  joint mu 0, thumb anywhere: press = Sb 5.20. Lane 25 two-part reproduced: press mu.2 10.21/13.45/8.23, mu.3 12.21/18.42/9.13
  (l25: 18.41), return JAM/JAM/JAM. With the bolt part's own friction in (joint): 11.94/15.74/9.62.
- FINDINGS on the way:
  (1) the ledge belongs at the bolt front face t' -2: a bolt TAB reaching toward the button is worse at every length (probe.log:
      per N of bolt spring, thumb -27, mu.3: TC -2 4.53, -14 7.76, -21 92, -25 JAM) -- the bolt's guide racks instead.
  (2) **lane 25's well floor at d' 1.5 breaks through the child-side face**: under the skirt footprint the child face is at d' 2.96
      (t' -29, z >= 243) .. -2.44 (t' -21) (l26/floor.py -> floor.log; 8cb5 L-L-LO). Floor = face + 1.2: 4.16 at t' -29 ..
      -1.24 at t' -21. The skirt bottom now FOLLOWS that floor (+ the 8.9 stroke). It helps: the front guide is shorter but the rear
      one longer, and the couple that matters gets the longer lever (bolt per N, thumb -27, mu.2: 3.03 -> 2.46; sweep4.log).
  (3) a 0.6 x 16 or a 0.5 x 25 cannot pass: press at thumb +-5 needs a SOFT, long spring (sweep2.log: k >= 0.10 fails press;
      sweep3/4.log). Stainless 0.35 is over-stressed (~1200 MPa); music wire is needed.
  (4) G = 0 (the bolt's foot rests on the bar tips latched; the button is the bolt's up-stop) raises the return (the bolt preload
      helps lift the button) without hurting the insertion (the lip pushes the bolt AWAY from the bar tips: lost motion one way).
  (5) two button springs (same type, t' -24 + -19): return up, press up as well; best margin 2.1 % (twin.log) < one spring (below).
- CHOSEN (l26/final.py -> final.log): bolt + own coaxial spring (t' 3.4, plug floor 3.7 -> bore top d' 25.7, Lb 22.0), foot
  t' -5.3..-2 d' 12.9..15.0 under the bar tips; button = cap (patch, lane 25) + skirt t' -29..-21 (bottom follows floor + 8.9) +
  bar t' -21..-2.2 (full z under the cap, 3 webs 4.0 wide from t' -15, joined by a tip bar t' -5..-2.2 d' 15.2..19.2) + own spring
  at t' -23.5 (seat d' 3.41, top = cap underside 18.0, Lc 14.5); 2 fixed ribs 6.6 wide in the plug between the webs.
  SPRING (ONE type, 2 per carrier): music wire OD 6.0 x 0.35 x free 45, 10 active, closed ends, solid 4.2;
  k = G d^4 / (8 D^3 n) = 79000 x 0.35^4 / (8 x 5.65^3 x 10) = 0.0822 N/mm. tau at the stop 1181 MPa, at solid 1223 (MW 0.35
  UTS ~2700-3000 -> 0.45 UTS 1200-1350: at the limit -> buy pre-set; coupon set test). BOM row flagged (BOM_r5c.md, NEW).
  | target | result (thumb centre t' -22 / -27 / -17) | verdict | log |
  |---|---|---|---|
  | press <= 12 @ mu 0.2, thumb centre and +-5 | 8.20 / 10.02 / 6.94 | PASS | final.log |
  | press <= 15 @ mu 0.3 (deviation cap) | 9.62 / 12.95 / 7.65 | PASS | final.log |
  | return >= 1.5 @ mu 0.3 | latched 2.69 / 2.03 / 3.59; along the stroke min 2.06 | PASS | final.log |
  | bolt re-latches by itself >= 1.5 net @ mu 0.3 | 1.86 (pre 1.89) | PASS | final.log |
  | insertion <= 25 @ mu 0.3, with a click | bolt-only lead-in LP 4.0 + 1 plug friction = 5.0 (mu.2 3.7); bolt snaps out under 1.89-2.57 N | PASS | final.log |
  | spring margin to solid >= 1 | button 1.40, bolt 8.90 | PASS | final.log |
  | robustness, cavities NOT re-tuned | k x 0.85 .. x 1.15 and free 44 / 46: all PASS (worst: x 1.15 press mu.3 14.90; x 0.85 return 1.72, relatch 1.58) | PASS | final.log |
  | 50 N forced press | free: skirt on the floor after 8.9 (bolt 0.9 clear), 0.33 MPa; bolt jammed: the bar tips stop on the foot; webs 7.7, full bar 7.0, foot 6.0 MPa (<= 9 = cross-layer 18 / 2) | PASS | final.log |
  | held by shape @ mu 0.05 | bolt faces normal t' / z, travel d': 0 N along the travel (unchanged) | PASS | l25/design.log |
  | 9.5 mm slot under the mouth edge (l25) | the bar crosses the plug face as 3 webs 4.0 between fixed ribs: pressed, each slot is 4.0 + 2 x 0.3 = **4.6 wide (< 5)**; tip zone t' -5..-2.2 is 2.8 long (t') | PASS (arithmetic) | sketch |
  | wobble @ 60 mm (deviation allowed) | 0.880 one-sided (-t'), p-p t' 1.494 d' 0.928 z 0.670 (lane 22: 0.896); the open web slot costs nothing measurable | DEVIATION (coupon variable, as lane 22) | l26/wobble_b.py 0 / 1 -> wobble_b_s0.log 0.880, wobble_b_s1.log 0.946 (lane 22 s1 0.94) |
  | strength (E8 bolt + pocket) | unchanged from lane 22 / 25 (same bolt section and pocket; the foot is on the bolt's inside) | PASS (cited) | l25/strength_d_E8_l25.log |
  Captive / no wrong assembly / hidden openings (concept, arithmetic only -- verify in CAD):
  - order: bolt (+ spring on a floor guide post) drops into its channel from the plug face; then the button drops in through the
    patch opening, webs between the ribs, tips over the foot; 2 snap arms on the skirt's rear face (z ends, beside the spring) flex
    in t' (in the layer plane), L 9, t 1.2, hook 0.6 -> strain 1.5 x 0.6 x 1.2 / 81 = 1.3 % (PETG ok); the hook stops under a 0.6
    ledge in the well's rear wall = the button's up-stop; the bolt's up-stop is the button (foot under the tips). Both captive.
  - wrong way: the button only fits its patch outline; the bolt's foot only fits the channel's front notch; a bolt flipped in d'
    lands its solid end on the guide post and stands 8+ proud -> the button cannot go in (poka-yoke).
  - openings: the plug-face channel and the patch hole, each filled by its own part; the web slots < 5. UNDETERMINED until CAD:
    the snap ledge vs the floor slope, assembly clearance of the webs past the ribs with the bolt held down.
  Print audit (arithmetic): button z-up (profile in t'-d', webs bridge 10 mm between the cap body and the tip bar <= 11, spring
  bore horizontal -> teardrop, bar bending in the layer plane); bolt z-up (lead-in, foot in the profile; spring bore -> teardrop);
  ribs are part of the carrier (its print orientation unchanged). UNDETERMINED until CAD: the snap hook overhang, the floor slope.
  Safety on meshes: NOT RUN on new geometry (no new-part meshes exist yet; run in Phase 2 on the export with l15/checks.sh).
  By construction / cited: D3b = 0 (floor = child face + 1.2, floor.log); |x| crown <= 164.68 (lane 25 patch); pinch (connect
  motion) lane 20 5.5 neck = 0 mm2 outside the mouth (unchanged); kit-off trap: bolt protrudes 8.35 (lane 22 PASS), web slots
  4.6 < 5; R1.5 on cap and bolt edges = a Phase 2 spec item; arm rest L-LO 9.1 < 12 still OPEN (unchanged by this lane).
  Coupon spec (C, add to F3): socket slice + plug end with the bolt, button, both springs, ribs; variables: bolt channel clearance
  0.10 / 0.15 / 0.20, pocket front clearance 0.15 / 0.20 / 0.30, web-rib clearance 0.2 / 0.3 / 0.4, dry vs PTFE (mu ladder).
  Tests: C-SPR spring rate (force at L 22 and 13.4 on a kitchen scale + calipers; accept 0.070-0.095 N/mm) and free length after
  1000 presses to the stop (accept >= 44); C-PRESS press at thumb centre / +-5 (accept <= 12, report mu-equivalent); C-RET the
  button returns flush on its own from every depth, thumb at +-5; C-LATCH insertion force (<= 25) with an audible click, then the
  bolt fully home (orange tell hidden) without help; C-PULL 700 N; C-JAM 50 N press with the bolt loaded; wobble at 60 mm vs BAND13.
  Sketch: l26/sketch_twopart_8cb5.png (z 244 section + plug-face view of webs and ribs).
- PHASE 1 RESULT: the two-part layout PASSES every force target with the new spring, with margin across k x 0.85-1.15 (best-case LP,
  as lanes 20-25). Open: safety meshes on new geometry, snap / print details (need CAD). Phase 1 took ~25 min (14:38-15:03).
- PHASE 2: NOT STARTED in this lane. This lane's context went to the model, sweeps and write-up; an FS1 rewrite (delete the turn
  mechanism, new parts, 8 carriers, coupon, export + checks, assembly, shots, docs) does not fit in what is left, and a half-done
  FS push would break the 'review assembly never breaks' rule. Onshape untouched (no sign-in check by this lane; lane 25 found it
  signed in at ~14:00). FS1 / Part Studio 1 / review assembly as lane 25 left them (9f8fb109 / ASSEMBLY READY 977cbd15).

## HANDOFF (session 26 end, lane 26) -- read this first
STATE: Phase 1 PASS (l26/final.log table above); Phase 2 not started; Onshape untouched; commits local, NOT pushed.
DESIGN TO BUILD (S frame, left side, E8): see the CHOSEN bullet + sketch l26/sketch_twopart_8cb5.png. Key numbers: bolt t' -2..8.8,
d' 12.9..27.85 latched, z 230.5..257.5, foot t' -5.3..-2 d' 12.9..15.0, spring bore at t' 3.4 to d' 25.7 (teardrop), plug floor 3.7
+ guide post; button cap = lane 25 patch (d' 19.5, faired), skirt t' -29..-21 bottom = floor(t') + 8.9 with floor 4.16 @ -29 ..
-1.24 @ -21 (floor.log), spring t' -23.5 seat d' 3.41 / top 18.0, bar t' -21..-2.2 d' 12.9..19.2 (webs 3 x 4.0 from t' -15, tip bar
t' -5..-2.2 d' 15.2..19.2), 2 snap arms on the skirt's rear face; plug ribs 6.6 wide between the webs, ending at t' -5.3;
stroke 8.9 to the floor; bolt release at 8.3. Spring: MW OD 6 x 0.35 x 45, 10 active (BOM row flagged NEW).
NEXT: Phase 2 exactly as lane25_brief.md (scratch first; FS1: delete the turn mechanism + dead code, add the plug / bolt / button /
2 springs / pocket / bulge / 5.5 neck / patch; l19 pin-hole patch; 8 carriers + coupon; export + l15/checks.sh incl. the safety
meshes NOT run here (pinch, kit-off trap, R1.5, |x|, D3b, arm rest x 8); assembly + shots + ASSEMBLY READY; ACCEPTANCE / BOM /
PRINT_GUIDE). Check in CAD: snap ledge vs the floor slope, webs past the ribs with the bolt held down, hook overhang.

## Session 27 (CAD lane 27) 2026-11-25 -- Concept A E8 two-part direct press: PHASE 2 (Onshape build of lane 26's design)
Lane 27 started (base 9e8f114). Brief: lane 27 (lead message) + lane25_brief.md Phase 2 (+ lane20/21). Build lane 26's CHOSEN design in
'SCRATCH lane27' FS + PS first, then FS1; l19 pin-hole patch; 8 carriers + coupon; export + l15/checks.sh incl. the safety meshes;
assembly + kit-off tab; shots cad/l27/; ACCEPTANCE / BOM / PRINT_GUIDE. Files: cad/l27/.
- started; progress section written first.
- ONSHAPE CHECK (2026-11-25, REST from a plain /api tab): sessioninfo 200, doc permissions OWNER/WRITE -> SIGNED IN. No credentials typed.
  Part Studio 1 mv 9f8fb109 (unchanged since lane 17), Feature Studio 1 mv 24ab26fd.
- FS rewrite (git 094c3b6 + fixes): turn mechanism + button B deleted with their dead code (teeth, bosses, catch + notch, release
  shaft + arm, rear key plug, return springs + pegs + pockets, cam grooves, tooth recesses, 2 turn reliefs, tooth/boss/notch check
  hooks, D1_CONTROL, dead helpers); l19 pin-hole patch applied (git apply, clean). Added: E8 bolt pocket + lane-22 growth (GROW_P 2.82
  in bulgeProfile, 6 extra bulge stations), neck 5.5 (rear plane moved 5.25 forward), button FACET = plug face plane d' 19.5 cut over
  the collar's parent side + crease round, latchX() (well / web slots / bolt channel / tell recess / snap recesses / seat boss / guide
  post; button, bolt, tell, 2 springs). Arm-rest check poses -> straight push. Scripts: cad/l27/edit_*.py, dead.py.
- SCRATCH lane27: FS f403d03e (compiles, 2 specs), PS 52ce79ca (REST copy of PS1; its FS1-namespace wing X + kit deleted, new ones
  inserted from the scratch FS: wing FI2Yqoxu.., kit FnDY0JUX..). Gotchas met: intersectInto() CONSUMES its tool body (the envelope
  copy vanished -> CANNOT_RESOLVE_ENTITIES); a REST feature update that regenerates > 330 s returns 500 but WAS applied this time
  (namespace changed); the forward part of the cap sits on the crease round (d' ~18.2 at t' -29), so the first snap-arm layout (arms
  hanging from the cap at the skirt front) cut through the cap -> arms moved to the skirt's z ends (t' -24.6..-21.6, L 8.1, flex in z
  with the beam axis in the layer plane, hook into recesses in the well's z walls; tell set back 0.8 so the hook clears it).
- SCRATCH BUILD scr27f (FS = git 4907870^, crease as a tangent-cylinder trim tool): kit BUILDS, Part Studio 45 parts (7 chair + 2 x 19:
  carrier, button, bolt, tell, 2 springs, 2 screws, 2 nuts, depth, pad, ring, foam, cover, 4 carbon) -- the expected count with the
  turn parts gone. Export (REST translation, metres) -> <scratchpad>/l27/stl_scr27f (45 STLs). Local checks (py = <scratchpad>/
  l10venv/bin/python 3.12.3, trimesh 5.2.2; cmd: l27/latch_checks.py <scratchpad>/l27/stl_scr27f stl -> l27/latch_checks_scr27f.log,
  instrument fixed -> _v2.log). ON THE scr27f GEOMETRY (before the fixes listed below):
  | check | result | verdict |
  |---|---|---|
  | kit |x| max | carrier 164.50, button 164.50, tell 164.82, bolt 156.14 (wing 161.59) | PASS (<= 165) |
  | static overlaps latched | car x btn / bolt / tell 0.000; spring x car 0.18 / 0.07 (end coil on the seat); **btn x bolt 3.99** (bolt foot front 0.15 into the web ends) ; **bolt x wing 7.02** (bolt rear-top corner inside the socket's rear guide WEDGE at d' 18.5-18.9, t' 7.5-8.8: the pocket started at d' 18.85) | 2 FAIL -> fixed in FS (FOOT t' -4.7; pocket from d' XD+XCLR-WEDGE-0.5), NOT rebuilt |
  | press sweep 0 -> 8.9 (button + bolt together) | btn x car 0.000 up to 7.9, **0.27 at 8.9** (skirt lands on the floor: the hard stop; contact, check it is the floor face); bolt x car 0; bolt clears the wall at REL 8.3 (top 19.55, x wing 0) | PASS (stop) |
  | assembly sweep (button +25 -> 0 with the bolt held at its stop) | outside the snap arms 0.000 at every step (webs past the ribs, tip bar past the foot); snap-arm zone 0.97-1.94 mm3 = the hooks against the well walls (they flex) | PASS |
  | pressed openings | v1 metric wrong (z-run only); v2 joins the cap hole + web slots + tip zone into ONE region (25 x 28): the per-slot widths need a rib-zone metric -- web slots are 4.0 + 2 x 0.3 = 4.6 by construction | UNDETERMINED (instrument) |
  | well floor skin | min 1.05 < 1.2 (1 mm samples of a curved child face) | FAIL -> FLOOR +0.2 in FS, NOT rebuilt |
  | D3b (left wing child-side vertices d' < 2 vs the 8cb5 export) | max 0.057 mm (tessellation level) | PASS (mesh; the FS D3b check not run) |
  | kit-off pocket | depth 8.38 from the wall (< 10), opening t' -2.25..7.5 x z 230.25..258 (v2; v1 rays started inside the wing) | PASS (lane 22 rule) |
  | print (z-up button / bolt, tell flat) | button 401.9 mm2 of > 45 deg down-facing area (mostly web / slot BRIDGES <= 10, not split out yet), bolt 4.5, tell 0 | UNDETERMINED (needs a bridge-aware audit); the button spring bore was a plain cylinder -> teardrop in FS |
  Kit warnings on scr27f: 8 collar-round edges could not take R1.5 (cylinder crease) + 48 convex edges in the collar re-check + 1 cap
  edge. With the crease FILLET R8 (fs27e) only the 2 |x|-face top/bottom edges at t' -37 / -38 (d' ~10.5, z 268 / 218, dihedral 54)
  failed -> git is back on the fillet (4907870); its full build (fs27g) was started in scratch at the end of this lane.

## HANDOFF (session 27 end, lane 27) -- read this first
STATE: Phase 2 PARTLY done. Feature Studio 1 / Part Studio 1 / review assembly / carrier tabs UNTOUCHED (FS1 mv 24ab26fd, PS1
9f8fb109, ASSEMBLY READY 977cbd15 still stand). git (local, NOT pushed) = the new FS (turn mechanism gone, latch in, l19 patch) + the
fixes above, NOT yet built in the fixed form. Onshape scratch elements LEFT IN PLACE for the next lane: Feature Studio 'SCRATCH
lane27' f403d03e7c9c11431aa45063, Part Studio 'SCRATCH lane27' 52ce79cafcc2e93f2b901766 (wing X FI2YqoxugSbg3d2_2 + kit
FnDY0JUXy7o5ODs_1 from the scratch FS; update the kit to a new FS microversion with REST updFeat -- it may return 500 after 330 s
but it applied each time here). Loopback server stopped; tab closed.
WHY NOT FINISHED: each scratch rebuild is ~4-6 min; four iterations went to real build faults (envelope consumed, snap arms through
the crease-thin cap, rim-scan BAD_GEOMETRY, collar rounds) and the context ran out before FS1.
NEXT (in order):
 1. Push git HEAD to the scratch FS, update the kit feature, read gbgSkipped / gbgKitErr (fsVar + putTxt to the loopback sink: the
    extension blocks long JSON in the reply). Expect: the 2 |x|-face edges at t' -37/-38 (if they still fail: exclude the crease
    edge from the collar-round batch and fillet the crease AFTER the collar rounds, or try crease R5).
 2. Export, re-run l27/latch_checks.py (and CTL=1 negative control: button +0.6 z must make sweep 4 fail), l20/pinch_push.py (connect
    pinch on the real neck), l27/armrest_sweep.py on the 8 carriers (straight push), l12/carwing_depth.py, options/interfere.py (add
    'spring' x 'bolt'/'button' as deliberate seats), kit_sharp R1.5 + its control. Write a rib-zone slot metric for 'pressed slots < 5'
    and a bridge-aware print audit.
 3. Only then FS1 (2 specs, PS1 part count = 45 now, not 53: the review assembly's deleted-part instances must be removed in the same
    step) + carriers + coupon + assembly + shots + ACCEPTANCE / BOM / PRINT_GUIDE (not touched this lane).
OPEN DESIGN POINTS (for the lead): (a) the TELL shows orange only when the BUTTON is down; with the lane-26 lost motion a bolt that
fails to extend by itself (kit seated, bolt stuck) moves no part the parent can see -- the tell does not catch that case; (b) the
cap's forward ~2 mm sits on the crease round (d' ~18.2 at t' -29), so the cap top is not flat there; (c) plug section at the neck
with the full bar head slot (d' 3.7..19.5 x z 230..258) is weaker than lane 20's PLUG_SEC (slot floor 5.45 -> 3.7): re-run the
plug strength line.
- LAST SCRATCH RUNS: fs27g / fs27h (crease FILLET R8 + the fixes): collar round leaves the 2 |x|-face edges (t' -35.7 z 269, t' -37.5
  z 217, dihedral 54) at < R1.5, then the build stops after 'latch: bolt' with BAD_GEOMETRY (13 parts). Most likely an unguarded edge
  evaluation in convexIn() during the carrier D1 re-check (the stage log has nothing after 'latch: bolt'); guarded in git HEAD
  (fs27i), pushed to the scratch FS and the kit feature updated at the end of this lane -- RESULT NOT READ: start step 1 of the
  HANDOFF by reading gbgKitErr / gbgSkipped of the scratch Part Studio.

## Session 28 (CAD lane 28) 2026-11-25 -- Concept A E8 two-part: tell follows the bolt (C1), no silent fallbacks, crease-after-collar, plug strength, rebuild, then Phase 2
Lane 28 started (base f40c331, lane 27 guardFail commit). Brief: lane 28 (lead message: decisions 1-6 + lane 25 Phase 2) + lane25/20/21 briefs + Session 27 HANDOFF.
Files: cad/l28/ (+ the FS, checks, docs). Scratch: 'SCRATCH lane27' FS f403d03e / PS 52ce79ca (inherited; delete at the end).
- started; progress section written first.
- ONSHAPE (REST from a plain /api tab, loopback 127.0.0.1:4428 = <scratchpad>/l28/srv28.py): signed in (doc OWNER); no credentials typed.
  Scratch PS at fs27i (lane 27's last push) had BUILT: 45 parts, no gbgKitErr. Re-synced the scratch FS to git f40c331 (fs28a).
- DECISION 2 (BAD_GEOMETRY): fs28a (guardFail live) named the failing edges: 'GUARD opening-rim edge scan' x 3 at world (160.7,84.4,
  299.2) (163.7,80.4,289.3) (162.8,83.7,298) + 'GUARD convexIn edge scan' at (162.8,83.7,298): all at the top end of the crease R8
  fillet where it ran into the collar (z 289-299). ROOT CAUSE = the crease-FIRST fillet; with the crease filleted after the collar
  rounds (decision 3) fs28b has NO guard warning (the edges are gone, not skipped). guardFail now also reports L and face count.
  The collar D1 re-check loop had no stage (its throw read as 'latch: bolt') -> staged 'carrier: collar D1 re-check' + guarded.
- DECISION 1 (C1 tell) -> l28/captured.py (+ .log). Capture the bolt foot in the button's tip block. FOUND: a button pulled at its
  TIP (the bolt dragging it down on insertion) self-locks in the 8 mm skirt guide at mu >= 0.15 (tip pull at t' -3.35: mu .1 20.3 N,
  mu .2 JAM) -- lane 25's racking physics. FIX inside the concept: guide the tip both ways -- the tip bar's rear face on the bolt's
  front face (no relative d' motion when captured: frictionless) + a 0.7 front PLATE on the rib ends (t' -5.3 vs -5.45). Negative
  controls: plate guide off -> insertion JAM at mu .3; bolt contact off -> JAM. Geometry (S, z-prismatic, full z): tip block t'
  -5.3..-2.3 d' 12.9..19.2 minus the foot pocket t' -4.6.. d' 14.45..16.75 (tip bar over, plate in front, JAW under); foot t' -4.45
  ..-2.0 d' 14.6..16.7. Pre-assembly: the foot slides into the pocket along z; the pair drops in -d'; z held by the channel.
  | target | lane 26 (uncaptured) | lane 28 captured | verdict |
  |---|---|---|---|
  | press <= 12 @ mu .2 (thumb centre/+-5) | 8.20/10.02/6.94 | 8.10/9.90/6.86 | PASS |
  | press <= 15 @ mu .3 | 9.62/12.95/7.65 | 9.36/12.61/7.44 | PASS |
  | return >= 1.5 @ mu .3 | 2.03 min | 2.48 min (latched + stroke) | PASS |
  | insertion <= 25 @ mu .3 (+1 plug) | 5.0 | 14.84 (mu .2 10.26) | PASS |
  | bolt re-latches by itself @ mu .3 | 1.86 | 2.60 min over the stroke | PASS |
  | k x 0.85 / x 1.15 | -- | press mu.3 10.72/14.50, return 2.11/2.85, insert 12.8/16.9, relatch 2.21/2.99 | PASS |
  Tell: orange shows once the cap is >= ~1.6 below the facet (tell top d' 17.9) + 0.2 lost motion = a bolt short by >= ~1.8
  (engagement < 6.5 of 8.35); measured on the mesh in latch_checks 3b. Strength at the stop: foot 3.1 MPa, tip bar 2.0, jaw 1.6
  (cantilevers in the layer plane, <= 9).
- DECISION 4 (plug strength, l28/plug_strength.py -> plug_strength_{ribs,full,tip}.log; lane 25's E8 contact model, section by a
  0.02 grid, scaled by the ratio to lane 20's PLUG_SEC (control: grid on lane 20's slot A 1123 vs 1125, I 845558 vs 922000 -> ratio)):
  real throat t' -13.27 (3 web slots 4.6 between the ribs) 2.16 x fuse PASS; full channel slot at the rib ends t' -5.45 2.02 PASS;
  CONSERVATIVE one full slot d' 3.7-19.5 at the throat (not the real geometry: the ribs are there) 1.92 (< 2). Wing >= 1.34 x first
  in every direction PASS. No slot / web change needed for the real geometry; the tip-zone margin is thin (2.02).
- DECISION 3 (crease after the collar rounds): attempt 1 (fs28b): collar R1.5 on ALL 31 edges (0 failures; lane 27 had 2), crease
  R8 on 3 edges; but the D1 re-check found 22 convex edges >= 10 deg (the crease ends at z ~205-211 / 283-301 + 4 arm-side neck-cut
  edges at x ~115 that lane 27's builds had as well). Attempt 2 (fs28c): one more round pass (R1.5 / 1.0) over every edge >= 10 deg
  left in the collar box, after the crease.
- DECISION 3 result: attempt 1 + 2 (fs28c-e): collar round R1.5 on all 31 edges (0 failures), facet crease R8 (3 edges) AFTER it,
  collar round 2 (15 edges, the crease ends + arm-side neck cut) -> the collar D1 re-check lists only the latch opening (below).
  NAMED WARNING (kept in the feature message, not hidden): 'collar D1 re-check: 8 convex edges >= 10 deg still SHARP' = the well's
  REAR WALL / rib fronts at the facet (S t' -14.7..-14.1, d' 19.1-19.5, z 229-259, 85-94 deg) after the opening-rim batch (R1) and a
  rim pass 2 (46 edges). Under the cap when latched; exposed when the button is pressed / kit off. OPEN.
- BAD_GEOMETRY (decision 2): the last guard warning (opening-rim scan, an edge L 20.8 at the crease top end) went away with
  evEdgeTangentLine(arcLengthParameterization false) in the scans (fs28d, fs28e: no GUARD line). Fixed, not routed around.
- FS1 PUSH 1 (git 2d3475b = <scratchpad>/l28/serve/fs1_l28a.fs; FS1 before = <scratchpad>/l28/serve/fs1_before_l28.fs): 2 specs;
  PS1 wing + kit features re-pointed (REST, 164 s + 57 s): Part Studio 1 = 45 parts. SAME STEP: review assembly 4aa2e4aa -- 18
  deleted-part instances removed (button / tell sleeve / rear key plug / release shaft / release arm / catch / 3 springs, x 2), 10
  new parts inserted (button, bolt, tell strip, 2 springs, x 2): 45 instances, 0 missing; kit-off b6514e54 7/7, 0 missing.
- CHECKS on PS1 ps1a (FS1 push 1 export, <scratchpad>/l28/stl_ps1a; py = <scratchpad>/l10venv/bin/python 3.12.3, trimesh 5.2.2):
  latch_checks (l28/latch_checks.py -> latch_checks_ps1a.log + _CTL / _CTL5 / _CTL8 / _CTLT): |x| kit <= 164.50 (tell 164.10) PASS;
  static overlaps 0 except the spring end coils on their seats (0.18 / 0.07, deliberate); press sweep clean, bolt clears the wall at
  REL (0.000); 3b CAPTURE: the button follows the bolt (v = u - 0.1 at every u to 8.3) PASS, tell rays seen u 0/0.5/1/1.5/2/3/8.3 =
  3/4/9/13/23/65/153 -> 3 rays LATCHED at the cap's front corner (S d' 15, t' -27..-28, the cap sits on the crease round there)
  -> tell front end -28.6 -> -26.6 (fs1_l28b); 4 pair assembly 0.000 outside the snap arms PASS; 4b z pre-assembly 0.000 PASS;
  5 slots pressed: seated-exposed (mouth) max inscribed 4.60 < 5 PASS; kit-off plug face 5.24 at the web-slot / tip-zone T junction,
  depth 9.20 (< 10: lane 22 kit-off rule PASS); 6 floor skin 1.27 >= 1.2, D3b 0.057 (tessellation) PASS; 7 kit-off pocket 8.39 < 10
  PASS. Controls: CTL (button +0.6 z) 4 FAIL 74.0 mm3 = sees it; CTL5 (6 x 6 notch in a rib) slot zone 6.62 = sees it; CTL8 (14 x 14
  shelf) audit flags it (196 mm2 span 14); CTLT run used a too-small cube (left a 0.45 jaw sliver -> PASS): cube fixed, NOT re-run.
  PRINT (l28/print_audit.py, bridge in any direction <= 11 + support under both ends): bolt PASS, tell PASS; button: 5 bridges
  (largest 10.6 = the webs, cap -> tip block) PASS but 2 patches UNSUPPORTED: the button's base is 0.75 above the bed because the
  z-low SNAP HOOK protrudes 0.75 below it (85 mm2 at S (15, -23, 230.5) + 13.6 mm2 at the tip block). OPEN: needs a 0.75 raft /
  support under the base, or the z-low hook moved (e.g. inset the arm so the hook tip is flush with the base + a deeper recess).
  R1.5 (l17/kit_sharp.py --scene, kit on, ps1a): carrier 0 reachable flagged features; BUTTON 1 reachable (L 605, R_est 0.6 = the
  cap perimeter, built 'cap edge R1' < R1.5): OPEN; depth piece / pad shell / clip ring flags = pre-existing parts (not latch).
  Control: --rmin 3.0 on the carriers flags 7846 mm vs 5183 mm (the R1.5-3 rounds become visible) = the instrument sees radius.
  FS R1.5 re-check control: KIT_CONTROL build (fs28f_ctl, pass 2 skipped too) -> 43 sharp edges listed vs 8 nominal = sees it.
  Pinch (l20/pinch_push.py): closing through 5 outside the mouth 0 mm2, min seated gap outside the mouth 5.54 PASS.
  carwing (l12/carwing_depth.py): NEW 3.8 / 4.05 mm3, depth 0.48-0.50, at S d' 2.69-3.21 t' 1.2-5.6 z 241.8-246.2 = the bolt-spring
  GUIDE POST bottom sticking out of the plug's inner face into the wing. FOUND with it: the plug's inner face tapers out (guide
  wedge, d' 2.85 + 0.11 (t' + 1)) but the bolt channel floor was flat at 3.7: skin 1.2 at t' -3, 0.44 at t' 3, 0.01 at t' 7, THROUGH
  behind (l28/channel_skin.py -> channel_skin_ps1a.log). FIX (fs1_l28b, git): channel floor = max(3.7, inner face + 1.0) (sloped),
  bolt underside rises with it (bottom >= floor + 8.9 + 0.2: 12.9 -> 14.03 at the rear), post + spring from the sloped floor
  (bolt spring 22.0 -> 21.37 latched): captured.py LB 21.37 -> press 10.02 / 12.78, return 2.49, insertion 14.90, relatch 2.65 PASS.
- LEAD (looks): the 'two dark slot openings' at the wing-side edge of the button recess in review_parent_ps1a.png = the 3 WEB SLOTS
  (4.6 wide, z 230.5-235.1 / 241.7-246.3 / 252.9-257.5) crossing the facet between the cap's rear edge (t' -15) and the wing's
  leading edge (t' -14.27): the webs carry the button's press into the plug, so the slots must cross the mouth; with the cap
  flush they read as dark slots 0.7-1.0 long (t') at the wing edge -- visible from a standing view (they face the parent). The two
  'lines' along the facet = the R8 crease blend boundaries + the cap / opening rim rounds.
- FS1 PUSH 2 (git = fs1_l28b: sloped channel floor, post / spring from it, bolt underside rises, tell front -26.6): scratch build
  first (scr28g: channel skin >= 1.0 at every t' (0.91 at the wedge start t' -1), carwing 1.14 / 0.50 mm3), then FS1 (2 specs),
  PS1 wing + kit re-pointed: 45 parts, NO part-id change -> review assembly 45 instances / 45 fixed / 0 missing, kit-off 7 / 7 / 0.
  Carrier tabs left d305c538 + right 8af50fa6 re-pointed (set, wing, kit): 27 parts each (4 carriers + latch parts + hardware).
  Coupon (scratch kit option COUPON, fs1_l28b) -> cad/stl/coupon (13 parts: plug end, socket slice, button / bolt / tell / 2 springs
  (coupon), 6 clearance gauges). The latch clearance ladders of lane 26's coupon spec (channel 0.10/0.15/0.20, pocket front, web-rib)
  are NOT in the coupon build yet: OPEN.
- FINAL CHECKS on ps1b (= PS1 mv 75521f19 export; logs l28/*_ps1b.log): latch_checks all PASS (tell hidden latched: 0 rays; follow
  PASS; pair assembly 0.000; slots at the mouth 4.60; kit-off 5.24 x 9.20 deep; floor skin 1.27; D3b 0.057; kit-off pocket 8.39);
  controls CTL / CTL5 / CTL8 / CTLT all go red where they should (CTLT re-run with the fixed cube: follow FAIL). Print audit: bolt +
  tell PASS, button 2 unsupported patches (the z-low snap hook, OPEN). pinch 0 mm2 / gap 5.51. carwing 1.14 / 0.50 (slivers).
  channel skin >= 1.0. kit_sharp (--scene): button 1 reachable (cap perimeter R1, OPEN); carriers 6-7 reachable flagged features each
  (largest 424 mm R_est 0.26 at S d' 9 t' -38.5 z 255; 221 mm R_est 0.67 at d' 17.4 t' -8.7 z 257): UNDETERMINED (no baseline run of
  this mesh tool on a pre-lane-27 carrier; my ps1a parser skipped the carriers by a name bug, so ps1a is not a baseline either).
  Arm rest x 8 (l27/armrest_sweep.py, straight push): HI 14.87-14.93, S-LO 12.75 / 12.69 PASS; L-LO 9.11 / 9.07 OPEN (as lane 17).
  Carrier tabs: 'facet crease: no crease edge found' on one carrier per side (named warning; which one: not split per carrier) OPEN.
- SHOTS cad/l28/: review_fullchair_ps1a.jpg, review_parent_ps1a.png, review_front_ps1a.png, review_kitoff_ps1a.png (browser,
  Onshape review / kit-off tabs after push 1; push 2 changed only hidden latch geometry), close_button_u0 / u1.5 / u3_ps1a.png (local
  render along the facet normal, bolt retracted 0 / 1.5 / 3: orange only when retracted), standing_parent_before_ps1b.png (3/4 kit-on
  render = the 'before' for the lead's looks request).
- Scratch 'SCRATCH lane27' FS + PS DELETED (REST 200 / 200). Loopback server and tab closed at the end.

ASSEMBLY READY -- review assembly 4aa2e4aa (mv 7982cdc4c6e072f363108902): 45 instances, 45 fixed, 0 missing, 0 suppressed; kit-off
b6514e54 (mv 5318de4aa87c71dbcafe66c2) 7 / 7 fixed; Part Studio 1 mv 75521f19e72d9b44f80b79d5; Feature Studio 1 mv
4b7f6b6dc607f138488bf2da; carriers L d305c538 mv dace1636fd38ba4f2be26564, R 8af50fa6 mv 00e4170473800c996f424fb5; workspace mv as
read 02193129c178b5e6c1bf3bdf. No Onshape version saved.

## HANDOFF (session 28 end, lane 28) -- read this first
STATE: Concept A (captured-foot two-part button + bolt) is BUILT in FS1 / PS1 / both carrier tabs / coupon; review + kit-off assemblies
current and fixed. git local, NOT pushed. Lead decisions 1-6: done (numbers above); decision 3 left 8 latch-opening edges (named).
NEXT (lead's looks request, 2026-11-25, NOT started):
 (1) ANSWER: the 'two dark slot openings' = the 3 web slots (4.6 wide, z 230.5-235.1 / 241.7-246.3 / 252.9-257.5) where they cross the
     facet between the cap's rear edge (t' -15) and the wing's leading edge (t' -14.27) / the collar's rear; they face the parent and
     are visible from a standing view (standing_parent_before_ps1b.png). The extra lines = the R8 crease blend's two boundaries + the
     opening rim R1 + cap edge R1 + the 0.25 cap gap.
 (2) PROPOSAL to hide them: extend the CAP rearward over the slot mouths to the collar's rear edge (cap t' -29..-14.6; the ribs then
     start under the cap: RIB_T0 -14.7 -> under the cap's new rear edge) so the facet shows only the cap outline; re-run captured.py
     (the cap mass / guide unchanged), plug_strength (ribs shorter at the throat?), latch_checks 5 (slots at the mouth then covered).
     Alternative: raise the web tops to the facet (d' 19.5) over t' -15..-14.27 so the slots are filled flush (3 small lines remain).
 (3) lines: one facet blend = drop the opening rim to the cap gap only (rim round inside the gap), keep the crease R8 as the one blend.
OTHER OPEN: button z-low snap hook 0.75 below the base (print support); cap perimeter R1 < 1.5; 8 sharp latch-opening edges; carrier
'no crease edge' on one carrier per side; kit_sharp carrier flags UNDETERMINED; L-LO arm rest 9.1; latch ladders not in the coupon.

## Session 29 (CAD lane 29) 2026-11-25 -- looks (hide the web slots, fewer lines), R1.5 safety (cap edge, latch-opening edges, mesh flags, 'no crease edge'), flat-printing button, coupon ladders, L-LO arm rest
Lane 29 started (base d5dd302, lane 28 HANDOFF). Brief: lane 29 (lead message, items 1-5) + lane25/20/21 briefs + Session 28 HANDOFF.
Files: cad/l29/ (+ the FS, checks, docs). Scratch: <scratchpad>/l29/. Onshape: SCRATCH lane29 FS + PS (to be made, deleted at the end).
- started; progress section written first.
- ONSHAPE (REST from a plain /api tab, loopback 127.0.0.1:4429 = <scratchpad>/l29/srv29.py): signed in (doc OWNER); no credentials typed.
  Scratch: SFS 4522a69e4d8c293e39f20b1b SPS 23c5aae57da5c17dd6f34faf (REST copies of FS1 / PS1).
- LOOKS, what shows (l29/render_close.py: orthographic close-ups with Onshape-style edge lines; before_standing / before_facet from
  l28/stl_ps1b): the facet strip between the cap's rear edge (t' -15) and the wing shows the 3 web-slot mouths + 2 rib fronts. The
  wing's mouth edge is ROUNDED (l29/mouth_probe.py on ps1b: wall inner face d' 19.85 from t' -11.9; d' 20.2 at -12.7; front face
  -13.85 at d' 22-23), so the plug face is visible back to t' ~ -11.9 along the facet normal, not just to -14.27.
- PLUG STRENGTH for hiding them under a cap PLATE (l29/plug_strength.py = l28's model + case 'lowrib': web slots full depth + ribs topped
  at RIBTOP under the plate; CUT = section t'; py = ~/go-baby-go-core/.../.venv/bin/python 3.12.3 (shapely)):
  | section | plug x fuse (min over 12 cases) |
  |---|---|
  | control: l28 'ribs' at -13.27 / 'full' at -13.27 | 2.16 / 1.92 (= lane 28's numbers) |
  | ribs topped 8.4 (plate 2.0), slot floor 3.7: t' -14.5 / -13.27 / -12.5 / -11.8 | 2.01 / 2.00 / 1.99 / 1.98 FAIL |
  | ribs topped 8.9 (plate 1.5), slot floor 3.7, t' -13.27 | 2.00 |
  | ribs topped 8.4 + web-slot floor 4.7: t' -13.27 / -11.8 | 2.02 / 2.01 |
  | ribs topped 8.4 + web-slot floor 5.3: t' -13.27 / -11.8 | 2.04 / 2.02 PASS (chosen; thin, like lane 28's tip zone 2.02) |
  CHOSEN: cap plate t' -15 -> -12.0 (CAP_T1), 2.0 thick, top = the facet; ribs under it topped at d' 8.4 (t' -14.7..-11.75); web-slot
  floor 3.7 -> 5.3 in the rib zone, webs' bottom 12.9 -> 14.4 (they only carry the press to the tip block).
- PRINT (item 3) reasoning, recorded because the obvious fixes do not work: a hook that sticks out past the print face cannot print
  flat; a hook kept inside the slide plane needs a carrier ledge above it inside the button's swept prism, which the cap sweeps
  through over the 8.9 stroke (stroke 8.9 > the room under the cap: ledge >= hook top 10.6 vs cap bottom pressed 8.6); an internal
  catch fails the same way (pocket top >= hook + 8.9 leaves a 0.7 cap); front/rear t' arms are too short (button depth 4.9-6.6 there).
  The only geometric way out: a JOG -- the arm inset 0.75 so the hook tip is flush with the print face, and the well wall bulges in
  0.75 over the arm's t' range (a rib of the thick wall, R1.5-able). On the LOW side the jog rib would block the tell strip's
  insertion path (tell recess t' -26.6..-15.4 in the low wall), so: the jog is on the z-HIGH side and the button prints z-high face
  DOWN (the low hook then points up in the print; the spring-bore teardrop flipped to -z). Bridges: the jog face 3.6 (t') and the arm
  hook-pad -> root ~7 (d'), both <= 11.
- R1.5 MESH FLAGS (item 2c): l17/kit_sharp.py --scene --reachonly --detail on the L-L-LO carrier: ps1b 111 reachable features 1598 mm
  (l29/kitsharp_reach_ps1b.log) vs the LANE 17 export 8cb5 105 features 1302 mm (kitsharp_reach_8cb5.log) = the same order of size,
  and the biggest groups sit at the same place (collar nose t' -39..-42 at the |x| face). l29/sharp_clusters.py (only breaks >= 20
  deg = no round at all, clustered 3 mm, + the share of SLIVER facets < 0.3 mm high on the edge): ps1b 221 edges / 554 mm in 42
  clusters, the large ones 58-100 % sliver facets = tessellation artefacts at fillet run-outs (the B-rep re-check in the FS finds no
  convex edge >= 10 deg in the collar box other than the 8 latch-opening edges); 8cb5: 125 edges / 409 mm, same kind. Non-sliver ones:
  (a) a 90 deg loop L 17.2 (Ø5.5 rim) at xyz (117-123, 40-43, 180-186) = the TENON end inside the depth piece's socket (depth piece
  box x 91.9-127.8): the probe sphere fits in the enclosed cavity -> a false 'reachable' (no path from outside); present in 8cb5 too;
  (b) single long 20-23 deg edges at S d' -2.1 t' -23.2 z 264 / 282 (8cb5: z 250 / 271) = a coarse chord across the collar loft's
  smooth child-side face (no B-rep edge there). Real ones: the cap perimeter (R1, button) and the 8 latch-opening edges -> fixed below.
- SCRATCH ITERATIONS (Feature Studio 'SCRATCH lane29 FS' 4522a69e, Part Studio 'SCRATCH lane29' 23c5aae5; the FS1-namespace wing + kit
  features cannot be re-pointed to another Feature Studio by update ('Feature does not match'): deleted and re-added from the scratch FS):
  fs29a: BOOLEAN_INVALID at 'latch: carrier cuts' = my jog-rib block made the env copy under the rib's own id prefix (solids(JR) took the
  env copy too) -> separate ids. fs29b: BUILT, 45 parts; the 8 old latch-opening edges are gone (well rear wall now under the wing lip);
  NEW: D1 re-check 4 sharp edges at the box jog rib's corners on the facet (z 257.4-258.8); cap edge R1 at the low arm bridge (t' -25.4);
  plug-face slot edges R1 / R0.5 (t' -8.7, -4.2, -3.7). fs29c (cosine-spline jog, arm root 17.0, rim pass 2 from d' 16): FAILED (14 parts,
  7 high-side rim edges un-roundable, then the button stage threw) -> switched approach (2 jog iterations = the anti-spin limit):
  fs29d: polygon jog (straight ~14 deg ramps 3.0 long, exact planes), the outer web slots' z walls = the bolt channel's (a 0.15 step at
  the tip zone caused the R0.5 / R1 rim edges there), deeper rim pass 2 only at the front wall.
- CHECKS on scr29b (logs l29/*_scr29b.log, run l29/run_all.sh; py = <scratchpad>/l10venv 3.12.3, trimesh 5.2.2): |x| <= 164.50; static
  overlaps 0 (spring seats 0.58 / 0.07); press sweep clean to the stop (0.284 at 8.9 = skirt on the floor, as lane 28); 3b the button
  follows the bolt, tell hidden latched (0 rays), 3 / 11 / 49 / 132 rays at u 1.5 / 2 / 3 / 8.3; 4 pair assembly 0.000 outside the snap
  arms; 6 floor skin 1.27, D3b 0.057; 7 kit-off pocket 8.39; PRINT button z-HIGH face DOWN: 0 unsupported, 5 bridges <= 9.9 PASS
  (z-up run of the same mesh = the positive control: lane 28's 89.2 + 13.6 mm2 unsupported patches, CHECK). Section 5 split moved to
  t' -11.25 (the pressed cap hole now runs to -11.75). Controls CTL / CTL5 / CTL8 / CTLT all red where they should be. pinch: closing
  through 5 outside the mouth 0 mm2, min seated gap 5.52; carwing 0.24 / 0.24 / 0.02 mm3 slivers (= ps1b); channel skin = ps1b.
- LATCH-EDGE REACH (item 2b, l29/latch_reach.py: Ø5.5 probe touching each latch-zone edge with R_est < 1.45 or break >= 45, swept straight
  out 30 mm along the bisector, per state; positive control = ps1b; negative control CTL=1 = contact only, no sweep -> more reachable in
  every state): ps1b kit on latched 22 edges / 76.8 mm, pressed 53 / 234.5 (incl. the 30.6 mm 127-deg knife edge where the well's front
  wall meets the crease round, S t' -29.2 d' 16.8: never selected by the rim scans, which started at d' 18.9 / 17.9), kit off 55 / 179.0;
  scr29b latched 18 / 28.7, pressed 39 / 141.9 (the knife edge still there in 29b, fixed in the FS from fs29c on). Pressed matters: the
  cap sits 8.9 down, the pressing finger is IN the 14 x 27 x 8.9 pocket above it. The mesh R_est is fuzzy near 1.5 (an R1.5 round can
  read 1.4): the B-rep list gbgLowR (every edge that got < its target radius, with its place) is the radius record; the probe gives
  reachability.
- fs29e / fs29f (jog ramp 2.0): WORSE (rim + cap rounds fell back to R0, 7 sharp edges: the steeper ramp's corners land next to the
  snap-arm slot walls, 0.1 mm edges) -> back to ramp 3.0. fs29g = fs29d + the cap's FRONT edge selected for the cap round (it lies on
  the crease round at d' ~17: sharp, break 52.8, reachable latched since lane 27, l29/latch_reach_scr29d.log): BUILT 45 parts, opening
  rim R1.5, cap front edge rounded. Remaining B-rep low-R (gbgLowR): cap edge R1 t' -25.4 z 230.5 L 5.2 + jog L 1.1; rim R0.5 / R1
  pieces t' -11.8 (x2, L 1.8 / 1.6), -11 (x2, L 0.6), -15.6 z 258.4 (L 6.3), jog (L 1.3); 2 obtuse 29-30 deg edges where the jog's front
  ramp meets the crease round (D1 re-check). The mesh R_est cannot arbitrate these: the translation export draws an R1.5 round as ~2
  facets of ~41 deg (l29/latch_reach_scr29g.log lists B-rep-R1.5 rim pieces), so gbgLowR is the record.
- FS1 PUSH (fs29g = git HEAD FS; FS1 before = <scratchpad>/l29/serve/fs1_before_l29.fs): 2 specs. NOTE: in one workspace Onshape moves
  every Part Studio's custom features to the Feature Studio's new microversion by itself (PS1, both carrier tabs regenerate on the
  push; lane 28's explicit re-point was not needed). Part Studio 1: 45 parts, no feature error; review assembly 4aa2e4aa: 45 instances,
  45 fixed, 0 suppressed, every instance's partId present in PS1 (no part-id change); kit-off b6514e54: 7 / 7 fixed.
- LOOKS result (l29/render_close.py on scr29g, before = ps1b): after_facet_l29.png (along the facet normal) = cap outline + gap only,
  no slot mouths; after_standing_l29.png (standing 3/4) = three small dark notches remain right at the wing edge (the slot mouths
  behind the plate, t' -11.75..-11, under the wing's mouth round) -- much smaller than before, not a full hide.
- FINAL CHECKS on the PS1 export ps1c (logs l29/*_ps1c.log, run l29/run_all.sh) = scr29g, identical: |x| <= 164.50; static overlaps 0
  (spring seats 0.58 / 0.07); press sweep clean, 0.283 at the stop; tell hidden latched (0 rays), button follows the bolt; pair assembly
  0.000; floor skin 1.27; D3b 0.057; kit-off pocket 8.39; kit-off plug face 5.24 x 9.20 deep (= lane 28, lane 22 kit-off rule PASS);
  pinch: closing through 5 outside the mouth 0 mm2, min seated gap 5.52; carwing slivers 0.24 / 0.02 mm3 (= lane 28); channel skin =
  lane 28; print button z-high face down: 4 bridges <= 9.9 + 1 flagged 3.6 bridge (stacked on the jog bridge) + 36 mm2 ramp (CHECK on
  the coupon print); controls CTL / CTL5 / CTL8 / CTLT red; latch_reach ps1c latched 41 / 152.7 mm (mesh R_est fuzzy, see above).
- SHOTS cad/l29/: before_standing_ps1b.png / before_facet_ps1b.png (before) vs after_standing_l29.png / after_facet_l29.png /
  after_threeq_l29.png (scr29g = the FS1 content); ps1c_fullchair / ps1c_parent / ps1c_front / ps1c_threeq / ps1c_kitoff.png (local
  renders of the PS1 export, l28/render.py), ps1c_close_{standing,facet}_latched, ps1c_close_facet_u3 (bolt 3 short: orange shows),
  ps1c_close_facet_pressed, ps1c_close_kitoff.png (l29/render_close.py). Browser (Onshape) shots not taken this lane.
- CARRIER TABS after the push (auto-regenerated): left d305c538 mv 5ed56236 26 parts, right 8af50fa6 mv f8a47e5c 27 parts: AR-x-L-HI
  MISSING on both (BOOLEAN_BAD_INPUT at 'latch: carrier cuts'; 4 unnamed leftover bodies each). The 'no crease edge' warning is on
  BOTH HI carriers per side (drop 22 and 44), not one: on HI the crease edge is taken by the collar-round batch before the R8 crease
  step (HI blend R ~5.5-8.6 vs LO 6.4-11.9 in z sections, l29/crease_r_ps1c_L.log); the 5-point isCrease did not change that. On
  L-HI the diagnostic lists NO convex edge near |x| 164.5 / d' 19.5 at all. Lane 28's tabs had no KitErr -> new in lane 29.
  fs29h (intersectInto guard: skip the second subtraction when the target lies wholly inside) does NOT fix it (scratch, kit LONG/HIGH).
- COUPON (fs29g, scratch kit option COUPON): FAILED at 'coupon: spring fixture' (BOOLEAN_SAME_INPUT: the sleeve's hole was created under
  the sleeve's own id) -> fixed in git (fs29i), NOT rebuilt / exported. Latch ladders + PTFE pair built before that stage.

ASSEMBLY READY -- review assembly 4aa2e4aa (mv e271021b56a0b3fbdb31f211): 45 instances, 45 fixed, 0 suppressed, every instance's partId
in Part Studio 1; kit-off b6514e54 (mv b523f3e710ca6841a8902adb) 7 / 7 fixed; Part Studio 1 mv 84217d5fe17ccbf5f084bb7d (45 parts, no
feature error); Feature Studio 1 mv fe9216e5e068e47fd750eef8 (= git fs29g, 2 specs). Carrier tabs: L-HI carriers missing (above).
No Onshape version saved.

## HANDOFF (session 29 end, lane 29) -- read this first
STATE: FS1 / PS1 / review + kit-off assemblies = lane 29 design (cap plate over the slot mouths, lowered ribs + raised web-slot floor,
z-high snap jog + button printed z-high face down, cap front edge + well front edge rounded, web-slot walls = channel walls). git
local, NOT pushed; git HEAD FS = fs29i (fs29g + intersectInto guard + coupon sleeve fix) is AHEAD of FS1 (fs29g).
Scratch LEFT IN PLACE for the repro: Feature Studio 'SCRATCH lane29 FS' 4522a69e4d8c293e39f20b1b (= fs29h), Part Studio 'SCRATCH lane29'
23c5aae57da5c17dd6f34faf (kit feature FUzqKBN5AHwprp0_1 set to arm LONG / kit HIGH both sides = the failing case; wing FkWgyjmt16Z0YW3_2).
NEXT (in order):
 1. L-HI carriers (regression): in scratch (kit LONG/HIGH), stage the 'latch: carrier cuts' block (well cut / jog rib tzPolyPrism +
    intersectInto + union / seats) to find the failing boolean; note L-HI has NO convex edge near the |x| face / facet after the trims
    (the whole parent-face geometry differs there) -- compare the L-HI collar with S-HI. Then push FS1 (check 2 specs, PS1 45 parts,
    review 45/45, both carrier tabs 27 parts with 4 named carriers each) and re-export.
 2. Coupon: rebuild with fs29i (scratch kit option COUPON), export (expect 28 parts), PRINT_GUIDE / BOM already describe it.
 3. OPEN R1.5 (B-rep gbgLowR on PS1): cap edge R1 at the low arm bridge (t' -28..-22.8, L 5.2) and at the jog (L 1.1); rim R0.5 / R1
    pieces at the plate's rear corners (t' -11.8 / -11, under the wing lip kit on), at t' -15.6 z 258.4 (L 6.3), at the jog (L 1.3); 2
    obtuse 29-30 deg edges where the jog's front ramp meets the crease round. HI carriers: crease taken by the collar round (R3 path).
 4. Looks: from a standing 3/4 view three small notches remain at the wing edge (slot mouths t' -11.75..-11 under the wing's mouth
    round); a full hide needs the plate under the bearing band (t' -11..-6.5) -- band / wobble trade, owner call.
 5. Print: the ramped jog leaves one 3.6 bridge stacked on the jog bridge + 36 mm2 of 14 deg ramp: check on the coupon print.
DEVIATION for the owner: L-LO arm rest 9.1 (12 not reachable inside |x| <= 165: best route 9.86 model / ~10.4 built, a 22 mm arm only
10.7; l29/armroute_scan.log).

## Session 30 (CAD lane 30) 2026-11-25 -- L-HI carrier regression (root cause + fix), HI 'no crease edge', coupon rebuild, R1.5 low-radius edges, re-export + full checks
Lane 30 started (base f03c7e7, lane 29 HANDOFF). Brief: lane 30 (lead message, items 1-4) + lane25/20/21 briefs + Session 29 HANDOFF.
Files: cad/l30/ (+ the FS, checks, docs). Scratch: <scratchpad>/l30/ (loopback 127.0.0.1:4430 = l30/srv30.py). Onshape scratch = lane 29's
SCRATCH lane29 FS 4522a69e / PS 23c5aae5 (inherited, kit LONG/HIGH; delete at the end).
- started; progress section written first.
- ONSHAPE (REST from a plain /api tab, loopback 127.0.0.1:4430): signed in (doc OWNER); no credentials typed. Scratch = lane 29's
  SFS 4522a69e / SPS 23c5aae5 (kit LONG/HIGH both sides): reproduced 'latch: carrier cuts: BOOLEAN_BAD_INPUT' on fs29i (git HEAD).
- ROOT CAUSE (item 1, bisect by staging every op of 'latch: carrier cuts' on L-HI, fs30a/b): the well cut 'wc' succeeds (body 98848.6
  -> 83991.8 mm3); the lane 29 JOG RIB step 'intersectInto(rib, copy of the uncut carrier)' leaves the rib EMPTY ('jri done jr 0'),
  and the union of the carrier with the (now dead) rib query throws BOOLEAN_BAD_INPUT. The rib does overlap the carrier: point probes
  at (d' -2..19, t' -23.1, z 257.4 / 257.9) are inside BOTH the envelope and the rib, yet a direct opBoolean INTERSECTION of copies
  gives 0 bodies = a kernel boolean failure on this collar's geometry (S-HI / LO carriers were fine). Lane 29's guard (skip when the
  COPY is consumed) handled the opposite case (rib wholly inside) and was a silent skip.
- FIX (fs30g, git): the rib is made by NOT cutting it: the jog prism is subtracted from the (sheared) well TOOL before the carrier cut,
  B \ (W \ R) = (B \ W) u (R n B) = the same solid, no rib/envelope boolean at all. intersectInto: lane 29's silent skip -> a named
  warning (copy consumed: 'target wholly inside, nothing trimmed') + a named regenError when the result is EMPTY (never a dead query).
  First try fs30c-f built the jog prism BEFORE the W shear: the tell-recess tipBox and the W shear then threw 'Execution error'
  (seen only because debug try-wraps reported it; that debug build's geometry was discarded) -> prism after the shear (= lane 29's
  op order). fs30g on L-HI both sides: BUILT, 45 parts, both AR-x-L-HI carriers named, no kit error, no intersectInto warning.
  Remaining named warnings on L-HI: 'facet crease: no crease edge found' (x2) + 'collar D1 re-check: 2 edges 29 / 30 deg' (x2).
- HI 'no crease edge' (item 1, fs30h staged in scratch L-HI): crease edges on the body 3 before the collar round, 3 after it (R2.5),
  0 after the ARM-SIDE neck-cut round (ceA): one of its edges (S d' -2.6 t' -20 z 284.6, 87.5 deg) shares a vertex with the crease
  and its round took the crease. (Lane 29's 'collar round' diagnosis was the wrong step.) FIX (fs30i, git): the neck-cut-on-the-arm
  round now runs AFTER the facet crease. L-HI both sides: 'facet crease R8 on 3 edges', no 'no crease edge' warning.
  With the crease restored, the jog's front ramp meets the R8 round: NEW named warning 'button opening rim pass 2: 2 of 42 edges could
  not take R0.5' at S (d' 18.3, t' -26, z 257.3, 43 deg, L 2.8) + (17.7, -27.6, 257.7, 52 deg, L 0.7), plus lane 29's 2 D1 edges 29 /
  30 deg at world (160.9 81.9 257.5) / (161.8 80.9 257.7). OPEN (item 3).
- ITEM 3 try 1 (fs30j, kept as <scratchpad>/l30/serve/fs30j_arcjog.fs): the jog ramps as tangent-arc S-curves (R 4.0, crossing the face
  at 7 deg, run 3.5). WORSE: 'button opening rim: 10 of 53 edges could not take R1' + 'pass 2: 14 of 45 could not take R0.5' along
  the whole z-high rim t' -25.8..-7.9 + 8 D1 edges (likely: the G1 arcs join the rim into one tangent chain, so one failure fails
  the chain). Reverted to lane 29's straight ramps (fs30k = git). Flattening the wave out of the CAP is not possible inside the
  concept: the cap sweeps d' 19.5 -> 8.6 over the rib's up-stop ledge (10.6), and the hook cannot move lower (pressed it would hit
  the floor, FLOOR 0.6 at t' -24.6). Cap z-low edge R1 (t' -28..-22.8): the cap's top there IS the R8 crease round (down to d' ~17.9)
  over the low arm (root d' 17.0): not yet fixed.
- The 2 rim edges that take no round (rim pass 2, R0 at S (18.3, -26, 257.3) / (17.7, -27.6, 257.7)) are NOT new: lane 29's own PS1
  vars (<scratchpad>/l29/serve/ps1_l29_vars.json) carry the identical warning (same edges, same L / dihedral) -- lane 29's HANDOFF
  listed only 'jog (L 1.3)'. CORRECTION of my bisect note: fs30g on L-LO equals lane 29 there; neither lane-30 change adds them (the
  L-LO carrier STL of PS1 differs from lane 29's ps1c by 382 tessellation lines / 9 bytes; latch_checks + latch_reach logs identical).
  On HI they appear now because the crease exists there again.
- FS1 PUSH (fs30k = git 76b58bf FS; FS1 before = <scratchpad>/l30/serve/fs1_before_l30.fs): 2 specs; PS1 45 parts, no kit error;
  review assembly 45 instances / 45 fixed (occurrences) / 0 suppressed / every PS1 partId present; kit-off 7 / 7 fixed.
  PS1 named warnings: 'button opening rim pass 2: 2 of 42 edges could not take R0.5' x2 (L, R) + 'collar D1 re-check: 2 edges 29 / 30
  deg' x2. Microversions: PS1 3dc8959bbd673230b5a2eb37, FS1 e400c59ceabb771eb81f6801, review 5d8ea7a7e883c3b7dd26672d, kit-off
  6514b69106fe72f3122468f8.
- CARRIER TABS after the FS1 push (auto-regenerated): left d305c538 mv 4adbdef93b9e163f2836a162, right 8af50fa6 mv
  b3104ce4f93dcdc1eefd8d87: 27 parts each = 4 named carriers (S-LO, S-HI, L-LO, L-HI) + latch parts + hardware + the 7 chair parts;
  no kit error, NO leftover bodies (lane 29: 4 unnamed each), 'no crease edge' 0 times in either tab (facet crease R8 on 3 edges per
  carrier), named warnings left: rim pass 2 (2 edges R0) + D1 re-check (2 edges 29 / 30 deg) per carrier (item 3, OPEN).
- COUPON (item 2; scratch, fs30k, kit check set COUPON): BUILT, 28 named parts, no kit error: plug end, socket slice, button, bolt,
  tell, 2 springs, 6 P / B gauges, the 9 lane-29 latch ladders (C 0.10 / 0.15 / 0.20, K 0.15 / 0.20 / 0.30, W 0.2 / 0.3 / 0.4), PTFE
  button + bolt, spring fixture (base + post, cap, stop sleeves L 22 / L 13.4). Exported -> cad/stl/coupon (28 STL).
- EXPORTS: PS1 ps1d (45 STL) + 8 carriers (from the tabs) + coupon -> <scratchpad>/l30/stl_ps1d (+ carriers/), cad/stl (local, ignored).
- CHECKS on ps1d (bash l30/run_all.sh <scratchpad>/l30/stl_ps1d ps1d; py <scratchpad>/l10venv 3.12.3, trimesh 5.2.2; logs l30/*_ps1d.log, all
  EXIT=0): latch_checks + the 4 controls CTL / CTL5 / CTL8 / CTLT, print_audit (+ z-up control), latch_reach (+ CTL), channel_skin:
  IDENTICAL to lane 29's ps1c logs; pinch / carwing / kitsharp differ by tessellation only (pinch min seated gap 5.54 vs 5.52, closing
  through 5 = 0 mm2). Arm rest x 8 (l27/armrest_sweep.py -> l30/armrest_ps1d.log): HI 14.81-14.93, S-LO 12.69 / 12.72, L-LO 9.10 / 9.08
  (owner deviation, unchanged).
- ITEM 3 PROBE (l30/edge_probe.py = l29 latch_reach's 5.5 probe swept 30 mm, aimed at each named low-R B-rep edge; CTL=1 contact-only =
  the negative control; logs l30/edge_probe{,_CTL}_ps1d.log): EVERY listed edge is finger-reachable in some state:
  | edge (S d' t' z) | latched | pressed | kit off pressed |
  |---|---|---|---|
  | rim pass 2 R0 #1 (18.3 -26 257.3, 43 deg) | 1/17 | 16/17 | 16/17 |
  | rim pass 2 R0 #2 (17.7 -27.6 257.7, 52 deg) | 2/7 | 7/7 | 7/7 |
  | D1 29 deg (19.4 -19.9 257.5) / D1 30 deg (19.5 -21.3 257.7) | 2/19, 14/43 | 16/19, 40/43 | 19/19, 42/43 |
  | cap low edge R1 over the snap arm (19.2 -25.4 230.5, L 5.2) | 3/9 | 0/9 | 0/9 (latched kit off 3/9) |
  | cap edge at the jog R1 (19.2 -21.9 257.5, L 1.1) | 1/9 | 0/9 | 0/9 |
  | rim R0.5 t' -15.6 z 258.4 (L 6.3) | 0/1 | 0/1 | 1/1 |
  | rim R0.5 t' -11.8 (z 230.1 / 257.9) | 0/48, 0/50 | 0/48, 0/50 | 19/48, 23/50 (kit off) |
  The CTL run is >= the swept run in every cell (it sees contact). So no listed edge can be recorded as 'not reachable' (the t' -11.8
  pieces are unreachable kit ON only). ITEM 3 NOT FIXED: OPEN (see HANDOFF).
- SHOTS cad/l30/: onshape_review_fullchair_l30.jpg + onshape_review_kitoff_l30.jpg (BROWSER: the Onshape review / kit-off tabs after
  the push; instance icons show the Part Studio's named warnings); local renders of the ps1d export: ps1d_fullchair (3/4 full chair),
  ps1d_parent, ps1d_front, ps1d_kitoff (l28/render.py), ps1d_close_standing_latched (standing-view button close-up) + ps1d_close_threeq
  (l29/render_close.py).
- Scratch 'SCRATCH lane29' PS + 'SCRATCH lane29 FS' DELETED (REST 200 / 200; no SCRATCH element left, 21 elements). Tabs closed;
  loopback server stopped by PID.
- DOCS: ACCEPTANCE (lane 30 status block), BOM (lane 30 status line; no part-list change), PRINT_GUIDE (coupon built, 8 carriers).

ASSEMBLY READY -- review assembly 4aa2e4aa (mv 5d8ea7a7e883c3b7dd26672d): 45 instances, 45 fixed, 0 suppressed, every instance's partId
in Part Studio 1; kit-off b6514e54 (mv 6514b69106fe72f3122468f8) 7 / 7 fixed; Part Studio 1 mv 3dc8959bbd673230b5a2eb37 (45 parts, no
kit error); Feature Studio 1 mv e400c59ceabb771eb81f6801 (= git FS fs30k, 2 specs); carriers L d305c538 mv 4adbdef93b9e163f2836a162,
R 8af50fa6 mv b3104ce4f93dcdc1eefd8d87 (4 + 4 named carriers); workspace mv after the scratch delete 8f66cb367bf01403db724084.
No Onshape version saved.

## HANDOFF (session 30 end, lane 30) -- read this first
STATE: FS1 = git FS (fs30k). All 8 carriers + PS1 + coupon build; review 45/45, kit-off 7/7. git local, NOT pushed. No scratch studios.
DONE: L-HI regression (root cause: kernel-empty rib n envelope intersection -> union BAD_INPUT; rib now = not-cut, no boolean);
HI crease (arm-side round moved after the crease); intersectInto guards named; coupon built + exported; battery + controls on ps1d.
OPEN (item 3, R1.5 -- all reachable, cad/l30/edge_probe_ps1d.log):
 a. 2 rim edges with NO round at the jog front ramp x crease R8 (S 18.3/-26/257.3, 17.7/-27.6/257.7; pre-existing on LO since lane 29,
    now also on HI) + the 2 D1 edges 29 / 30 deg there. Ideas not yet tried: (i) a dedicated variable-radius / setback round on the
    ramp x crease corner before the rim batch; (ii) extend the jog's FRONT end into the well's front wall (no front ramp; the print
    then needs the inset region bridged from the rear ramp only: check the print audit); (iii) move the snap arms rearward out of the
    crease band (t' -24.6..-21.6 -> ~ -20..-17: check SKIRT_T1 -21.0, the tell recess, the bar head).
 b. cap low edge R1 over the low snap arm (the cap top is the crease round, d' ~17.9, over the slot top 17.0): lower SNAP[2] (root)
    to ~16.0 (arm L 6.6, strain ~1.7 %: re-run captured.py / the press + insertion numbers) or move the arms out of the crease band (a.iii).
 c. cap edge at the jog R1 (L 1.1); rim R0.5 at t' -15.6 (L 6.3); rim R0.5 at t' -11.8 (kit-off reachable only).
 Anti-spin: the tangent-arc jog (fs30j) is a dead end (G1 chain fails as a whole).
UNCHANGED: L-LO arm rest 9.1 (owner deviation); 3 small notches at the wing edge (owner call); looks / button concept / plate position.

## Session 31 (CAD lane 31) 2026-11-25 -- R1.5 on every finger-reachable edge around the button cap + opening rim
Lane 31 started (base 7405cd4, lane 30 HANDOFF). Brief: lane 31 (lead message: one item, R1.5 cap/rim; routes 1 snap arms out of the crease
band, 2 jog front ramp, 3 special corner round; 2 attempts each, rebuild < 15 min) + lane25/20/21 briefs + Session 30 HANDOFF.
Files: cad/l31/ (+ the FS, checks, docs). Scratch: <scratchpad>/l31/. Onshape: SCRATCH lane31 FS + PS (to be made, deleted at the end).
- started; progress section written first.
- ONSHAPE (REST from a plain /api tab, loopback 127.0.0.1:4431 = <scratchpad>/l31/srv31.py): signed in; no credentials typed. Scratch: SFS
  ba1f1a0112d5db8dffeb5c0f / SPS 379095db1a78a9393bf8235d (REST copies of FS1 / PS1).
- CREASE BAND (l31/cap_profile.py on <scratchpad>/l30/stl_ps1d): the cap top dips below the facet for t' < ~-24.3 (all z); flat d' 19.5
  from -24 to -12. The jog (old arms t' -24.6..-21.6, ramps 3.0) ran -28.4..-17.8: its front ramp sat in the crease band.
- ATTEMPT 1 (route 1 + the t' -11.8 step, fs31a): arms -> t' -20.6..-17.6 (bar zone, flat cap top), JOG_RAMP 3.0 -> 2.4 (jog t' -23.3..
  -14.9 at the face: wholly on the flat facet, ends before RIB_T0 -14.7), a floor pocket under each arm (pressed arm bottom d' 0.5 <
  CH_FLOOR 3.7; pocket to 0.3, child face ~-2.4), outer web-slot z walls start at the well walls at t' -11.75 and taper 0.1 to the
  channel walls (cause guess for the t' -11.8 R0.5 pieces: the 0.1 step between well wall 0.25 and slot wall 0.15 clearance).
- fs31a pushed to the scratch FS: compiles (2 feature specs, no error). The scratch PS re-point (delete + re-add the wing / kit features
  from the scratch FS) did NOT run: the first try timed out in the tab (45 s eval limit); the background retry got HTTP 429.
- BLOCKED (OBSERVED, not caused by a build error): every /api/partstudios/... call (features GET, PS1 included) returns 429 'Too many
  requests', header retry-after 63993 s (~17.8 h from ~19:40 UTC 2026-11-25), x-rate-limit-remaining 0. Documents / elements / Feature Studio
  endpoints still answer 200. No Part Studio regen, export, assembly or carrier read is possible until then. No UI workaround tried: an
  STL export from the UI is a file download (needs the owner's OK) and the full check set needs ~50 STL exports.
- LOCAL checks that do not need the build (attempt 1 geometry):
  | check | result | verdict |
  |---|---|---|
  | press / return / insertion / re-latch (l28/captured.py LB 21.37 -> l31/captured_fs31a.log) | 10.02 / 12.78 mu.3 / 2.49 / 14.90 / 2.65; byte-identical to l28/captured_LB2137.log | PASS, but the model has NO snap-arm term (button contacts = the floor guides), so it cannot see the arm move: not evidence for or against it |
  | plug strength, outer slot walls 230.25 / 257.75 (l31/plug_strength.py) | t' -11.8 lowrib 2.02 (control = lane 29 case 2.02, A 1119 -> 1118), t' -13.27 2.04, t' -11.0 full ribs 2.17 | PASS (thin, as lane 29) |
  | snap strain (arithmetic, L = root 17.0 - bottom 9.4 = 7.6) | 1.5 x 0.5 x 1.0 / 7.6^2 = 1.30 % (lane 29's comment used L 7.8 -> 1.23 %: L is 7.6 since the root moved to 17.0) | PASS <= 1.5 |
  | jog vs crease band (l31/cap_profile_ps1d.log) | jog face crossings t' -23.3 / -14.9; crease band t' < ~-24.3; RIB_T0 -14.7 | by construction, UNVERIFIED in CAD |
  | arm-pocket skin (l26/floor.log child face t' -21: -2.44) | pocket floor 0.3 -> skin ~2.7 >= 1.2 | arithmetic |
  | outer web slot width | 4.85 at the well end (was 4.75) | < 5 by arithmetic; latch_checks 5 NOT run |
  NOT RUN (need the build): slots < 5 on the mesh, tell, pinch, print audit, latch_reach, edge check + targeted probe + controls, carriers,
  coupon, review / kit-off.
- Scratch 'SCRATCH lane31' PS + 'SCRATCH lane31 FS' DELETED (REST 200 / 200; 21 elements, none of mine left; the 2 'SP review ... (scratch)'
  elements predate this lane). PS1 mv 3dc8959b / FS1 mv e400c59c = lane 30's: the review assembly was not touched. Tab closed; loopback
  server stopped by PID (2762061).

## HANDOFF (session 31 end, lane 31) -- read this first
STATE: BLOCKED by the Onshape Part Studio API throttle (429, retry-after ~17.8 h from ~19:40 UTC 2026-11-25). Onshape = lane 30's ASSEMBLY
READY state, unchanged (no FS1 push, no version). git: the FS = fs31a (attempt 1 below), compiles, NOT BUILT; FS1 is BEHIND git. Not pushed.
NEXT (when /api/partstudios answers 200 again; check with one GET first):
 1. Scratch: copy FS1 + PS1, push git FS (fs31a) to the scratch FS, delete + re-add the wing / kit features from it (lane 29 note: update
    cannot re-point to another FS). Run long calls in the background (window.bg pattern) and poll: they exceed the tab's 45 s eval limit.
 2. Read gbgSkipped / gbgLowR on L-LO and L-HI (kit feature params). Expect: no 'rim pass 2 ... R0.5', no 'D1 re-check 29 / 30 deg', no cap
    edge R1, no rim R0.5 at t' -11.8. If the jog corners still take < R1.5 on the flat: route 3 (a dedicated round on the 4 jog bend
    edges before the rim batch) is the next try; the tangent-arc jog (fs30j) is a known dead end.
 3. The t' -15.6 z 258.4 R0.5 rim piece (L 6.3): cause NOT found (not the slot step; z 258.4 is 0.65 outside the well wall). Read its
    endpoints from gbgLowR after the build; the new rear jog crossing at -14.9 is close to it.
 4. Then the full check set (cad/l30/run_all.sh, with lane 30's edge probe re-aimed at the new gbgLowR list), FS1 push, carriers, coupon,
    review 45/45, kit-off 7/7, shots in cad/l31/, ACCEPTANCE.
EDGES STILL OPEN (all reachable, lane 30's cad/l30/edge_probe_ps1d.log, S frame left carrier):
 | edge | location (d' t' z) | radius | reachable in |
 |---|---|---|---|
 | rim at the jog front ramp x crease R8 #1 | 18.3 -26.0 257.3 (43 deg, L 2.8) | none (R0) | latched 1/17, pressed 16/17, kit off 16/17 |
 | rim at the jog front ramp x crease R8 #2 | 17.7 -27.6 257.7 (52 deg, L 0.7) | none (R0) | latched 2/7, pressed 7/7, kit off 7/7 |
 | D1 edges there | 19.4 -19.9 257.5 / 19.5 -21.3 257.7 | 29 / 30 deg, unrounded | pressed 16/19, 40/43; kit off 19/19, 42/43 |
 | cap low edge over the snap arm | 19.2 -25.4 230.5 (L 5.2) | R1 | latched 3/9 |
 | cap edge at the jog | 19.2 -21.9 257.5 (L 1.1) | R1 | latched 1/9 |
 | rim at t' -15.6 | 19.5 -15.6 258.4 (L 6.3) | R0.5 | kit off pressed 1/1 |
 | rim at the plate rear corners | 18.9 -11.8 230.1 / 19.0 -11.8 257.9 (L 1.8 / 1.6) | R0.5 | kit off only: 19/48, 23/50 |
UNCHANGED: L-LO arm rest 9.1 (owner deviation); the 3 small notches at the wing edge (owner call).

## Session 32 (CAD lane 32) 2026-11-26 -- final fix round: plug strength sweep, stock spring, up-stop, standing tell, plate pinch, stowage, docs
Lane 32 started (base 88fa8ff, lane 31 HANDOFF). Brief: <scratchpad>/lane32_brief.md + lane25/20/21 + reviews2/*.
Files: cad/l32/ (+ the FS, checks, docs). Scratch: <scratchpad>/l32/. Onshape: SCRATCH lane32 FS + PS (Phase 2 only, after the 429 clears).
- started; progress section written first.
- ITEM 1 (plug strength, l32/): l32/strength_d.py = l28's + CUT_T for every case + plug_x(rows, sec, mode) on a REAL section (modes REV
  = the reviewer's (real A / I, fibres 45 / 8.5 about (11, 255)), FIB = abs-sum at the real centroid + fibres, LIN = the beam stress
  field over the real cells) + vectorised contacts. Control: CASE=ribs via l32/plug_strength.py is IDENTICAL to l31's (diff of logs).
  l32/plug_sweep.py = the STANDING mesh-section sweep (t' -14..9 step 0.25, exit 1 below MIN). On lane 30's ps1d L-L-LO
  (l32/plug_sweep_ps1d.log): REV min 1.71, FIB 1.45, LIN 1.47, all at the pins (t' -5.25..+0.5); throat REV 2.06-2.08 / LIN 2.04-2.07.
  Local pin-move estimate (PINMOVE fills the old columns, cuts the new ones; control PINMOVE -3.2,-3.2 gives LIN 1.42 vs the mesh 1.47
  = conservative): PIN_T +5.0 (flats +-t', nut top 13.6): REV >= 2.06 all along (min = throat), LIN 1.85 at t' 2.5; +5.5: LIN 1.91
  but the hex is 0.1-0.5 from the plug's rear face (9.6-10.0). FINDING (inherent, not the pins): the latch zone t' -5.25..-0.5 (stadium
  minus the full 3.7..19.5 x 230.2..257.8 channel, A 1030) is REV 2.07-2.35 but LIN 1.91-2.0: below 2.0 by the honest fibre methods.
  No fix inside the owner decisions (bolt 8 x 27, stroke 8.9 set the channel); the coupon full-carrier corner pull settles it.
  FS: PIN_T -3.2 -> +5.0, both nut hexes flats +-t' (rot 30).
- ITEM 2 (stock spring): web research (catalogue pages opened: leespring.com product pages + US catalogue PDF; federnshop.com D-042J).
  l28/captured.py changed IN PLACE: env K / L0 / LC + DRAG (bore drag fraction: +on press / insertion, -on return / re-latch);
  control (no env) = l31/captured_fs31a.log byte-identical. Candidates, DRAG 0.03, LB 21.37 (logs l32/captured_<part>.log):
  | spring (stock) | k N/mm | L0 | solid | press mu.2 / .3 | return | re-latch | insert | verdict |
  |---|---|---|---|---|---|---|---|---|
  | Lee CI 012EG 13 M (0.30 x OD 5.54) | 0.061 | 44.45 | 4.01 | 7.54 / 9.62 | 1.76 | 1.87 | 11.47 | PASS (k x .85: return 1.49) |
  | Lee CI 012EG 12 M | 0.072 | 38.10 | 3.56 | 7.22 / 9.18 | 1.62 | 1.64 | 11.22 | PASS, thin (k x .85: 1.38 / 1.40) |
  | Lee CI 012EG 11 M | 0.087 | 31.75 | 3.10 | 6.69 / 8.47 | 1.41 | 1.30 | 10.76 | FAIL return / re-latch |
  | Gutekunst D-042J-03 (0.4 x 6.0) | 0.175 | 30.2 | ~4.2 | 12.46 / 15.76 | 2.56 | 2.29 | 19.37 | FAIL press |
  | Lee LC 016C 14 M (0.41 x 6.10) | 0.193 | 31.75 | 4.14 | 14.84 / 18.80 | 3.12 | 2.89 | 22.66 | FAIL press |
  CHOSEN: CI 012EG 13 M with the bolt spring's bore top 25.7 -> 23.73 (LB 19.4): press 7.84 / 10.03, return 1.77, re-latch 1.99,
  insertion 11.60; k x 0.85: return 1.51 / re-latch 1.69; k x 1.15: press mu.3 11.54 (l32/captured_CI012EG13M_LB19.4.log).
  Margin to solid: button 14.5 - 8.9 = 5.6 vs 4.01 = 1.59; bolt 10.5 vs 4.01. Max force 2.37 N < Lee load at solid 2.49 N.
  FS: SPR_B / SPR_ID, bore r 3.3 -> 3.05 (Lee hole 5.94), end-coil GRIP r 2.66 x 1.2 at each part's bore top (springs ride in their
  part: assembly not blind), button-spring guide pin r 2.2 to d' 8.0 on its boss (buckling L0/D 8.5; the bolt spring has its post),
  coupon fixture stops 19.4 / 14.5.
- ITEM 3 (up-stop): POCKET tip clearance 0.35 -> 0.0 (latched, the bolt top lands on the wing's pocket floor; the button lands on the
  bolt foot via the tip bar's 0.05) + HOOK_FREE 0.45 (snap ledge above the hook's latched top): connects slam into the wing, not
  the hooks; the hooks carry only the kit-off preload (cap 0.5 proud kit-off). Snap strain unchanged 1.30 % (L 7.6, 0.5 overlap).
- ITEM 5 (plate pinch): wing lip over the plate's path measured on ps1d (ray +d' at z 233-250): no wing for t' <= -14, d' 21.0 at
  -13.5, 20.3 at -13, 20.0 at -12.5, 19.9 at -12. PLATE false: the cap ends at its own rear end BTN_T[1] -15 (1.1 short of the lip);
  lane 28's well end (RIB_T0) back, ribs full height (no lowrib section: plug stronger there), outer-slot taper from RIB_T0.
  LOOKS COST: the 3 web slots (4.6 wide) show again in the facet between the cap and the mouth (t' -14.7..-12, partly under the lip).
- ITEM 4b (tell strip): real SNAP: a bump r 0.5 (0.3 proud, 0.15 interference) on each end, dimples in the recess end walls.
- ITEM 4 (second, standing-visible tell): NOT BUILT. Analysis: the button moves along -d' = world (-0.80, -0.61, 0); the flat face's
  normal is +x, so a window there looks along (-0.80 d', +0.61 t'): the skirt front face slides IN its own plane past the window and
  an orange band on it is seen only for u ~0.5 .. ~4 (band 15.15-17.0 under the crease) and chair colour again beyond (u 8.3 = bolt
  fully out would read 'latched': unsafe). The collar top is ~46 above the well (z 304 vs 257.5). A correct standing tell needs a
  motion reverser (a lever flag = a new part) or a sight-line change: owner decision. OPEN.
- ITEM 6 (stowage): NOT BUILT. Candidate: a 2-cap pocket on the depth piece's carrier-facing face (x 115, 15 x 22.6, covered when
  assembled; the M5 x 20 pins do not fit there). OPEN (needs a look at the depth piece's internals in CAD).
- ITEM 7 + 8 docs: PRINT_GUIDE r5c section rewritten (stale lane 28 mv removed, assembly with spring grips / tell snap / pins at the
  rear, 'fit the pads before seating the child; keep children's hands clear while connecting', static-pin release note, coupon tests
  C-HOOK 500 connects + 24 h 60 C, C-PULL full carrier corner pull pins OUT, press at both cap ends in t' and z, C-SPR 19.4 / 14.5);
  BOM rows (button, bolt coupon units, tell orange PETG, coupon, spring stock part + 16 + 8, closed ends, materials).
- ONSHAPE (08:45 UTC, own tab, plain /api page; REST with the raw XSRF cookie; loopback 127.0.0.1:4432 = <scratchpad>/l32/srv32.py):
  signed in (sessioninfo 200); no credentials typed. Part Studio API NOT touched (429 window until ~13:30 UTC).
  - FS COMPILE CHECK: FS1 copied to 'SCRATCH lane32 FS' (e ca56901159a29ff8a4ecb2d6); git FS (= <scratchpad>/l32/serve/fs32a.fs,
    git 328ac69) pushed: contents read back identical (273722 chars), featurespecs 2 -> compiles. NOT BUILT (no Part Studio call).
  - AUDIT ITEM 4 (lead): branch 'Assembly 1' (e 88a86efd) had support_left_wing <1> / support_right_wing <1> with partId '' (Part
    Studio 1 no longer makes them; no mate referenced them). Both DELETED by REST (200 / 200): 18 -> 16 instances, 0 broken.

## Session 33 (CAD lane 33) 2026-11-26 -- Phase 2: build + owner/lead decisions (plug deviation, collar-top tell, cap plate, stowage) + audit
Lane 33 started (base a4ff5db, STATE.md + lane32_brief Phase 2). Files: cad/l33/ (+ the FS, checks, docs). Scratch: <scratchpad>/l33/
(loopback 127.0.0.1:4432 = <scratchpad>/l33/srv33.py, PID in srv33.pid). Onshape: Chrome signed in (sessioninfo 200, 11:20 UTC); Part
Studio API not touched before 13:32 UTC (lane 31's 429 window).
- OWNER (2026-11-26): plug kept at the 348 N fuse; plug 1.85-1.91x (stricter) / 2.06x (reviewer) = accepted DEVIATION, the coupon's
  full-carrier pull decides.
- PLATE vs LIP (l33/lip_start.py on lane 30's ps1d, l33/lip_start_ps1d.log): +d' rays from the plate path (55 z rows) first meet the
  wing at t' -13.8 (d' 21.78); none at t' <= -13.9. A plate ending >= 1 mm short of the lip ends at t' <= -14.85, which is the cap's
  own rear end (-15.0) and in front of the slot mouths (RIB_T0 -14.7): no moving plate can satisfy both the 1 mm rule and hide the
  slots. A fixed bridge over the slot mouths blocks the button's drop-in assembly (the webs enter the slots along -d').
- LEAD DECISION (plate conflict): keep the pinch rule; the plate ends <= -14.85 (= the cap's own end -15.0, PLATE stays false); hide
  the slot mouths with lane 28's fallback: web tops flush with the facet (FS: web box to d' 20.5, trimmed to the uncut carrier =
  19.5; was 19.2), ribs already full height; the cap-edge R1.5 pass now also takes the web-top edges (t' < WEB_T[1] + 0.1).
- FS (git): fs33a = collar-top TELL FLAG (new orange part GBG-SP-TF, snapped into a button socket; channel + head cavity + window
  3.2 x 8 in the collar dome t' -24.0..-20.8, -t' wall chamfered 30 deg; window rim R1.5/1/0.5) + cap STOWAGE pockets in the depth
  piece's tenon-socket floor (2 at z +-6; D0 1 on the axis); fs33b = + flush web tops. Both pushed to the scratch FS (= lane 32's
  'SCRATCH lane32 FS'): compile, 2 specs. NOT BUILT yet (Part Studio API until 13:33).
- Pins stowage: NOT built (no hidden face with the 21 mm depth an M5 x 20 needs on every depth piece; D0's solid behind the socket
  floor is ~10 mm). OPEN.
- PINCH PROBE (l33/pinch_probe.py = reviews2 probe.py, STL dir arg) NEGATIVE CONTROL on lane 30's ps1d (plate to -12), U 8.9: 13 centres under the wing lip (t' -13.5, d' 14.5..17.5, clearance 3.53) = RED as required (l33/pinch_probe_ps1d_NC.log).
- LEAD CORRECTION (audit item 1): Sweep 3, Sketch 33, Fillet 13 / 14 / 15 / 18 are in error on Main and in V11 (Nov 12) = PRE-EXISTING chair errors, not ours: NOT fixed (owner decision); listed in ACCEPTANCE. Audit items left: 2 (carrier-set errors) + 3 (skipped rounds).

## Session 37 (oval lane) 2026-11-26/27 -- r5c-flush-oval build (D-sp-012)
- fs37a: rear-perimeter fillet roll R4/3.5/3 FAILED (ring narrows to 0 at the facet). fs37b: loft z-taper sections broke the collar
  rounds upstream (collar R0 on 26 edges, crease R3). fs37c: cylinder cutters R3.5 -> a 146 deg step at the arc start (loft
  overshoot 0.2). fs37d: R4.5, arc start 0.4 above/below, vertical at t' -19.3 -> collar R1.5 on 36 edges, crease R8. Pushed to FS1.
- Checks + table: viewer/review_r5c/ACCEPTANCE.md lane 37 block; logs l37/checks; new skill tools engrave_any.py, render_view.py;
  fixed latch_checks spring name, kit_sharp/latch_reach nan.

## Lane 38 (flush, 2026-11-27) - STOPPED at the concept gate, no Onshape change
- Joint step fs37d (l38/step_before_after.log): +0.07..+0.23 at t' -21..-19, +1.4..+1.5 at -23..-21, +2.9..3.0 forward of -25.
- Flush concept (skin x <= 161.4 + R8 blend into the facet, collar + button, l38/skin.py on the fs37d meshes): step -0.11..-0.19;
  pinch 0 mm2 x 3 seeds (controls red, l38/pinch); |x| 161.4. Press at the front-end thumb 12.78 N mu .2 (normal push) / 12.10 (axial),
  gate 12: FAIL (l38/flush_forces.py, press_vs_step.log: 12 N needs +0.8 mm proud). Spring grip skin 0 (stack -2.05 needed), low
  snap-arm bridge 0.8 (needs t' +0.6). Drop-in 'overlap' located = the snap hooks outside latch_checks' stale arm zone; skill fixed,
  fs37d rest 0.000 PASS, CTL 36.2 FAIL (l38/checks). MCP 1787 -> 1787.

## Session 62 (2026-12-01): FINAL build before the Main merge
Merged r5c-button (1f93171) + r5c-pad (28667ba) clean; cover-glued-to-ring docs. fs62k -> FS-kit, one settle: Kit 49 / Carriers 47, kitErr + gbgLowR empty, rib ends 4/4. Export stl_l62 + full checks: ACCEPTANCE lane 62 (no FAIL; open: button cap ledge, carrier carry-over print, arm rest). Review asm intact. Skill fix: latch_checks spring names globbed. Detail: l62/progress.txt.
