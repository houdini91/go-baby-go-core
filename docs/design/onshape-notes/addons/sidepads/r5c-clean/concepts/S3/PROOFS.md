# S3: button fit re-proof. The collar's child side runs straight forward from the wing tip (gate 6 back to gate 3)

## Verdict: FAIL. Short by 0.55 mm at the upper spring. The one allowed alternative (a tilted spring axis) also FAILS, on forces. Stopped.
- **Fit (1): FAIL by 0.55 mm.** The S2 layout has two Lee springs at t' -28.0, installed 14.6. Extending the child face forward gains a lot: the depth along d' at the forward edge of the lug becomes 18.9 mm, where today it is about 9.
  - The lead's count measured everything along d' (1.2 + 14.6 + 1.5 + 0.3 + 1.2 = 18.8). By that count it fits, but with only **+0.08** margin.
  - The real skin over the lug is the flush parent skin, which slopes 37.4 deg to d'. The 1.2 skin, the 0.3 gap and the 1.5 lug roof must be measured square to that skin, so they take 3.0 / cos 37.4 = 3.78 mm along d', not 3.0.
  - Rule-correct margin: **-0.55 at z 236 and -0.56 at z 252** (tilt.log, row tilt 0).
  - On the LO carriers the lower spring (z 236) is saved by the arm, which already reaches d' -9.2 there: margin **+0.97**. The **upper spring (z 252) fails by 0.56.**
  - On the HI carriers the arm already fills the child side at t' <= -28 for z 211..285 (child face d' -15..-22), so both springs fit there.
  - So the LO carriers (L and R are mirror images, and their sections agree within 0.1) decide it.
- **Rib at t' -21 and the carrier floor at d' -2.0 (t' -31..-21): PASS.** The skin to the child face becomes **5.3** (today 0.4..1.2, and 0.15 on HI at z 252).
- **D3b (2): PASS, 0.000.**
  - The reference plane is the tangent to the wing's child side at the tip lip (the most child-ward point, t' about -11): d' = -6.53 - 0.00323 z. Sampled: -7.18 at z 200, -7.31 at z 244, -7.50 at z 300 (wface.py).
  - The mock-up's child face (the seam outline, about -6.8) stays **0.46 inside** that plane. Max protrusion is 0.000, blend included.
  - latch_checks' D3b method (the wing's child-side vertices against the export) gives **0.0000**, because the wing is not changed. Its control (a 0.3 bump) reads 0.3000, so the instrument sees.
  - Caution: the wing's child face is **not one plane**. It bulges to -7.3 at the lip (t' -11), then recedes to -6.2 by t' -4. "Continuing the plane" fitted over t' -13..-2 would put the face at -6.35 (stack margin -0.94). Use the tip-tangent plane above.
- **Clearance (3): PASS, no new interference** (checks3b.log: the extension alone, against each part of the L-LO scene).
  - Overlap is 0 with every part.
  - Nearest: wing 0.92 (before the 0.4 seam cut), arm rest 6.98, button 3.85, tell 7.20, nuts 8.65, pins 10.5, bolt 15.1, depth piece 21.5, pad 47.9, foam 52.0, cover 49.0.
  - Pushing it on along the travel (pulled out 0..40 mm) gives 0 overlap with the wing.
  - |x| max 164.50.
  - The pad, foam and cover STLs exist only for LO. The pad sits about 48 mm away, so HI is very unlikely to differ, but that is **not measured**.
- **Look (4), APPROXIMATE mock-up** (render/A_after.png, C_after.png, F_after.png):
  - It reads as the wing tip carried straight forward, a flat child face, and not as a lump. In F the child edge is one straight line into the arm.
  - Cost: the child half is now full wing height (z about 183..334) as far as t' -33, so the collar looks taller from the parent side (A: a flat strip above the old collar top).
  - My hull blend leaves a **pointed top front corner** (C, left pad). CAD must round it, with a spline loft, not a hull.
- **Forces (5): the extension alone changes nothing.** The springs, guides and rib keep their t', so S2's numbers stand (forces_S3.py at tilt 0 reproduces S2 TH37.3 exactly: 11.758 / 14.176 / 10.738 / 3.933).

