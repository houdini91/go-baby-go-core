# Car mount r8 (D-cm-031): child-safety / ergonomics proposal

2026-12-03. A paper review, read-only; no probe has been run yet. Sources: DECISIONS D-cm-013/014/021/023/030/031, page10, back/NOTE, round5c/NOTE + `round5c/work/chairmod5c.py`, chair_facts, and the r1/r2 safety hazards (H1–H22 still apply). Frame: chair mm, −Y front, Z up. **ESTIMATE** marks any number that is not measured. The probe commands are in `hazards.md`.

## Ruled out first (the number that rules each one out)
- **A front-lock slot that is 5.5 wide** (round 5c `SLOT w=5.5`, through a 10 mm floor plus a 3 mm channel = 13 deep). With the kit off, this is exactly the 5.5 probe in an opening ≥ 10 deep, so it fails TRAP-KITOFF at the boundary. **Fix: ≤ 5.0 wide (the M5 shank is 5.0), or cover the slot with the kit off.** The slider washer (11.4×20×3) comes loose when the screw is out, and it is a small part (H15). Make it captive.
- **Lego extensions held by friction or by studs alone** in the back load path: this breaks "no friction-only joints". The studs locate; one screw retains the whole stack.
- **A static CG ahead of the front bearing line, with nothing designed for it.** 5y P95 seated CG y −50 (chair_facts). The pivot is at y −90 + overhang o, so **o > 40 mm puts the parked child on the rear bolts in permanent tension**, and the hot car turns that into creep. At 0.5 g braking the resultant reaches y ≈ −163 (h ≈ 226 mm, ESTIMATE). So the rear bolts already work in braking; the overhang cuts their lever from 144 to 144 − o mm.

## Hazard map
| # | hazard (motion / opening) | who / body part | rule |
|---|---|---|---|
| S1 | The chair lowered 78–136 mm along the back over the key: shear at the rail mouth against the key top, plus the underside closing on spools/strips (H22) | parent's fingers | PINCH-5, PROBE-CLOSE |
| S2 | Stacking the extensions: mating faces close to 0 | parent's fingers, on the bench | PINCH-5 (**Q-a**) |
| S3 | Gap between the chair back and the seat back (extension missing or 1 short, wrong wedge): the chair rocks, so the gap opens and closes on bumps | a sibling's or the child's hand down the 35–125 mm side gap | PINCH-5; r2 rule gap ≤ 2 or ≥ 12 |
| S4 | **Two wedges:** a vertical channel between them, as deep as the wedge (3–93 mm) | fingers, 2–5 | TRAP (kit on and kit off) |
| S5 | **Kit-off chair** (wheelchair/bike): rail 20 mouth / 30 inside / 7 deep; lock slot; slider channel 12×3; sockets 26×10×3.5; M6 holes (H13, 17 mm FAIL, Q2 open); new zip-tie/screw points | fingers, hair | TRAP-KITOFF |
| S6 | **Car kit left in the car, chair out**, so another child sits on the bare seat: key or wedge stack, nut pocket, screw heads at back height; spool tops under the thighs | the back, the thighs | edges R ≥ 1.5, no proud heads (**Q-b**) |
| S7 | Overhang: the front-support "nose" part and its screws in the leg zone (y < −90, z −100…110); a foot tucked under the overhang | shins, calves, ankles | R 8–10 leg edges; foot trap |
| S8 | Forward placement: the knee moves toward the wheel by o; head clearance improves | knees | H8: knee ≥ 25 mm, or the wheel off |
| S9 | Screw tips (self-tappers ≤ 3 mm behind the seat back; longer when they pass a stack), M6 head + Ø20 washer proud **≥ 0.9 mm** in the 4 mm counterbore (page 10 lists 8 washers), zip-tie tails | thighs (insensate skin), hands | H12; page-10 Q1 exception |
| S10 | Hot car 60–80 °C (ESTIMATE): PETG creep under screw heads and countersinks, so clamp loss and rattle, then S3 | everything | STR at 60 °C, no preload-only joints |
| S11 | Too many extensions; a forgotten front lock; the wrong-angle wedge; a forced chair; L/R wedges mixed | the whole child | poka-yoke (below) |

