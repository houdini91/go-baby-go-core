# carmount 7truss: PVC + printed + carbon truss, seat-out, 13 cars

Paper ESTIMATES. Hot, need ≥ 2×, round6pvc loads. Sources: `r7truss_checks.log`/`.json`; sketch `truss_jeep.png`.

**Layout.** Two Warren trusses on the page-10 beam lines, with 20 mm PVC chords, PETG nodes every ≤ 100 mm and carbon diagonals. Each end is a printed end frame: a post plus a shoe on the ledge. A horizontal carbon X sits between the top chords. The chair can rise at most 30 mm, so depth ≤ seat height + 50 mm.

| car | open | room | 8 km/h: d, fits, margin | 6 km/h | 4 km/h | kg 8 / 6–4 |
|---|---|---|---|---|---|---|
| CLA45 | 351 | 185 | 105 Y 2.01 | 60 Y 2.42 | 40 Y 4.28 | 1.87 / 1.62 |
| McQueen | 351 | 177 | 105 Y 2.01 | 60 Y 2.42 | 40 Y 4.27 | 1.85 / 1.61 |
| Porsche | 371 | 177 | 110 Y 2.00 | 65 Y 2.41 | 40 Y 4.26 | 1.87 / 1.62 |
| Lambo | 406 | 177 | 125 Y **1.99** | 70 Y 2.40 | 40 Y 4.24 | 1.89 / 1.65 |
| TY327424* | 434 | 164 | 135 Y **1.97** | 75 Y 2.38 | 40 Y 4.20 | 1.87 / 1.63–1.70 |
| Dune* | 444 | 157 | 135 Y **1.97** | 80 Y 2.37 | 40 Y 4.19 | 1.86 / 1.62–1.69 |
| Silverado | 455 | 177 | 140 Y **1.98** | 80 Y 2.38 | 40 Y 4.21 | 1.93 / 1.68–1.76 |
| Gator | 511 | 164 | 160 Y **1.99** | 90 Y 2.40 | 45 Y 4.25 | 2.28 / 1.90 |
| Jeep, Barbie Jeep | 513 | 177 | 160 Y 2.00 | 90 Y 2.41 | 50 Y 4.26 | 2.34 / 1.95 |
| Jumbo, Land Rover | 521 | 177 | 165 Y 2.00 | 95 Y 2.41 | 50 Y 4.26 | 2.35 / 1.96 |
| RZR 900 | 533 | 164 | 170 **N** (+36) 1.99 | 95 Y 2.40 | 50 Y 4.23 | 2.34 / 1.92–2.03 |

d = minimum depth in mm, centre to centre. Margin = the worst check, joints included, at the depth built (155–180). \*The battery may sit in the seat well, so the depth is UNDETERMINED.

**Coverage.** 4 and 6 km/h: all 13 cars pass with margin. 8 km/h: the structure passes, but the joints sit at 1.97–2.01×. That number rests on an assumed 2 MPa hot epoxy bond into PETG, so 8 km/h is **UNDETERMINED** until a pull-out coupon is tested. The RZR does not fit at 8 km/h.

**Lead's estimate.** The pipe takes 3.05 kN, but only 2.46 kN at the M5 hole, so a 150 mm truss gives 369 N·m, not 450. The chords are not what limits the truss. The joints, the shoe fixings and the sideways load are.

**Joints.**
- Chord to node: 1–2 M5 through the pipe (≤ 540 N each, PVC bearing). Glue is not counted.
- Diagonals: 8 mm rods in 40 mm epoxy sockets at 8 km/h; 6 mm rods in 33 mm sockets at 6 km/h. An M4 cross-pin is weaker (800 N, the PETG cheeks).
- Shoes, per shoe: an M5 + bar for uplift (2.62×) and a Ø30 boss through the ledge for the forward load (2.14×), or 6 screws.

**Sideways.** Without the X-brace: 0.30/0.54/1.21×, so it is needed at every speed. With an 8 mm carbon X per side, plus rungs and bottom ties every ≤ 213 mm, sway is 1.5 mm.

**Parts.** 4 PVC (361–553 mm), 39–49 carbon pieces (diagonals ~210 mm, X 204–222, rungs 193), 18–26 nodes, 4 end frames, 34–76 bolts.

**Controls (red).** No diagonals: 0.18× (r6pvc single pipe 0.09/0.15/0.26 reproduced; PVC 40 0.59). 25 mm deep: 0.30×. One M5: 1.16×. Trusses under the bolt rows: fail at 6 and 8 km/h.

## Home-cut single beams (same model, worst car)
Wood 17 MPa = 30 × 0.7 (wet) × 0.8 (60 °C). Al 6061 240, GRP 165, carbon 360, EMT 235.

| beam | free 8/6/4 | feet 8/6/4 | sideways 8 | kg |
|---|---|---|---|---|
| hardwood 40×40 | 1.03/1.69/3.15 | 1.13/2.01/4.46 | 3.92 | 0.85–1.26 |
| ply 18×80 | 0.97/1.66/3.35 | 1.02/1.81/4.06 | 1.59 | 0.75–1.10 |
| ply 2× 36×80 | 2.80/4.70/9.11 | 3.02/5.35/11.9 | 6.35 | 1.49–2.21 (+50 mm lift) |
| Al 25×25×2 | 1.78/2.93/5.46 | 1.96/3.48/7.72 | 6.79 | 0.38–0.56 |
| **Al 30×30×2** | 2.66/4.39/8.19 | 2.95/5.21/11.6 | 10.2 | 0.46–0.68 |
| GRP 30×30×3 | 2.48/4.09/7.62 | 2.74/4.86/10.8 | 9.48 | 0.46–0.68 |
| carbon tube 30×27 | 2.37/3.85/6.93 | 2.68/4.73/10.5 | 7.10 | 0.16–0.23 |
| EMT 3/4" | 0.68/1.11/1.99 | 0.77/1.36/3.01 | 2.04 | 0.45–0.66 |

**Pick:** Al 6061 30×30×2, cut with a hacksaw and a printed guide. It passes 8 km/h in every car at a third of the truss mass. GRP 30×30×3 is the non-metal fallback.
