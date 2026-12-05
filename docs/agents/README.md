# Agent setup for the GoBabyGo chair add-ons

How Claude Code agents have run this project, and what LEOS needs on homebase to keep doing it. The project handover itself
is [`../HANDOVER-LEOS.md`](../HANDOVER-LEOS.md).

## What is here
| Path | What |
|---|---|
| `skills/gobabygo-design-cycle/` | The DESIGN phase skill: idea -> owner-approved, CAD-ready design through seven gates (brief, parallel expert diverge, local concept proofs, owner decision page, CAD-ready gate 5, feedback loop, decision log). Scripts: `run_proofs.py`, `fit2d.py`, `forces.py`, `strength.py`, `pinch.py`, `printcheck.py`, `build_page.py`; templates for PROBLEM.md, expert briefs, DECISIONS.md, the STATE handoff. |
| `skills/gobabygo-onshape-cad/` | The CAD lane skill: MCP-first FeatureScript inner loop, push + background regen wait, one export per milestone, local mesh checks, review-assembly protocol, STATE.md, API budget. `scripts/osh/` (governor, loopback receiver, browser helpers), `scripts/checks/` (mesh checks), `scripts/strength/`, `scripts/fs_modules.py` (split/join/compose the FS), `references/` (api-budget, checks, fast-architecture, mcp, onshape-rest, owner-rules), `templates/` (lane brief, reviewer brief, STATE.md, MCP stub feature). |
| `memory/` | The persistent notes the laptop agents loaded every session: owner preferences, design principles, quality gate, car fit, hardware rules, lane workflow, the Onshape project log. Read `MEMORY.md` first. |
| `process/perf_retro.md` | Timing retro (24-26 Nov 2026) that shaped the efficiency rules. |
| `process/onshape_tab_audit.md` | Read-only audit of the Onshape tabs (2026-11-26), with screenshots. Partly outdated by the V17 merge (tabs renamed and foldered). |
| `lane-briefs/` | Real lane and reviewer briefs, as examples next to the skill templates. |

Install the two skills where LEOS keeps Claude Code skills (for example `~/.claude/skills/<name>/`), or point lane briefs at
this folder. Placeholders used in the copies: `<scratchpad>` (a session temp dir), `<laptop-notes>` (now
`docs/design/onshape-notes/`), `<worktree:X>` (a lane worktree), `<repo>` (this repo's root), `<cache>`.

## Roles
- **Lead**: the one session that talks to Mikey. Plans, writes narrow briefs, dispatches 3-4 lanes in parallel, merges their
  results, decides everything that is not an owner-only choice, and reports finished results with a NEEDS YOU block (each
  item has a default).
- **Design lanes** (design-cycle skill): experts (ID / mechanical / safety) diverge in parallel, proofs run locally, the lead
  converges, a review page goes to Mikey, gate 5 freezes the constants in a `constants.json` before any CAD.
- **CAD lanes** (onshape-cad skill): one Onshape workspace writer at a time; MCP inner loop; one push and one export per
  milestone; checks with negative controls; STATE.md at every commit point.
- **Docs / merge-prep / reviewer / tooling lanes**: run in parallel with CAD, each in its own worktree.

## What LEOS needs on homebase
- **Onshape access**: Mikey signed in to Onshape in the Chrome profile the browser agent drives (the browser route for pushes,
  regens and STL export), and/or the **Onshape FeatureScript MCP** connected with Mikey's OAuth (inner loop and small pushes),
  or Onshape API keys if Mikey prefers them. Mikey types every credential himself. Mind the allocation (2,500 MCP requests/year;
  1,133 left on 2026-12-04) and route all browser REST through `scripts/osh/governor.py`.
- **Python 3.12 venv** with `trimesh`, `manifold3d`, `numpy`, `scipy`, `matplotlib`, `shapely`, `python-markdown` for the
  checks, proofs and the build pack. Point `GBG_VENV` / `GBG_PY` at it.
- **Headless Chrome** (`google-chrome --headless`) for renders, review pages and the build-pack PDFs; `pdfinfo`/`pdftoppm`
  (poppler) optional. **Node** for the helpers' self-tests.
- **gh** CLI logged in to GitHub with push access to `houdini91/go-baby-go-core`.
- Fresh STL exports from Onshape for anything mesh-based: the laptop's mesh folders (chair mesh, lane exports) were not moved.
  Set `GBG_STL_DIR`, `GBG_CHAIR_MESH` etc. to the new export folders.
- Optional: the claude.ai artifact tools (review pages are published as private artifacts for Mikey).

## Environment variables used by the scripts
`GBG_VENV`, `GBG_CORE_VENV`, `GBG_PY`, `GBG_SKILLS`, `GBG_REPO`, `GBG_SCRATCH`, `GBG_RESEARCH`, `GBG_STL_DIR`, `GBG_STL`,
`GBG_STL_L`, `GBG_NC_STL`, `GBG_CHAIR_MESH`, `GBG_PRINT_DIR`, `GBG_SHOTS_DIR`, `GBG_GOV_DIR` (default `~/.cache/gbg-onshape`),
`GBG_GOV_TEST_CLOCK`, `GBG_TIMEBOX_MIN`, `GBG_EXHAUST`, `GBG_D`. See `skills/gobabygo-onshape-cad/scripts/README.md`.
