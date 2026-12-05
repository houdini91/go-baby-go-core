# <addon> round <N>: DESIGN → CAD handoff (YYYY-MM-DD HH:MM UTC)
<!-- Gate 5. <= 2 KB (wc -c). The CAD lane (skill gobabygo-onshape-cad) starts here, not in the design conversation. -->
Concept: <key> "<name>", owner decision D-<addon>-<NNN> ("<owner words>").
Proofs: <round dir>/concepts/<key>/PROOFS.md = PASS on export <dir> mv <8> (all controls red). Safety veto pass: OK <conditions>.
Constants: <round dir>/HANDOFF/constants.json (frozen; copy into ONE FS constants block; ranges = the proved envelope).
Approved look: <page / render path>. Deviations from the approved design: <none | list + D-ids>.

## Build (in order)
1. <feature>: <one line, the key constants by name>
2. ...

## Acceptance: re-run on the built export (same tools, same limits)
python docs/agents/skills/gobabygo-design-cycle/scripts/run_proofs.py <round dir>/HANDOFF/proofs.json --stl <new export>
Plus the CAD skill's checks (R1.5 edge probe, D3b, kit-sharp, |x|, arm rest).

## NOT decided (don't invent; ask through the design cycle)
- ...

## Feedback rule
A design problem found in CAD goes back to gate 3 (design cycle), not into CAD retries. Inside the proved range of a
constant: fix it and update constants.json. Outside: stop, report the number.

## Live pitfalls (<= 5)
- ...
