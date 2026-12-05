# Lane 36: finish r5c X in Onshape. Start only after the owner says they're signed in.

Before anything else, invoke the `gobabygo-onshape-cad` skill and follow it. Then read cad/STATE.md (the lane 35 handoff, commit edf757f). Don't read PROGRESS.md.

## Order. Assembly first: the owner is waiting to look.
1. Check the Chrome sign-in once. If it's signed out, STOP and report. Never type credentials.
2. **Review assembly** (e/4aa2e4aa2a8d336ffd14fe73). It is probably part-rebuilt, because lane 35 was cut off when the session dropped.
   - Re-run asm_rebuild: delete the instances whose partId is gone, then insert the missing PS1 parts, including the 2 tell flags (orange).
   - Fix all of them in the UI.
   - Run asmChk on both REV and KOFF: 0 missing, all fixed.
3. **Straight away**, SendMessage to "main" with "ASSEMBLY UPDATED" and the microversion.
4. **Edges.** Fix the skipped rounds: the 23 sharp collar edges at the new flag channel and window, and the 5 button-opening rim edges under R1.5.
   - Inner loop: MCP test_feature on stubbed inputs where that helps.
   - Then ONE push. After it, check the post-push part count is 47 and read the kit error text.
   - Re-check the review assembly after the push.
5. **Carrier tabs:** recheck "Carrier set left/right" (same latch code), and fix them. Coupon builds.
6. **Pin stowage:** skip it. Lane 33/35 found no cheap place. Record it as OPEN for the owner.
7. **One export**, then run_checks.sh (full set, negative controls), including:
   - carbon skin (c5a33a9),
   - plug sweep ≥ 2.0 (with the fixed script) or the recorded deviation,
   - pinch probe,
   - standing-view tells (button + collar top, latched/unlatched),
   - print audit, |x|, D3b, arm rest, R1.5 probe.
8. **Shots** in cad/l36/: at least 3 from the Onshape browser. Full chair, parent side, a standing button close-up (latched/unlatched), the collar-top tell, and kit-off.
9. **Wrap up:**
   - Write ASSEMBLY READY.
   - Update ACCEPTANCE (lane 36 block), BOM and PRINT_GUIDE.
   - Keep STATE.md ≤ 2 KB.
   - Delete the scratch elements.
   - Commit; don't push; no Onshape version.
   - Don't touch tab names or order: the next lane does that.

Budget: MCP ≤ 60 requests; check get_api_usage at the start and at the end. On a 429, stop that call. No polling through model turns. Hand off cleanly at about 300k tokens. You are the only agent editing <worktree:r5c-x> and the Onshape branch.

## Report (≤ 300 words)
A table of check results, what's built, the shots, the warnings, and what's open.
