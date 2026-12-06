# r5c-flush-oval: child-safety / ergonomics hazard map (gate 2, safety reviewer)

Reviewer: CHILD-SAFETY / ERGONOMICS. I don't design. Inputs: PROBLEM.md, ../../DECISIONS.md, references/rules.md, and the role block.
All verdicts are PROVISIONAL: they get confirmed or changed when PROOFS.md comes back. CLOSED rules are read as written.

## Common setup for gate 3 (every command below)
- `PY=<scratchpad>/l10venv/bin/python` (trimesh + manifold3d).
  The system python3 has no trimesh.
- `S=<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl`: today's ps1d export. Each concept runs on its own
  concept meshes in the same frame; pass `--units mm` if you build them yourself.
- Frame `r5c_S`: d' across the tip (+ = parent side), t' into the wing, z up. Today's bounds in this frame (I measured them):
  wing d -30.1..32.0, t -14.3..81.2; carrier (L-L-LO) t -48.4..10.0, z 168..306; button d 7.9..19.7, t -29.0..-2.3, z 229.8..257.5.
- Stems: `CAR="GBG-SP-AR-L-L-LO-r5c carrier@L"`, `BTN="GBG-SP-BT-r5c button@L"`, `WING=left_wing`. Run R as well (`@R`, right_wing).
- Every pinch run uses **seeds 1, 2 and 3** and n ≥ 50,000. Reason: the toolkit smoke test found 0.5–0.9 mm² closing through 5 mm on
  today's ps1d carrier, at d' 2.8, t' −17.2, z 236 (the child-side edge of the mouth lip). Lane 30's unseeded run missed it.
  **Today's design is not a clean PINCH-5 baseline.** Every concept must show 0 mm² on all three seeds, or prove that spot is removed.

## Hazard table (one line per concept; the probes gate 3 must run)

