# r5c-clean HANDOFF state (lane S, 2026-11-28): BLOCKED, gate 3 FAIL
Concept: D-sp-021 flush collar + one 15x32 oval. Proofs: concepts/S/PROOFS.md. Constants (NOT frozen): HANDOFF/constants.json. Render input: concepts/S/dims.json.
## Ready for CAD once the button is decided (seam part)
- NECK 5.5 -> SEAM 0.40. The rear trim copies the wing face levels (-14.3 / -13.8) minus 0.40.
- Collar rear section = the wing section at t' -13.5 (all sides). Drop COL_W / COL_DL.
- Wing LIP_RS -> one R1.5. Wing leading corner R1.5 along the collar span; collar rear edge R1.5.
## Blocked
- Button forces: 0 of 36 layouts pass with one Lee spring. 2 springs give press 13.5 > 12. The 37 deg face makes it 19.6-25.8 N.
- Re-latch 1.498 < 1.5 in every run. This is today's bolt and spring.
- Travel 6-8 is impossible with the 8.0 bolt engagement (release 8.3 / stop 8.9).
## Owner / lead must decide
1. The seam look: an even soft V (1.9 mm parent, 3.4 mm elsewhere), not a hairline.
2. The button route: (a) flush oval with an angled push (needs a new guide base + re-proof), or (b) a square facet patch (lines come back).
3. Travel 8.9 vs a 7.4 engagement.
4. The tell move.
## Acceptance checks for CAD (re-run on the built export)
- seam 0.35-0.45 measured all round
- forces.py with the built contacts
- pinch.py with the overtravel control (seam exempt, report its numbers)
- probe.py close / trap
- R1.5 edge probe at the seam ends
- D3b = 0; |x| <= 165
- strength stall
- printcheck of the button
