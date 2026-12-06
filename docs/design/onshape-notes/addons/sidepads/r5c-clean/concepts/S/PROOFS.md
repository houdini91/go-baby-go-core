# r5c-clean lane S: mechanical proof of D-sp-021 (flush collar + 15x32 oval), with audit items folded in

## Summary (read this first)
**Gate 3 verdict: FAIL. Do not start CAD on this as specified.** Two requirements fail on numbers that no constant in the proved range fixes:
1. **Button (B): FAIL.** The stock Lee spring (0.061 N/mm) plus a 37° face gives no layout that passes press, minimum press and return together.
   - One button spring: return is 1.13 N (rule ≥ 1.5) and the centre press is 7.74 N (rule ≥ 8).
   - Two springs side by side (still one spring type): the press rises to 13.5–15.0 N (rule ≤ 12).
   - With the thumb pushing square to the 37° flush face, the press is 19.6–25.8 N.
   - Re-latch is 1.498 N against a 1.5 limit in every run. That number belongs to today's bolt and spring, not to the oval: it was already marginal.
2. **The look (A): the "hairline" can't be a hairline everywhere.** The seam can be 0.4 mm and nothing collides. But the R ≥ 1.5 rule on the wing's own leading corners (kit off, a child can reach them) makes the seam read as an even soft V:
   - parent side: about 1.9 mm wide and 0.6 mm deep;
   - top, bottom and child side: about 3.4 mm wide and 1.5 mm deep, once the collar grows to the wing outline;
   - collar left at today's size: the wing face shows round it as a ledge (audit #8).
   A 0.3 mm skin step is reached only on the parent side, and only between the two skins, not at the V.

What does work:
- seam 0.4, latch margin and full seating;
- insertion 4.2 N;
- spring solid margin;
- no new pinch on the button (the gap around it stays a constant 0.45, the well walls run straight along the push, nothing overhangs);
- |x| (the parent skin stays at x 161.4).
Every number here is a paper model on the ps1d STL, which is **older than fs37d**: ESTIMATE.

