# <The problem in 6 words>: GoBabyGo <add-on>, round <N>

<!-- Gate 1. Fill every section. Each dead end gets the NUMBER that killed it. Keep it under ~2 pages.
     Model: scratchpad latch_rethink/PROBLEM.md (r5c). Path: docs/design/onshape-notes/addons/<addon>/<round>/PROBLEM.md -->

## What the product is
GoBabyGo modifies ride-on toy cars for disabled toddlers (ages 2–5). The seat is 3D-printed; volunteer chapters print it.
<One paragraph, plain words: what this add-on is, where it sits on the chair, what the child and the parent do with it.>

## Current design
- <part>: <what it does, one line, with the key dimension>
- Connect: <how the parent fits it> / Release: <how it comes off>

## The job (with numbers)
- Loads: <e.g. 300 N at the pad, any direction; a reprintable part (fuse, 348 N) gives first>
- Users: children 2–5 on THIS chair (seat 250 × 175); <body landmarks that matter: knees, groin keep-low zone, head>
- Operation: one-hand blind connect with a click; press 8–12 N; a visible not-latched tell
- Envelope: kit |x| ≤ 165; nothing on the child-side face; nothing behind the back below z 260; <add-on specific>

## Why it's stuck (dead ends, measured)
1. **<dead end>**: <what fails> — <the number> (<which check / lane measured it>)
2. ...

## Decisions already made (from DECISIONS.md; CLOSED = constraints, not questions)
- D-<id> <decision> (<date>, "<owner's words>")

## Hard rules (binding)
<Paste the rule block from docs/agents/skills/gobabygo-design-cycle/references/rules.md: the measured table + the paper rules.
 Delete only rules that cannot apply to this add-on, and say why.>

## Where the real files are (READ-ONLY)
- Latest export: <dir> (ASCII STL in METRES), = <Part Studio> mv <8>
- Frame: <r5c_S (d' across the tip, + = parent side; t' into the wing; z up) | world>
- CAD state: <cad dir>/STATE.md; FS: <path> (read only)
- Previous rounds / pages: <links>
- Python: GBG_PY=<venv>; tools: docs/agents/skills/gobabygo-design-cycle/scripts/

## Out of scope
- <what this round does NOT decide>
