# r5c X state (lane 61, 2026-12-01 ~15:15 UTC+2; KIT + CARRIERS BUILT; review asm ready)
git: laterals-r5c-x HEAD = l61 commit; FS unchanged since 0a7d62e (sha 25284a51). FS-kit 357b5d0c = fs61k (FS + ChairPS import of Wing PS mv 3abc695c + gbgChairImport tail; sha 49d181d0; specs 5 = expected outside FS1).
Branch sidepads-r5c-main w 172aae62: Wing PS eebd18e0 (7 parts) | Kit PS f02d3ff7 "Side pads – Kit r5c" 49 parts, kitErr empty, WARNING = Finish report | Carriers PS 1521b1bc 47 parts (8 carriers + 32 CF pins + 7 chair), kitErr empty.
REVIEW: "Side pads – Review r5c" https://cad.onshape.com/documents/3dffc9f60676d33d64824a88/w/172aae6225c9c035b9333e12/e/c2b7eb5bf55e7acf2ed5ffb8 (49 inst, L latched, R 70 out, all fixed).
Export: cad/stl_l61 (+carriers/). Checks: cad/l61/checks. Shots: cad/l61/shots.
API: MCP 1160 -> 1160. REST l61 48/60 (brief cap 55), STOP none, lock free. Loopback stopped.

## Next (in order)
1. Owner review of the r5c X review assembly + l61/shots.
2. Rib-front 4 edges R1 (t' -14.7): reachable kit-off/connecting, NOT under the ring -> needs an FS fix (R1.5) or an owner OK.
3. C2 button print: 2 unsupported down-faces (spans 4.9 / 2.3) -> coupon or tweak.
4. Kit-off assembly on the new branch; merge only with the owner's OK.

## Open owner decisions
- Ring 9.5 vs 5.5; snap arms removed (ring retains the button) = deviation.
- Arm rest seated gap 7.5-7.8 on all 8 carriers (closes through 12).

## Accepted deviations
- l57 list; press 13.20 N; wing lite (bulge top ~317, mouth R1.5 + 8 deg flare, rims R1.5); l60 pocket past the socket back.
- Bulge-crossing concave edges: GONE on the export (socket cut removes them).

## Live pitfalls
- featurescript REST is 4/h GLOBAL: a postPush right after l59/l60 got refused -> plan fsVar reads.
- Whole-PS insert of the Kit PS also brings its 7 imported chair parts: delete them (asm_inst.json / sidemap.py).
- Translation STLs are coarse: wl D3b 2.1 is a mesh artefact (latch_checks D3b vs stl_l54 = 0.0000).
