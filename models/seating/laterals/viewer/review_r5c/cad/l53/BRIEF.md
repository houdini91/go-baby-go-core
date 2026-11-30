# Lane 53 brief: kit-only Part Studio (stop rebuilding the whole chair), then build all pending fixes

## Owner, 2026-11-30
- "Why are we even rebuilding the entire chair, it doesn't make sense."
- "Do the best logical thing an expert 3D modeller would do."
- "Allow it to take small measures to make it work."

You have autonomy for small fixes: log them, don't ask. See SKILL.md §9b.

Invoke the `gobabygo-onshape-cad` skill and follow it, including the governor (budget ≤ 40 REST, ≤ 20 MCP). Read cad/STATE.md and cad/l52/progress.txt. You are the only Onshape editor. Never type credentials. If you're signed out, stop.

## Architecture (lead decision; the shortcut to fast-architecture.md step 4, with no module split yet)
1. **"Side pads – FS kit r5c".** Create a new Feature Studio in this branch with a copy of the FS. Only the kit Part Studio references it.
   - FS1 keeps feeding PS1 for the WING feature only.
   - Kit edits are pushed to FS-kit only, so PS1 (the chair) never regenerates for kit work.
2. **"Side pads – Kit r5c".** Create a new Part Studio:
   - Feature 1: Derived import from PS1 of only what the kit and the checks need (both wings, plus the chair parts that findWing / armRestCheck use).
   - Feature 2: gbgSidePadX from FS-kit, with the same parameters as PS1's kit feature (copy them; don't guess).
   Verify that findWing works on the derived bodies.
3. **Remove or suppress the kit feature in PS1,** so PS1 = chair + wing. Do this only after the kit PS builds the same kit part count. Suppress it rather than delete it, so it's easy to roll back.
4. **Re-point the review assembly ("Side pads – Assembly r5c" / e 4aa2e4aa…) and the kit-off and chair assemblies:**
   - chair and wings from PS1;
   - kit parts from the kit PS;
   - all fixed, 0 missing, same colours.
5. **Measure the kit-only regen time after a trivial FS-kit push.** That's the evidence for the owner.

Rollback: un-suppress the kit in PS1 and re-point the assemblies back. FS1, PS1 and the wing code stay intact.

## Then build every pending fix in ONE FS-kit push
Use the design lane's merged patch in ~/gbg-wt/r5c-design/.../cad/l52d/patches/:
- fs52d_merged.fs: items 1, 6, 8, 9 (tell lip, rounds reporting, carbon skin, channel skin);
- E_collar_child_edge.diff, if present (child-side collar edge);
- the button drop-in fix, if the independent verifier says it's real. The lead will message you. Default: springs 4 mm back inside the oval.

Use one scratch test first, by MCP test_feature or a stub, as the skill describes.

Wing-only changes (fs47i wing parts, the item 4 mouth edge kept at R1.5) also need ONE FS1 push and ONE PS1 regen. Do that once, at the very end, and only if PS1 doesn't already hold them.

## Done
- One export from the kit PS (plus PS1 wings), then the full local checks with controls.
- Owner-accepted deviations logged: R0.5–1 on the oval rim and seam; the R1.5 mouth edge; slicer support under one hidden button face; arm rest 7.5.
- The review assembly is complete, with shots in cad/l53/.
- STATE.md and ACCEPTANCE updated. Commit; don't push. No version.

Report: the regen time before and after, the part counts, the check table, and the shots.

## Lead decision, 2026-11-30: button drop-in (verified REAL)
Independent verification: /tmp/claude-1000/-home-mikey-mikey/361a8116-886a-46f6-82ed-6fdd40aedccb/scratchpad/verify_dropin/. The LUG_T tabs (commit 6013925) sit 3 mm under the collar skin. Overlap is 61 mm³, and no insertion path exists.

**Fix:** move the button springs and lugs 4 mm rearward, so the lugs sit entirely inside the oval footprint (t' > −28.06 + clearance). The button must then drop in with 0 rigid overlap; re-run the drop-in sweep.

**Accepted deviation:** press 12.3–13.3 N at μ 0.2 (about 16–17 N at μ 0.3). Measure it on the coupon.

Also fix the 2.3 mm³ rub between the cap's rear top edge and the oval's rear rim (t' −15.4). Lane autonomy covers that.

## Lead update: start now, and don't depend on PS1
The owner doesn't care about the previous version. PS1 is slow and fragile to regenerate, so the kit PS must NOT derive from PS1. Derive the wings and chair parts from the already-built "SCRATCH lane39" Part Studio instead (e ea4d3727, fs47i, 47 parts, loaded clean on 2026-11-30).
- Rename it "Chair – Part Studio (wing build r5c)", or note that it is the wing source.
- Do NOT regenerate PS1 at all in this lane.
- Point the review assembly at the scratch PS for the chair and wings, and at the kit PS for the kit.
- Leave PS1 as it is; the tab clean-up lane decides its fate.
