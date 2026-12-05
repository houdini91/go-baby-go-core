# GoBabyGo Knee Pommel v0.6 (PVC), current version

**Why it changed:** an expert-panel review (`../../research/pommel_panel_review.md`) found v0.5 sat under the upper thigh, near the groin. With the child's back against the backrest, the knees land **58–177 mm past the front of the seat pan** (ages 2–5). So v0.6 puts **nothing on the seat pan**. A knee wedge sits in front of the seat, carried by two kit 20 mm PVC pipes that run in a printed carrier under the pan.

| Code | Age | Use | Width at thigh → knee | Height above seat | Block position (from seat front edge) |
|---|---|---|---|---|---|
| **K23A** | 2–3 y | Alignment (~5° per leg) | 58 → 70 | 65 | 10–140 mm (5 pin positions) |
| **K23B** | 2–3 y | Abduction (~10° per leg), PT only | 80 → 105 | 65 | same |
| **K45A** | 4–5 y | Alignment | 68 → 80 | 78 | 55–185 mm |
| **K45B** | 4–5 y | Abduction, PT only | 100 → 125 | 78 | same |

**Parts:**
- 1 knee block. Print it standing on its rear face; the size code is on that face.
- 1 carrier plate. Print it upside down, with the seat-pan face on the bed.
- 2 domed pipe end caps.
- 2× 20 mm PVC pipe, 312 mm (2–3 y) or 357 mm (4–5 y), each with Ø6 cross-holes.

**Hardware:**
- 2× Ø6 hitch or clevis pins on lanyards: pin A sets the block position, pin B locks the pipes in the carrier.
- Car-mount M6 bolts 30 mm longer than now (the chair sits 30 mm higher).

**Transfers:** pull pin A and slide the block forward off the pipes.

**Load paths (hand estimates, untested):**
- A sideways knee push becomes push/pull in the two pipes.
- A downward push goes through the block's foot into the car seat.
- An upward pull gives about SF 2 in the PVC.

**Must check on the real car:**
1. The car seat surface in front of the chair is level with the carrier bottom. If not, add a PVC leg under the foot.
2. The 30 mm seat raise is acceptable.
3. Load tests: 300 N down, 200 N sideways, 150 N up.
4. A PT fit on a real child: knee position, width, and 10–15 mm foam padding.

---

# (Superseded) v0.5 on-pan pommel. Kept for reference; Onshape version "v0.5 on-pan pommel (pre panel review)", source gbg_pommel_v05.fs

# GoBabyGo Pommel (medial knee support) for GbG_chair_forth

A printed knee support that bolts to the three M3 holes already in the front of the chair's seat pan.
It keeps the knees apart so the legs don't cross ("scissor") or collapse inward.

> **It is not a seat belt.** A pommel must never be what stops a child sliding forward, because the groin
> is not built to take load. Always use the pelvic belt as well. The pommel is low at the groin end and
> rises toward the knees for exactly this reason.

## Pick a size
Sized for this chair (seat 250 × 175 mm) and children 2–5. **The whole part sits on the seat pan.** Nothing hangs past the seat edge, so the three bolts and the full base carry the load. Ask the child's PT/OT; these are starting points.

| Code | Age | Use | Knee-end width | Length | Height at knee end |
|---|---|---|---|---|---|
| **23A** | 2–3 y | Alignment: knees apart, neutral | 40 | 58 | 45 |
| **23B** | 2–3 y | Abduction: scissoring / high tone | 50 | 58 | 44 |
| **45A** | 4–5 y | Alignment | 46 | 66 | 51 |
| **45B** | 4–5 y | Abduction | 58 | 66 | 50 |
All sizes are in mm. The code is debossed under the part. Any other size: use **Custom size** in the Onshape feature.

If a child ever needs support further forward (toward the knees), don't extend the pommel past the seat edge as a cantilever.
Use a support pipe tied into the chair's skeleton instead. That would be a separate add-on.

## Print
- **PETG**, flat side down, **no supports**, 3 walls, 15% infill. Layer 0.28 mm is fine (the kit uses 0.35 where possible).
- v0.4 test slice (12A, larger): 1.2 h / 47 g on a Bambu P1S. The v0.5 sizes are 46–92 cm³ solid and not re-sliced yet.

## Hardware (same for every size)
- 3× **M3×30 socket-head** bolts
- 3× M3 hex nuts (these sit in the chair's existing pockets under the seat pan)
- Soft cover: wrap with 3–6 mm closed-cell foam (EVA / pipe-insulation foam), or a stretch neoprene sleeve. The core is hard PETG, so don't let skin touch it directly.

## Install (from the top, no need to take the seat out of the car)
1. Drop the M3 nuts into the three hex pockets under the front of the seat pan if they aren't already there.
2. Put the pommel on the seat with the tall end toward the front (knees) and line up the three holes.
3. Put the bolts in from the top through the 10 mm holes and tighten with a 2.5 mm hex key until snug. **Don't over-tighten** PETG.
4. Put the soft cover on. Check that the child's groin doesn't touch the rear end, and that the knees rest against the sides.

## Design notes
- **Safety:** no moving parts, so no pinch points. The bolt holes are 10 mm (finger-safe per the ASTM F1004 5.33/9.53 mm rule). Every edge is rounded, with a 0.6 mm chamfer only on the bed edge.
- **Kit standards:** M3 hardware, PETG, flat-printed, no supports.
- **Source:** `gbg_pommel.fs` (Onshape FeatureScript). It has the presets, Custom size, "Place on chair" and "Preview all presets".

## Reference
- Body measurements vs pommel (why it is low over the screws): https://claude.ai/artifact/DYfr42ZHXEjDm94Hnmj3jo (source: tools/pommel_body_page.py, output body_v07/index.html)
