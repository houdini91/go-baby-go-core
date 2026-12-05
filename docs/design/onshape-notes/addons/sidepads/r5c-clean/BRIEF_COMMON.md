# r5c-clean: shared brief (owner decision D-sp-021, 2026-11-28)
Product: GoBabyGo side pad that clicks onto the chair wing tip (plug + collar into a stadium mouth; a sliding bolt locks; button releases). Read the skill
docs/agents/skills/gobabygo-design-cycle/SKILL.md (gate 3 rules: negative controls, UNDETERMINED != PASS, label approximations) and
docs/design/onshape-notes/addons/sidepads/DECISIONS.md (D-sp-021 at the end is the decision; it overrides D-sp-019/020).
Background: docs/design/onshape-notes/addons/sidepads/r5c-flush-oval/PROBLEM.md (geometry numbers, frame r5c_S: d' across tip + parent, t' into wing, z up;
collar rear t' -20.0, wing leading face t' -14.3..-14.8, NECK 5.5; button 12x24 on 37 deg facet; bolt 8x27).
Owner page with screenshots: docs/design/onshape-notes/addons/sidepads/r5c-clean/page/index.html, shot.png, shot2.png.
Owner screenshots: <screenshot> (2026-11-26 22-35-41, 22-36-28, 22-38-12, 2026-11-28 20-17-44, 20-20-54). Onshape currently shows build fs37d.
STLs (ASCII, METRES, export ps1d lane 30, a bit older than fs37d - say so where it matters):
  <worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl ; FS source <worktree:r5c-x>/models/seating/laterals/featurescript/gbg_sidepad_r5c.fs (READ ONLY).
Python with trimesh/manifold3d/scipy/shapely: models/seating/laterals/viewer/.venv/bin/python. Tools: docs/agents/skills/gobabygo-design-cycle/scripts/.
HARD LIMITS: no Onshape, no MCP, no browser, no git commits, nothing in the repos/worktrees is modified. Write only in your own folder.
Owner rules (still binding): R>=1.5 finger edges, |x|<=165, nothing on child-side face (D3b=0), print without supports, one spring type (Lee CI 012EG 13 M),
stock screws/real nuts, PINCH-5 for every moving gap EXCEPT the collar-to-wing seam (D-sp-021). Owner wants: one piece look, clean, no odd surfaces.
Owner is not an engineer: plain words. Never claim more than you measured; write ESTIMATE / APPROXIMATE / UNDETERMINED.
Time box: 60 min wall. Finish with a <=1 page summary at the top of your main output file.
