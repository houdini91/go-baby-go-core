# r5c X state (lane 44, 2026-11-27) - STOPPED at gate 3: option B (D-sp-019) fails R1.5 at rise 1.6 / 2.5 / 3.0; no build, no push, no export
git: HEAD = lane 44 commit. FS git = fs39d + flag lowered 2.0 (D-sp-017; NOT built). FS1 = fs37d, PS1 mv 9a607e8a, 47 parts, assemblies
untouched. Scratch kept: SFS c692bf78 / SPS ea4d3727 (fs39d). No browser step ran (no sign-in check needed).
## Lane 44 (l44/progress.txt, l44/stub44.fs; DECISIONS D-sp-019 lane 44 = REOPENED BY EVIDENCE)
- skinCutterRise: whole finished skin raised delta x smoothstep(t' -24 -> -19.5) along +d' (one extruded cutter, spline in the zone).
- delta 1.6: 7 rear-zone edges sharp (rear strip 1.3-1.4 < 1.85 set-back). 2.5 / 3.0: strip 2.3 / 2.8 yet 5 still sharp (batch, per half,
  ladder all fail): roll x raised-skin corners (d' 19.4-20.5, t' -21.1..-22, z ~207 / ~302, a 87-95) + the rear strip chain.
- Step: 0 at t' <= -24, max +0.70 / +1.33 / +1.66 at t' -19.7 (B is proud near the rear on the x side too).
- Control delta 0 (same code): RED (lane 41's corner set, 7). x-plane x loft edges t' -33/-29 (a 53-56) sharp in ALL runs incl. control.
## Next (owner via lead; design gate 3, not CAD)
1. Owner/lead: B as decided cannot meet R1.5. Options: fix the roll x skin corner itself (end the loft roll before the crease zone / cut
   ball vertex blend at the 2 rear corners: untested, ~2 MCP calls), keep A (FS1, proud), or C (4 sharp, breaks R1.5).
2. Before any flush build: check the x-plane x loft edges (t' -33/-29) in a real scratch build (stub has no arm).
## Deviations to record at build: nose 3.9 d', tell strip 4.0, front press ~12.8 N (D-sp-016), flag lowered 2.0 (D-sp-017).
## Pitfalls
- ANY notice drops the MCP console (all l44 calls notice-free).
- Per-edge loops skip edges re-created by neighbours: re-scan with fresh queries.
- Stub nose edges (t' -42.4, -42) fail without the arm: ignore.
API: MCP 1610 -> 1565 (45 of 60: 5 test_feature + 3 usage); browser 0 calls, no 429.