| # | concept | motion / opening | body part, age | rule | gate-3 probe (tool, args) | limit |
|---|---|---|---|---|---|---|
| H-A1 | A1 soft cove (5.5 neck kept, R3 on the collar rear edge and the wing parent rim, collar trimmed flush) | connect push +t': the collar rear face closes on the wing leading face down to the neck; the R3 rounds widen the mouth of the groove (~11.5 at the surface, 5.5 at depth ~3, floor 2–5 below) | finger / fingertip of a parent or a child (2–5) on the wing face at the mouth | PINCH-5, R1.5, TRAP-KITOFF | (1) `$PY pinch.py $S --moving "$CAR" --fixed left_wing --frame r5c_S --push 0,1,0 --travel 60 --keep "t < -13.77" --n 50000 --seed {1,2,3}`; (2) kit-off `$PY probe.py trap $S --fixed left_wing --frame r5c_S --box -12,-24,188:36,40,322 --step 0.5 --into 0,1,0 --ctl-at 20,-10,290` (move `--ctl-at` onto solid wing if the control does not go red); (3) the CAD-skill R1.5 edge probe on the trimmed collar edge and the wing rim | (1) 0 mm² closing through 5; seated min ≥ 5.0 (today 5.51); (2) deepest 5.5–12 region < 10 mm; (3) every reachable edge R ≥ 1.5 |
| H-A2 | A2 lap in a shallow recess (rear edge laps 2 mm into a 1.5 recess, 0.3 clearance) | connect push +t': the lap's leading end face runs up to the recess step and its inner face runs over the recess floor. Both close from > 5 to 0.3. It is a scissor/shear edge on the outer parent face | finger on the wing face beside the mouth; parent hand during connect; a child's hand if the parent connects with the child seated (misuse) | **PINCH-5 (D-sp-011 CLOSED)** | `$PY pinch.py <A2 meshes> --moving <A2 carrier> --fixed <A2 wing> --frame r5c_S --push 0,1,0 --travel 60 --keep "t < -13.77"`. Do NOT exclude the lap with `--keep`: the lap lip is outside the socket, so it is finger-accessible | 0 mm². Expected FAIL (closest-point leading faces end at 0.3) |
| H-A3 | A3 TPU soft edge filling the neck | connect push +t': the TPU edge closes from > 5 to contact (0) with the wing. Second issue: a soft separate part a toddler can pick at or bite, which can tear off | finger (closing); mouth / choking (ages 2–3 mouth objects) | PINCH-5; "small parts captive"; material list ("PETG, carbon, PVC, standard bolts"; TPU is not on it) | the same pinch.py run on the TPU part as the moving body; plus a pull-off / tear check on the TPU retention (no tool in the kit: hand calc or coupon) | PINCH-5 0 mm² (expected FAIL if it "fills" the neck); TPU retained by shape, not glue or friction |
| H-B1 | B stadium 12 × 24 button, one central web 4.3 in a 4.9 slot | release press −d' (today 8.9; use B's real stroke): the web retracts and leaves a 4.9 slot. The cap returns into its pocket under the spring | fingertip / nail of a child 2–5 poking the button area; the pressing thumb | PROBE-CLOSE, PINCH-5 (the release motion), R1.5 | (1) `$PY probe.py close <B meshes> --moving <B button> --fixed <B carrier>,<B bolt> --frame r5c_S --dir -1,0,0 --u <B stroke> --box <button bbox ±6> --step 0.5,0.5,0.5` (control: `--u 0` must give 0); (2) `$PY pinch.py <B meshes> --moving <B button> --fixed <B carrier> --frame r5c_S --push -1,0,0 --travel <B stroke> --seed {1,2,3}` (the release motion); (3) the connect push as in H-A1 with the B carrier | (1) 0 centres in the slot and in any gap around the cap (4.9 < 5.5 passes only if it is 4.9 or less everywhere, ends included); (2) 0 mm²; (3) R ≥ 1.5 on the cap, the pocket rim and the web ends |
| H-B2 | B under misuse | a parent forces 50 N at a stadium END (±10 from the single web) while the child leans: the cap tilts on one web, jams or cracks; a cap stuck pressed leaves the bolt out (pad unlocked) | the child (the pad lets go while driving) | STR-STALL, RETURN, RELATCH, PRESS-MU02/03 (ends) | `strength.py` with a B spec (single web, 4.3 wide, the 50 N stall applied at the stadium end); `forces.py` press/return at centre and ±10 | stall margin ≥ 1; return ≥ 1.5 N at the ends at μ 0.3; press ≤ 12 N at the ends at μ 0.2; tell orange whenever the bolt is not home |
| H-C | C bulge fairing (longer fades) + smaller collar-top tell ear | the wing changes (kit-off state); a thinner ear on the collar top near the child's arm. No new motion | kit-off: a child's fingers on the wing; kit-on: the child's forearm / hand at the collar top (z ~300) | TRAP-KITOFF, R1.5, D3b, XMAX, "no sections that taper into a snapping point", the tell (D-sp-003 CLOSED) | (1) probe.py trap as H-A1 (2) on the C wing; (2) the R1.5 edge probe on the ear and the fade ends; (3) D3b = 0 and \|x\| ≤ 165 (CAD skill) | trap < 10 deep; R ≥ 1.5; ear wall not thinner than its neighbours (no snap point); the orange flag still readable from the standing view |

## Cross-cutting checks (apply to every concept)
- **Loaded wobble while the child leans (needs a probe, not yet a rule).** Wobble is ~0.9 mm at 60 mm (D-sp-001 ACCEPTED
  DEVIATION), about 0.86°. A child's lean in d' tilts the collar about z, so one end of the neck closes. The neck margin is only
  0.51 mm (5.51 vs 5). Check: rotate the seated carrier by ±0.86° about `0,0,1` through `0,-14.3,255`, and by ±0.86° about `1,0,0`,
  then measure the closest point between the leading faces (the min-gap code from pinch.py on a pre-rotated mesh: pinch.py's
  `--turn` path ends at the seated pose, so it cannot model a tilt beyond the seat). **Limit: min ≥ 5.0.** Until this runs, I mark it UNDETERMINED for A1 and B.
- **Assembled wrong.** A one-web B cap must not go in rotated 180° (the stadium is symmetric). Check: the cap keys by shape, or a
  180° cap still drives the bolt and still shows the tell (`assembly.py` both ways).
- **Small parts.** The B cap, the web, the tell flag and any TPU part must be captive when latched and when released.
- **Child-body clearances.** None of these concepts moves anything child-side (D3b = 0 for A1, B and C). The pommel keep-low zone
  is not affected. The collar top (z ≤ 306) sits by the forearm and the arm rest. L-LO arm rest is 9.1 mm (D-sp-002 ACCEPTED
  DEVIATION). Nothing here may reduce it.