### The one alternative: springs tilted toward the thumb (bottom seat stays at t' -28, top leans to +t'). FAIL.
| tilt | fit margin (rule-correct) | worst PRESS-MU02 (<= 12) | worst PRESS-MU03 (<= 15) | log |
|---|---|---|---|---|
| 0 (S2) | -0.55 | 11.76 PASS | 14.60 PASS | forces_tilt0_TH*.log |
| 7.5 | about +0.1 (interpolated) | **12.40 FAIL** | **15.32 FAIL** | forces_tilt7.5_TH37.3.log |
| 10 | +0.37 | **12.51 FAIL** | **16.07 FAIL** | forces_tilt10_TH*.log |
| 15 | +0.97 | **12.58 FAIL** | **16.45 FAIL** | forces_tilt15_TH*.log |
- Tilting pushes the button toward +t' and onto its guides, which adds friction. Fit only opens up from about 8 deg, and by then the press is already over.
- Model limit: the spring is treated as a straight strut. The sideways shift of the spring top over the stroke (8.9 x sin tilt = 1.5 mm at 10 deg) is not modelled, and it would add rubbing. So it can only get worse than this.
- Both controls are red in every run (lane-25 JAM, mu-0 tilted-guide error 1.02..1.26 N).

### Numbers for the lead (sensitivities, not tried as designs)
- **Springs installed at 13.91** (the shortest that keeps 1.0 to solid): forces still PASS (11.83 / 14.67 / 8.20, forces_L1391_TH*.log). Fit margin rises only to **0.00 / -0.01**, so zero margin, not a pass.
- **Vertical springs moved to t' -27.0:** fit **+0.05**, but PRESS-MU02 **12.13 FAIL** at 37.3 deg and MU03 15.17 FAIL at 0 deg (forces_v27_TH*.log). At -26.5 fit is +0.35, and S2 grid c already shows -26 FAILS (12.4).
- What would close the 0.55, if the lead or owner allows it (each one is a rule change, so it is not mine to make):
  - a 1.0 lug roof (saves about 0.6 along d');
  - a 0.15 lug gap (saves about 0.2).
  - Or accept the LO z-252 spring at zero margin, using the 13.91 install.

## Outline constants for the CAD lane (r5c_S frame: d' across the tip, + parent; t' into the wing; z up; mm). Use them only if the lead proceeds.
- **Child face of the collar's child half:** straight in t' (no loft taper) from the collar rear (t' -14.7, seam 0.4) to **EXT_T = -33.0**.
  - At the seam it follows the wing's leading-face outline (S/dims.json `collar_rear_outline_proposed` points with d' <= 4.0, child edge d' = -6.06 - 0.00305 z: -6.78 at z 236, -6.83 at z 252).
  - Hard limit: d' >= **-6.53 - 0.00323 z** (the D3b tip-tangent plane). The face may lie anywhere between the two lines. On the plane, the stack is as above. On the seam line, the margin is 0.43 worse.
- EXT_T is no less than **-32.9**: the lug pocket's front at -31.4 plus a 1.5 wall.
- **Blend:** from t' -33 into the arm / collar front by about t' -40 (7 mm), as G1 spline sections, not a hull. Round the top front corner.
- **z extent:** the wing outline's child half, z about 183..334 at the seam, top and bottom following that outline.
- **Spring stack per spring (t' -28.0, z 236 / 252):**
  - carrier seat d' = face + 1.2 = **-6.09 / -6.14**;
  - lug seat (latched) = seat + 14.6 = **8.51 / 8.46**;
  - lug roof 1.5, gap 0.3, collar skin 1.2, all measured square to the flush skin x = 161.4 (its d' at z 244: 11.48 at t' -31.1, 12.33 at -30, 13.81 at -28.06);
  - bore Ø6.2, t' -31.1..-24.9.
- **Rib t' -21, floor d' -2.0:** skin to the child face 5.3 (target >= 1.2).

## Method and files (all in this folder; geometry is the ps1d STLs, older than fs37d; every number is an ESTIMATE from a paper model or mock-up)
- sec.py, sec.log: d' intervals of the 8 carriers + the wing along t' at z 231..257 (the R carriers mirrored). front.py: (d', z) sections across t'.
- stack.py, stack.log: skin line, wing fit, the along-d' budget. tilt.py, tilt2.py, tilt.log, tilt2.log: the rule-correct 2D stack (the normal distance from each point of the spring's top disc to the slanted skin >= 3.0; the bottom rim >= face + 1.2).
- forces_S3.py: S2's model + TILT / S0. It reproduces S2 at tilt 0. Logs forces_tilt*, forces_v27*, forces_L1391*.
- render/src (a copy of page/renders/src; build_after.py adds EXT_T / EXT_BL / D_SPLIT), render/*_after.png. checks3.py and checks3b.py with their logs.
  - checks3.log's "new material" includes the whole round-1 S mock-up collar and pocket fill, hence its btn/tell overlaps. checks3b.log is the extension alone.
- Not done: no strength, print or edge-probe run (no CAD mesh). The rotation of the button about z is not modelled.
