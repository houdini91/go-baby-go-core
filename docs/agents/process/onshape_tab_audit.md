I finished the audit read-only, but `report.md` was not written. The file tool refused it ("Subagents should return findings as text"), so the full report is below. Four screenshots are saved in `<scratchpad>/onshape_audit/`.

While looking for the version history I opened Onshape's "Create version from Main" dialog by mistake. I cancelled it, and no version was created.

**Short answer to the owner's question:**
- **No duplicate pods from repeated inserts, and no old v11 or test pods.** The "Headrest review gallery" tab is the Review-gallery option of the headrest feature. It has exactly 6 pods, one per yaw (12/20/28°) and side. That is the released printable set in `stl/` and the README.
- **Where the extras come from:** the "Headrest v1.0" tab builds the same pod twice under one name ("on the chair" plus "print layout"), and "Assembly 1" has one more. That makes 9 pod bodies across 3 tabs, which is why it looks like too many.
- **No headrest tab is called "all parts".** The only one is the side-pad tab "(r5, outdated) Side pads r5 - all parts", which has 4 button-catch parts. If that is the tab the owner means, it is superseded by r5c and can go.

**Other key findings:**
- On the side-pad branch, "Assembly 1" has 2 broken instances (the support wings, which the branch's Part Studio 1 no longer makes).
- The old r5 side-pad assembly has 26 broken instances.
- The branch adds 3 errors to Part Studio 1 that would merge into Main, plus one error (rounds skipped) in the side-pad kit feature.
- "Assembly 1" has no mates and nothing fixed.
- The live side-pad code is in a tab called "Feature Studio 1", while "GbG Side Pads v1" holds round-5 code.

---

# GbG_chair_forth: tab audit (read-only, UI only, 2026-11-26)

Screenshots, all in the folder above:
- `01_main_headrest_review_gallery_14parts.jpg`
- `02_main_assembly1_18_floating_0_mates.jpg`
- `03_branch_ps1_errors_sidepad_kit_finish_skipped.jpg`
- `04_branch_r5_outdated_all_parts_33.jpg`

## 1. Inventory

**Main** (6 tabs, no folders)

| # | Tab | Type | Project | Contents |
|---|---|---|---|---|
| 1 | Part Studio 1 | Part Studio | base chair | 232 features, 9 parts. Ends with the pommel mount and the headrest receiver. Errors: Sweep 3, Fillet 13, Fillet 14. Shows a "newer versions of linked documents" icon |
| 2 | Assembly 1 | Assembly | all | 18 instances: 9 chair parts; headrest pad, mast H50, right pod yaw 20, left blank and 2 rods; pommel K23A and 2 rods (from another document, v0.7.3). **0 mates, nothing fixed** |
| 3 | GbG Pommel Mount | Feature Studio | pommel | Pommel v0.7.3 seat recess |
| 4 | GbG Headrest v1.0 | Feature Studio | headrest | Headrest code (its header says v1.1, although the tab says v1.0) |
| 5 | Headrest v1.0 | Part Studio | headrest | 2 features ("on the chair" and "print layout"), 10 parts: the same 4 part names twice, plus 2 rods |
| 6 | Headrest review gallery | Part Studio | headrest | 1 feature, 14 parts: `rev0` pad, `rev1-5` masts, `rev6-11` pods, `rev12-13` blanks |

**sidepads-r5c-x** (17 tabs, no folders)

| # | Tab | Type | Project | Contents |
|---|---|---|---|---|
| 1 | Part Studio 1 | Part Studio | chair + side pads | 236 features, 45 parts: 7 chair parts (the 2 support wings are gone) and the r5c kit for both sides (38 parts). Errors: the 3 from Main, plus Sketch 33, Fillet 15, Fillet 18, and "GbG Side Pad X kit (r5c) 1", which reports skipped rounds ("could not take R0.5") |
| 2 | Side pads r5c X - carriers left (4) | Part Studio | side pads | A full copy of the chair history (237 features), with the kit suppressed and a "Carrier set left" feature that errors. 27 parts: 7 chair parts, 4 carriers, 16 pins |
| 3 | Side pads r5c X - carriers right (4) | Part Studio | side pads | The same for the right side; "Carrier set right" also errors |
| 4 | Feature Studio 1 | Feature Studio | side pads | The live r5c side-pad code under a generic name |
| 5 | (r5, outdated) Side pads r5 - all parts | Part Studio | side pads | Copy of the chair history, 33 parts: 8 carriers, 4 button-catches, 2 caps, 5 depth pieces, foams. The "GbG Side Pad Wing (chair)" feature fails |
| 6 | (r5, outdated) Side pads r5 | Assembly | side pads | 33 instances, 26 of them broken (every r5 kit part). 0 mates |
| 7 | (r5, outdated) Side pads r5 - kit (print layout + coupon) | Part Studio | side pads | Copy of the chair history, 11 parts; the wing feature fails |
| 8 | Assembly 1 | Assembly | all | Same as Main, but `support_left_wing` and `support_right_wing` are broken |
| 9–12 | GbG Pommel Mount, GbG Headrest v1.0, Headrest v1.0, Headrest review gallery | | | Same as Main |
| 13 | SP review test (scratch) | Feature Studio | side pads | A copy of the r5 code |
| 14 | SP review (scratch) | Part Studio | side pads | One feature, "review (temp)", fails; 0 parts |
| 15 | GbG Side Pads v1 | Feature Studio | side pads | Holds round-5 code despite the "v1" name. Used by tabs 5 and 7 |
| 16 | Side pads r5c X (review) | Assembly | side pads | 45 instances from Part Studio 1, all fixed, 0 mates. Each shows a "more than one part is fixed" warning |
| 17 | Side pads r5c X (review, kit off) | Assembly | side pads | The 7 chair parts, all fixed |

**Other branches (not opened):** sidepads-v1, podfix-test, review-v1.2, headrest-v1, pommel-mount. Three separate versions share the name "V16 Main: headrest v1.2c (pod always built)".

## 2. Headrest push-button mounts (button pods)

- **Headrest review gallery has 6 pods**, one per combination of yaw 12/20/28° and right/left (`rev6` to `rev11`). This tab is the gallery option of the headrest feature (the loop over 3 yaws × 2 sides in `gbg_headrest_v10.fs`).
- **No duplicates from repeated inserts, no superseded v11 pods and no test parts.** The gallery tab has exactly one feature.
- **Headrest v1.0 has 2 pods**, both named `headrest_pod_right_yaw20`: one from the "on the chair" feature and one from the "print layout" feature.
- **Assembly 1 has 1 pod.** That makes 9 pod bodies across the three tabs.
- **Compared with the repo:** `stl/` and the README release 6 pod variants (3 yaws × left/right), and the therapist picks one at fitting. So all 6 gallery pods are needed for printing. The only redundant copy is the print-layout duplicate, and the problem there is the repeated name.
- **If the owner meant the tab actually called "all parts":** that is the side-pad tab "(r5, outdated) Side pads r5 - all parts". It has 4 button-catch parts (2 left, 2 right), one per short carrier on each side. It is superseded by r5c, which uses 1 button, 1 bolt and 2 springs per side.

## 3. Cleanup proposal

| Action | Tab | Reason | Risk / references |
|---|---|---|---|
| Delete | SP review (scratch), SP review test (scratch) | Scratch tabs; the Part Studio fails and has 0 parts | None found. I couldn't run Onshape's "where used" check (not in this subscription), so confirm nothing else uses the scratch code |
| Delete (on the branch) | The three "(r5, outdated)" tabs | Superseded by r5c; the assembly has 26 broken instances | Low; the r5 history stays in the versions |
| Delete or rename | GbG Side Pads v1 (Feature Studio) | Holds r5 code and only the r5 tabs use it | Delete it only after the r5 tabs, because they reference it |
| Rename | Feature Studio 1 → "Side pads – Feature Studio r5c" | The live code has a generic name | Safe: Part Studios link to it by element, not by name |
| Rebuild | Both carriers tabs | Each copies about 237 chair features, which is slow and will drift from Part Studio 1 | Replace with one Part Studio that holds only the kit. Needs a FeatureScript change |
| Fix | Branch Assembly 1 | Its support-wing instances are broken because the branch's Part Studio 1 no longer makes those parts | Remove or replace the 2 instances before merging |
| Fix | Part Studio 1 errors | Main has Sweep 3, Fillet 13 and Fillet 14. The branch adds Sketch 33, Fillet 15, Fillet 18 and the kit's skipped rounds | The branch errors would merge into Main |
| Fix | Assembly 1 | 0 mates and every part floating | Fix the chair base in place; mate or group the rest |
| Rename parts | Headrest v1.0 | The same 4 part names appear twice; give the print-layout copies a `print_` prefix | Exports use these names |
| Fix descriptions | The three "V16 Main…" versions | Same version name three times | Versions can't be deleted; add descriptions instead |
| Update | Pommel link (v0.7.3) | Onshape says a newer version of the linked document exists | The owner decides |

## 4. Normalization proposal

- **Naming:** `<Project> – <Role> [vX.Y]`.
  - Projects: Chair, Headrest, Pommel, Side pads.
  - Roles: Part Studio, Feature Studio, All parts, Print layout, Review, Assembly, Kit off.
  - Examples: "Headrest – Feature Studio v1.2", "Side pads – Assembly (kit off) r5c".
- **Standard tabs per project:** Feature Studio, Part Studio (on the chair), All parts, Print layout. Add a Review tab only while a design round is open.
- **Assemblies:** one "Chair – Assembly" for the whole chair, with a "Kit off" variant only where a round needs it.
- **Tab order:** Chair first (Part Studio, Assembly), then Headrest, Pommel, Side pads, each in the standard order. Scratch tabs go last.
- **Folders:** none are used today. Use one folder per project, plus a "_scratch" folder that is emptied before each merge.
- **Colours:** the chair keeps its own colours (one per part). Printed accessories get one colour per project: headrest blue, pommel teal, side pads grey. Bought or reference parts (rods, screws, foam, springs) are translucent grey. Keep orange only for the tell strips. Print layouts are neutral grey.
- **"All parts" means** one instance of each printable part per released variant, with no hardware and no chair parts. For the headrest that is 1 pad + 5 masts + 6 pods + 2 blanks = 14, which the gallery already is. Drop the `revN_` prefix from the part names, or keep it only to set the order.
- **Fixing in place:** fix one chair part (the base) in every assembly and mate or group everything else.

## 5. Order of work

1. **On the branch (no owner OK needed):**
   - Delete the scratch tabs, then the r5 tabs, then "GbG Side Pads v1".
   - Rename "Feature Studio 1".
   - Fix the broken support wings in Assembly 1 and the Part Studio 1 errors.
   - Apply the naming scheme and folders to the side-pad tabs.
2. **Before merging the branch:** check that every feature regenerates cleanly, and compare part counts with Main (Main's Part Studio 1 has 9 parts).
3. **On Main (needs the owner's OK):**
   - Rename the headrest and pommel tabs, and the print-layout parts in Headrest v1.0.
   - Fix the base in Assembly 1 and add groups or mates.
   - Apply the colour convention.
   - Rename the gallery to "Headrest – All parts".
4. **Afterwards:** create one version with a clear, unique name.