# Item 10: arm rest L-LO 7.72 / R 7.83 (accepted D-sp-002: 9.1)
**Real? YES, but the closest point MOVED: it is no longer the arm, it is the collar's flush bottom.**
- armrest_sweep.py (l51): seated 7.72 / 7.83, never closes through 5. Instrument check: on stl_37d it gives 9.08 (l37 log) and my
  denser sample (tools_C/ar.py, 60k pts) 9.03; on stl_l51 7.50 (finer than the sweep's 8000 samples). Log: tools_C/ar_37d_vs_l51.log.
- 37d min: on the ARM, world (142.6, 58.5, 198.0), S d' -6.0 t' -23.4 z 198 (the D-sp-002 spot).
- l51 min: world (139.0, 65.5, 204.5), **S d' -5.0, t' -16.1, z 204.5 = the collar's child-side bottom corner**, 1.8 in front of the seam.
  The arm spot is unchanged: carrier min at z 200 / 202 = 9.10 / 9.07 (tools_C/arw.py).

**Cause (FS):** lane 47 (1a352e4, D-sp-021/022): the collar is one spline loft to the wing's leading-face outline,
`COL_OUT` at `gbg_sidepad_r5c.fs:1832` (child-bottom station [-6.7, 204.5, 2.5]), clipped at z 204.5 "like the approved mock-up"
(comment 1828). Before (fs37d) the collar bottom stood higher / inboard; the flush collar now reaches down to z 204.5 on the child side.

**Is it a new gap?** No. The bare WING at the same height is closer to the arm rest than the collar (tools_C/arw.py, 12 mm ball):
| z | wing -> arm rest | carrier -> arm rest |
| 202 | 3.98 | 9.07 |
| 204.5 | 6.50 | 7.50 |
| 206 | 8.02 | 8.05 |
| 208 | 9.94 | 9.88 |
The wing face continues below the collar and meets the arm rest (0.11 at z 197, chair geometry). The collar is flush with that face
(D-sp-021), so it sits in the chair's existing wing / arm-rest corner and adds no narrower opening; it never closes during the push.

**Fix options:**
- A (no change, recommended): ACCEPT-DEVIATION L-LO 7.5 / R-LO 7.8 at the collar bottom. The arm stays 9.07-9.10 as D-sp-002.
- B: raise the collar child-bottom clip 204.5 -> ~207.5 (gap >= 9.1 needs z >= ~207.2: 206 -> 8.05, 208 -> 9.88). Cost: changes the
  approved collar outline (owner's "flush on all sides" + mock-up), moves the LO arm-root crease (R6 at z 205.1, #11) and leaves a
  2-3 mm step of bare wing face under the collar. Not proved; would need a CAD build + D3b / kit_sharp re-check. No patch written.

**Owner question:** "The flush collar now ends 7.5 mm above the arm rest (was 9.1 at the arm). The wing itself there is 6.5 mm,
so it adds no tighter gap. Accept 7.5 (Recommended), or raise the collar's bottom edge ~3 mm (the collar looks shorter at the bottom)?"
Default if no answer: A (accept, log in DECISIONS as D-sp-002 update).

**Status: ACCEPT-DEVIATION (owner confirms).** No FS change in C.diff for this item.
