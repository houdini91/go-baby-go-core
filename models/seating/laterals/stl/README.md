# Side pads r5c: print files (STL)

**The design is final; the STL files come later** (owner decision). This folder will hold one STL per printed part, named
by part number, already in print orientation (on z = 0), as in `headrest/stl/` and `pommel/stl/`. Export them from the Onshape
Main version "V18 side pads r5c (short-arm parity)" (tabs "Side pads – Kit r5c" with the kit option "Test coupon", and
"Side pads – Carriers r5c"); do not hand-edit them. The padding tools are already in `../padding/` (`foam_template_part_2mm.stl`,
`foam_bevel_guide.stl`, `cover_template_part_2mm.stl`).

This table is the STL names list. `release/build.py --check` fails if a printed part number in the BOM
(`viewer/review_r5c/BOM_r5c.md`) has no row here, and warns about expected files that are not in this folder yet
(`--strict-stl` makes that a failure too). `{a,b}` expands to one file per choice.

| Part no. | Expected STL file(s) | Files |
|---|---|---|
| GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c | `GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c.stl` | 8 |
| GBG-SP-BT-r5c | `GBG-SP-BT-r5c.stl` | 1 |
| GBG-SP-BL-r5c | `GBG-SP-BL-r5c.stl` | 1 |
| GBG-SP-TS-r5c | `GBG-SP-TS-r5c.stl` | 1 |
| GBG-SP-TR-r5c | `GBG-SP-TR-r5c.stl` | 1 |
| GBG-SP-PC-r5c | `GBG-SP-PC-r5c.stl` | 1 |
| GBG-SP-DP-Dn-Tm-r5c | `GBG-SP-DP-{D0,D1,D2,D3}-{T0,T8A,T8B,T15A,T15B}-r5c.stl` | 20 |
| GBG-SP-PD-r5c | `GBG-SP-PD-r5c.stl` | 1 |
| GBG-SP-RG-r5c | `GBG-SP-RG-r5c.stl` | 1 |
| GBG-SP-WG-{L,R}-r5c | `GBG-SP-WG-{L,R}-r5c.stl` | 2 |
| GBG-SP-CPN-r5c (tool) | `coupon/GBG-SP-CPN-*-r5c.stl` (one file per coupon piece, named at the export) | - |
| GBG-SP-GA-r5 (tool) | `../../headrest/stl/tools/rod_cutting_gauge_{base,lid}.stl` (shared tool, lives with the headrest) | 2 |

These rows are the Concept A part list (straight push-in plug, two-part button + bolt with the C2 domed cap and its trim ring TR (no snap arms), one tell strip (the tell flag TF is gone, D-sp-022), pin caps;
the turn mechanism's catch CT, release shaft RD, release arm RA and rear key plug RK are gone). When the final latch changes the part list, change the BOM first, then this
table; the check tells you which rows are missing or stale.
