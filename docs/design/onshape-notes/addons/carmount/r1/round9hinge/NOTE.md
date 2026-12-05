# round 9: concept B (hinge + rear lock), gate 3, 2026-12-03
**Verdict: B WITH 5 FIXES.** Paper + l62 mesh + ESTIMATE car shells; `work/hinge9.py`, `sketch9.png`. All controls red.

## 1 Strength (hot, per side, need 2×; joint is o-independent, runner-to-seat = round 8)
| | 0° | 30° |
|---|---|---|
| lock uplift; counterbore / nut | 1079 N; 2.05 / 2.10× | 739 N; 2.99 / 3.06× |
| pin shear (all 1400 N); M6 / CF8 | 700 N; 27.6 / 5.7× | 542 N; 35.6 / 7.4× |
| bearing / tear-out | 2.14 / 2.47× | 2.76 / 3.19× |
| sideways 70 N | 7.9× | 7.9× |

Knuckles: runner nose = tongue (30). Chair: 2 cheeks, 15 wide, wall 8. **F1:** cheeks are hooks, mouth down, with an R11 cradle so the 1206 N nose load bypasses the pin (6.2×). Controls: 8 mm cheeks carrying the nose 0.57×; lock on the front row 0.80×. **Pin: M6** (carbon caps can walk out).

## 2 Swing (needed: 24.5° at 0°, 44.5° at 30°)
- 0°: all 13 cars pass; wheel touch 43–71.5°.
- 30°: Dune, Gator, RZR, TY327424 pass; Jeeps pass at o 0 only (54.5°); Silverado marginal; CLA, McQueen, Land Rover, Lambo, Porsche fail (27.5–39.5°). **Fix: wheel off for install.**
- Roof bars UNDETERMINED (chair top 466 above seat; measure).
- Over centre at ~43°. **F4:** M5 hold-open pin at 30° (Ø5.3, under the trap band).
- Spine: dovetail **binds at 0.13°**. **F2:** lipless U-rail 20×7; key clear by 10°; also kills the 13 mm lip trap.

## 3 Positioning
Hooks lift off without dragging the runner. Carpet tape on the rubber is enough (ESTIMATE; coupon drag ≥ 30 N). No front tack, no access holes. 2 mm back-gap feeler after the first swing-down.

## 4 Safety
- Pinch: scissor near the pin (~1100 N at 20 mm). **F5:** side skirts 0–80 mm from the pin. Child out, hands on the back top.
- Kit-off: hook mouth 6.4 for ≤ 4 mm, then flare ≥ 12 (`probe.py`). Cheeks stand 16 proud: add flat rear feet.
- Forgotten lock: **F3** spring latch clicks shut, holds ≥ 1× alone; M6 through it gives 2×; red tail while open.

## 5 A vs B
| | A | B + fixes |
|---|---|---|
| daily | 4 M6 + M5, 2 keys | 2 M6, one 4 mm key |
| base change | sockets, rail, slot, 4 holes | hooks, catch, U-rail |
| risk | no rear tack; 13 mm trap | scissor; wheel off at 30°; new latch |

---
## Full assembly order (concept B), plain steps. UX = obvious / feedback / tools / solid.
**Bench**
1. Check the prints: hooks, cradle, latch slide free; 0.3 mm feeler. *UX ok.*
2. Nyloc + M6×70 hinge pin through each runner nose (4 mm hex, 10 mm spanner). Rear M6 nut into the side slot. Spring + latch in. *Flag: two tools. Fix: hex pocket for the nyloc.*
3. Choose stack layers for the back gap (11/22/44; lanes only fit ascending). Cut the rubber 50×152; tape it to the runner bellies. *UX ok: lanes are one-way.*

**First fit**
4. Hook the runners on the chair (they hang, mouth down). Stand the spine in the U-rail. Place the chair; press. *Obvious; it self-centres.*
5. Spine tack through the lock slot (T20, 4.5×L by depth); foot self-tappers ×4–6 (T20). *Flag: long bit only.*
6. Swing the rear up to 30°; M5 hold-open pin (3 mm hex). *Flag: small cars at 30° tilt: wheel off first.*
7. Rear spools: hole saw 41, spool, M6 ×2 (4 mm hex). *Two hands; F4 makes it safe.*
8. Remove the hold-open pin; lift the chair off the hooks. Front spool, M6 (4 mm). *Ok.*
9. Hook on, swing down: **click** (latch, red hides). Drive the M6 lock (4 mm). 2 mm feeler at the back. *Ok: click + flag; solid.*

**Daily:** off = 2 M6 out, press latch, swing, lift. On = step 9. *One 4 mm key.*
**Tilt change:** chair off; swap runners (4 spool M6, 4 mm); refit. *Ok.*
**Forward change:** reprint the chin, or move the runners (new spool holes). *Flag: per car, not daily.*
