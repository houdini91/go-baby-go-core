# l58w handoff: gbgSidePadWingLite (Concept A, straight push) for the new branch's Wing PS

Branch r5c-wing (from laterals-r5c-x 7900798). The FS patch is `patches/l58w_wing_lite.diff`, committed here. It does not touch Onshape: no REST and no push.
gbgSidePadWingX is unchanged and stays as the reference.

## What is in the FS (gbg_sidepad_r5c.fs, section "WING LITE (l58w)")
1. **`gbgSidePadWingBase`** removes the support plates and runs `fillW2` on both wings. This code is unchanged; it is a separate feature so its result stays cached.
   - `w2Scan` now pre-filters faces with `qWithinRadius(40)` around QS(-5, 0, 245).
   - The pre-filter is lossless: every face the S-box test keeps lies within 37 mm of that point.
2. **`gbgSidePadWingLite`**, per side. Tools are built on the left and mirrored.
   - **Bulge:** ONE loft through the `WL_TAB` stations.
     - The stations are generated locally by `tools/gen_table.py` from the V16 wing: a port of the fs47i reference + bulgeProfile, with top z 320 and a 15 mm top fade.
     - **Guard:** 6 plain V16 points (`WL_GUARD`) must lie within 0.05 mm of the wing, else a named error. This catches a non-V16 wing.
   - **Socket:** closed-spline sections, built as plug + 0.35:
     - stadium prism → roof ramp (loft, tangent at both ends) → teardrop prism → wedge tip;
     - R1.5 back loop on the tool;
     - **new: `WL_FLARE`**, an 8° mouth flare (see Deviations).
   - **Bolt pocket and pin holes:** the same tools as fs47i. `pinHolesR(..., false)` is the old `pinHoles` with the rim rounding moved out; the old `pinHoles` wraps it, so its behaviour is unchanged.
   - **Rounds:** 5 groups. Each is one fillet with at most one retry, and throws `Wing lite: <group>: round failed ...` if it cannot be made:
     - crossing R4 (retry R3), real edges ≥ 10° only, seams counted;
     - mouth R1.5, real edges only (the flare's ~8° edge with the face is a seam);
     - pocket mouth R2 (retry R1.5);
     - spot-face rims R2 (retry R1.5);
     - pin entries R1.5.
   - No checks run in the feature.

## Proofs
**MCP stub runs** (`proofs/t_wl_s2.fs` = compose + the `stub_wl.fs` stub). The stub wing is a loft of V16 plain-blade sections with W1 filled and the slit closed, and the exact guard points.
- **Run 1:** compiled with 0 compile notices. Both sides threw at `wlGuard`: the stub's front face at guard point 0 was 0.425 off. That is a stub-fidelity problem (40-point sections), not an FS fault, and it shows the guard works.
- **Run 2:** the guard passed. It failed with `@opLoft LOFT_START_CONDITIONS_FAILED` in the socket roof-ramp loft (two sections, `tangentToPlane` at both ends).
  FIX: the ramp is now 4 sections (f 0, 7/27, 20/27, 1) with no end conditions.
- **Run 3** (`proofs/t_wl_s3.fs`):
  - Built OK: guard, bulge loft, cheek cut + bulge union, and the socket tool.
  - Both sides THROW `bulge crossing: round failed on 3 edges` (R4: FILLET_OVERLAPS_EDGE_LOOP; R3: FILLET_FACE_RANGE_TOO_LARGE / EDGE_OVERLAPPED_BY_FILLET). The visible error worked as designed.
  - Stages after the crossing (socket cut, mouth, pocket, pins, the other rounds) are **NOT yet exercised**.
  - Whether the crossing failure is stub-only is UNDETERMINED: the stub's lofted faces are not the V16 B-rep, and fs47i took R4 on 10 crossing edges per side on the real wing.
  - **Next (one MCP call):** print the 3 crossing edges (S position, length, dihedral) before the round, and run the rest with `rX` failing soft in the STUB ONLY, to exercise the later stages. Do not add a silent fallback in the FS. If the real wing also fails, the options are a smaller listed radius (R2) or rounding the crossing after the socket cut: both are owner-visible, so list them.

**Local emulation** (`tools/emulate.py`, manifold3d, APPROXIMATE):
- polylines instead of splines, and ruled lofts;
- no fillets;
- the W2 fill is not emulated (the W2 zone is reported apart).

Results on the left side, checked with `tools/wl_checks.py`:

| check | wing lite (emu) | fs47i stl_l53 | control |
|---|---|---|---|
| FIT carrier L-L-LO (plug + collar) | **0.000 mm³** | 1.07 (coarse-mesh artefact inside the socket) | XCLR -0.25: **808 mm³ RED** |
| FIT bolt / nuts / bolt spring | 0 / 0 / 0 | 0 | — |
| FIT M3 pins | 3.3 / 4.8 with the l53 screws as placed; **0.20 / 0.20 with the head on the new land** | 1.1 | — |
| D3b child face vs V16 (max) | **0.0000** | 2.1 (coarse mesh) | wing shifted 0.2 into the child side: **0.1998 RED** |
| D5 wall from the socket, outside the zones | child 6.27, parent 6.10, floor 6.10, roof 6.45 (**≥ 6**) | child 7.73, parent 4.23, floor 4.55, roof 4.23 | zones reported apart: pocket 7.86, pins 8.24, mouth 3 mm 5.59 |
| bulge top (outer face > 0.1 proud of V16) | **319.0 at t' -8/0/5/10** (B = 0 at 320) | 332.5-335 | — |
| pin bores / pocket open | 0 / 0 material points | 0 / 0 | — |

Notes on the table:
- **Pins:** the kit puts the head on `pinFace(wing)`, so with no kit code change the head and nut move out 0.21 / 0.32 mm. The screw tip still ends inside the nut (2.1 mm of 2.4 engaged).
- **Table fidelity:** `proofs/table320_vs_fs47i_mesh.log` is not a fidelity test. stl_l53 is coarse (7,992 triangles): its bulge "flat panel" triangles sag up to 7.6 mm. Compare at mesh vertices only (median -0.85).

## Deviations from fs47i (owner-visible)
1. **Bulge top at z 320** with a 15 mm fade (owner-approved l56d). fs47i was 338 / 33 mm. Renders: `img/pair_parent.png`.
2. **Mouth edge:** an R1.5 fillet replaces the rolled-lip loft (owner-accepted). It sits on **a shallow 8° flare**, which is NEW (my fix).
   - The flare is 0.77 deep × 5.5 wide on the plain front and 0.38 × 2.7 on the bulged front.
   - Why: with a plain R1.5 edge, the kit collar's rear face sat 0.02-0.07 mm INTO the front face below the mouth (d' 9.6-10.4 and 17, z 205-212; 0.42 mm³). It had been laid against the fs47i lip, which recessed the face there by 0.12-0.3.
   - With the flare the carrier overlap is 0.000 and the kit is unchanged. Render: `img/pair_mouth.png`.
