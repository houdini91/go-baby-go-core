---
name: gobabygo-cad-quality-gate
description: "GbG Onshape CAD must be visually checked against the approved HTML design before showing; no faceted/polyline geometry, no silent fallbacks, no unapproved design changes"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-18T21:23:27.341Z
---

A model that only passes clash tests is not done. On 2026-11-18 the side-pad v1 FeatureScript passed a 39-setting clash matrix, but the owner found it "very odd". The arm had layer lines (a failed loft that silently fell back to piecewise lofts). The pad had stripes (60-segment polylines). The lock and carbon rods had been changed or dropped without approval. Overall it looked nothing like the approved v1.0 HTML renders. The owner asked for a full remodel.

**Why:** the owner judges by looking at it: printable, flowing, pretty ([[gobabygo-design-principles]]). Diverging from the approved design breaks trust.

**How to apply:**
- Use one smooth loft or sweep, with sections square to the 3D path.
- If an operation fails, throw a visible error. Never fall back silently.
- Use splines (skFitSpline or opFitSpline) for every visible curve. Never use polylines of short line segments.
- Change nothing from the approved design without asking: lock, rods, screw side, positions. List any deviation and get an OK first.
- Before showing the owner: look at every part in Onshape. Put screenshots next to the approved render, from the same view, with the chair wing visible.
- Show progress in Part Studio 1 on the branch, with the kit fitted on the wing. The owner wants to see the wing and the kit together.
- **Assembled, it must read as ONE flowing piece**, like the headrest pod. Where two parts meet, the outer surfaces continue flush: same section, no overhangs, no steps, no leftover gaps. Only functional hairlines are fine, such as the dovetail clearance.
- No visible nuts or bulging bosses. Screws are flush countersunk or hidden under the foam.
- No sections that taper into a snapping point.
- The mount under the pad must be elegant: a smooth flare into the pad back, not lands, slots and plates.
- Every part has a clear print orientation.
- Quality bar: "a high quality product".
