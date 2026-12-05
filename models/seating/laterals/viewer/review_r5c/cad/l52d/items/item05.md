# Item 5: print audit on the button: 7 unsupported regions (CHECK)
**Real?** Partly. The 7 are measured in the WRONG orientation. `print_audit_latch.py` (latch_checks.py §8) tests the button
"z-high face down" (and `BTN_ZUP` z up). That orientation dates from before lane 37. PRINT_GUIDE.md:24 prints the button **front (-t') face down**.
Re-run in the PRINT_GUIDE orientation, with the same §8 code (only the up-vector changed), on stl_l51:
`<venv>/python cad/l52d/evidence_B/pa_tdown.py stl_l51` (the five orientations: ±t', ±z, ±d'):
| orientation | unsupported | sloped 45-80 | note |
|---|---|---|---|
| -t' face down (PRINT_GUIDE) | **1**: 121.1 mm², span 6.7, h 3.1, at S d' 10.8 t' -28.0 z 242 | 98.4 mm² | 10 bridges ≤ 11, supported both ends |
| z-high face down (l51 audit) | 7 | 37.5 | reproduces l51 exactly |
| +z / ±d' / +t' down | 5 / 12-13 / 12 | | worse |
Control: CTL8 (a 14 x 14 floating shelf) goes 1 -> 2 in the -t' orientation and 7 -> 8 in the old one, so the instrument sees.
**The one real region** is the skirt's front face (t' -28.0, d' ~7.5-14, under the collar skin, not visible). The 2 spring lugs
reach 3.1 further forward, to LUG_T[0] = -31.1, so only the lugs (13.5 mm²) touch the bed and the face floats 3.1 above it. This is
the same as PRINT_GUIDE's "OPEN (review #4)".
**Cause:** fs47i.orig.fs:2059 `LUG_T = [-31.1, -27.6]` with BSP_T -28.0 and BSP_BORE 3.1, so the lug front is the bore's front (wall 0).
The lugs are built at :2520 `tipBox(... LUG_T[0], BTN_T[0] + 1.0 ...)`. The skirt front is BTN_T[0].
**Fix options:**
- (a) Trim the lugs flush to the face. Rejected: it halves the spring bore and loses the end-coil grip.
- (b) Move the springs back 3.1 (BSP_T -24.9). Rejected without re-proof: the lane 47 S4 forces are marginal (±1.5-2 % of the spring rate), and every oval or spring move broke PRESS.
- (c) Fill under the face with a 45° ramp. This needs a full-z pocket in the carrier under the skin (skin over the lug 1.80 against the 1.5 rule). It was not proved here.
- (d) Print -t' down with slicer support under that one face only: a hidden face, 121 mm², 3.1 high.
**Recommendation:** (d) as an ACCEPTED DEVIATION. PRINT_GUIDE already says "add support under the front face if needed". Make it "add support".
**Tool fix (skill owner):** latch_checks.py §8 should audit the button with up = +t' (the PRINT_GUIDE face), not ±z.
Until then, read `pa_tdown.py`.
**FS change:** none.
**Status: ACCEPT-DEVIATION** (owner question Q-B1 below). Default if no answer: (d).
**Q-B1 (owner):** "The button prints front-face down. One hidden face under the collar skin (121 mm², 3 mm up) needs a little
slicer support. OK (Recommended), or should we redesign the springs' lugs (re-prove the forces, 1 more CAD round)?"
