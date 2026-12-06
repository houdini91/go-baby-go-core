---
name: gobabygo-design-cycle
description: "GoBabyGo add-on DESIGN phase: from an idea to a CAD-ready, owner-approved design through seven gates (brief, parallel expert diverge, fast local concept proofs, owner decision page, CAD-ready gate, feedback loop, decision log). Use whenever the GoBabyGo chair (GbG_chair_forth) add-ons need design or concept work: side pads / laterals, headrest, pommel, wing mounts, latches, buttons, locks, clips, joints, a new option or mechanism, \"rethink X\", \"how should X work\", an expert or safety review of a concept, a feasibility / fit / force / strength / pinch / printability check BEFORE CAD, an explainer or decision page for the owner, or logging an owner decision. Also use when a CAD lane finds a design problem (it comes back here, not into CAD retries). The CAD build itself (FeatureScript, Onshape, export) is the gobabygo-onshape-cad skill; this one ends with a clean handoff into it."
---

# GoBabyGo design cycle

**Why this exists.** The Nov 2026 retro measured about 10 agent-hours lost to latch concepts that failed late, inside Onshape:
turn-in → rocker → bar → angled patch → two-part. Each one died on a number that a 5–20 min local check could have
produced on day one:
- the notch area (14 mm² against the 31 needed);
- a rocker with 0 collision-free layouts;
- a 1,460 mm² pinch from the 15° turn;
- a 7.7 mm kit-off trap.

What worked:
- a plain-language explainer with sketches traced from real CAD cuts;
- three expert proposals written in parallel;
- lane 26's 26-minute local sweep before the build;
- one recommendation, put to the owner as one question.

This skill turns that into gates. `SK=docs/agents/skills/gobabygo-design-cycle`.

Read only what the current gate needs:
- `references/gates.md`: the gate checklists, the artifacts and the exit criteria. Also maps each latch failure to the gate that would have caught it.
- `references/rules.md`: the binding owner rules and which check measures each one. The machine-readable copy is `scripts/rules.json`.
- `references/experts.md`: how to run the diverge round (the roles, read-only, parallel) and how to merge the results.
- `references/owner-comms.md`: how to talk to the owner, the decision-page anatomy, the explainer pattern and the AskUserQuestion form.
- `scripts/README.md`: each tool's source, usage and smoke-test result.
- `templates/`: PROBLEM.md, the expert briefs, decision_page.json, DECISIONS.md, proofs.json, constants.json and STATE_handoff.md.

## The cycle

```
1 BRIEF ──► 2 DIVERGE ──► 3 PROVE ──► 4 CONVERGE ──► 5 GATE TO CAD ──► gobabygo-onshape-cad
 PROBLEM.md   3 experts     local,      lead picks;     all PASS, owner       │
 + rules      in parallel   ≤20 min     decision page   decided, constants    │
 + DECISIONS  (read-only)   per search  + 1 question    frozen, STATE.md      │
                               ▲                                              │
                               └──────── 6 FEEDBACK: CAD finds a problem ◄────┘
 7 DECISIONS.md is read at gate 1 and written at gates 3, 4 and 6. A logged decision is never re-asked.
```

**Where the work lives (durable, never only in the scratchpad).** Use `docs/design/onshape-notes/addons/<addon>/<round>/`:
`PROBLEM.md`, `experts/<role>/`, `concepts/<key>/`, `page/` and `HANDOFF/`. The log is `docs/design/onshape-notes/addons/<addon>/DECISIONS.md`.
The scratchpad gets wiped on resets, and a whole page was lost that way once. Repos and worktrees are read-only to this
skill: STLs are read from the latest export, and nothing is committed.

## Gate 1: Brief (≤ 20 min)

1. Read the add-on's `DECISIONS.md` first. Anything marked CLOSED is a constraint, not a question.
2. Write `PROBLEM.md` from `templates/PROBLEM.md`:
   - what the product is, in plain words;
   - the current design;
   - the job, with numbers (loads, ages 2–5, press 8–12 N, envelope);
   - the dead ends so far, each with its measured number;
   - the hard rules: paste the rule block from `references/rules.md`;
   - the real files: STL dir, frame, and units (ASCII STL in **metres**);
   - what is out of scope.
