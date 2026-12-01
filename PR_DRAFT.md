<!--
DRAFT, not opened. Re-prepared by the merge-prep lane on 2026-12-01 (pass 4) against laterals-r5c-x @ eacb231 (lane 61;
lane 62 still working). Fill every TBD from the final ACCEPTANCE.md / STATE.md after lane 62 and the "r5c X" version, before opening.

PR A: base laterals-v1  <-  head laterals-r5c-x (with the r5c-mergeprep hygiene + docs merged in), SQUASH.
Title: Side pads r5c: mount X, Concept A straight-push latch, C2 button (pre-first-print)
PR B (owner-approved): laterals-v1 -> main, after PR A; carries the root README side-pad section and assets/sidepads_r5c_*.png.
-->

Round 5c of the side pads (lateral trunk supports): **mount X with the Concept A straight-push latch** and the **C2 button**
(domed cap in a flush trim ring). It replaces the r5b tongue mount and the turn mechanism of lanes 13-26. It is built in Onshape on
branch **`sidepads-r5c-main`** (made from Main V16; it only adds side-pad tabs) and has not been printed yet.

**What changes (models/seating/laterals)**
- `featurescript/gbg_sidepad_r5c.fs` (new; r5b stays as `gbg_sidepad_r5.fs`): `gbgSidePadWingBase` + `gbgSidePadWingLite` (the
  wing reprint) and `gbgSidePadX` (the kit, check modes, coupon). `featurescript/mk_kitps.sh` + `gbg_sidepad_r5c_kitps.fs.tail`
  make the Onshape FS-kit text (FS + a pinned `ChairPS` import of the Wing PS + `gbgChairImport`).
- **Onshape architecture (lanes 56-61):** a one-way, pinned chain on `sidepads-r5c-main`: **Wing r5c** PS (Derived of Main V16
  Part Studio 1 + wing base + wing lite, 7 parts) -> **Side pads – FS kit r5c** -> **Side pads – Kit r5c** (49 parts) ->
  **Side pads – Carriers r5c** (8 carriers) + assembly **Side pads – Review r5c** (49 instances, left latched, right 70 mm out).
  The old branch `sidepads-r5c-x` (its Part Studio 1 no longer loads) is a frozen archive and is never merged.
- **Wing reprint GBG-SP-WG-{L,R}-r5c ("lean wing"):** whole wing, closed stadium socket in the leading edge (17 x 90 plug + 0.35),
  mouth R1.5 with an 8 deg flare, a faired parent-side bulge (top ~317-320) with the bolt pocket running through the socket's back
  end; the child-side face is the original wing's (D3b 0.0000).
- **Carrier x 8 (AR-{L,R}-{S,L}-{LO,HI}-r5c):** prismatic plug, a collar that closes flush onto the wing outline (soft seam ~0.4 mm),
  now with a flat rounded nose and a flat 320 top; the r5b arm + tenon carry over.
- **Latch, Concept A:** straight push along t', no turn. An 8 x 27 bolt slides into the pocket in the bulge; its foot is held in the
  button so the button follows the bolt both ways.
- **C2 button (D-sp-023):** an 11 x 27 stadium cap with a domed pillow top (crown +1.3, no dish), charcoal PETG, held by the new
  **trim ring GBG-SP-TR-r5c** (1.8 thick, outer offset 9.5, 2 snap legs; 1 per carrier, 8 + 1 coupon). **No snap arms.**
- **Tell:** one orange strip on the lower wall of the button opening: 0 rays latched, visible pressed.
- **Springs:** one stock type, Lee CI 012EG 13 M, 3 per carrier (1 bolt + 2 button at t' -28.2 under the ring). Weigh 2 before
  printing. **Static pins:** two optional M3 x 20 DIN 7991 + M3 nuts, otherwise flush caps.
- **Docs:** laterals README + PRINT_GUIDE rewritten to the headrest's standard (status box, images, parts / print table, strength,
  fits, hardware, files, CAD, review, pre-first-print list); BOM_r5c (trim ring row, C2 notes); `stl/README.md` (TR row);
  ACCEPTANCE (lane by lane), `cad/STATE.md`, `cad/LANES.md`; build pack + checklist PDFs under `release/` (draft, `--check` lists
  the open items).
- Repo hygiene: no hardcoded home / session paths in lane scripts (`GBG_*` env vars), MCP stubs, generated meshes and caches ignored.
- Also in this PR: the headrest rod-cutting gauge's Ø2 lane SP-2 29 -> 22 (a6bec8e, matches the carbon pin Ø2 x 22).

