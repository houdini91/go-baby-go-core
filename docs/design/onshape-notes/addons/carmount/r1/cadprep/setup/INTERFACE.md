# Car mount: chair-base interface sheet (measured locally, 2026-12-04)

Machine-readable: `interface.json` (`sheet` = these values with sources; `unmeasurable`; plus the raw B-rep holes, planes, bores and ray profiles). Re-measure: `<venv>/python interface/measure_interface.py` (about 5 s, no Onshape calls).

**Sources**
- **BR** = `chair_mesh/chair_bodydetails.json`: the Onshape B-rep of the base (body `J/H`, capture microversion `caac6c51…`, 2025-11-17, Main V16 era). Exact planes, cylinders and cones, in metres.
- **MS** = mesh rays on `chair_mesh/chair_base.stl`.
- **DS** = design value from round 11 (`d11.py`) or D-cm-050. These are not measured; round 12 can change them.

**Units (checked).** The `chair_mesh/*.stl` files are **BINARY, in MILLIMETRES**, not ASCII metres (header bytes, bbox 184.3 × 213.1 × 166.4). Onshape exports such as `stl_l62/base.stl` are ASCII in metres. Every loader detects the units by bbox: largest extent < 5 means metres. The l62 base used by all the concept meshes equals chair_mesh within tessellation (max 0.85 mm, p99 0.46 mm).

## Frame and origin
| item | value | src |
|---|---|---|
| chair frame | mm, z up, **−y = front**, mirror about x = 0; side **L = x > 0**; underside z 0 | BR |
| concept frame | the same frame: the round 8–11 meshes are the l62 export × 1000 with no transform | build11.py |
| car frame | chair → car = `T @ Rx(θ) @ FLIP` (FLIP = 180° about z); car +y toward the dash; y 0 = the seat-back face; z 0 = the floor | build11.py (ESTIMATE shells) |
| kit pose contract | every kit part is in the chair frame, installed, with the chair at position 0 (runner top = chair underside = z 0, runner centre x ±45) | ONSHAPE_PLAN.md |

## Seat pan
| item | value | src |
|---|---|---|
| underside | plane **z 0**, box x ±92.1, y −90…110. Side bevels run from x ±79.7 at z 0 to ±90.4 at z 20 | BR |
| top | plane **z 20** | BR |
| thickness | **20.0**, solid z 0…20 across the runner band (x 35.6…54.4) except the holes and the x-axis bore below | BR + MS |
| flat top extent | **y −89.3 … 54.5** (plane box). In front: R4 front edge (axis x at y −86, z 16) to the front face y −90. Behind y 54.5: an **R40.71 fillet** (axis x, centre y 54.5, z 60.7) rises to the back wall. Top z at x 45: 21.1 at y 64, 23.1 at y 70, 26.2 at y 76, 32.7 at y 84 | BR, MS |
| front face | y −90, z 0…16 | BR |
| pommel recess | plane z 18.5 (1.5 deep), box x ±41.9, y −92.4…−31.4 | BR |
| pommel bores | Ø6.5 along y at x ±12, z 7, y −90…−33 | BR |
| front M3 row | x 0, y −45 / −60 / −75: Ø3.3 holes, nut pockets floor z 2.4 | BR |

## Existing holes the car mount touches
| item | value | src |
|---|---|---|
| 4 × M6 | **(±45, −33.43)** and **(±45, 54.45)**. Ø6.3, z 0…15, 1 mm chamfer to Ø8.3 at z 15…16. **Counterbore Ø20, 4 deep** (floor z 16, 1 mm 45° into the wall at z 16…17, wall z 17…19, top chamfer to Ø22 at z 19…20). At y 54.45 the top chamfer (r 11.32) runs into the R40.71 fillet | BR |
| centre M6 | (0, 34.45): Ø6.3 with a Ø30 counterbore, floor z 16 | BR |
| side M5 | along x, Ø5.3 at y −75.8 (z 10.1) and y 36.7 (z 10.7), from x ±59.4 outward: 5.0 mm outboard of the channel edge | BR |
| **x-axis bore** | **Ø6.16 at y −17.77, z 7.33…13.49, 45° teardrop roof to z 14.8, across the FULL width (x −86.3…86.4)**. It runs through both runner bands. Not in NOTES.md; purpose unknown (U3) | BR |

