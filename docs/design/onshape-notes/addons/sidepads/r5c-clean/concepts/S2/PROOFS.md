# S2: button round 2 for the flush 15x32 oval (D-sp-021)

**Recommended layout, S2-rec: two Lee springs (the same type) seated at t' −28.0; a new fixed guide rib at t' −21; bolt spring set 2.9 mm shorter; a plain 1.2 mm centred dish; travel unchanged.**
Rules, nominal spring, thumb anywhere from along the travel (0°) to square to the face (37.3°):
PRESS-MU02 **PASS** 11.76 ≤ 12 | PRESS-MU03 **PASS** 14.60 ≤ 15 | PRESS-MIN **PASS** 8.11 ≥ 8 | RETURN **PASS** 3.93 ≥ 1.5 | RELATCH **PASS** 1.675 ≥ 1.6 (rule 1.5) | INSERT **PASS** 4.44 ≤ 25 | SPRING-SOLID **PASS** 1.69 ≥ 1.0 | SPRING-ONE **PASS** 1 type | VALID-MU0 **PASS** 0.000 | both controls red in every run.
**Big caveat: the margin is thin.** The layout passes only if the real spring force is within about −1.5 % / +2 % of the catalogue rate (×0.98 fails PRESS-MIN by 0.03, ×1.02 passes at 11.99).
- 10 % softer: PRESS-MIN is 7.32, so it misses ≥ 8 by 0.68.
- 10 % stiffer: PRESS-MU02 is 12.93, so it misses ≤ 12 by 0.93.
The reason is physics, not layout. A thumb pushing square to the face costs about 1.45× the force of a thumb pushing along the travel. The 8–12 window only allows 1.5×.
**Before CAD:** weigh two springs from stock. A kitchen scale on the spring squeezed to 14.6 mm should read 1.82 N (186 g) each.
Everything is a paper model on the ps1d geometry (older than fs37d). The room for the rib, the forward spring lug and the floors is **UNDETERMINED until CAD**: ESTIMATE.

## Layout (dims.json `button_S2`; frame r5c_S: t' into the wing, d' + = parent side)
| part | where | what changes vs round 1 |
|---|---|---|
| oval cap | t' −28.06..−16.15, z 228–260, flush, gap 0.45 | none |
| dish | 1.2 deep, concave, deepest at the centre (t' −22.1, z 244), **no tilt** | none (see d) |
| button springs | **2** Lee CI 012EG 13 M at **t' −28.0**, z 236 and 252, installed 14.6 (1.82 / 2.33 N each, latched / release) | 2 springs instead of 1; the seat moves from −22.1 to −28.0. The spring bore reaches 3 mm forward of the oval: a hidden lug under the collar skin |
| front guide | the oval's front-end wall (t' −28.06), fixed wall down to d' −2.0 | the wall goes deeper (floor d' −2.0) |
| rear guide | the oval's rear-end wall (t' −16.15, between the webs), down to d' 3.7 (the plug channel floor) | it was at t' −21 |
| **new rib** | a fixed rib at t' −21 from the carrier floor d' −2.0 up to d' 8.0, facing −t'. A fin under the cap slides on it | new. Without it the front-thumb case **jams** (grid a) |
| bolt spring | installed **16.5** (was 19.4): 1.70 N latched | the seat is 2.9 mm shorter (FS `SPR_STOPS`) |
| travel | release 8.3, stop 8.9 | none |