**Numbers (lane 61 checks on export `cad/stl_l61`; ACCEPTANCE "lane 61") — TBD: re-run after lane 62**
- Press about **13.2 N** worst at mu 0.2 (C2 as built, paper model; owner-accepted band 12.3-13.3, target 12); return >= 4.07 N,
  re-latch 1.68 N.
- Drop-in into the socket 0.024 mm3 (control 1439 red); latch pair drop-in 0.000; tell 0 / 20 rays (latched / pressed).
- Plug sweep REV 2.08 / LIN 1.92 / HI 2.08 x fuse (control red); carbon skin 1.50. |x| max 162.07 (<= 165). D3b 0.0000.
- Pinch: closing-5 outside the mouth 0 mm2; ring gap min 0.40, never closes; slot zone kit-off 5.59 x 9.2 deep (no trap).
- Arm rest 7.54-7.76 on all 8 carriers. Kit PS 0 errors, `gbgKitErr` empty (warning = Finish report only).

**Owner decisions** (D-sp-001..023)
- Mount X: whole wing, outboard bulge only, identical child-side face (D-sp-007 / 008). Strength: the carrier gives before the
  wing, 348 N fuse (D-sp-006). Concept A straight push + sliding bolt (D-sp-009). One spring type, no printed threads, real nuts.
- Truly flush collar (D-sp-021: **fit the pads with the child out of the seat**); full review of the fixed model (D-sp-022).
- C2: "ring yes, domed cap (pillow), no inner oval" (D-sp-023).
- Full merge to main in git and Onshape: approved by the owner (2026-12-01, via the lead).

**Deviations (build pack "Deviations")**
- Accepted: press 13.2 N; R0.5-1 on the old oval rim / seam; mouth R1.5 + 8 deg flare; bolt pocket through the socket's back;
  bulge top ~317; slot zone 5.59 kit-off (no trap); plug LIN 1.92; wobble ~0.9; 60 °C case; hidden slicer supports.
- **Open for the owner:** ring 9.5 vs 5.5 and the snap arms removed; arm rest 7.5-7.8 (all carriers above the accepted 7.5).
- **Open (lane 62):** the 4 rib-front edges R1 (reachable kit-off); the C2 button's 2 unsupported down-faces. TBD: final status.

**Test plan (coupon first; PRINT_GUIDE §7)**
- [ ] Test 0: weigh 2 stock springs at 14.3 mm (1.84 N nominal).
- [ ] Clearance ladders P / B / C / K / W: the tightest that slides freely sets the value; feed it back into the FS.
- [ ] C-PRESS (<= 12 N target, 13.2 modelled), C-RET / C-RELATCH, C-HOOK (500 cycles + 24 h at 60 °C, the ring's snap legs), C-SPR.
- [ ] C-PULL: a full carrier in a printed wing, pins out, to 348 N at a pad corner. Load tests 5c.T1 / T2.
- [ ] Tell: no orange latched, orange when pressed / not home.
- [x] Mesh checks with negative controls, logs under `viewer/review_r5c/cad/l28..l61/`.

**Onshape**
- Doc `3dffc9f60676d33d64824a88`, branch `sidepads-r5c-main` (workspace `172aae6225c9c035b9333e12`):
  https://cad.onshape.com/documents/3dffc9f60676d33d64824a88/w/172aae6225c9c035b9333e12. Version **"r5c X": TBD** (after lane 62).
- Merge into Main: pre-merge Main version TBD; merge preview showed TBD (expected: 6 added side-pad tabs + metadata renames of
  Main-origin tabs only); post-merge baseline TBD (PS1 232 features, the same 6 pre-existing red features Sweep 3, Sketch 33,
  Fillet 13/14/15/18, Parts 9). Main version after the merge: TBD.

**Links**
- Review page: https://claude.ai/artifact/EP4RENcvs85KFU2YujuE6n
- Review page: https://claude.ai/artifact/RgP6DrYkUUaSTreyDvAmSo
- X design doc: https://claude.ai/artifact/NCdDtrZswQGtgnN1QXhxiR
- D-sp-021 decision page: https://claude.ai/artifact/N1zUshFZXnRfMQZgYeswf6

Pending: lane 62, the two owner rulings, "r5c X", the final shots (MERGE_CHECKLIST §D), the STL export into `stl/`, and the first
print of the coupon and one carrier set.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
