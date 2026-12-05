# Talking to the owner

The owner designs these add-ons for disabled toddlers, and volunteer chapters print them. They are **not a mechanical
engineer**. They decide by looking. What worked:
- the latch explainer: real CAD cuts, one dead end per card;
- the pinch-rule page: one idea, two readings, one recommendation;
- the r5c options page: A/B rendered from the real STLs.

What frustrated them:
- menus with no pick;
- long waits;
- "button on a ledge" mock-ups that didn't look like the product;
- jargon.

## Rules

1. **Plain words.** Write "the bolt slides sideways into a pocket in the wing", not "D1T bolt square to the wall". Explain a technical word once, in brackets, the first time it appears. Numbers are fine; give each one its meaning ("5.5 mm: a small fingertip can't get in").
2. **Recommendation first.** State it, give the reason, then the trade-off. Never send a list of options without a pick.
3. **One decision at a time.** One AskUserQuestion with one question and 2–4 options, the recommended one first and labelled "(Recommended)". Put context on the page, not in the question.
4. **Sketches from real geometry.** Use `section_svg.py` on the real export, label the child side and the parent side, and draw concept parts dashed and labelled "concept". Flat diagrams drawn from memory are hard for the owner to read, and they can be wrong. Use 3D renders of the real STLs (the r5c `options/` pipeline) when the question is about looks.
5. **Mock-ups must convince.** Use real meshes and real boolean cuts, rounded lips and smooth shading. Look at the close-ups before showing. "No cutting corners, I need to see how it can look." Label every approximate part.
6. **Show the current direction first.** Remove superseded designs from the page entirely: the owner found leftover old mounts confusing. A faint size ghost is the most that may remain.
7. **Don't make them wait.**
   - Say what you are doing and when the page will be ready.
   - Send the link as soon as it exists.
   - Run reviews, docs and proofs in parallel.
   - While a question is open, keep working on everything that doesn't depend on the answer.
   - Never block a whole session on one question.
8. **Honesty.**
   - "ESTIMATE" for hand models.
   - "UNDETERMINED" when a control was blind.
   - "approximate" for concept meshes.
   - Never round a FAIL into a pass. Never say "fixed in CAD" for something that failed on paper.
9. **Owner decisions are theirs.** Log them with their words (DECISIONS.md). Don't re-ask. Don't quietly change an approved design: list every deviation and get an OK.

## The decision page (build_page.py)

Order (the `templates/decision_page.json` skeleton follows it):
1. **Title + one line**: which add-on, which round, "sketches traced from the real CAD".
2. **What you're deciding**: two or three sentences.
3. **My recommendation**: the pick, a one-line headline, and 2–4 "why" bullets in owner terms.
4. **The problem, explained**: a short card per dead end or idea, each with one sketch. Use the latch explainer's structure: "the 15° turn makes a pinch", "the catch has almost nothing to push on", "kit off, the empty mouth is a finger trap"…
5. **Each option**: you see and do / the child touches / cost (CAD effort, parts, prints) / risk / sketches / the PROOFS table.
6. **Side by side**: a trade-off table with green / amber / red tags, at most 6 rows.
7. **When I'd pick differently**: the condition that would flip the recommendation (the pinch page's "if the pads are often fitted with the child seated…").
8. **The question**: exactly as AskUserQuestion will show it.

Publish it as a private artifact. Read the artifacts `guide` "pages" topic once per session before the first publish, then give the link.

## The explainer pattern (one rule, one idea)

Use an explainer when the decision hinges on what a rule MEANS. The pinch-rule page is the model (`scratchpad/pinch_rule/index.html`):
1. What is happening: three small sketches of the motion (start / pushing / clicked in) with the measured gaps.
2. Why the numbers: the finger sizes (under 5 can't get in; 5–12 a fingertip fits and can be squeezed; over 12 fits but isn't trapped).
3. The two readings of the rule side by side: what each says, whether our design passes it, what a finger would feel, and what passing the stricter one would cost.
4. Why I recommend X: 3–4 bullets.
5. When I'd choose the other one.

Build it with `build_page.py`: sections only, no options, one question.

## AskUserQuestion form

```json
{"questions": [{"header": "Latch", "multiSelect": false,
  "question": "Which latch should the CAD lane build for the side-pad mount?",
  "options": [
    {"label": "A: straight push + sliding bolt (Recommended)", "description": "One slider, one spring, no turn. Every proof passes; nothing near the child moves."},
    {"label": "B: keep the turn, bolt in the bulge", "description": "Keeps more of today's CAD, but the side teeth stay 1.56x (FAIL) and the kit-off cap is needed."}]}]}
```
`build_page.py` writes exactly this as `<out>.question.json`. The header is at most 12 characters.
