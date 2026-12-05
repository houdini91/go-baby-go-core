# Round 12: D-cm-050 folded in, every proof re-run (concept meshes, paper ESTIMATES, hot PETG 60 °C, need ≥ 2×)

Work files:
- geometry: `work/d12.py`, `place12.py`;
- proofs: `work/proofs12.py` → `proofs12.json` (one-line table: `work/summary12.py`);
- renders: `work/shots12.py` → `img/` (see `img/README.md`);
- constants: `work/constants12.py` → `round8/HANDOFF/constants.json`.

**Every number has a source.** "mesh" = measured on the concept mesh or on the real chair STL; "paper" = hand ESTIMATE. A check whose control did not come back red is UNDETERMINED.

## What changed (all owner picks + the lane fixes)
1. **Lock.** Snug pocket in the chair, 2 washers under each M6 head, nut flats bearing in a 10.2 slot. The washers are now **Ø18** everywhere (Ø20 left a 3.6 mm wall to the spool well): Ø18.4 × 6.6 chair pocket, runner washer slot 18.6.
2. **Captive bolts with a detent.** A parked bolt is lifted 20 mm and frees the slide. A loose bolt (unscrewed but left down) still crosses the joint.
3. **Small car +25.** The punching re-check keeps the runners fixed.
4. **Rear tooth** rated as a moment with the bolts in.
5. **Tacks.**
   - Rear tack (y −58.4) goes through the spare lock bore; front tack (y 16) through the spool bore. The 44 hole is gone.
   - Ø13 holes moved to −58.4 / 16; the 54.5 hole stays open.
   - One 4.5 × 30 pan head everywhere. At 15° it is dropped through the window into a Ø13 well (≥ 12, so not a finger trap) onto a Ø10 × 3 recess.
6. **Rail.** 45° lip, 12/18/6, printed on its side. Click bump 0.7 (0.3 interference: the round-11 0.4 bump against 0.4 clearance gave nothing). Head B moved to 31–84 so its lead-in clears the spool well.
7. **Windows.**
   - Keep 12 mm from the *real* nose cut: at 30° that cut slants back about 60 mm at the bottom.
   - A 12 mm post under −33.4 (the Jeep band was 1.17×).
   - Small-car chin runners keep the seat-edge zone solid.
   - Corners R7, height ≥ 14.
   - Layers: the 25 gets 3 vents of 5 mm, the 44 a diamond window.
