## Filament and strength zones per part

All parts are PETG on a Bambu P1S (BOM). Orientation and supports: the table above (PRINT_GUIDE).

| Part | Filament | 6 perimeters + 100 % infill modifier (PRINT_GUIDE) |
|---|---|---|
| WG wing reprint | PETG, chair colour | the bolt pocket in the parent-side bulge (socket wall t' -2..10, z 228-260) |
| AR carrier | PETG, chair colour | the whole plug (throat to rear), the arm root (first 15 mm), the tenon (keep it as specified: it is the designed weak point) |
| BT button | **PETG, charcoal** (contrasting; BOM) | none |
| BL bolt, TR trim ring | PETG, chair colour | none |
| TS tell strip | **PETG, orange** (about 1 g per strip) | none |
| PC pin cap | PETG, chair colour | none |
| DP depth piece, PD pad shell, RG clip ring | PETG | none |
| CPN coupon | as the kit part it copies (chair colour; tells orange) | as the kit part |

The rod cutting gauge is shared with the headrest and printed from its files:

| Part | Orientation | Supports | Notes |
|---|---|---|---|
| GA rod cutting gauge v2 (base + lid) | flat side on the bed, as exported | none | `headrest/generator/rod_cutting_gauge.py`; 3 walls, 15 % infill, 4 / 3 top / bottom (headrest PRINT_GUIDE §4) |

**Real slices:** walls / infill / top-bottom / time / grams per part from Bambu Studio on the final STLs, as in the headrest
PRINT_GUIDE §4. **Not sliced yet (a known gap, not an omission):** the owner decided the STL files come after this release, so the
real times and grams are written into PRINT_GUIDE §4 and here at the first slice of the STLs exported from Main "V17 side pads r5c".

STL files by part number: `stl/README.md`.
