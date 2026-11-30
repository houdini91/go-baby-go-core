<!--
DRAFT, not opened. Re-prepared by the merge-prep lane on 2026-11-30 (pass 3) against laterals-r5c-x @ 1d29150 (lane 53;
lane 54 still committing); laterals-r5c-docs @ 9fd422a is already in. Fill every TBD from the final ACCEPTANCE.md / STATE.md
after lane 54, the tab clean-up and the "r5c X" version, before opening.

Proposed PR A: base laterals-v1  <-  head laterals-r5c-x (with laterals-r5c-docs + r5c-mergeprep hygiene merged in), SQUASH.
Title: Side pads r5c: mount X, Concept A straight-push latch (pre-first-print)
-->

Round 5c of the side pads (lateral trunk supports): **mount X with the Concept A straight-push latch**, a **two-part button + bolt**. It replaces the r5b tongue mount and lane 13-26's turn mechanism. It is built in Onshape on branch `sidepads-r5c-x` in a kit-only Part Studio (lane 53) and has not been printed yet.

**What changes (models/seating/laterals)**
- `featurescript/gbg_sidepad_r5c.fs` (new; r5b stays as `gbg_sidepad_r5.fs`) = fs52d_merged + E + the lane 53 drop-in fix. `featurescript/mk_kitps.sh` + `gbg_sidepad_r5c_kitps.fs.tail` turn it into the FS-kit text (adds the `ChairPS` import and the `gbgChairImport` feature).
- **Onshape architecture (lane 53):** the kit lives in its own tabs on `sidepads-r5c-x`: FeatureScript **"Side pads – FS kit r5c"**, kit-only Part Studio **"Side pads – Kit r5c"** (`gbgChairImport` brings in the 7 chair parts from the **SCRATCH lane39 PS** at mv 435cac48, fs47i wing; then the kit; 47 parts, regen ~180 s), and assembly **"Side pads – Review r5c (kit PS)"** (47 / 47 fixed, 0 missing). **FS1 stays at fs47h for now**: the Chair – Part Studio (PS1) never loaded on fs47i, so it was reverted. **Main's chair Part Studio is no longer affected by the kit** (after the tab clean-up suppresses the kit feature in PS1 and re-points the assemblies).
- **Wing reprint (GBG-SP-WG-{L,R}-r5c):** the wing stays whole. A closed stadium socket sits in the leading edge (17 x 90 plug + 0.35) with a teardrop roof (it prints upright). The extra thickness is a faired bulge on the parent side only, and the child-side face is the original wing's.
- **Carrier x 8 (AR-{L,R}-{S,L}-{LO,HI}-r5c):** a prismatic plug, and a collar that is one loft to the wing's leading-face outline. It closes flush with an even soft-V seam (about 0.4 mm seated; D-sp-021 / 022), and the r5b arm + tenon carry over.
- **Latch, Concept A (two-part button + bolt):** a straight push along t' with no turn. An 8 x 27 bolt slides into a pocket in the parent-side bulge, and its foot is captured in the button's tip block. The button is one ~15 x 32 oval flush in the collar skin (1.2 dish), in a contrasting PETG (charcoal). The turn mechanism is deleted: cams, teeth, catch + notch, release shaft / arm, rear key plug and button B.
- **Tell:** an orange strip in the button well shows whenever the bolt is not fully home, and is hidden when latched (lane 53). **The collar-top tell flag (D-sp-003, lane 33) was dropped in D-sp-022** (lead decision under the owner's go; the owner confirms in the build review).
- **Springs:** one stock type, Lee CI 012EG 13 M (0.30 x OD 5.54 x 44.45, 0.061 N/mm), **3 per carrier** (1 bolt + 2 button). The 2 button springs sit at t' -24.3, inside the oval's footprint, so the button drops in (lane 53). Weigh 2 stock springs before printing (1.84 N each at 14.3 mm). **Static pins:** two optional **M3 x 20 DIN 7991 + M3 nut** from the parent side (D-sp-015, was M5), otherwise the flush caps. The caps stow under the tenon.
- **Coupon** (kit option "Test coupon"): latch ladders, a PTFE pair and a spring fixture. TBD: not exported from the Kit PS yet.
- Docs: README, PRINT_GUIDE, BOM_r5c, `viewer/review_r5c/ACCEPTANCE.md` (line-by-line evidence), `cad/STATE.md`, `cad/PROGRESS.md`, `cad/LANES.md` (lane index + the check battery). The Build pack + checklist PDFs are under `release/` (`release/build.py`; from laterals-r5c-docs; draft, `--check` lists 35 open items).
- Repo hygiene: no hardcoded session / home paths in the lane scripts (`GBG_*` env vars), generated meshes / stubs / caches ignored.
- Also in this PR: the headrest rod-cutting gauge's Ø2 lane SP-2 29 -> 22 (a6bec8e, matches the carbon pin Ø2 x 22).

**Numbers (lane 53 checks on export `cad/stl_l53` = Kit PS mv 87b63560; ACCEPTANCE "Lane 53 status")**
- Press: about **13.2 N** worst at mu 0.2 (interpolated, owner-accepted band 12.3-13.3; limit 12), about 16-17 N at mu 0.3, after the springs moved to t' -24.3. Lane 47 before the move: 8.7 N centre, 11.3 N worst; return 3.97 N, re-latch 1.68 N, insertion 4.4 N. Spring rate is marginal, hence weigh first.
- Button drop-in 0.000 mm3 rigid (lane 51: 61.4). Tell latched 0 rays (lane 51: 6). Carbon skin 1.50, channel skin 1.25, no THROUGH. Print audit button 0 unsupported.
- Plug sweep REV 2.08 / LIN 1.92 (negative control RED). |x| kit 161.40 (<= 165). pinch_probe 0, pinch_push 0 mm2 (min gap 5.71). Well skin 18.58, kit-off pocket 8.04 (< 10). carwing <= 0.26 mm3. Interference: 0 unexplained pairs. D3b child face 0.000.
- TBD after lane 54 + the final export: HI carriers (plug sweep HI is UNDETERMINED: no HI carrier in the kit PS), coupon, the re-pointed Chair – Assembly / kit-off counts.

**Owner decisions** (DECISIONS.md D-sp-001..022, owner 2026-11-20..28 unless noted)
- Mount X as agreed: the wing stays whole, the bulge goes outboard only, and the child-side face is identical (D-sp-007 / 008).
- Strength: "lets do your recommendation" (fuse 348 N; the carrier gives before the wing) (D-sp-006).
- Concept A straight push + sliding bolt (D-sp-009). One spring type from stock, no printed threads, real nuts.
- Truly flush collar + one clean 15 x 32 oval button ("S: truly flush"; D-sp-021). PINCH-5 no longer applies to the collar-to-wing seam (an adult-only fitting step: **fit the pads with the child out of the seat**).
- "do it all on the onshape version already i want a full review of the fixed model ready to merge" (D-sp-022). The lead decisions under it: soft-V seam, collar to the wing outline, **flag dropped / tell in the well**, S2 button layout, concentric pin rings.
- M3 static pins (D-sp-015, recommended on paper, built lane 37).
- Merge to Main / main only with the owner's OK (ROUND5_PLAN 2.18 / 6.16).

**Deviations (owner-accepted unless marked)**
- **Press 13.2 N** at mu 0.2 (limit 12; accepted band 12.3-13.3 N, springs at t' -24.3). Measure on the coupon.
- **Arm rest L-LO 7.45 mm** (R 7.93; target 12, accepted 7.5): 0.05 under the accepted value, **owner glance needed**.
- **Slot zone 5.59 mm** with the button pressed, kit off (latch §5, target < 5): **open**, unchanged since lane 51.
- **R0.5-1 on the oval rim and seam** (Finish report names them: rim pass 2 R0.5, collar round 3 R1, collar R2.5 fallback).
- **R1.5 mouth edge** (the wing's socket lip, one constant R1.5).
- **Slicer support under one hidden button face.**
- **Open owner decision:** two 4.9 x 1 mm web-slot notches at the oval rear rim (the drop-in fix opened the web-slot mouth 1 mm over each web; may change in lane 54).
- Still FAIL but improved (lane 54 / design lane): kit_sharp 61 reachable features / 3141 mm (CTL 11575), latch_reach 56 edges / 145 mm, the E residual fin 1.4 mm at t' -37.0 z 284. Latch §4 pair drop-in 0.051 mm3 (strict < 0.01, mesh level).
- Earlier, unchanged: A3 bulge start z 199 with a 15 mm fade; wobble ~0.9 at 60 mm and the 60 C case (D-sp-001); front-end press (D-sp-016).
- TBD: the final status line from lane 54.

**Test plan (coupon first; PRINT_GUIDE "Coupon tests")**
- [ ] Test 0: weigh 2 stock springs at 14.3 mm (1.84 N each; Lee +-10 % = 1.66..2.02).
- [ ] Clearance ladders: the tightest one that slides freely sets the value. Feed it back into the FS.
- [ ] C-PRESS: <= 12 N with the thumb at the oval's centre and both ends in t' and z, dry, then with PTFE.
- [ ] C-RET / C-RELATCH: the button returns and the bolt re-latches by itself from every point of the stroke.
- [ ] C-HOOK: 500 connects at room temperature, then 24 h at 60 °C, kit off. No whitening, no set, the oval still flush.
- [ ] C-PULL: a full printed carrier in a printed wing, latched, pins OUT, pulled to 348 N at a pad corner. No crack before the fuse.
- [ ] Tell: no orange when latched, orange in the well when pressed / not home.
- [x] Mesh checks in the repo (latch_checks, plug sweep, armrest sweep, edge probe, pinch) with negative controls. Logs under `viewer/review_r5c/cad/l28..l53/`.

**Links**
- Onshape: doc `3dffc9f60676d33d64824a88`, branch `sidepads-r5c-x` (workspace `87ff4ead6b299bf583000662`): https://cad.onshape.com/documents/3dffc9f60676d33d64824a88/w/87ff4ead6b299bf583000662. Tabs "Side pads – FS kit r5c", "Side pads – Kit r5c", "Side pads – Review r5c (kit PS)". Version **"r5c X": TBD** (saved after lane 54 and the tab clean-up).
- Main merge preview: TBD (read-only, before the owner's OK). Main's pre-existing chair errors are Sweep 3, Sketch 33, Fillet 13/14/15/18, and they are not caused by this branch.
- Review page: https://claude.ai/artifact/EP4RENcvs85KFU2YujuE6n
- Review page: https://claude.ai/artifact/RgP6DrYkUUaSTreyDvAmSo
- X design doc: https://claude.ai/artifact/NCdDtrZswQGtgnN1QXhxiR
- D-sp-021 decision page: https://claude.ai/artifact/N1zUshFZXnRfMQZgYeswf6

Pending: lane 54 (E fin, slot zone, notches), the owner rulings above, the tab clean-up (PS1 kit feature suppressed, assemblies re-pointed to the Kit PS), the "r5c X" version, the final shots, and the first print of the coupon and one carrier set. The Onshape merge of `sidepads-r5c-x` into Main needs the owner's OK. `laterals-v1` -> `main` follows as its own PR.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
