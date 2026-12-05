# Lane 37: build the r5c-flush-oval redesign in Onshape. It must be ready for the owner's morning review.

Invoke the `gobabygo-onshape-cad` skill and follow it, starting at §0, "Before CAD". The design-cycle handoff is
docs/design/onshape-notes/addons/sidepads/r5c-flush-oval/HANDOFF/STATE.md, with constants.json beside it. The owner directed GO; see DECISIONS.md D-sp-012 (CLOSED). Proofs and specs are in r5c-flush-oval/concepts/ and page/specs/. Read <worktree:r5c-x>/.../cad/STATE.md (lane 36) for the CAD state.

## Build (one scratch build, then one FS1 push)
- **A1, the groove.** Roll the collar's rear edge and the wing's mouth rim (R3–4) into one soft groove, with the narrowest point kept at 5.5 mm. Remove the collar edge that stands 0.8–0.9 mm proud, the 6 mm "ears" and the square slot. The wing silhouette must stay unchanged and D3b must stay 0.
- **B, the oval button.** A 12 × 24 stadium with a thumb scoop, at t' −27..−15. Two webs, 4.3 × 6.8 mm and at least 6.8 deep, in 4.9 slots. Spring at the cap centre (t' −21). Keep the tell strip and the collar-top flag. If needed, move the flag window to t' −26..−23 and fair the dome into the collar.
- **Top bump.** Keep the bolt bulge and give it longer, softer fades.
- **D, static pins.** M3 DIN 7991 at t' +5, with a ≥ 2.0 wall at the tip. Confirm the plug sweep is ≥ 2.0 with the fixed script. If it fails, report it and use the smallest change that passes.
- Fix the pre-existing child-side lip pinch spot (d' 2.8, t' −17.1, z 236). Pinch must be 0 mm² on 3 seeds.
- Clear every leftover sharp edge in the collar and button area (R1.5).
- Check the pad-shell "PD r5c" engraving and the coupon labels against the full-or-nothing rule.

## After the push
- PS1: the part count is as expected and the kit error is empty.
- The review assembly AND the single "Chair – Assembly", if the tabs lane has built it by then. Check STATE.md for its side-pad instances and transforms. Resync instances whose partIds changed. Left kit seated, right kit 60 mm out, everything fixed, review colours (button charcoal).
- The carrier tabs (4 + 4) and the coupon.
- ONE export, then the full checks with controls: run_checks.sh, design-cycle run_proofs.py on concepts/A1 and concepts/B, foam_cover, engrave_face, plug sweep, pinch (all three tools), print audit, |x|, D3b, arm rest, R1.5.
- Shots in cad/l37/: owner-eye views before and after of the joint and the button (the eye point of the owner's screenshot <screenshot> from 2026-11-26 22-36-28.png), a silhouette overlay, kit-off, full chair, and a cut-away of the latch with the springs. At least 3 of them from the Onshape browser.
- Update ACCEPTANCE, BOM (M3 pins), PRINT_GUIDE and STATE.md. Commit; don't push; no Onshape version.

## Rules
- You are the only agent editing FS1 and PS1.
- A tabs lane may be renaming and arranging tabs. Coordinate through the lead, and never delete or rename tabs yourself.
- MCP budget: 60 requests.
- On a 429, stop that call.
- Hand off at about 300k tokens of context.
- Never type credentials.
- If a hard rule can't be met, STOP and report with numbers (gate 6). No CAD retry loops.

## Report (≤ 300 words)
The table of checks, what was built, the shots, and anything open.
