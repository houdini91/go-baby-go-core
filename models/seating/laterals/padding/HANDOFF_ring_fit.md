# HANDOFF to the CAD lane: pad clip ring / cover groove (r5c-pad, 2026-12-01)

Branch `r5c-pad` (commit below). FS: `featurescript/gbg_sidepad_r5c.fs`. Evidence: `~/research/onshape/gobabygo/addons/sidepads/r5c-padding/ring_fit/`
(corner_gap.py + mesh_gap.py on stl_l61, offset_check.py, ring_retention.py hand model = ESTIMATE, mcp/mcp_run1.log).

## FS changes (all hidden on the pad's back; shell look unchanged)
1. `padOffsetYZ(zc, d)` (new): TRUE parallel offset of the outline. `band()` now uses it, so the groove, undercut, ring band and barb follow
   it. Why: `padOutlineYZ(zc, ins)` shrinks the semi-axes, and at the corners the cover space was 2.85 mm, not 2.4 (5 % squeeze, no grip).
   The stl_l61 sections read 2.7-2.9. The shell outline, foam and cover reference still use `padOutlineYZ` (inset 0 / 0.5 / -2.5): unchanged.
2. `BARB` 0.4 -> 0.6 and `UNDERCUT` 8.0 -> 8.4 (0.2 tip clearance; it was 0). With about 0.2 of print rounding per edge, a 0.4 barb has no flat
   retention face left. 0.6 keeps a 0.2 square face, so it self-locks.
3. `BARB_LEAD` 0.6: a 45 deg chamfer on the barb's inner bottom edge loop (the old square barb jammed on the wall edge). It throws on failure.
4. `RING_SCOOP` [r 2.0, depth 1.0, length 6]: 2 half-cylinder tool notches in the ring's inner top edge at the top and bottom centre. They cut
   the ring only.

## Proved (MCP, 1 test_feature, stub `mcp/stub_ring.fs`)
- Shell 1 body, 24,703 mm3. Ring 1 body, 1,122.9 mm3: the chamfer loop was found and chamfered, and both scoops cut.
- Ring/shell overlap 0.
- Cover space 2.40 at 0/30/45/60/90 deg. Control (old bands) 2.40/2.77/2.85/2.76/2.40: RED.

## NOT proved: run on the next export (scratch first, SKILL §7)
- `postPush` OK.
- Pad-shell and ring volumes match the stub.
- Interference of pad shell vs ring = 0 at all 8 pads.
- The generator's `stl_check` re-run on the new export (`--stl <dir>`): groove inset 3.2-7.6 (undercut 8.4), ring_ok.
- R1.5 edge probe: the scoop edges sit on the flush ring top, like the existing ring edges. If the probe flags them, round them R0.5. That is
  an accepted hidden-face deviation; log it.
- Print audit of the ring "on its bottom end": the lead-in is a 45 deg face at the bed.
- A coupon: a 60 mm straight section of groove + ring with 3 mm neoprene. Press in by thumb, check it can't be pulled out by hand,
  and check it releases with a 2.5-3 mm screwdriver twist.

## Numbers (ESTIMATE, ring_retention.json)
- Clamp: 3 -> 2.4 mm (20 %) seated, 40 % during the snap.
- A doubled 6 mm cover would need 60-70 %: it does not fit. The pattern prevents doubling: butt darts with the last 5 mm open in the groove
  (DART_RELIEF 1.5). The PDF was regenerated.
- Press per spot about 3-10 N.
- Pull-off: self-locking. Lip-limited at 33-43 N for a point hook (none exists: the ring is flush, with zero gap), and 49-65 N for a 2 mm grip.
- Release: about 2-6 N lateral at the notch, twisting a blade.

## Open
- Cover tug: a toddler pinching the cover edge could pull it out of the groove at roughly 3-16 N; the ring stays in. Option: glue the cover's
  tail to the ring. Lead/owner call.
- The dart pattern is untested on real neoprene.

MCP: 1142 -> 1133 remaining (1 test_feature = 9 requests). No REST.
