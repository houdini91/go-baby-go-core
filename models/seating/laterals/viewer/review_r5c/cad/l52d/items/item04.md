# Item 4: D3b 0.642 on the mouth-lip line (fork D, l52d)
**Real?** Yes, real geometry, but it is the mouth lip, not the child face.
- `proofs/d3b2.py stl_l51 l37o/stl_37d` (core viewer venv): the check's set d' < 2 gives max 0.642 (97 verts). The child face proper,
  d' < 0.8 (n 1068), gives **0.000**. The set d' < 2 minus the mouth ring (t' > -14.6, d' > -0.5) gives **0.000**.
- Controls: self-compare 0.000 (l51). The new wing shifted +0.1 / +0.3 in d' reads 0.100 / 0.300, so the instrument sees.
- Where it sits: the moved verts are at d' 0.84..1.99, t' -14.3..-13.6, z 214..295. That is the round between the wing's front (leading) face
  (t' -14.28) and the socket's child-side inner wall (d' 2.15). It is ~8 mm in from the child face (d' ~ -6.3 at z 250).
  It is inside the mouth and covered by the collar when the kit is on. Section: `proofs/sec250.png` (red l51, blue 37d).
  Signed distances are -0.37..-0.64: the new surface lies OUTSIDE the old one (a smaller round leaves more material).
- The parent-side lip (d' ~20) changed the same way. The change runs all round the mouth, not only on the child side.
**Cause:** `featurescript/gbg_sidepad_r5c.fs:762`, `const LIP_RS = [1.5];`. Lane 47 #9 changed it from [3.0, 2.5, 2.0, 1.5] in commit 1a352e4
(D-sp-022 lead decision: "mouth lip one constant R1.5", an even soft V seam). fs37d's child-side lip took R3.
Closed form: the tangent-round offset on the bisector is (3.0 - 1.5)(sqrt2 - 1) = 0.621, against a measured 0.642 (the 5 deg LIP_ANG crossing adds the rest).
Lines 805/814 pick the radius per perimeter point, and 840/841 set the loft stations from LIP_RS[0].
**Fixes:**
- A (recommended, no FS change): keep R1.5 (D-sp-022 #9 stands). Re-scope D3b to the child face. latch_checks.py:165 `sel = v[:,0] < 2.0` becomes
  d' < 0.8, or excludes the mouth ring. That is a skill-check edit for the lead, not this lane's files. Proof: 0.000 on both scopes (above).
- C (owner option, patch ready): `patches/D_item4_optC.diff`. The child half of the stadium (normal nd < 0.5) uses LIP_RS_CHILD =
  [3.0, 2.5, 2.0, 1.5], i.e. fs37d's list. The parent half stays [1.5]. The loft stations use LIP_RMAX 3.0, the same as fs37d.
  `fs_modules.py verify` gives BYTE-IDENTICAL round trip on the patched file. Not built: there is no Onshape or MCP in this lane.
  Expected D3b vs 37d: ~0 on the child straight. The arcs lie at d' > 2.15, outside the D3b set. The running-min/average radius ramp falls in the parent-half arcs (ESTIMATE).
  Cost: the lip is uneven again (R3 child / R1.5 parent), against #9. The seam V on the child side gets wider by ~1.5 mm (ESTIMATE).
  CAD must re-run lipgap3 and D3b vs stl_37d.
**Status: OWNER** (default A = ACCEPT-DEVIATION, i.e. the D3b check is re-scoped).
**Owner question:** "When the pad is on, the collar hides the edge of the opening in the wing. Off the pad, that edge is now a small even R1.5 all round.
It used to be R3 on the child side. The surface the child touches is unchanged (0.000 mm). Keep the even edge (Recommended), or put R3 back on the child half
(the edge is uneven, and the seam line on the child side is ~1.5 mm wider)?" Default if unanswered: keep R1.5.
