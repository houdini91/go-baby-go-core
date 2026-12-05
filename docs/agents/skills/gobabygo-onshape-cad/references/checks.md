# Local checks: what each one measures, its gate, and its control

All checks run on an Onshape STL export (metres, scaled to mm on load). They work in the r5c **S frame** (d' across the wing socket, t' along the plug, z), from `checks/sframe.py`. That frame mirrors `gbg_sidepad_r5c.fs`. Left parts are picked by bbox centre x > 0; the right side is the mirror.

Part names are r5c names (`GBG-SP-AR-L-L-LO-r5c carrier`, `GBG-SP-BT-r5c button`, …). A new design round has to update the stems and the S-frame constants (see the TODOs in `scripts/README.md`).

**Rule:** a check counts only if its negative control is red. A clean control means the instrument is blind: report UNDETERMINED. A missing mesh exits non-zero with "could not look". It is never a pass.

| Check (run_checks name) | Measures | Gate | Negative control |
|---|---|---|---|
| `latch_checks` §1 | kit `\|x\|` max, every kit part + wing | ≤ 165 (r5c: 164.50) | — |
| `latch_checks` §2 | static overlaps button / bolt / tell / springs / carrier / wing (manifold3d) | 0 except named seats | CTL (button +0.6 z → webs hit ribs) |
| `latch_checks` §3/3b | press sweep 0 → stroke 8.9; capture (button follows a short bolt) + tell rays | overlaps ≈ 0; tell hidden latched (0 rays), seen when ≥ 0.5 short | CTLT (jaw removed → no follow) |
| `latch_checks` §4/4b | pre-assembled pair drop-in, foot into pocket | worst < 0.01 mm³ | CTL |
| `latch_checks` §5 | pressed openings: max inscribed diameter per region | slot zone < 5 | CTL5 (6×6 notch cut in the carrier) |
| `latch_checks` §6 + D3b | well floor skin; **D3b** = wing child-side vertices vs the OLD export | skin ≥ 1.2; D3b max deviation ≈ 0 (lanes 29–30 logged 0.057 and passed it) | needs `OLD=` |
| `latch_checks` §7 | kit-off bolt pocket depth / opening | depth < 10 or opening > 12 | — |
| `latch_checks` §8 = `print_audit[_zup]` | bridge-aware print audit for button (z-high face down; `BTN_ZUP=1` the other way), bolt, tell | no sloped overhang > 45° unsupported; bridges ≤ 11 supported both ends | CTL8 |
| `print_audit.py <stl> <up\|auto>` | any part, any orientation: SUPPORT-to-bed / on-part / INTERNAL regions, bridges | INTERNAL = 0 | the button `auto` shows support on the wrong faces |
| `latch_reach` | finger reach (Ø5.5 probe, swept 30 mm out) to sharp mesh edges in the latch box, 7 states | 0 reachable sharp edges | CTL=1 (contact only, no sweep) |
| `edge_probe` | the same, for NAMED low-R B-rep edges (targets list `T` in the file: update it per round) | none reachable | CTL=1 |
| `kitsharp` (`kit_sharp.py --scene`) | **R1.5 probe**: convex mesh edges with R_est < R_MIN or break ≥ 20°, grouped, reachability | 0 reachable below R1.45 | `--rmin 3` (must flag the real R1.5 rounds) ; scene: `--legacy-scene` (lane 63: carriers/ variants are probed with the pad group moved to their arm end; legacy must read S-LO/HI excess, e.g. stl_l62 S-LO >=60-deg features 508 vs 283) |
| `pinch_push` | straight-push pinch: carrier points whose gap to wing + arm rest closes through 5 | 0 mm² outside the mouth | — (lane 20: 12 → 5.5 collar closing accepted) |
| `pinch_probe <u> <dir>` | Ø5.5 probe in the space the button returns into at press u (8.9) + overhang above it | 0 centres under an overhang | lane 30 ps1d export (plate to −12) must show 13 centres |
| `carwing` | carrier × wing intersections: depth + thickness (slivers vs real) | depth ≈ 0 (slivers < 0.3 mm³) | — |
| `channel_skin` | skin between the bolt-channel floor and the plug's child face | ≥ 1.2, no THROUGH | — |
| `lipgap3` | collar-to-wing-lip gap where the collar actually is | per brief | — |
| `carbonskin` | skin round each Ø2 carbon pin inside its carrier | ≥ 1.2 | `SKIN=3` (must fail) |
| `armrest` (`armrest_sweep.py <dir> carriers`) | each carrier vs its arm rest over the straight push | seated ≥ 12 (L-LO 9.1 accepted); no 12 → < 12 / 5 → < 5 closing | — |
| `plugsweep[_LIN/_HI]` | standing mesh-section strength sweep t' −14..9 (xi contact model, real sections) | REV ≥ 2.0 all along; LIN ≥ 1.9 | `GBG_NC_STL=` lane 30 ps1d (pins t' −3.2) must exit 1 |
| `interfere.py LABEL DIR` | every kit pair + kit × chair pair, intersection volume and where; exposure of hidden parts | only `deliberate` pairs | — |
| `strength/strength_d.py` | xi contact model, the 8 configs, lean / corner, per direction | wing ≥ 1.3× first-gives; bolt / plug ≥ 2× fuse | — |
| `strength/plug_strength.py` | plug section cases (`CASE=ribs/full/tip/lowrib/lowrib31/ribs31`) through strength_d | ≥ 2× fuse | CASE control printout ('CONTROL lane 20 slot') |

Venvs:
- `<scratchpad>/l10venv`: trimesh 4.x, manifold3d, scipy, matplotlib.
- `models/seating/laterals/viewer/.venv`: the same plus shapely; it runs the strength chain.
