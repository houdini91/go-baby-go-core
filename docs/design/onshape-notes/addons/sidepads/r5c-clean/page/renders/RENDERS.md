# D-sp-021 before/after renders (visualisation lane, 2026-11-28)

**Summary.** These are 12 renders (6 views A-F, each before and after) and 2 comparison sheets.
- BEFORE: the ps1d STL export (lane 30), drawn with Onshape-like shading.
- AFTER: an APPROXIMATE concept mesh made by booleans on the same STLs. It uses the oval from `concepts/S/dims.json`, status FINAL-FOR-THIS-ROUND, read at build time: 15x32, centre world (161.4, 78.348, 244), set into the flat skin at world x = 161.4, 0.45 gap, 1.2 mm dish.
- Every AFTER image carries the label "concept mock-up (approximate)".
- Cameras: A and B match your 28 Nov screenshots 20-17-44 and 20-20-54. The pin spacing and the collar-tip-to-wing distance line up to within a few pixels. The cameras are orthographic, like Onshape's default view.

**ps1d vs Onshape fs37d (checked in the renders):**
- The 5.5 mm gap is the same. In B it measures about 5.4 mm, the same as your shot.
- The raised top tip is the same.
- The button is NOT the same. ps1d still has the old **rectangular 14x27 cap** with web notches. It does not have the fs37d oval-in-pocket-in-rim pod. So the "busy button" in your screenshot appears only in the OWNER panel of A_compare, not in the BEFORE render.
- The fs37d bolt end next to the wing is likewise not in ps1d.

**What the mock-up shows:**
- The collar is lofted from its own outline at t' -22 to the wing's leading-face outline at t' -13.4 on all sides: child side, top (up to z ~335) and bottom (z ~204.5). The bottom is clipped there so it does not run down the wing's leg.
- The collar is clipped to the flat skin x = 161.4 from t' -30 to the seam. It ramps back out to 164.5 by t' -36.
- The rear edge has a 1.0 mm edge-break. The seam is the wing moved 0.4 mm along the push.
- The old pocket is filled. The oval cavity and the button have a 0.8 chamfer, standing in for a round.
- The tell strip and bolt are left out.
- Checks on the mock-up mesh only: collar vs wing overlap 0.000 mm3, button vs collar 0.000 mm3.

**What the mock-up cannot show honestly:**
1. **Seam look.** The wing is unchanged, so its ps1d mouth lip (R1.5-3, varying) is what borders the seam. The audit's "one even R1.5 lip" is NOT modelled. Read the seam as "soft line, width not final", not as a hairline.
2. **Surfaces.** The loft is a convex hull with straight ruled faces, so faint facet creases show on the collar. The real part would be a smooth loft or fillets.
3. **Front of the collar.** Forward of t' -22 the old collar front is kept. In F-after you can still see the old raised top and the rounded boss inside the new outline. The real design must blend this, and the arm-to-collar join (audit #11) too.
4. **Crease on the parent face.** There is a crease where the flat skin meets the ramp back to x 164.5. Its position is a guess.
5. **Button.** Travel, webs, snaps, spring and bolt link are not modelled. The button is shown in its rest position only. The wall between the cavity and the seam is only about 1.5 mm along t'. dims puts the rear of the oval at t' -16.15 (-15.7 with the gap), and the collar rear is at -14.2. In D-after, thin slivers of the cavity wall show at that edge.
6. **Tell.** The tell strip and the collar-top tell flag are gone (the flag notch is filled by the loft). Where the orange shows is UNDETERMINED.
7. **Shading.** The wing STL is coarsely meshed, so its shading shows faint streaks. Those are mesh artefacts, not the design. The pin heads are drawn as plain grey discs.
8. **Gate 3.** The S lane's PROOFS.md gives a gate-3 FAIL on B and on A's look rules. These pictures show the look only; they prove nothing about strength, pinch or print.

**Files** (all in this folder): A_before/after (760x1250, matches the owner's aspect), A_compare (owner | before | after), B_before/after (1224x792), B_compare, C_before/after (chair 3/4 from the front; left pad seated, right pad pulled out 45 mm along its push axis), D_before/after (button face-on, along -world x), E_before/after (kit off, mouth 3/4; the wing is unchanged, so the two are identical), F_before/after (front view along the push, +t').
**Re-run:** `cd src; PYOPENGL_PLATFORM=egl ./venv/bin/python build_after.py && ./venv/bin/python views.py`.
- `load.py` builds `M.pkl` from the STLs (it must exist first).
- `rlib.py` is the renderer: pyrender/EGL normal, depth and id buffers, shading and edges in numpy.
- `build_after.py` makes the mock-up and writes `after_meta.json`.