## Back
| item | value | src |
|---|---|---|
| rear face | **y = 110 + 0.0875 z** (5° recline), normal (0, 0.9962, −0.0872), box x ±59.9, z 0…149.4 | BR |
| child-side back face | y = 90 + 0.0875 z, box x ±80.1, z 57…149.4 (below z 57 is the pan fillet) | BR |
| back wall | **19.92** along the rear normal (x 0 and 15, z 57…146) | MS |
| top / lap | base top z 166.43; lap step plane z 149.43; M3 joint pins z 151.4 / 164.4; back M3 joints at x −35 / 0 / 35, z 158; wing-back M3 (oblique) x ±62.7 at z 47 / 87 / 127 | BR |
| **T-slot** (page 10, design) | mouth 20 (lips 3 thick), cavity 30, 7 deep, open at the bottom (z −2), top z 146 with a 45° roof, sheared onto the rear plane. Wall left behind the cavity: 12.9. Gaps: 10.3 to the z 158 M3, 47 to the wing-back M3. Fits | DS (`d11.rail_toolT`) + BR |
| M5 back-lock slot | round-8 `slot_tool8` (w 5, s 62…122, d 7…17). D-cm-050 #9: removed if the stack lips pass | DS |

## New chair features (design) against what exists
| feature | design | measured clearance to existing geometry |
|---|---|---|
| channel | x 45 ± 9.4, z 0…6.4, through from the front face to the rear | **0.93 mm skin** between the channel roof (z 6.4) and the x-axis bore (bottom z 7.33), over y −20.9…−14.7, right above tooth TF (−18…0). FAIL vs the 4 mm ligament rule |
| teeth TF / TR | y −18…0 and 58…76; lip = a triangle from x 6.4 to 9.4 at z 0, closing to 9.4 at z 6.4 | TF's lip roots sit under that 0.93 skin. TR is clear |
| lock hole −33.4 | **the existing hole (B-rep y −33.43)**; reuse −33.43, don't redrill at −33.4 | counterbore Ø20 × 4 exists. The D-cm-050 snug pocket is Ø20.4 × 6.6 |
| lock hole −8.4 | new Ø6.6 + counterbore | hole edge to the x-axis bore: **2.99 mm** (< 4). Counterbore over the bore (it reaches y −18.6 / −18.9): Ø21 × 5 (floor z 15) leaves **0.2 mm** over the teardrop peak (z 14.8). **The snug Ø20.4 × 6.6 (floor z 13.4) BREAKS INTO the bore** (bore top z 13.49) |
| grip (chair) | counterbore floor minus channel roof | round 11: 15 − 6.4 = 8.6. Snug pocket: 13.4 − 6.4 = **7.0** |
| access Ø13 at 16 / 44 | through the pan | both on the flat top (44 + 6.5 = 50.5 < 54.5). The y 44 hole overlaps the y 54.45 counterbore's top chamfer (Ø22 reaches y 43.45), so the 54.45 fill must cover r 11.32 up to z 20.05 and follow the fillet |
| fill 54.45 | hole + counterbore filled | round 11 filled r 10.6 to z 19.9: too small (the chamfer ring r 10.6…11.32 at z 19…20 stays open) |
| T-slot | see Back | fits (12.9 wall behind) |

**Builder action (round 12, before CAD).** The x-axis bore at y −17.77 conflicts with three things: the channel roof (0.93), the −8.4 lock hole (2.99) and the snug counterbore (it breaks in). Options: move the second lock hole to y ≥ −2 (at y −2 the hole edge is 9.4 from the bore, and the Ø20.4 pocket edge is 4.2 from the teardrop at the pocket-floor height z 13.4; it changes the round-11 layout, so re-prove the teeth and the rail heads); fill or reroute the bore inside the band (only if nothing uses it, U3); shorten TF or move it behind y −14.7 and re-prove the layout; or raise the channel roof locally. This is a design problem, so it goes to the design gate, not CAD. The acceptance runner's `ligaments` check flags it on the round-11 concept (0.93 vertical, 3.06 horizontal).

## Unmeasurable locally: the only things worth a REST read
| id | what | cost |
|---|---|---|
| **U1** | Main V17 (`c3f304eec5c9de8b1d78a4a3`): the chair Part Studio element id and the base **partId** (capture body id `J/H`). The Derived feature needs both | **1 REST** `GET /api/parts/d/3dffc9f60676d33d64824a88/v/c3f304eec5c9de8b1d78a4a3/e/<PS eid>`, or 0 if the owner reads it in the Derived dialog |
| U2 | Is the V17 base B-rep identical to this capture? Memory: the V17 merge left the chair Part Studio unchanged | 0: the milestone export carries the derived base; `cm_mesh` compares it to chair_mesh |
| U3 | What the x-axis Ø6.16 bore at y −17.77 is for (feature name, the add-on that uses it) | 0 if the owner looks in the UI; a `/features` read is 429-prone (cap 8 an hour) |
| U4 | Regen time of the kit-only Part Studio with a Derived base | measured by L2's first `settle` (no extra call) |
