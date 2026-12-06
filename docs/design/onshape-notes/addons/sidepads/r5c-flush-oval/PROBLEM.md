# Flush collar, oval button, top bump: GoBabyGo side pads, round r5c-flush-oval

## What the product is
GoBabyGo modifies ride-on toy cars for disabled toddlers (2-5). The seat is 3D-printed (PETG, Bambu P1S). The side pad clicks onto
the chair's wing tip: its carrier ends in a plug + collar that is pushed straight into a stadium "exhaust" mouth on the wing's
leading edge; a sliding bolt locks it; a button on the collar's angled parent-side patch releases it. Pads go on before the child sits.

## Current design (r5c X, export cad/stl = PS1 ps1d, lane 30; FS lanes 31-35 not exported)
- Collar: plug stadium + 4.5 (COL_W), rear plane t' ~ -20.0 = 5.5 (NECK) in front of the wing's leading face (t' -14.3..-14.8).
- Button: rectangular cap 14 (t' -29..-15) x 27 (z 230.5..257.5) on the 37 deg facet (d' 19.5); 3 webs (z 230.8-234.8 / 242-246 /
  253.2-257.2) in slots t' -15..-5 to a tip block that captures the 8 x 27 bolt foot; 2 snap arms; orange tell strip; tell flag
  on the collar top (lane 33). Press 10.02 N worst mu 0.2, return >= 2.49, re-latch 2.65, insert 14.90 (l28/captured_LB2137.log).
- Connect: straight push along +t'. Release: press the button (-d' 8.9 stroke), pull.

## The job (owner feedback 2026-11-26, from the review assembly + 3 screenshots in page/sketches/)
A (TOP priority) Flush: the collar must read as one continuous surface with the wing from the parent side, the front, a standing
  3/4 view and up close: no stand-off, no proud flange, no shadow gap, no "small wings". Owner idea: "like for the pommel, a nice round
  groove for the arm to rest in ... merge the shapes, better flow" + "looks like something supposed to be there, but not affect the
  shape of the wing". Wing silhouette unchanged; D3b = 0; wing >= 1.3x first-gives; kit-off finished, no trap; no support.
B Oval button: back to the r5b 12 x 24 stadium, square push, thumb scoop, flush, on the angled patch, driving the same bolt;
  no dark slots visible from the owner's viewpoint. Press <= 12 N mu 0.2 (centre and ends), >= 8 N; return >= 1.5; re-latch;
  insert <= 25; slots < 5; captive; print flat; R >= 1.5; |x| <= 165; plug >= today's strength; tells work.
C Top bump: identify it ("if it's functional leave it, if not remove it").

## Measured today (S frame, left side, this study's work/look.py, xw.py, sect.py, bump.py on cad/stl)
- Neck: collar rear t' -20.0, wing leading face t' -14.3 -> 5.5 axial; seated min gap 5.51 (l28/pinch_push_ps1b.log); smallest visible gap 1.65 (lead).
- Parent view (world x): collar rear edge 162.3-162.4 vs wing face 161.45-161.6 -> collar PROUD 0.8-0.9 mm; neck floor (plug) x 156.1-159.7 = 2-5 mm below.
- "Small wings": collar ring stands 6.0 above the plug top (z 305.9 vs 299.9, t' -24..-20) and ~5 below at the bottom (205.3 vs ~210), each with a flat rear face 5.5 off the wing.
- Wing parent outline d' 27.0 general, 31.9 over the bolt bulge (t' -10..+20, z 224-262): bulge +4.9 mm.

## Dead ends (measured)
- Collar touching the wing (no neck): closes to < 1 mm on the push -> PINCH-5 FAIL (lane 20; the reason for NECK 5.5).
- Cap plate over the web slots (lane 29): 3 dark notches remain at the wing edge; PLATE now false.
- Turn-in latch, catch, rocker: see DECISIONS.md D-sp-009.

## Decisions already made: ../DECISIONS.md (CLOSED: D-sp-003..011; pinch 5 mm; facet button; straight push + bolt; bulge; mount X)

## Hard rules: docs/agents/skills/gobabygo-design-cycle/references/rules.md (all apply; PINCH-5, PROBE-CLOSE, TRAP-KITOFF, PRESS, RETURN,
RELATCH, INSERT, STR-*, PRINT-*, XMAX, R1.5, D3b, look rules).

## Files (READ-ONLY)
- STLs: <worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl (ASCII, METRES), frame r5c_S (d' across the tip, + parent; t' into the wing; z up).
- FS: <worktree:r5c-x>/models/seating/laterals/featurescript/gbg_sidepad_r5c.fs (consts ~1818-1925). Logs: review_r5c/cad/l26..l35.
- Python: models/seating/laterals/viewer/.venv/bin/python. Tools: docs/agents/skills/gobabygo-design-cycle/scripts/.

## Out of scope
Latch mechanism change (CLOSED), spring type, arm route, pin stowage, R1.5 rim fixes of lane 35 (CAD lane owns them).
