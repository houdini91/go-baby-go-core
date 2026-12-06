# review2 proofs (2026-12-02)

Python: `PY=models/seating/laterals/viewer/.venv/bin/python` (plain python3 for fit/tip). Run from this folder.
Skill tools: `S=docs/agents/skills/gobabygo-design-cycle/scripts`. **Car numbers ESTIMATE; concept meshes APPROXIMATE.**

| check | command | log |
|---|---|---|
| fit / legroom, 13 cars × A/B × R2-A/R2-B × 0–30, controls C1–C4, wedge formula W1, stay W2 | `python3 fit_review2.py fit_review2.json` | `fit_review2.log`, `fit_review2.json` |
| tip 15° | `python3 tip_review2.py` | `tip_review2.log` |
| strength (PETG judged with explicit `*_hot` allowables; ignore the tool's extra "60 C" column for those rows) | `$PY $S/strength.py strength_review2.json` | `strength_review2.log` |
| concept meshes (wedges ×4 + rotated, rails offset −60/+75, foot bar, foot block, jaw + 2.0 rim) | `$PY make_meshes_r2.py` | `meshes/` |
| keying (assembly ×8) + print ×4 (+ square-channel and upright variants) | `./run_checks.sh` (first block) | `logs/asm_*.log`, `logs/print_*.log` |
| kit-off traps (corrected boxes: ≥ 14 mm air, cap box ends 12 inside the foot face) | `./run_traps.sh`; jaw: see run_checks.sh | `logs/trap_*.log` |

Notes:
- `probe.py trap` crashes (`column_inside`, empty broadcast) when a `--fixed` mesh lies entirely outside the box: list only the parts inside the box. A box with < 12 mm of air around the parts reports false 5.5–12 "regions" along its own faces (first runs read 36.8 / 22.5 / 21.0 FAIL; all box artefacts). Both are skill-tool TODOs.
- `logs/print_30_sq.log` control read "2 → 1" (shelf merged), so that run is UNDETERMINED by the rule; its 2 unsupported patches are the square channel ceilings (10 × 199.5 mm).
- Assembly control uses `--ctl-offset 0,0,-0.6` (into the rails); +z would just float the part.
