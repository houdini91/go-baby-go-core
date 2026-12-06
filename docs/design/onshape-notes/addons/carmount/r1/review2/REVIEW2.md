# carmount r1: REVIEW 2 (2026-12-02)

**Verdict: R2-A rim-rest, seat-out (mode B) first. Every gate-3 re-run PASSes, controls red.** Car numbers ESTIMATE; mode A at full speed waits on coupon (d). Commands/logs: `proofs/README.md`. Owner page: `../page/index.html`.

## 1. Cross-critique
**Agree:** R2-A first, R2-B runner-up; nothing beats the 0.7 mm/mm line (C3 = 0.700); only mode B moves the rim; 2020 fore-aft; Al stay; child-out angle change.

**Number conflicts, settled with one model (`fit_review2.py`):**
- Deck: mech 28/32, ID 32/+12, safety 25 → A 28; B = ledge (seat top −20) + 32.
- Seat-back thickness 40/50/40 → 40. At 0 (seat back = body wall) the B 30° hip drops from +14…+57 to −26…+17.
- Mode-B legs at 20°: mech "all clear"; with the lower B deck 4/13 (13/13 at 30°).
- Stay: one hole per car (mech) vs per angle (ID/safety). Measured spread over 4 angles **0.0 mm** → mech right.
- Mech wedge formula vs placement: **0.0 mm** error.
- Hold-down 1,300 N: judged **per bolt** (mech log), not per pair.
- "Ø24 washer": DIN 9021 M5/M6 are 15/18 OD → buy M6×24 penny washers.
- Tip 1.47 / 1.79 / **1.72** (CG +30). Jaw 100 vs 60 wide → 120, pads |x| 30–60.

**Gaps found:** mech had no wedge→rail forward path (now: wedge front bears on the printed foot bar); ID's rear key into the jaw can't work (wedge rear is 13–138 mm ahead of the jaw); ID's daily ball-lock pin contradicts Q4; ID's "on its side, no bridges" assumed transverse notches: fore-aft channels give 10 mm unsupported ceilings; ID's 1.7 kg open frame can't print on its side with a far skin.

## 2. Gate-3 re-runs (ESTIMATE cars, approximate meshes)
| check | result | control |
|---|---|---|
| fit 13 cars × A/B × 0–30 | B 30°: hip +14…+57, seat +31…+47. A 30°: hip −83…−6, seat +56…+84. Legs (wheel off) clear at 30° 13/13. Knee <25 (wheel on) at some angle: 9/13 A, 6/13 B. Roll bars UNDETERMINED | C1 129, C2 −475, C3 0.700, C4 0.0 |
| strength, 16 items, PETG 60 °C | min 2.17 (chair M6 head); rails 2.66/2.18; jaw 2.67; rim lip 2.40; hold-down 2.69; T-nut 3.66; goalpost 3.06 | Ø18 1.42, 6 mm jaw 0.96, PVC 0.46 |
| tip 15°, 104 poses | worst 1.72 | 0.65 |
| kit-off traps | foot (box 12 inside) 0.0; rail slots 1.5/0.8; jaw throat 0.0; empty deck 2.0 | all red |
| keying ×4 | right way 0.000; 180° FAIL ×4 (contact 8–10 mm up, 33–40 cm³) | red ×8 |
| print on side ×4 | 0 unsupported, 0 mm²; square channels 2 unsupported; upright FAIL (20.4 bridges) | red |
| pinch, lowering onto jaw | NOT RUN (CAD) | — |

## 3. Final concept spec
- **Deck:** 2 × 2020 fore-aft, **offset x −60/+75** (the key); ends 12 mm into printed blocks.
- **Feet:** mode B front foot bar on the opening's front wall + L-hooks under the ledge; mode A pads, M5 through the seat shell with printed plates, hook on the seat lip; side-wall locator only.
- **Wedge:** one solid PETG piece per angle, 176 wide, 20 % infill, on its side; channels 20.4 × 10, one 45° wall; front face on the foot bar; 2 × M5 T-nut hold-downs, 4 captive M6, Ø24 washers; colour + numeral + 0–3 ribs. h_w = rim − chair underside: raise = h_w(1 − cos θ + 0.0875 sin θ); set-forward = h_w(sin θ − 0.0875(1 − cos θ)) + 6; top = 12 + raise at θ.
- **Jaw:** 120 wide, 6 mm slot + 0/1/2 shims, 10 mm hook, printed on its back; pads 2 × 30×40, R8 ends.
- **Stay:** 2 × Al 25×3, B296 → jaw, one hole per car.
- **ATV goalpost:** 2 × 2020 uprights (~100) + crossbar in printed sockets; jaw clips on.
- **Battery cover:** closed PETG plate between rails; chair out to charge.

## 4. BOM (≈ ₪250/car, ESTIMATE)
2020 ×2 (1005001604693930) ₪45 (+₪22 goalpost); M5 T-nuts ×10 ₪10; M6×24 washers ×8 ₪5; Al flat 1 m ₪15; PETG ~2.4 kg ₪170; battery cover ₪10; screws from stock. Choice badge unseen: check the cart.

## 5. Parent sequence
**First fit (45–60 min):** measure → print, cut rails → seat out (battery cover) → rails into blocks, foot bar to front wall, hooks → jaw on rim, shim → wedge (one way), 2 bolts → chair, 4 M6 → stays → rock test, pad gap ≤ 2 mm, knee/wheel per angle → plug holes.
**Angle change (child out, ~10 min):** stays off → chair off → swap wedge → chair on → stays, same holes → check.

## 6. Measure on a real car (Jeep first)
Seat-back top above the seat; seat above floor; floor length back face → front wall; dash height/shape; wheel rim height, distance, removable?; lowest body rim above ledge; opening L×W, ledge widths; ledge vs old seat top; seat-back thickness; rim wall thickness/type; roll bar; battery and seat fixings; photos with tape.

## 7. Coupons and tests
(a) jaw on real PE rim ≥ 1 kN, also after 60 °C soak; (b) 2020 + T-nut + Ø24 washer ≥ 2.6 kN per bolt; (c) thin 0° wedge rejects 180° by hand; (d) mode A on a real seat ≥ 1.4 kN forward; (e) 30° wedge print time/mass; (f) 25 kg, 3 × 50 mm step at 0° and 30°, gap ≤ 2 mm after; re-run fit on the measured car.

## 8. DECISIONS to log (lead)
- **D-cm-004 RECOMMENDED** (not owner-confirmed): R2-A, seat-out first (`page/index.html.question.json`).
- **CLOSED by evidence:** stay one hole per car; keying by offset rails; forward path wedge → foot bar → car wall.
- **REJECTED:** hold-0° raise (86–169 mm); B-low except 0°; 2040 across; ball-lock pin; rear key into jaw; upright print; square channels; Ø18 washers 1.42×; 6 mm jaw 0.96×; closed-skin open frame on its side.
- **OPEN:** Q1–Q4; car measurements; mode A full speed (d); roll-bar head clearance; lowering pinch (CAD).
