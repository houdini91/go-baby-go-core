# The gates in detail

Every gate has: entry conditions, the artifacts it must produce, its exit criteria and a time-box. A gate is passed when its
exit criteria hold. "I think it's fine" is not an exit criterion.

## What the latch would have looked like under these gates

| what happened (r5c, 24–26 Nov) | cost | gate that catches it | the number that would have killed it |
|---|---|---|---|
| Turn-in latch: catch notch too small to carry the wing rule | lanes 15–18, 4.9 h | 3 strength | notch bearing ~14 mm² vs 31 needed: `strength.py` control row, 0.63× fuse |
| Turn-in latch: the 15° turn swings the collar onto the wing face | (same) | 3 pinch (`--turn`) | ~1,460 mm² closing through 5 mm (PROBLEM.md) |
| Turn-in latch: 7.7 mm gap between the side teeth, kit off | (same) | 3 probe trap | 5.5–12 wide, 15–23 deep |
| Concept A link: rocker between the button and the bolt | lanes 21–23 | 3 fit | 0 collision-free layouts in the real room, while the control finds 394 |
| Lane 23's 3D rocker search | 92 min idle | 3 time-box | the control finds 0, so stop at minute 1; or stop at 20 min |
| The expert reviews came AFTER three latch lanes | 1.3 h + rework | 2 before 3 before CAD | — |
| Two-part (lane 26): local sweep first, then the build | 26 min, then CAD | the pattern this skill copies | press 8.20 / return 2.03 / re-latch 1.86: PASS |

## Gate 1: Brief

**Entry:** an idea, a complaint from the owner, or a CAD finding (gate 6).

**Do:**
1. Read `DECISIONS.md` for the add-on, then the latest `STATE.md` of the CAD lane, if there is one (≤ 2 KB). Don't read PROGRESS.md end to end; grep it.
2. Find the latest export: the STL dir, and its microversion (from STATE.md). Note the frame:
   - `r5c_S` for the side-pad wing tip;
   - `world` for anything else.
3. Fill `templates/PROBLEM.md`. Every dead end gets the number that killed it. Paste the rules block from `rules.md`.

**Artifacts:** `PROBLEM.md`.

**Exit:**
- The problem fits in three lines.
- Every binding rule has a number or a named check.
- The CLOSED decisions are listed as constraints.

**Time-box:** 20 min.

## Gate 2: Diverge

**Entry:** PROBLEM.md exists.

**Do:** spawn the three expert agents in ONE message (parallel), each with `templates/expert_brief.md`, filled with its role block. See `experts.md`.

**Artifacts:** for each expert, `experts/<role>/proposal.md` and `experts/<role>/*.svg`.
- The safety reviewer's file is `hazards.md`: the probes and limits for gate 3.
- Each expert's work scripts stay in their `work/` folder.

**Exit:** a shortlist of ≤ 2 concepts. For each one:
- a one-paragraph description;
- the expert hand numbers;
- the list of proofs it needs, with the limit for each.
Write every concept rejected on paper into DECISIONS.md as REJECTED, with its reason, so it is not proposed again.

**Time-box:** 30 min wall. If an expert has not returned by then, merge without it and note that.

## Gate 3: Prove

**Entry:** a shortlisted concept, and the latest export on disk.

**Do, per concept, in `concepts/<key>/`:**
1. Write the specs:
   - `forces_<key>.py` (a `forces.py` spec);
   - `strength_<key>.json`;
   - `fit_<key>.py` (a `fit2d.py` concept module);
   - the CLI arguments for pinch, probe, assembly and print, in `proofs.json`. Start from `templates/proofs.json`.
2. Geometry for new parts: a quick concept mesh. Use manifold3d `extrude` of the sketch polygon, placed in the frame and saved as an mm STL. Pass it with `--units mm` where the tool takes a path. Label it "approximate".
3. `run_proofs.py concepts/<key>/proofs.json --stl <export>`, from a background shell. You get notified when it finishes.
4. Read `PROOFS.md`. For each FAIL, ask: can a parameter inside the rules fix it?
   - Yes: change the parameter and re-run that one check.
   - No: the concept is dead. Log it REJECTED with the number, and stop working on it.