## Rules each concept must meet
1. **No motion near the child:** tilt, wedges and extensions change only with the chair lifted off and the child out. Every closing motion is a hand push.
2. **Openings:** each new slot or hole (lock slot, zip-tie, screw points, the space between wedges, extension sockets) is **< 5.5 or ≥ 12 in its narrow dimension, or < 10 deep**, kit on AND kit off. None on child-contact faces (seat top, back front, arm-rest tops and inner walls), and no zip tie across the harness webbing (H14).
3. **The back gap after fitting is ≤ 2 mm** at every angle and every stack; there is never a "nearly touching" 5–12 mm gap. Positioning stays "push until it touches" (round 5c).
4. **Max stack enforced by shape:** one through-screw per stack, from the listed lengths only. Over the max stack, the screw **cannot reach** its nut (0 threads engaged, visibly loose); at every allowed stack it engages ≥ 5 mm (1 d). The wedge face piece is the terminal part (no studs on its seat-back face), so it can only go last.
5. **Wedge keying:** one angle = one colour + a big embossed number visible with the chair on. If there are 2 wedges, they are a joined pair or have a key unique to each angle, so a mixed L/R pair can't seat. Turned 180°, a wedge collides by ≥ 5 mm (r2 H17).
6. **A forgotten front lock** must show: the slider washer is captive on the screw, and the cushion strap passes over the head, so a missing screw leaves a visible hole. With the bottom bolted, the rail still holds fore-aft and sideways, so this is a tell, not a fuse.
7. **A forced chair:** a ≥ 3 mm × 45° lead-in on the rail mouth and key top. INSERT ≤ 25 N. A rail lip under a 50 N misaligned push ≥ 2× (cross-layer allowable, hot).
8. **Overhang:** the nose part stays behind y −90, or is R ≥ 8 with no fastener ends; no downward-facing edge under the overhang. The space under it is closed, or ≥ 60 mm tall (ESTIMATE, a 5y foot) so a foot leaves the way it came in. A child's push on the front edge (2 × 25.6 kg) deflects the front edge **≤ 2 mm**.
9. **Edges:** R ≥ 1.5 everywhere fingers reach; R 8–10 in the leg zone and on the stack ends facing the cockpit; cut car-seat edges deburred or trimmed.
10. **Tips and heads:** self-tapper tips ≤ 3 mm into a closed cavity at EVERY stack (screw length per stack in the BOM). Nothing proud of seat top z 20: ISO 7380 with no washer under the head, or a deeper counterbore (a chair change). Zip-tie tails flush-cut, heads away from the child.
11. **Hot car:** every sustained load (S10, and the overhang at o > 40) on a printed bearing face ≤ the 60 °C allowable; joints locate by shape; Ø20 washers or slider plates under heads; no DIN 7991 cone bearing straight on thin PETG.

## Gate-3 probes and limits (commands in hazards.md; each has its red control)
| probe | tool | limit |
|---|---|---|
| S1 lowering along the rail (0,−0.087,−0.996 at 0°; rotate per angle), travel 140 | `pinch.py` + `probe.py close` | 0 mm² / 0 centres |
| S2 stack push, keep = grip faces | `pinch.py` | 0 mm², or the owner answers Q-a |
| S4/S5 kit-on and kit-off traps: lock slot, channel, rail, sockets, tie points, inter-wedge channel | `probe.py trap` | depth < 10 |
| S3 gap at every angle × stack × car | paper/section + install feeler | ≤ 2 mm |
| Max stack + 1 → screw engagement | paper/BOM, `assembly.py` | 0 threads; allowed ≥ 5 mm |
| Wedge 180° and L/R swap | `assembly.py` | collide ≥ 5 mm |
| S8 knee to wheel at o, per car | fit2d/section | ≥ 25 mm or wheel off |
| Pitch: pivot vs CG, rear-bolt tension at o, 0.5 g and static | `strength.py` | ≥ 2× hot; static creep ≤ allowable |
| S7 front-edge deflection | `strength.py` | ≤ 2 mm |
| S10 coupon: M6 + washer through 16 mm PETG and a stack, torqued, 70 °C 8 h | bench | no play > 0.5 mm, no cracks |

## Veto criteria (any one vetoes the concept)
A TRAP or PINCH fail I can't attribute to an owner question; a closing gap with the child seated; a back gap 5–12 mm at any angle or stack; a stack that over-stacks silently or relies on friction; a wedge or pair that seats wrong; fastener tips or heads on a child-contact face; a nose part or edge < R 8 in the leg zone; knee < 25 mm with the wheel on, at any allowed o; a sustained hot load with no creep check; a loose small part.

## Unclear rules: explainer questions, not my own reading
- **Q-a:** do bench-stacking faces count under PINCH-5? Every stacked joint closes to 0.
- **Q-b:** is "car kit left in, another child on the bare seat" in scope?
- Q2 (the M6 holes, 17 mm) and page-10 Q1 (screw tips) are still open with the owner.