- **Child operating the release (information only, no rule).** A seated 4–5-year-old may reach the outboard button, and 8–12 N is
  within a 4-year-old's thumb force. PRESS-MIN is the only guard. I raise it for the owner's awareness only; I am not changing anything.

## Rule readings that need the owner (not decided by me)
1. **PINCH-5 and compliant materials (A3).** The rule is geometric: "no gap closes through 5 mm". It has no exception for soft or
   compliant faces. A TPU edge that reaches the wing fails it as written. Allowing a soft pinch would be a new owner decision.
2. **PINCH-5 scope: loaded wobble.** The rule covers "the connect or release motion". It does not say whether a gap that closes
   under load in use (a child leaning on the seated pad) is in scope. The neck margin is 0.51 mm, so this matters for every 5.5-neck concept.
3. **PROBE-CLOSE vs the cap's own column.** A literal reading counts the space above a pressed cap, where the thumb sits. That
   fails every push button (lane 33's ps1d NC: 6,642 centres). Owner question: does PROBE-CLOSE cover only gaps beside or under the
   cap (slots, the cap-to-pocket clearance, under lips), and exclude the open column above the cap, which pushes the finger OUT?
   Gate 3 should report both counts. Condition I would set either way: no lip may overhang the cap. A returning cap must never
   push a finger up against a fixed lip.
4. **Edge radius for ARM contact.** The rules say R 1.5 for fingers and R 8–10 for legs. They don't cover the child's forearm or
   elbow at the collar top and ear (C, top bump). I apply R ≥ 1.5 as the floor. Whether arm edges take R 8–10 is the owner's call.
5. **TPU as a material.** The material list doesn't include TPU. It is a new material and a second print process.

## Provisional verdicts
- **A1 soft cove: OK with conditions.** PINCH-5 must be 0 mm² on seeds 1–3, including the d' 2.8 / t' −17.2 / z 236 spot that already exists. The seated min must stay ≥ 5.0 everywhere after the collar trim (today 5.51). R ≥ 1.5 on the trimmed edges (R1.5). TRAP-KITOFF < 10 on the rounded-rim wing. The loaded-wobble min must be ≥ 5.0 (owner reading 2). Rules: PINCH-5, TRAP-KITOFF, R1.5.
- **A2 lap in a recess: VETO (PINCH-5, D-sp-011 CLOSED).** It does not pass. Along the straight +t' push, the lap's leading end
  face and its inner face (the closest-point leading faces) start more than 5 mm from the wing and end 0.3 mm from the recess step
  and floor. That closes through 5 mm in a finger-accessible place: the lip is on the outer parent face, outside the socket. It is
  the measured dead end of lane 20 (< 1 mm), plus a shear edge. The 0.3 clearance and the flush look don't change the rule. Only an owner decision re-opening D-sp-011 could change this.
- **A3 TPU soft edge: VETO (PINCH-5 as written; small parts captive).** If it fills the neck, it closes to contact. If it stays
  ≥ 5 mm off the wing, it fills nothing. It is also a bite-able, tearable small part for 2–3-year-olds. It could only reopen through an owner ruling on readings 1 and 5.
- **B stadium 12 × 24, single web: OK with conditions.** PROBE-CLOSE: 0 centres in the 4.9 slot and the cap clearances, the 4.9
  slot ≤ 4.9 everywhere, and no lip over the cap (reading 3). PINCH-5 0 mm² on the release press and the connect. STR-STALL ≥ 1 with 50 N at the stadium end. RETURN ≥ 1.5 N and PRESS ≤ 12 N at the ends. The tell shows orange whenever the bolt is not home. It cannot be assembled wrong. R ≥ 1.5 on the cap and the rim. Rules: PROBE-CLOSE, PINCH-5, STR-STALL, RETURN, PRESS-MU02, R1.5.
- **C bulge fairing + smaller tell ear: OK with conditions.** TRAP-KITOFF < 10 on the faired wing. D3b = 0, \|x\| ≤ 165. R ≥ 1.5 on
  the ear and the fade ends. The ear must not taper into a snapping point. The D-sp-003 tell stays readable (CLOSED). Rules: TRAP-KITOFF, D3b, XMAX, R1.5.
