# Car mount: off-the-shelf parts and practice research (r1)

Date: 2026-12-01. All URLs are in `links.json`.
- Prices: ILS from search pages; many are first-item promos.
- **The Choice badge was not visible in the fetched HTML.** `choice: null` means "check in the app".

## 1. GoBabyGo practice
- **Fixing to the seat or body:**
  - Harness straps riveted to the seat with finishing washers (Children's WI).
  - Belt fixed into the body with a self-tapping screw and washer, about 1 inch from the wheel well (FRC 1939).
  - "2 screws into the seat" (NAU).
- **Frames:** 1-inch Sch40 or ¾-inch PVC, padded with pool noodles. One NAU build strapped the 5-point harness to a PVC back frame.
- **Back support:** a kickboard or boogie board on the seat back with Velcro, because the cars recline.
- **Lessons:**
  - Luggage straps "not particularly effective"; screws through seat holes over 2 PVC tubes held (Hackaday).
  - A long frame tipped forward when stopping (Hackaday).
  - The seat's fixed tilt sat off-flush on the PVC, and 4 seat holes did not match 2 frame holes. NAU fixed it with a Y-joint and a printed drill guide.
- **Zip ties:** only seen on wiring.
- **No data:** no source has a generic seat interface, tilt, or published mount failure data.

## 2. Tilt and recline
| Source | Mechanism | Angles |
|---|---|---|
| Rifton Activity Chair | Lever with a safety lock | 15° forward to 15° back (hi-lo base: to 25° back) |
| Firefly GoTo floorsitter | Recline arm with discrete holes | 26 positions, 106–140° |
| Car seats | Adjustable foot with detents and an angle indicator | Rear-facing 30–45° |
| Bobike / Hamax / Thule | Seat bolted to a rack bracket (120–175 mm) or frame clamp (Ø28–40 mm); Go Maxi uses one knob | — |

**The owner's bike-chair idea is the Bobike/Hamax pattern.** It argues for one fixed hole pattern under the chair, with a car-specific adapter below it.

**Angles:**
- No evidence-based standard exists (systematic review).
- RESNA: posterior tilt under 15° does not relieve pressure. Studies used 25–45° tilt. Anterior tilt helps postural control.
- **Suggestion: 0°, 10°, 20°, 30° posterior.** No anterior tilt in a car that brakes. Confirm the set with the child's PT.

**Mechanisms, best first:**
1. **Pivot bolt plus an indexed pin plate on each side (double shear).**
   - At R = 70 mm, 10° steps are 12.2 mm apart.
   - Lock with a Ø6 ball-lock pin, or an M8/M10 indexing plunger that has a rest notch.
2. **Printed wedges** (0/10/20/30°): no moving parts, but changing angle needs tools.
3. **Rotating bracket with several bolt holes** (the Firefly arm pattern).
4. **Sofa ratchet hinge: avoid.** It locks one way only and releases on over-travel.

## 3. Generic clamping (no factory holes)
- **Through-bolt plus backing plate (baseline).**
  - Bodies are thin PP/PE (about 2–3 mm), so the plastic fails first.
  - Spread the load with a printed PETG plate about 40×60 mm, or DIN 9021 / penny washers.
  - Use 4 or more M5 bolts (DIN 7991) per part.
- **Well nuts (M5 rubber with brass insert):**
  - For blind holes. Wikipedia says they are "not particularly strong".
  - No pull-out data exists, so coupon-test them. Use only for secondary or locating loads.
- **Metal rivet nuts:** they crush and spin in soft PE. Avoid. DIN rail and mini-strut: skip.
- **Rim/ledge clamps** (printed jaw plus M5 through-bolt):
  - The plastic creeps, so they loosen. Add a locknut and re-check.
- **Toggle clamps** (GH-201B, rated 100 kg): fast, but vibration can release them. Use only the latch-with-catch type, or add a safety pin.
- **Adjustable cross-bar across the battery bay or the side walls:**
  - 2020 extrusion takes **M5 T-nuts**, which match the stock screws.
  - Sliding end pads cover any width, so this is the best generic answer for mode (b).
  - 20 mm PVC with clamp saddles also works, but it is less stiff.
- **Straps** (25 mm cam or ratchet, labelled "250 lb"):
  - Good as a secondary tether, or around the original seat in mode (a).
  - As a primary fixing they creep, and ratchet straps crush thin walls.
- **Rear-wall stabiliser:**
  - In compression: a large printed pad, or 2020 / Ø8 carbon struts.
  - In tension: 1–2 through-bolts with a backing plate.

## 4. AliExpress shortlist
| Need | Item ID (aliexpress.com/item/ID.html) | Variant | Price |
|---|---|---|---|
| Ball-lock pin, 304 SS, pull ring | 1005013552592319 | Ø6 mm | ₪10.59 |
| Indexing plunger, SS, with rest notch | 1005013662491003 | M8/M10 | ₪20.79 |
| 20 mm PVC tee/cross, 3–6-way | 1005003135254803 | 20 mm | ₪3.70+ |
| 20 mm PVC clamp connector | 1005005099695120 | 20 mm | ₪6.39 |
| CNC aluminium tube clamp | 1005007648063143 | 16–30 mm | ₪19.49 |
| 360° cross clamp | 1005012914693457 | bore unconfirmed | ₪14.90 |
| Rubber/brass well nut | 1005006221899366 | M5 | ₪6.17 |
| DIN 9021 fender washer, 304 SS | 1005012225052954 | M5 | ₪3.70 |
| Toggle clamp GH-201B, rated 100 kg | 1005007009714855 | ×4 | ₪34.44 |
| Latch clamp, rated 181 kg | 1005012134976485 | — | ₪14.93 |
| 2020 extrusion, cut to length | 1005001604693930 | 400–600 mm | ₪21.54 |
| Cam-buckle strap | 1005013089821170 | 25 mm × 1 m | ₪3.67 |

**Gaps:**
- No true 20 mm Kee-Klamp-style swivel tee was found. Use printed PETG clamp halves with M5.
- The fittings are metric OD 20 mm. US GoBabyGo ½-inch pipe is 21.3 mm OD.

## 5. Safety
**Toy standards** (STC comparison of EN 71-1:2014+A1 / ASTM F963-17 / ISO 8124-1):
- **Sideways stability:** 10° incline with the legs free, **15° with the legs restricted** (our case). Load 25 or 50 kg.
- **Fore/aft:** must not tip. (EN 71-1 was revised in 2026; re-check.)
- **Dynamic strength:** 25 or 50 kg, driven 3 times at **2 m/s into a 50 mm step**.
- **Overload:** ASTM uses 3× the 95th-percentile child weight. ISO 8124 uses 80 kg for 36–96 months.

**Other standards** (several paywalled):
- **EN 14344:2022** (bike seats, 9–22 kg): vertical and lateral dynamic tests.
- **EN 1888** (strollers): 9–15 kg test masses.
- **ISO 16840-3:2022:** static, impact and repetitive strength of postural supports.
- **Wheelchair tie-down (ISO 7176-19 / 10542):** 20 g at 48 km/h, which is not relevant in magnitude. Borrow the concept: **seat-to-vehicle securement separate from the occupant restraint, with the harness anchored to the seat.**

**Design loads** (28 kg, v ≤ 2.2 m/s):
- **Braking:** about 0.5 g, so about 140 N.
- **Wall or kerb hit** (50 mm crush):
  - About 5 g, so **about 1.4 kN forward** at the seat centre of gravity, 150–250 mm up.
  - That gives 200–350 N·m of moment, which puts the rear bolts in tension.
- **Vertical:** 3 × 28 kg ≈ **850 N**.
- **Tipping:**
  - Sideways at 15° with the seat's centre of gravity raised.
  - Backward at 30° tilt.
- **Proof test:** 1 kN forward and 850 N vertical static on each configuration, plus 3 step-drives with a 25 kg sandbag.
