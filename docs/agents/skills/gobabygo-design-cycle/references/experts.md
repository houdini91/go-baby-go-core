# Gate 2: running the expert diverge round

The r5c latch rethink (25 Nov) is the model. It ran a mechanical expert and an industrial-design expert in parallel, each
with the same PROBLEM.md and the real STLs. Both came back in 20–30 min. They converged on the same root cause ("drop the
15° turn"), each with a recommendation, a runner-up and hand numbers. Their only fault was the timing: they came after three
CAD lanes instead of before them. The sources are in the session scratchpad `latch_rethink/mech/`, `latch_rethink/id/` and
`latch_rethink/page/`.

## The three roles

| role | owns | must deliver | must NOT |
|---|---|---|---|
| **Mechanical** | load paths, the latch or joint, springs, press/return, strength | `proposal.md`: ruled out first; A (recommended) + B (runner-up); load-path table; hand numbers (bearing mm², lever ratios, spring forces); "how it beats each dead end"; "what the proof / coupon must show" | draw the look; pick fasteners not in stock |
| **Industrial design / 3D modeller** | the look, the flow, the print orientation, the parent's hands, the child's touch | `proposal.md` (what the parent sees and does / what the child touches / where the parts live / print / cost / risks) + 2–5 sketches TRACED from real sections (`section_svg.py`), concept parts dashed | invent geometry without measuring the room first ("measured on STL copies"); show a menu without a pick |
| **Child-safety / ergonomics reviewer** | pinch, traps, edges, the child's body, misuse | `hazards.md`: each hazard → motion / opening / body part → the probe that tests it (tool, args, limit). Later a 10-min veto pass per shortlisted concept: VETO / OK / OK-with-conditions, each with the rule id | design; soften a rule (rules change only by owner decision) |

Two is the minimum: mech + ID. Add the safety reviewer whenever anything moves near the child or leaves an opening.

## How to run it

- Spawn all of them in ONE message: parallel `Agent` calls (`subagent_type` general-purpose), each with `templates/expert_brief.md` filled with its role block.
- Each brief states READ-ONLY:
  - no git writes and no worktree edits;
  - no Onshape and no Onshape MCP;
  - write only under `experts/<role>/`;
  - copy STLs to `experts/<role>/work/` before any mesh surgery.
- Give each expert:
  - PROBLEM.md (its path);
  - the STL dir and frame;
  - the venv (`GBG_PY`, or the core viewer `.venv` for shapely);
  - this skill's `scripts/` (they may call `section_svg.py`, `forces.py`, `strength.py` for quick numbers);
  - the DECISIONS.md CLOSED list.
- Give them the time-box: 25 min of work, then report whatever they have. Tell them a null result ("nothing fits because X, measured Y") is a good result.
- Don't hand them your favourite answer. Hand them the problem and the dead ends with their numbers.

## Merging (the lead, ≤ 10 min)

1. Put the proposals side by side. Where both name the same root cause, say so: that is the strongest signal you will get.
2. Shortlist **at most 2 concepts**. For each one, write:
   - one paragraph (in the owner's terms);
   - the expert hand numbers;
   - the proofs it needs, each as a `proofs.json` entry with its limit;
   - the safety reviewer's probes that apply.
3. Reject the rest on paper. Each gets one line in DECISIONS.md: `REJECTED (paper): <concept> — <reason with a number>`.
4. Disagreements between the experts become proof questions, not opinions. Example: the ID expert's 6.5 mm stand-off with a TPU boot against the reviewers' 12 mm. That is a pinch run and a probe run, then an owner question if the rule itself is in doubt.

## After gate 3

The safety reviewer's veto pass reads `concepts/<key>/PROOFS.md` and the concept paragraph. Its output goes on the decision
page as "Safety review: OK / OK with conditions (…)". A VETO sends the concept back to gate 2, or to the owner when it hinges
on how a rule should be read (the pinch-rule explainer is the example).