## Evidence: forces (forces.py + forces_S2.py, μ .2/.3, thumb at the centre and ±5 mm on the face, along the stroke)
| thumb angle off the travel | press μ.2 worst | press μ.3 worst | centre press μ.2 | return | log |
|---|---|---|---|---|---|
| 0° (along −d') | 11.28 | **14.60** | 8.67 | 3.93 | forces_rec_TH0.log |
| 10° | 10.93 | 13.88 | 8.25 | 3.93 | TH10 |
| 15° | 10.89 | 13.70 | 8.14 | 3.93 | TH15 |
| 17.5° | 10.90 | 13.65 | **8.11** (lowest) | 3.93 | TH17.5 |
| 20° | 10.93 | 13.62 | 8.31 | 3.93 | TH20 |
| 25 / 30° | 11.05 / 11.27 | 13.65 / 13.78 | 8.81 / 9.45 | 3.93 | TH25, TH30 |
| 37.3° (square to the face) | **11.76** | 14.18 | 10.74 | 3.93 | TH37.3 |
Every run:
- re-latch 1.675;
- insertion 3.36 / 4.44;
- solid margins 1.69 (button) / 3.59 (bolt);
- VALID-MU0 0.000 (68 solves);
- control 1: the lane-25 layout reads JAM/JAM/JAM;
- control 2: the 10°-tilted-guide validation is out by 1.02 N.
Both controls are red, so the instrument sees.

Sensitivity (logs in this folder and sweep/):
| case | result |
|---|---|
| spring rate ×0.96 / ×0.98 | centre press at 15° is 7.81 / 7.98: **FAIL** (just) |
| spring rate ×1.02 / ×1.04 | worst press μ.2 is 11.99 / 12.23 (×1.04 FAILS). μ.3 is 15.19 at ×1.04 |
| spring rate ×0.9 / ×1.1 | 7.32 min / 12.93 max: FAIL (forces_rec_KS*.log) |
| thumb at the oval tips (±6.5 on the face, info: the rule is ±5) | 12.11–13.34 μ.2: over 12 (forces_rec_EDGE_*.log). The centred dish is there to keep the thumb off the tips |
| rib 0.3 mm clearance vs zero | no change |
| one spring, same guides | centre press 6.6–7.2: **FAIL** by about 1.4 at the worst angle (sweep/grid_c.log) |

**A finding on round 1's model.** Round 1 put the front guide at t' −28.06, d' 6.5–13, fixed. At release the button's front-end top is at 13.83 − 8.3 = 5.5, so that guide cannot touch there. Round 1 was optimistic. S2 computes every guide as the real overlap at each stroke position.
Overlap = [floor + 8.9 − u, skin − 1 − u] for a well wall. For an internal rib it is [floor + 8.9 − u, skin − 2.3 − 8.9].

## The levers, one by one
- **(a) Guide base.** This is the key lever, but in a different form than expected. The 37° skin puts the front wall low (skin 13.8) and the rear wall high (22.9). The guides then resist one turning direction well and the other hardly at all: when the thumb is forward of centre, the arm is 0.2 mm, and that thumb **JAMS**.
  - Deepening the walls does not help (grid a: front floor 0 / −2 / −4, all jam).
  - What fixes it is a contact that pushes −t' **low down**: the rib at t' −21, floor d' −2.
  - The rib must be at t' −20 to −21. At t' −23 or −25 it has no overlap when latched, because the cap must clear it at the stop, and it jams (grid c).
- **(b) Preload: why one spring gives both a low press and a low return.** The Lee spring is long and soft (free 44.45 mm, 0.061 N/mm). At 14.6 installed it is already squeezed 29.9 mm, which gives 1.82 N.
  - The binding constraint is the **solid-margin rule**. With ≥ 1.0 mm to solid at the 8.9 stop, the shortest install is 13.91, and that adds only **+0.04 N**.
  - So preload is not a lever. One spring gives about 1.8–2.4 N, plus about 2 N from the bolt. That is too little to make 8 N of press without friction, and too little to leave 1.5 N of return after friction.
  - Rows LC 14.6 / 14.2 / 13.91 in sweep/grid_d.log differ by ≤ 0.07 N.
  - The real lever is the **number of springs**.
- **(c) Spring under the thumb's force centroid.** Yes, but the centroid that counts includes the bolt: the button pushes the bolt at t' −2, 20 mm behind the thumb.
  - Balancing that moment puts the two springs at t' **−28.0**, at the oval's front end, not under the thumb (−22.1).
  - Seats at −26 / −24 push the worst press to 12.4 / 19+ (grid c).
  - −27.5 also passes (11.84 / 8.19), but with less margin on μ.3.
- **(d) Thumb dish.** **No tilt.** A dish cannot stop a thumb from pushing square to the face: inside a concave dish every direction across the range of its walls is possible, plus skin friction.
  - Tilting the floor 10° toward the travel needs a dish **3.0 mm** deep at its rear end. Tilting it 20° needs **5.4 mm**. Formula: depth = 11.9 × (0.765 − tan(37.3° − tilt)).
  - The worst case (37.3°) stays the same, and the low-force angles (15–18°) become more likely, which is where PRESS-MIN is tightest.
  - S2 passes across the whole 0–37.3° band anyway. So keep the **1.2 mm concave dish, deepest at the centre**. Its job is to park the thumb within ±5 mm of the centre, because at the tips (±6.5) the press reaches 12.1–13.3.
- **(e) Two springs, the same type.** Two full-length springs at the same seat do it. Different preloads change nothing useful (b).
  - Cutting the same stock shorter raises the rate. But the cut end is open and not ground, so it seats crooked. It also stretches the "one spring type" rule. **Not recommended, not needed.**
- **(f) Re-latch.** Re-latch is the bolt spring's latched force minus about 0.03, with no ramp in the model, so the ramp angle does nothing here.
  - The fix is the bolt spring's preload. Install it at **16.5 instead of 19.4**: 1.70 N latched, re-latch **1.675**, solid margin 3.59.
  - The cost is +0.1 N on the press (already in the numbers above).
  - LB 16.0 gives 1.71, but it pushes μ.3 to 14.76–15.2 in some layouts. LB 17.0 gives 1.64.
- **(g) Travel.** **Keep release 8.3 / stop 8.9 and the bolt pocket as is.**
  - The 0.6 mm between release and stop is a clear "it let go" before the hard stop.
  - 8.3 mm on a 15 × 32 button is a long but deliberate push. That suits a safety release.
  - The 8.0-stop option (release 7.7) would need a wing pocket change and lowers the latch to about 3.0× fuse (ESTIMATE).
  - The 8.0-stop option would also make PRESS-MIN **worse**: 7.89 at 15° (forces_travel80_*.log). The springs rise less, so it fails.
  - So shorter travel does not help the forces.

## Seam look: collar rear edge vs wing corner (seam gap 0.4)
The V width is the sum of the two setbacks plus the gap: width = (R_wing + R_collar) × tan(φ/2) + 0.4. Each side's depth is R(1 − cos φ).
| corner | turn φ | both R1.5 | wing R1.5 + collar R0.5 | (collar sharp, not allowed: reference) |
|---|---|---|---|---|
| parent side | 52.6° | **1.9 wide**, 0.6 deep both sides | **1.4 wide**: 0.6 deep on the wing side, 0.2 on the collar side | 1.1 |
| top, bottom, child side | 90° | **3.4 wide**, 1.5 deep both sides | **2.4 wide**: 1.5 deep on the wing side, 0.5 on the collar side | 1.9 |
What each looks like:
- **Both R1.5:** an even, soft groove, the same on both sides, like a deliberate parting line on a car panel. It is about 2 mm on the parent side and 3.5 mm round the other three sides.
- **Collar R0.5:** a crisp dark line at the pad's edge, with a soft shoulder rolling away on the wing side. It reads finer: about 1.4 mm on the parent side, about 2.4 elsewhere. It is lopsided if you look closely. It needs an owner exception to R ≥ 1.5 for the collar rear edge, on the grounds that it is touched only by adults with the pad off. That is like D-sp-020's R0.5–1 corners.
- It is not a hairline in either case.

## Not done / still open
- **Fit of the new parts: UNDETERMINED until CAD.** That means the forward spring lug (t' −31..−25 under the collar skin), the carrier floor at d' −2 under t' −31..−21, and the rib vs the webs, springs and bolt channel. The ps1d sections show the carrier floor at d' −0.9..−2.4 for t' −22..−24, and the plug channel floor at d' 3.7 behind t' −20 (inline section at z 236/244/252).
- No strength, print, pinch or probe re-run (no concept mesh).
- Rotation of the button about the z-axis (thumb high or low on the 32 mm length) is not in the planar model. The two springs at z 236/252 are symmetric about the centre at z 244.

## Files
- forces_S2.py (spec; env CFG, TH, EDGE, KS, CAP)
- layout_rec.json
- forces_rec_TH*.log, forces_rec_KS*.log, forces_rec_EDGE*.log, forces_travel80_*.log
- sweep.py and sweep/grid_a.log, grid_c.log, grid_d.log
- dims.json (copy of S with `button_S2` added)
- Run: `P=models/seating/laterals/viewer/.venv/bin/python; CFG=layout_rec.json TH=37.3 $P docs/agents/skills/gobabygo-design-cycle/scripts/forces.py forces_S2.py`