3. Exit: you can state the problem in three lines, and every binding rule has a number or a named check.

## Gate 2: Diverge (parallel, read-only, ≤ 30 min wall)

Spawn **three agents in one message** with `templates/expert_brief.md`. Every role is READ-ONLY: no git, no Onshape, no MCP, and writing only in its own `experts/<role>/` folder.
- **Mechanical**: load paths, the latch or joint, hand numbers. Each proposal says which proof would kill it.
- **Industrial design / 3D modeller**: the look (one flowing piece, no ledges, few lines), the print orientation, the parent's hands and the child's touch. Its sketches are traced from real sections (`section_svg.py`).
- **Child-safety / ergonomics reviewer**: a hazard map from the brief: pinch motions, kit-off openings, edges, the child's body (knees, groin keep-low zone, head), misuse such as a parent forcing the button while the child leans. It names the probes and limits that gate 3 must run. After the shortlist it makes a 10-min veto pass.

Each expert returns `proposal.md` (≤ 1 page) with:
- what it rules out first;
- one or two concepts with a recommended pick;
- the hand numbers;
- "what the proof must show".

The lead merges them into a shortlist of **at most 2 concepts** (`references/experts.md`).

## Gate 3: Prove, locally and fast (each search ≤ 20 min)

Every shortlisted concept passes ALL six proof kinds before it can reach the owner as a recommendation, and before CAD. Add the probe when the concept leaves an opening with the kit off.

| kind | tool | what it proves | known result it reproduces |
|---|---|---|---|
| fit | `fit2d.py` + concept module | packaging in the REAL room (section of the STL), every pose of the stroke | lane 22 rocker: 0 fits; control 394 (6.6 min) |
| forces | `forces.py` + spec | press / return / insertion / re-latch, one spring type, solid margin | lane 26 final: 8.20/10.02/6.94 N … exact |
| strength | `strength.py` + JSON | bearing / shear / bending vs fuse rules (≥ 2× 348 N latch, wing ≥ 1.3×) | mech proposal 3.3× fuse; l26 stall 7.7/7.0/6.0 MPa |
| pinch | `pinch.py` | no finger gap closes through 5 mm along connect / release (push or turn) | lane 20: 8cb5 1,329 mm² FAIL (1,316 here) |
| probe | `probe.py close / trap` | a 5.5 probe in a closing space; kit-off traps (5.5–12 wide, ≥ 10 deep) | lane 33 NC: 6,642 centres (trap: see TODO) |
| assembly | `assembly.py` | each part gets in along its path (flex zones apart) | lane 30 §4: 0.000 PASS; control 45.947 |
| print | `printcheck.py` | stated orientation: unsupported faces, bridges ≤ 11, overhang | lane 30 §8: button 36.0 mm² / 1 unsupported |

Run them together with `python $SK/scripts/run_proofs.py concepts/<key>/proofs.json --stl <export dir>`. It runs the checks in parallel and writes `PROOFS.md` and `PROOFS.json`.

Rules of the gate:
- **Every check runs its negative control.** A control that does not come back red means a blind instrument, so the check is **UNDETERMINED**. That is not a pass.
- A missing mesh or a crash means "could not look". It is never a pass.
- **Time-box: 20 min per search** (`GBG_TIMEBOX_MIN`). Stop at once when the control run finds zero (fit2d runs the control first). Report the null result with its numbers: a dead concept is a result.
- **Kill early.** Some first FAIL can't be fixed by a parameter inside the owner rules. When that happens, drop the concept, log `REJECTED` in DECISIONS.md with the number, and move to the next one. Never carry a FAIL to the owner as "we'll fix it in CAD".
- New parts that are not in CAD yet get a quick concept mesh (manifold3d extrusions of the sketch). Label it approximate everywhere it appears. Hand models (rockers, cams) are marked ESTIMATE.
- Run the safety reviewer's veto pass alongside the proofs, not after them.
- Python: `run_proofs.py` picks a venv with trimesh, manifold3d and scipy (plus shapely for fit2d). It looks at `GBG_PY` first, then the core viewer `.venv`, then the session `l10venv`.