8. **Hardware.** M6 everywhere, one 4 mm key, nuts in inner-face pockets.
9. **M5 back lock removed** (check passed).
10. **Layers 11/25/44.** The key moves 25·cos(tilt) toward the stack, so **the "25" layer is 25 / 24.1 / 21.7 thick at 0 / 15 / 30°**. With it the stop lands exactly on +25 (cadprep #1 confirmed).
11. **T key** (0.4 clear in the T-slot, body 0.4 behind the chair's rear plane) + a 20° tongue. **Tilt code:** wide-shallow at 0°, narrow-deep at 30°.
12. **Marks** 0 / 25 / DROP. **Labels:** +x = the child's LEFT (fixed).
13. **Ø13 × 3 flares** on the lock bores.
14. **Spool axis.** The runner bore stays chair-vertical. A car-vertical bore would exit through rail head A and the −8.4 pocket (30°: y −27) and through head B. The per-car spool's bore follows the runner bore (nut 5.4 / 11.5 mm off-centre in the plate). The spool mesh is not redrawn.

## Proof table (verdict, number, red control)
| check | result | control |
|---|---|---|
| teeth held 0/+25, clear at the drop | PASS (head B 31) | page-13 layout, red |
| ligaments ≥ 4 | PASS: runner 7.4, pockets 6.4, pocket–spool 4.6, pan 6.6, windows 4.5. **Bore: see blocker** | 54.5 cb beside a Ø13: −6.5, red |
| click | PASS (geometry): 0.3 mm interference. Force needs a coupon | round 11: 0, red |
| 1 lock, 350 N per bolt, bearing only | PASS: chair 2.37, runner under a head 2.95, +25 front bolt (open rail) 2.09 | 3 mm grip 0.43 |
| 2 loose bolt still blocks | **FAIL** at the +25 front station: 1.54× (chair 2.37, under a head 2.40) | parked = 0 |
| 2 parked | tip 0.6 above the rail top, 0.2 into the chair hole. Head 19.9 proud (a lump). Cushion thickness not on file → "under the cushion" UNDETERMINED | — |
| 3 small car punching (fixed runners) | PASS 2.08–2.72 (= mech) | r11 model 1.72, red |
| 3 chair pan over the nose at +25, real STL | **FAIL**: half-section 1.31× (today's chair without the Ø13 at −58.4: 1.66–1.78×); strip over the runner 0.88× | 60 × 3 strip 0.03 |
| 4 rear tooth moment, bolts in | PASS 2.64× (mech 3.4 was with Ø20 washers and the dovetail lip) | bolts missing 0.53 |
| 6 chair lips 45°, teeth only | **FAIL**: 1.07× both teeth, 0.53× TR alone (2.8 mm lip root). With the bolts: 4.79× per side | 6 mm teeth 0.36 |
| 7 windows, hard stop | windows themselves PASS: Jeep band 3.14–3.16, small car 30° 6.87. **FAIL, not caused by the windows:** small-car chin root 0° **0.21×** (the section at the seat edge is the 16 mm runner, because the chin starts 3 mm ahead; the round-8 model assumed full chin depth there) and 15° 1.75× (seat edge on the −33.4 pocket) | 4 mm strip 1.06 |
| 5 tacks, one 4.5 × 30, ≥ 8 into the seat | Jeep/Dune 0/15°: PASS (14–21 mm). **FAIL:** 30° rear (the nose cut leaves no floor under −58.4: −37 mm); small car at every tilt (seat 20–26 mm below the runner at y 16, or the point is in front of the seat edge) | r11 4 × 35 at 30°: −32, red |
| 10/12 stop at 0 / +25 (mesh, along the tilted rail) | PASS: 0.0 mm at all 12 cases (Jeep, small car × 0/15/30 × 0/+25), with the per-tilt 25 layer | r11 22 layer: 3.0, red |
| 13 tilt code | PASS: every wrong key stops ≥ 1.0 mm short; the right key goes home | same-tilt pair 0.0 |
| 9 M5 back lock | PASS → removed (lateral 71 N on the tongue ≥ 2×; pull-off held by the M6 bolts) | 0.5 × 3 flank 0.01 |
| nothing ahead of the chair | PASS | uncut nose 51 mm ahead, red |
| runner / T key vs chair clash | PASS (the round-11 key clash is gone) | runner +2 mm 5,067 mm³; key 2 mm sideways, red |
| drop and slide path | **FAIL (minor):** 2.5 mm³ at 30°, 0.5 mm before the stop (the tongue touches the groove flank on the tilted approach). Fix: groove clearance 0.6 or a lead-in | chair 25 behind 67,144 mm³ |
| car body (ESTIMATE shells) | **FAIL:** small car and Dune at 15/30°, position 0: the reclined back (mid back, wings, arm rests) enters the seat-back wall 6–10 mm at z 269–376. Comes from the placement (the stack only checks the key top). Jeep clear (min 6.0 mm). Small car 0°: 14 mm³ into the seat | chair +450 to the dash 31,707 mm³ |
| trap: chair Ø13 (−58.4, 16) | PASS 1.0 mm | 7.5 slot, red |
| trap: runner lock bores, chair off | nuts in: PASS (−33.4/−8.4). Empty pockets (install): FAIL 15–18. −58.4 with nut: UNDETERMINED (control not red) | slot, red |
| trap: inner-face nut pockets | **FAIL** even with the nuts in (the nut-layer mouth 10.2 × 6.8 in front of the nut) | slot, red |
| trap: windows 15/30° (seat in place) | PASS 2.1–2.8 mm | slot, red |
| pinch: drop (pan onto the runner tops) | **FAIL** 8,794 mm² (0°), 9,406 (30°) | overtravel, red |
| pinch: slide back to the stop | **FAIL** 2,827 mm² (0°), 2,594 (30°): the key face closing on the stack + the chair hole/channel walls over the rail heads (setup lane: ~250 for the holes alone) | overtravel, red |
| pinch: 25 layer onto the foot | **FAIL 228 mm²** | overtravel, red |
| print | spool PASS. **Runners FAIL:** the 3 mm straight top of the rail is an unsupported ledge (coupon: the 45°-full variant PASSES); the spool-well teardrop roof is a 17.6 flat. Layers / foot: overhang 70–348 mm² (rounds), no unsupported patch. Key: unsupported 4.9–16 patches. Chair channel roof: 18.8 bridge pan-down | shelf control, red |
| edges R ≥ 1.5 | UNDETERMINED: on marching-cube meshes `kit_sharp` flags fewer with `--rmin 3` (4,065) than at 1.45 (4,599), so the control is not red. The T key (manifold) has 1,570 mm of unrounded edges | — |

## Blocker (stop here, owner decision): the x-axis bore in the seat pan
- **What it is.** A Ø6.16 bore at y −17.77, z 7.33–14.8 across the full width (setup lane, confirmed on the l62 mesh). Probably the pommel rod hole, so it is treated as in use.
- **Channel roof.** Rail head A passes under y −17.8 during the slide, so the channel roof is **0.93 mm** under the bore at every layout.
- **Lock holes.** The −8.4 pocket breaks into the bore (−33.4 clears it by 4.04).
- **Search.** `lockscan12.py` tried about 23k two-bolt pairs: **0 satisfy** the bore, the spool well, the pocket spacing and the flat top together.
- **Options.**
  - (a) Move or re-route the pommel bore in the car-ready base (a pommel change).
  - (b) Lower the rail to ≤ 2.9 mm (the lips die).
  - (c) One lock bolt per side at −33.43 plus a different +25 scheme.
  - (d) Accept a sub-4 mm skin over the bore.

## Fix candidates for the other FAILs
- **Lips + rail print:** the ID's variant, 45° all the way to a 24 top (chair slot 24.8). Lips 2.20×, rear tooth 3.21×, coupon print PASS. One change fixes two FAILs.
- **Loose +25 front bolt 1.54×:** nut 4 mm deeper at −58.4 with an M6 × 35 (≈ 2.2×, paper), or rely on the parked/locked tell.
- **Pan at +25 1.31×:** move the −58.4 Ø13 off the nose section, or thicken the pan front in the car-ready base. The load model is conservative (pivot load put at the front edge).
- **Small-car chin root 0° (0.21×):** no room for depth over the seat at 0°. Forbid 0° in the small car, or a chin that bears on the seat front corner (redesign).
- **Tacks:** small car → its own tack scheme (rear spool bore 96 + a Ø13 at 96, on the pan curve) or 4.5 × 50. 30° → tack through −8.4 before the bolts go in.
- **Inner-face pocket trap:** narrow the pocket mouth below 5.5 (nut slid in, then 0.4 crush lip), or insert the nut from the top through a Ø11 hole under the rail head.
- **Drop pinch:** a procedure only ("hold here" on the arm rests, child out). A lip skirt on the chair edge would need owner OK.
- **Car body:** re-measure the real cars; otherwise add an 11 layer in the small car and Dune at 15/30°.
- **Spool-well roof:** Ø19 spot face (Ø18 washer) with a full 45° peak.
- **Chair base:** state the print orientation; the channel roof is an 18.8 bridge pan-down.

**Notes (safety, chair changes):**
- "hold here" marks on the arm rests;
- the cushion is fixed only at the back (it folds; a lump = a parked bolt).

**Not done / inconsistent:**
- d12 dropped the pill socket under the runner's spool stations, but the round-8 spool still has its pill key. The key/socket carried the forward hard-stop share into the spool (strength8), so **restore the socket**; it was not re-checked here.
- The spool mesh is not redrawn for the tilted bore.
- Note: click and park forces need coupons; the cushion thickness is not on file.