**Rules:**
- Each search is time-boxed at 20 min (`GBG_TIMEBOX_MIN`). fit2d runs its control first and stops if the control finds 0.
- A check whose control is not red is UNDETERMINED. Fix the instrument; don't argue the result.
- Never edit a limit in `rules.json` without an owner decision logged in DECISIONS.md.
- Run the safety reviewer's veto pass in parallel. It reads the concept and PROOFS.md, and answers "veto / OK / OK with conditions".

**Artifacts:** `concepts/<key>/PROOFS.md`, `PROOFS.json` and the logs.

**Exit:**
- verdict PASS (all kinds present, every control red);
- the veto pass is OK.
A concept that only passes with an accepted-deviation item lists that item for the owner.

**Time-box:** 20 min per search, and about 60 min per concept in total. Past that, the concept is too unclear. Go back to gate 2 with a sharper question.

## Gate 4: Converge

**Entry:** at least one concept PASSES gate 3, or none does. "None passes" is also a page: the owner has to know, and has to decide what to relax.

**Do:**
1. The lead picks. If two concepts pass, pick on the owner's priority order: printable > not pointy > flowing > functional > pretty. Ties go to fewer parts, fewer lines and less CAD.
2. Sketches: `section_svg.py`, cut from the real export at the planes where the decision lives. Add a before/after pair, and the child's side and parent's side labels.
3. `page.json` from `templates/decision_page.json`. Then `build_page.py page.json page/index.html`.
4. Publish as a private artifact and give the link. Then ask the ONE question with AskUserQuestion, using `index.html.question.json`.
5. Log the answer in DECISIONS.md at once.

**Artifacts:** `page/index.html`, `page/index.html.question.json`, the artifact URL, and the DECISIONS entry.

**Exit:** the owner's answer is logged as CLOSED.

**Time-box:** page ready ≤ 45 min after gate 3 ends. Send the link as soon as it exists.

## Gate 5: Gate to CAD

**Entry:** the owner decided for a concept that PASSES gate 3.

**Checklist:** see SKILL.md. Everything below goes into `HANDOFF/`:
- `constants.json`: every dimension, clearance, spring and fastener the proofs used. Give each one its proved range, where a range was proved. The CAD lane puts them in one FeatureScript constants block and never re-derives them.
- `STATE.md` (≤ 2 KB) contains:
  - the concept;
  - the decision ids;
  - the constants file;
  - the PROOFS path;
  - the acceptance list: each gate-3 check to re-run on the built export, with the same limit;
  - the open items (NOT decided);
  - the live pitfalls.
- `proofs.json` (the same file). The CAD lane re-runs it with `--stl <its export>`. A PASS on the built geometry is the CAD lane's own gate.

**Exit:** a CAD lane brief (CAD skill template) that points at `HANDOFF/STATE.md`.

## Gate 6: Feedback

**Entry:** a CAD lane reports a design problem, or a CAD check fails on a gate-3 rule.

**Classify:**
- **(a) Inside the proved envelope.** Move a constant within its proved range. The CAD lane does it and updates `constants.json`.
- **(b) Outside it.** Don't retry in CAD.
  1. Add the measured number as a check (a new proofs.json entry) or a rule.
  2. Re-run gate 3 on the CAD export.
  3. If it now fails, go to gate 4 with the evidence.

Log it as `REOPENED BY EVIDENCE: <decision id>` with the number.

**Stop rule:** a second CAD attempt at the same problem without a re-proof is not allowed.

## Gate 7: Decision log

The format is in `templates/DECISIONS.md`. It is written at gate 2 (paper rejections), gate 3 (proof rejections), gate 4 (owner decisions) and gate 6 (re-opens).
- Before asking anything, grep it. If the answer is there, use it and cite the id.
- Quote the owner's words. A decision with no quote is "RECOMMENDED (not owner-confirmed)".