## A. Seam (collar meets the wing face)
| item | number | how | verdict |
|---|---|---|---|
| wing leading face (ps1d) | two levels: t' −14.3 (d' < 9), −13.8 (d' > 10), step at d' 9–10 | rays along +t', work/face.py | measured |
| seated axial play | plug nose t' 10.02 vs socket floor 10.30 = **+0.28 overtravel**. Bolt front −2.00 vs pocket wall −2.20 = **−0.20 pull-back**. Latch needs ≥ −0.20 | work/pocket.py | measured |
| chosen seam | **0.40 at the export pose** = 0.12 at nose-bottomed, 0.60 pulled back | | |
| why 0.4 | Print scatter across the 4 faces involved is about ±0.14 (RSS of ±0.07 each). In a bad print the collar touches before the nose (by ≤ 0.02). Then the collar simply becomes the end stop, and the latch still has **0.60 mm** margin (it needs only −0.20). Fully seated: yes. A collar-to-wing collision before latching: none. 0.3 would touch in most prints; 0.5 shows 0.7 mm pulled back. | | PASS (ESTIMATE) |
| wobble ±0.9 at 60 mm (0.015 rad) | about ±0.75 axial at the collar ends (±50 mm). The seam varies 0–1.35 under load: it touches and acts as a stop, so the pad feels stiffer. It is never ≥ 5, so PINCH-5 doesn't apply while the child sits. Scuffing at the ends is possible. | hand | ESTIMATE |
| seam closing force (exempt, D-sp-021) | closes only during the adult push. Insertion peak is 3.2 (μ .2) / 4.2 N (μ .3), including 1 N plug friction. No spring snap. | forces_S.py | info |
| collar rear surface | must copy the wing face's two levels (offset 0.40). One plane would give a 0.4–0.9 uneven seam. | | rule for CAD |
| parent skin | the collar skin is x 161.4 vs the wing at 161.45–161.5: **0.05–0.1 step**. But the wing's parent leading corner is round (≈ R3.3, measured setback 1.62), so at the seam the wing sits up to **1.3 below** the collar skin. | work/wsec.py | FAIL unless the edges below change |
| even lip (#9) | Both sides R1.5 (the finger minimum, kit off). Parent corner (52.6° turn): V **1.9 wide, 0.59 deep**. A 90° corner (top, bottom, child): V **3.4 wide, 1.5 deep**. Width = 2·R·tan(φ/2) + 0.4; depth = R(1 − cos φ). | geometry | the best compliant look. Not a hairline |
| child side, top, bottom (#8, #2) | Wing face at t' −13.5: d' −7.05..24.6, z 179–334. Collar today: d' −2.0..19.5, z 205–306. So **5 mm short on the child side, 28 above, 26 below**. Fix: collar rear section = the wing section (dims.json `collar_rear_outline_proposed`). Clash with the arm or pad: **UNDETERMINED** (needs CAD). | work/outline.py | proposed |
| rear-corner sharp edges (D-sp-020) | With the facet gone, the crease they sat on is gone. Whether they vanish: **UNDETERMINED** until built (run the R1.5 probe) | | UNDETERMINED |
| kit-off mouth lip R ≥ 1.5, no trap | Changes only if the lip is made an even R1.5 (#9). The trap check was not re-run on new geometry. | | UNDETERMINED |
| D3b = 0, wing strength | No wing change except the corner and lip radius, so unchanged. | | PASS (paper) |
| PINCH-5 (other gaps) | Button: the 0.45 gap is constant along the push, so it never closes through 5. The bolt is inside the wing. **pinch.py was NOT run on new geometry** (no concept mesh built in the time box). | | UNDETERMINED |

**Changes in gbg_sidepad_r5c.fs (for when A is approved):**
- `NECK 5.5 → 0.40`. Rear plane `CR = COL_REAR_NORING − (NECK − 0.25)` (l.2707). Replace it with a two-level trim that copies the wing face (−14.3 / −13.8) minus 0.40.
- `COL_W` and `COL_DL` (l.1821–1822): the plug+4.5 stadium is replaced by the wing section at t' −13.5.
- `COL_T0` stays the same.
- `SKIN_X 161.4` stays.
- The facet `PATCH_D` and the crease `SKIN_R 8` go away with the pod (`POD_ON false`). That is #7: one smooth surface.
- `KIT_XMAX 164.5` is not touched (|x| max 161.4 + the oval ≤ 165).
- The wing `LIP_RS [3, 2.5, 2, 1.5]` becomes [1.5] all round, plus a wing leading-corner R1.5 over the collar span.

## B. Button: forces (forces_S.py, the lane-26 LP model, the Lee CI 012EG 13 M spring, centre press per the rule)
Oval 15×32 in the flush skin. Projected along the travel it spans t' −28.06..−16.15 (11.9), z 228–260. That is **no forward collar growth needed**. The face is at 37.3° to the −d' travel (#15). Button spring at t' −22.1.

| case | press μ.2 worst | press μ.3 | centre press (≥ 8) | return (≥ 1.5) | re-latch (≥ 1.5) | insert | solid margin |
|---|---|---|---|---|---|---|---|
| 1 spring, thumb along −d' (face square to the travel) | 10.34 (ends 11.50) | 14.69 | **7.74** | **1.13** | **1.498** | 4.17 | 1.69 |
| 1 spring, thumb 20° | 13.11 (ends 15.50) | 21.6 | 8.67 | **1.13** | **1.498** | 4.17 | 1.69 |
| 1 spring, thumb square to the 37° face | **19.59 (ends 25.80)** | 43.6 | 10.87 | **1.13** | **1.498** | 4.17 | 1.69 |
| 2 springs (one type), along −d' | **13.45 (ends 14.96)** | 18.3 | 10.07 | 2.26 | **1.498** | 4.17 | 1.69 |

- Controls are red in every run: the lane-25 layout jams (JAM/JAM/JAM), and the 10° tilted-guide validation is out by 0.50–0.65 N. VALID-MU0 is 0.000.
- Sweep: 36 runs over spring t' −21/−22.1/−23.5, front-guide depth and thumb 0/10/20°. **0 runs pass** all of press ≤ 12, centre ≥ 8 and return ≥ 1.5.
- Travel: the bolt engages its pocket 8.0 deep. It releases at **8.3** and hits its stop at **8.9**, so the owner's "6–8 mm" can't be met with the same bolt engagement.
  - Option: 7.4 engagement. Then release is at 7.7 and the stop at 8.0. Latch strength scales to about 3.0× fuse (from 3.28×; ESTIMATE). That is a pocket-depth change in the wing.
- #15 fix: a face square to the travel can't also be flush. Over its 11.9 mm the 37° skin rises 9.1 mm, so a square face is either a 9 mm pod or a 9 mm-deep scoop. The real choice is between:
  - (a) the oval flush in the skin, accepting a 37° push (forces FAIL above);
  - (b) the old facet patch (square, forces near PASS with tuning, but the facet lines and pocket edges come back: #3, #7).
  - Both need a stiffer return than one Lee spring gives with this guide base. The next lever is a longer guide base (skirt guides from t' −28 to −16 and below d' 6), then a re-run.
- Strength (webs, stall): not re-run. The webs and tip block are unchanged from r5c-flush-oval B (stall 1.02–1.16×, STR-STALL PASS), and the bar is the same depth.
- Printcheck of the button: not run, because there is no concept mesh. The oval prints on its −t' flat like lane 37's teardrop ends: UNDETERMINED.

## Tell (#6, #21): proposal
- Drop the collar-top flag (`TF_*`): the notch disappears.
- Move the orange tell strip into the **well wall at the oval's low end**, its top 0.6 below the skin. Latched, the button's side hides it. When a short bolt holds the button down by ≥ 1.5, it shows as an orange crescent in the gap.
- ESTIMATE, needs a look render.

## Logs
- forces_NBS*_TH*_EDGE*.log (in this folder);
- the sweep is inline in this lane (36 runs, table above);
- work/: face.py, pocket.py, prof.py, wsec.py, outline.py, dims.py, params.json.
