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