## Gate 4: Converge: recommend, explain, ask ONE question

1. The lead picks one concept. Never send a menu without a pick.
2. Build the page:
   - sketches: `section_svg.py` (real cuts; concept parts dashed);
   - the page itself: `build_page.py page.json page/index.html`.
   The page anatomy and tone are in `references/owner-comms.md`. Each option shows: you see and do / the child touches / cost / risk / proofs.
3. A rule the owner must interpret gets an explainer page first. The pinch rule (5 mm vs 5/12 mm) is the model: one idea, simple sketches, the two readings side by side, a recommendation and when you'd choose otherwise.
4. Publish it as a private artifact (read the `guide` pages topic first), and give the link.
5. Ask with **AskUserQuestion**, using `page/index.html.question.json`:
   - one question;
   - the recommended option first, labelled "(Recommended)";
   - 2–4 options.
6. Log the answer in DECISIONS.md at once, with the owner's own words.
7. While waiting, keep working on independent things. Never sit idle on a question.

## Gate 5: Gate to CAD (all boxes, or no CAD lane)

- [ ] `PROOFS.md` verdict PASS for the chosen concept, with every control red, re-run on the latest export.
- [ ] The owner decided (DECISIONS.md entry, quoted) and the safety veto pass is clean.
- [ ] Parameters frozen in `HANDOFF/constants.json` (`templates/constants.json`). The CAD lane copies them and never re-derives them.
- [ ] Every deviation from the approved design is listed and OK'd.
- [ ] `HANDOFF/STATE.md` (`templates/STATE_handoff.md`, ≤ 2 KB) lists:
  - the concept, the constants file and the proofs;
  - the acceptance checks the CAD lane must re-run on the built export, with the same tools and limits;
  - what is NOT decided.
- [ ] Hand off to **gobabygo-onshape-cad**. Its brief points at HANDOFF/STATE.md, not at this conversation.

## Gate 6: Feedback, when CAD finds a problem

A CAD lane that finds a design problem stops and reports. Don't make ad-hoc CAD retries. Classify the problem:
- **Inside the proved envelope** (a constant moves within its proved range): CAD fixes it and logs the new value.
- **Anything else** (a new interference, a force or strength number outside its limit, a rule that can't be met): go back to **gate 3**.
  1. Add the CAD-measured number as a check or a rule.
  2. Re-prove the concept on the new export.
  3. If it now fails, go to gate 4 with the evidence.
  Log it in DECISIONS.md as `REOPENED BY EVIDENCE`.
Two CAD attempts at the same problem without a re-proof is the latch pattern again. Stop.

## Gate 7: Decision log (DECISIONS.md, `templates/DECISIONS.md`)

One entry per decision. Each entry records:
- an id;
- the date;
- the question as asked;
- the answer, with the owner's own words quoted;
- the status: CLOSED, OPEN, REJECTED or REOPENED BY EVIDENCE;
- the evidence links (the page, PROOFS);
- what it rules out.

Read it at gate 1. Never re-ask a CLOSED item. Re-open one only with new evidence, and say so in the question.
Accepted deviations live here too (for r5c: L-LO arm rest 9.1 mm, wobble ~0.9 mm at 60 mm, 60 °C below the fuse).

## Owner communication (short form; full rules in `references/owner-comms.md`)

- The owner is not a mechanical engineer. Use plain words, explain any term once, and show sketches from real geometry.
- Lead with the recommendation, then the reason, then the trade-off. One decision at a time.
- They are frustrated by long waits. Give an ETA, ship the page early, and run independent work in parallel. While a question is open, keep doing everything that doesn't depend on the answer. The decision itself stays theirs.
- Never claim more than the check measured. Write ESTIMATE, UNDETERMINED or "approximate" where they apply.