3. **Socket floor:** prismatic (straight push). Near the mouth it is 1.55-1.81 mm higher than the dead turn-path envelope (PLAN env.log), and it now matches the plug + 0.35 all along.
4. **Pin heads / nuts:** they sit 0.2-0.3 mm further out (the bulge at the pins is fuller than the coarse fs47i). Not visible.

## MCP runs 4-5 (lead: wing lite = critical path; V16 Derived + base + lite)
- **Run 4:**
  - The crossing is 3 concave edges (S frame, left side):
    - d 10.4 t 35.6 z 234, L 65.9, 92°;
    - d 13.5 t 26.9 z 317, **L 320.6**, 30° (the whole fade loop as ONE edge; its dihedral runs down to 0 at the fades);
    - d 10.8 t 35.3 z 234, L 66, 36°.
  - The group fillet refused R4, R3 and R2, both before and after the socket cut.
  - The later stages died on `WL_MOUTH_RS not found`. My trailing comment had swallowed 4 consts (the LIP_PIN_R trap). FIXED: one const per line.
- **Fix (lead authority, logged):** `wlRoundCross` tries the group at [4, 3, 2]. If that fails it goes edge by edge (longest first, fresh query) at [4, 3, 2, 1.5]. A concave edge that takes nothing stays unrounded and is reported in the feature info and `gbgSkipped`, never silently.
- **Run 5 = full build, both sides, every stage, nothing skipped** (proofs/t_wl_s5.fs, mcp_run5_result.txt):
  - Crossing: the group failed, then edge by edge **R4 on all** (the 3rd edge was consumed by its neighbour). Same result before (L) and after (R) the socket cut. **Chosen: `WL_CROSS_AFTER = false`** (round right after the union). Look unchanged from the plan (R4).
  - Mouth: 3 edges R1.5 (+1 flare seam). Pocket mouth: 6 edges R2. Pin entries: 14 edges R1.5.
  - Spot-face rims: 2 edges **R1.5** (the R2 group refused, FACE_RANGE_TOO_LARGE). fs47i got R2 there on the real wing. R1.5 meets the rule.
  - Inner (child) face d' at t' 10, z 200-320: identical before and after.
  - Outer d' at t' 5: z 300 28.88, z 315 18.04, z 320/325 15.55 (= the plain V16 wing): the bulge ends at 320.
  - Stub FIT check: **UNDETERMINED.** Both plug +0 and the +0.6 control came back empty, so the stub's overlapInfo is blind (it uses start/abortFeature in the scratch). The fit evidence is the local emulation (0 mm³; control 808 RED).
