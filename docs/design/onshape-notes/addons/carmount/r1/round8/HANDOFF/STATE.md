# carmount: DESIGN → CAD handoff (rewritten 2026-12-05 for ROUND 12, D-cm-050 + D-cm-051)
**Concept.** Runner + Spine:
- 45° rail, drop-and-slide, push back to the stack stop;
- 0 / +25;
- 2 captive M6 per side in snug Ø18.4 pockets;
- windows, T key + tilt-coded tongue;
- layers 11 / 25 / 44 (the 25 is 25·cos tilt thick).

**Where things are.**
- Constants: `round8/HANDOFF/constants.json` (round 12, sourced).
- Proofs: `round12/NOTE.md` + `round12/proofs12.json`.
- Look: `round12/img/`. Order: `round12/ASSEMBLY.md`. BOM: `round12/BOM.md`.

## NOT ready for CAD (gate 5 OPEN)
- **BLOCKER (owner decision).** The x-axis bore (Ø6.16, y −17.77, z 7.33–14.8; likely the pommel rod) sits 0.93 mm above the channel roof, and the −8.4 lock pocket breaks into it. No two-bolt layout clears it (`work/lockscan12.py`).
- **Chair lips 45° (12/18/6):** 1.07× teeth-only. The rail's straight top is an unsupported print ledge. Fix: the 45°-full variant (24 top): 2.20× and the coupon prints.
- **Loose +25 front bolt:** 1.54×.
- **Pan over the nose at +25:** 1.31× (real STL, conservative).
- **Small car:** chin root at 0° is 0.21× (the round-8 model was wrong); tacks fail; 15° chin 1.75× on the −33.4 pocket.
- **30° rear tack:** no floor under −58.4.
- **Inner-face nut pockets:** a trap even with the nuts in.
- **Pinch:** drop 8,794 mm²; stack 228 mm².
- **Car body (ESTIMATE):** in the small car and the Dune at 15/30° the chair back enters the rear wall by 6–10 mm.
- **Print:** runner ledge + spool-well roof; key patches; chair channel roof 18.8 bridge.
- **Edge audit** UNDETERMINED on concept meshes.

## Passed (red controls)
- lock bearing 2.37 / 2.95 / 2.09;
- rear tooth moment 2.64;
- punching 2.08–2.72;
- teeth hold;
- ligaments (apart from the bore);
- stop exactly at 0 / +25 at every tilt;
- tilt code (wrong key ≥ 1 mm short);
- M5 back lock removed;
- ahead; clash (the T key now fits);
- windows (band 3.1×, traps);
- chair Ø13 traps;
- lock bores with the nuts in;
- spool print.

## Acceptance (re-run on the export)
`round12/work/proofs12.py` checks, each with its control. Use binary-mm STL. Seat probes need the seat plane as a fixed part. Use cropped/decimated meshes for pinch.py, or trimesh hits its MemoryError.

## Feedback rule
A design problem goes back to gate 3, not into CAD retries.