- **Stub notice trick for later lanes:** notices are cut at 300 characters, and ANY notice drops the console. Emit 250-character pieces as caught `throw regenError(...)` inside `try {} catch {}`: each caught throw comes back as its own notice.

## CAD lane steps (the new branch's Wing PS: V16 Derived (9 parts) + gbgSidePadWingBase + gbgSidePadWingLite)
1. **Push the FS** to the Wing FS tab: `gbg_sidepad_r5c.fs` at this commit, via browser `pushFS`. It is 377 KB, too big for MCP put. Governor record: `--bundle proofs/t_wl_s5.fs`.
2. **In the Wing PS, after Derived(V16):**
   - add `GbG Side Pad Wing base (r5c)` (defaults);
   - then `GbG Side Pad Wing lite (r5c)` (Side = Both);
   - remove `Wing X` if it is still in the list;
   - settle (expect minutes, not 30), then `postPush`. Expected parts: 7 chair + 0 supports.
3. **Read the Wing lite feature info.** Expect: crossing R4 per edge, mouth R1.5, pocket R2, pins R1.5, rims R1.5 (R2 possible on the real wing), `gbgSkipped` empty.
   - If the guard throws, the Derived wing is not V16: stop, do not loosen it.
   - If "concave crossing edges left unrounded" shows, log it and show it in the shots.
4. **Export, then the checks on the left and right wings:**
   - `tools/wl_checks.py`: FIT 0 (carrier/bolt/nuts/spring; pins ≤ 0.2 after the kit's pinFace), D3b 0, D5 ≥ 6 outside the zones, top 319-320; plus the two controls RED;
   - `kitsharp` / `edge_probe` R1.5 on the wing change zone;
   - `pinch_push`, `lipgap3`, `armrest`, `print_audit`.
5. **Owner shots** beside the approved render, wing visible. Point out the bulge top 320, the mouth R1.5 + 8° flare and the rims R1.5.

## Open / watch
- The rounds are proven on the stub wing (V16 sections lofted), not on the real B-rep: the real wing splits the crossing into more edges, which is the easier case. CAD confirms it.
- The flare is a new visible detail: show it to the owner next to the approved render, wing visible.
