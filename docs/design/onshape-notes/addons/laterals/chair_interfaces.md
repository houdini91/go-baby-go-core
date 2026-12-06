# Lateral trunk supports: chair interfaces and mounting options (ideas stage)

2026-11-17. Analysis only. **Nothing in Onshape was changed.**

**Constraint:** use only features already on the printed PoC chair. No chair part gets reprinted.

## TL;DR
- **The wings are not lateral trunk supports.** At pad height they sit **46–68 mm per side** away from the chest. They also end at y ≈ 67–85, which is 35–55 mm *behind* the widest part of the chest (y ≈ 25–35). They contain the head and shoulders. They don't hold the trunk.
- **Best existing mount: the "wing pivot".** It is actually a **tongue receiver** in the front tip of each wing:
  - a pocket **10.0 wide × ~51 tall × ~32 deep**, opening on the flat front face of the wing;
  - crossed by **2× M5** at z 228 / 261 (33 mm apart), each with a **Ø15 counterbore** on the child side and an **8 AF hex nut pocket** on the outer side;
  - nothing in the CAD uses it.
- **Recommended:** a printed **tongue + vertical rail** that bolts into that pocket with the existing 2× M5, plus a **sliding pad carriage** on the rail.
  - Height range: pad top z ≈ 200–355, which covers 2y P5 to 5y P95.
  - Width: set with spacers or a slot, about 0–30 mm.
  - Swing-away: a vertical hinge pin, or swap the two M5 cap screws for thumb screws so the whole unit lifts out.
- **Also worth noting:** `support_left/right_wing` are **not brackets**. They are 1.5 mm plates coplanar with the wing front face, touching the wing along one 10 mm line, 3.1 cm³ each. They look like modeled **print supports** for printing the wing on its front face. They can't take load.

Renders:
- `laterals_front.png`: front view, pad zones, 2y P5 / 5y P95 torsos, mount points A–E
- `laterals_top.png`: top view, torso ellipses vs chair sections at pad-top height
- `wing_tip_receiver.png`: close-up and mid-plane section of the pocket

---

## 0. Data and conventions
- Geometry comes from the **current Main workspace** of GbG_chair_forth, Part Studio 1 (eid 1c89007ad952836e45a389e2). I used 2 GET calls from the browser session: `/tessellatedfaces` (fine chord) and `/bodydetails` (exact B-rep surfaces).
  - Files: `chair_mesh/chair_all_tessfaces.json`, `chair_mesh/chair_bodydetails.json`.
  - Per-part STLs built from them: `chair_mesh/chair_{base,left_arm_rest,right_arm_rest,mid_back,top_back,left_wing,right_wing,support_left_wing,support_right_wing}.stl`.
  - The STLs are open-edge per-face tessellations. Fine for sections and ray casts, but **not** for slicing.
- Frame: chair origin, mm, **Z up, −Y is the front**, mirrored about X = 0.
  - **The `left_*` parts are at +X** and `right_*` at −X. All numbers below are for the +X side; mirror x for the other side.
  - The seat pan top is at z = 20, so "seat+N" means z = 20 + N.
- The back and wings recline about 5° (axis component −0.087). Features move back about 8.7 mm in y per 100 mm in z.
- Scripts are in `addons/laterals/tools/`:
  - `load_chair.py`, `hole_inv2.py`, `wing_secs.py`, `tip_secs.py`, `freewidth.py`, `child_fit.py`: run with `../../.venv/bin/python`
  - `rend.py`, `render_laterals.py`, `render_tip.py`: run with system `python3`, because the venv has no matplotlib

## 1. Inventory of mountable features

### 1a. Wing (`left_wing`, x 60.5–161.5, y 65.5–143.8, z 179.3–390)
The wing is a curved shell about 18–20 mm thick wrapping the back corner. In plan view its inner face is an arc of R ≈ 65–80 mm, with the centre near (61–76, 42–62).

| # | Feature | Position (left side) | Size / orientation | Status |
|---|---|---|---|---|
| **W1** | **Tongue receiver pocket** (NOTES calls it "wing pivot") | Mouth on the wing front face. Mouth centre ≈ (152, 80, 242). Pocket mid-plane d = 15.7 from P0 = (131.3, 80.7, 227.8) along the M5 axis. | **10.0 wide** (between cheek faces at d 10.74 and 20.74 along the M5 axis (0.795, 0.605, −0.053)). **~51 tall** (z 216/218 → 266/268, follows the recline, R4 corners). **~32 deep** from the front face (t −13 → +19). The pocket runs along t = (−0.607, 0.792, −0.069), so the mouth faces **forward and outward**, 37° off −Y. | **Free.** Nothing in the CAD occupies it. |
| W2 | M5 cross-bolts through W1 | Axes through (131.3, 80.7, 227.8) and (132.1, 83.4, 260.7), direction (0.795, 0.605, −0.053), 33 mm apart. They sit 13 mm behind the front face. | Stack from the child side: **Ø15 counterbore** (spot-face on the inner face, floor at d 3.2) → inner cheek 7.5 mm, Ø5.3 → pocket 10.0 → outer cheek 7.0 mm, Ø5.3 → **hex nut pocket 8 AF, ~2 deep** on the outer face (d 25.7–27.7). Grip from counterbore floor to nut-pocket floor is **22.5 mm**, so with a 9.6 mm tongue the bolt is **M5×25 socket head** (nut flush). | Free in the CAD. **Check whether bolts are fitted on the printed chair.** |
| W3 | Outer cheek, apparently a clamp flap | Outer side of W1, x 146–161.5, z ≈ 213–273 | A 7 mm cheek. It seems to be separated from the wing body behind it by a 6 mm slit (vertical R3 at (143.6, ~107)), so it joins the wing only above and below the pocket. Tightening the M5s squeezes the tongue. *Inferred from sections; confirm on the part.* | — |
| **W4** | Wing front face (flat) | Plane normal (0.607, −0.792, 0.069). x 131.5–161.5, z 179.5–325. Most-forward edge (inner corner) at x ≈ 136.9, y = 66 (z 200) → 85 (z 345). | **30 mm wide × ~145 tall flat face**, 2618 mm². W1 opens into it at z 216–268. Above z ≈ 330 the wing rounds over. | Free (it was the print-bed face) |
| **W5** | Vertical strap slots, 2 per wing | Slot walls at **x 98.15 / 101.15** and **x 115.55 / 118.55**. **z 202–272** (≈70 tall, follows the recline). They run through the shell in Y; on the inner face they open at y ≈ 100–110 (x 100) and y ≈ 93–100 (x 117). | **3.0 × 70 mm** each, with a 14.4 mm bar between them. Takes webbing ≤ ~2.5 mm thick and ≤ 65 mm wide, running horizontally around the wing. | Free, unless a chest strap uses them |
| W6 | Wing ↔ back M3 column, wing side | x 75.5, z 204 / 244 / 284 / 324 / 364. Axis (0.477, 0.875, −0.077), i.e. 61° off X, pointing rear-outward. | Ø3.3. Heads are on the back parts (see B3). | **Used** (structural) |
| W7 | Wing ↔ arm rest M3 | (141.3, 88.5, 186.6), axis (0.835, 0.533, 0.138) | Ø3.3. The Ø6.5 counterbore is in the arm rest. | **Used** |
| W8 | Vertical rod channel | x ≈ 107.5, y 113 (z 180) → 127 (z 389). Continues as a Ø6.3 channel down the arm rest pillar to z ≈ 0. | Teardrop ~Ø6.5, full height. It seems to reach the top face; confirm. | Enclosed. No lateral access. Purpose unknown (a skeleton rod?). |
| W9 | Ø8 cross hole near the top | (60.7→80, 139.8, 386), along X | Ø8 | Top edge; irrelevant for laterals |

The `support_left/right_wing` parts are 1.5 mm plates: one coplanar with W4, extending it inward to x ≈ 105, plus a horizontal gusset at z 286–287.5. They touch the wing only along x 117–127 at z 286–287. They look like modeled print supports for printing the wing face-down on W4 (the edges have interface teeth). **They are not mounts.** If they are still on the printed wing, they sit right where a lateral would go (x 105–135, y 48–100, z 268–304) and should be snapped off.

### 1b. Arm rests (`left_arm_rest`, x 60–165, y −90–126, z 0–198)
| # | Feature | Position | Size | Status |
|---|---|---|---|---|
| A1 | Vertical strap slots, 2 | x 98.15–101.15 and 117.45–120.45, y ≈ 82–119, **z 105–136** | 3.0 × ~31 | Free (waist/hip height, too low for chest) |
| A2 | Angled lap-belt slots, 2 | Side wall, about 45°, about 80 long | — | Used by the lap belt |
| A3 | Side M5 holes | (x 84→146, y −75.8 and 36.7, z 10) along X. Ø5.3 with an Ø9 counterbore on the outer side. Plus Ø6.15 at y −17.8. | M5 | Pan-level side mounts (pommel rods were proposed here) |
| A4 | Front cross holes | Ø10 along X at (88→113, −85, 15); Ø10 vertical at (160, −85, z 59–87); Ø8 vertical at (161, −86, z 0–87) | — | Front of the arm rest, low |
| A5 | Internal Ø10 bore | Along Y at x ≈ 143, z 144.4, y −27.6 → 63.7, inside the arm-rest top | Ø10 | Enclosed, no access |
| A6 | M3 column, arm-rest side | x 75.5, z 45 / 85 / 125 / 165 | Ø3.3 | **Used** |
| A7 | Inner wall face | Planar, normal −X, **x ≈ 135–143**, y −47…59, z 59–145. The arm-rest top is at z ≈ 146–150 and the wall is ~26–34 thick (x 135–169). | — | Free. A clip-over-the-wall is possible, but it is below the pad zone |

### 1c. Back (`mid_back` z 150–286, `top_back` z 268–391)
| # | Feature | Position | Size | Status |
|---|---|---|---|---|
| **B1** | mid_back M5 | **(±30, y 110→130.5, z 230)**, axis (0, 0.996, −0.087) | Ø5.3 through, **Ø10 counterbore 4.4 deep on the FRONT** (child side) | Free. **Rear is against the car wall** (below z 260), so a nut or bolt head can't stick out at the back. |
| **B2** | top_back M5 | **(±30, y 115.6→136, z 295)** | Same as B1 | Free. Rear accessible. Still open on the headrest-receiver top_back (checked on `FINAL/stl_v11`). |
| B2' | top_back M5 z ≈ 373 (x −37 / 0 / 37) | — | M5 | x 0 is used by the headrest. On the receiver top_back the lens covers x ±37 at the rear. |
| B3 | M3 column, back side (counterbore heads) | **(±68.5, y ≈ 106–124, z 165 / 205 / 245 / 285 / 325 / 365)**, axis (±0.477, 0.875, −0.077) | Ø3.3 with Ø6.5 counterbore on the angled corner face between back and wing (faces forward and inward) | **Used** (wing and arm rest to back) |
| B4 | Back joint M3 | x −35 / 0 / 35 at z 157 and 277 | Ø3.3 / Ø6.5. z 277 at x 0 is Ø5.2 / Ø12 | Used (segment joints) |
| B5 | Shoulder-harness slots | x ≈ −45…45 at z ≈ 205, 255 (mid_back) and ≈ 310 (top_back) | ~90 × 15 | Used by the harness |

### 1d. Free width between the chair sides (ray cast from x = 0, print supports ignored)
The wing front tip is the most-forward y where a side exists. Widths are 2 × inner x. The torso is centred at x = 0.

| z (seat+) | side starts at y | w @ y 70 | w @ 75 | w @ 80 | w @ 90 | w @ 100 | backrest front y |
|---|---|---|---|---|---|---|---|
| 180 (160) arm-rest pillar | 65 | 265 | 261 | 255 | 238 | 210 | 106 |
| 200 (180) | 70 | 267 | 262 | 257 | 242 | 216 | 110 |
| 220 (200) | 70 | 268 | 264 | 259 | 245 | 222 | 109 |
| 240 (220) | 70 | 271 | 265 | 261 | 248 | 227 | 111 |
| 260 (240) | 75 | — | 267 | 275 (pocket) | 261 | 237 | 114 |
| 280 (260) | 75 | — | 268 | 264 | 253 | 236 | (slot) |
| 300 (280) | 75 | — | 272 | 266 | 256 | 239 | 116 |
| 320 (300) | 80 | — | — | 267 | 258 | 243 | 121 |
| 340 (320) | 80 | — | — | 272 | 260 | 246 | 120 |
| 360 (340) | 90 | — | — | — | 267 | 249 | 121 |

- **Inner-face shape:** a near-vertical arc, R 65–80. It follows the 5° recline, so the front tip moves from y 66 at z 200 to y 85 at z 345.
  - At the front tip the inner face runs about **26° off the fore-aft axis**, converging inward toward the back. At y ≈ 100 it runs about 50° off.
  - The inner x at the front tip is ≈ 134–136 at all heights from z 200 to 345. The wing tip rounds off above z ≈ 350.
- **In front of the wing tips (y < 65–85) there is nothing**: no side at all at chest-centre depth.

## 2. Child fit (ages 2–5)
Sources: Snyder et al. 1977, UM-HSRI-77-17 ("1977"), and Snyder et al. 1975, UM-HSRI-BI-75-5 ("1975"). Both are hosted by NIST AnthroKids (math.nist.gov/~SRessler/anthrokids/, tables `data1977/*.htm`, `data1975/*.htm`). Sexes combined, mm.

| Measure | 2y P5 | 2y P50 | 5y P50 | 5y P95 | Source |
|---|---|---|---|---|---|
| Erect sitting height | 502 | 546 | 605 | 649 | 1977, groups 2.0–3.5 / 4.5–5.5 |
| Sitting mid-shoulder height | 284 | 313 | ~375 | 409–422 | 1975, 25–30 mo / 55–66 mo |
| Chest height at axilla (**standing**) | 599 | 648 | 781 | 867 | 1977 #62 |
| **Chest breadth at axilla** (standing, arms lowered onto the instrument) | **138** | **160** | **171** | **190** | 1977 #64 |
| Chest circumference | 461 | 505 | 548 | 597 | 1977 |
| Waist breadth | 143 | 160 | 178 | 195 | 1977 |
| Shoulder (bideltoid) breadth | 220 | 243 | 268 | 291 | 1977 #35 |
| Max hip breadth, seated | 171 | 190 | 205 | 230 | 1977 #11 |

**Derived, these are estimates.** Snyder has no sitting axilla height. I derived it two ways:
- (i) Sitting axilla = sitting height − (stature − standing axilla height). Means: 262 for 2.0–3.5 y, 282 for 3.5–4.5 y, 304 for 4.5–5.5 y.
- (ii) 1975 sitting mid-shoulder height − 6–7 cm. The shoulder-to-axilla drop is 61–64 mm from 1977 suprasternale − axilla height.
- The two agree within about 5 mm on the means.

Chest depth isn't tabulated. Ellipse-from-circumference gives 155–190 mm, which is probably an overestimate. I used 150 (2y P5) to 185 (5y P95).

| Case | Axilla above seat | Axilla z | **Pad top (axilla − 25)** | Pad zone (60/80 tall) | Chest B × D | Chest centre y |
|---|---|---|---|---|---|---|
| 2y P5 | ~220 | 240 | **z 215** | z 155–215 | 138 × 150 | ≈ 34 |
| 2y P50 | ~248 | 268 | z 243 | z 183–243 | 160 × 160 | ≈ 31 |
| 5y P50 | ~310 | 330 | z 305 | z 225–305 | 171 × 175 | ≈ 29 |
| 5y P95 | ~350 | 370 | **z 345** | z 265–345 | 190 × 185 | ≈ 27 |

**The pad-top range needed is z ≈ 215 → 345 (130 mm).** The whole pad envelope is z ≈ 155–345.

**Gap between chest and wing.** These numbers come from `child_fit.json`, a superellipse (n = 3) torso with its back against the backrest:
- **2y P5: 65–68 mm per side.** Free width at the wing front is 268 mm against a 138 mm chest.
- **2y P50: 56–58.**
- **5y P50: 53–54.**
- **5y P95: 46–48.**
- Measured from the chest's widest point to the wing inner line (x ≈ 134), the gap is **39–65 mm**.

**Does the chair already give lateral support? No.**
1. **Depth:** the wings stop at y ≈ 67–85. The chest is widest at y ≈ 25–35, and its front surface is at y ≈ −40 to −65. The wings cover only the back ~⅓ of the chest depth.
2. **Width:** gaps of 46–68 mm per side mean any child can lean 5–7 cm before touching a wing. Wing and shoulder contact only starts for big 5-year-olds (bideltoid 291 against a free width of ~250–265).
3. **Height:** the wings start at z 179. The 2y P5 pad zone (z 155–215) is mostly below and in front of them.

**What's missing:**
- a pad **~40–65 mm thick laterally** (shell plus foam, at size 0 to big);
- **forward reach to y ≈ 0–75**, pad depth ~60–75 mm, centred a little behind the mid-axillary line (y ≈ 35–40) so the upper arm hangs in front of and outside the pad;
- **~130 mm of height adjustment**, plus **~0–30 mm width adjustment**;
- a **swing-away or lift-out** for transfers.
- The mount arm must come from **behind** the arm. The wing tip is behind the arm, which suits that.

## 3. Mounting strategies (existing features only)

Design load used: **100 N lateral per pad**, applied at pad centre. That's a 12–20 kg child leaning into a 0.3 g turn, with margin. These are estimates; the first print gets a pull test.

### A. Tongue + rail in the wing-tip receiver (W1/W2): **recommended**
- **What it is:** a printed tongue, 9.6 thick × ~50 × ~30, slides into the pocket from the front. It is clamped by the existing 2× M5 (M5×25 SHCS, heads in the Ø15 counterbores, nuts in the hex pockets).
- Outside the mouth, a short plate bears flat on the 30 mm front face W4. That plate takes the outward push in compression.
- From that plate a **vertical rail** runs inward of the wing tip at x ≈ 115–125, y ≈ 55–70, from z ≈ 150 to 360. A **pad carriage** slides on it and locks with one M5 knob, or a pin in a hole ladder.
- **Height:** pad top **z ≈ 200–355** continuous on one rail. That covers 2y P5 (215) to 5y P95 (345). With two rail lengths (short or long) the 2-year-olds don't get a tall rail beside the head.
- **Width:** the pad inner face sits at x ≈ 69 (2y P5) to 95 (5y P95) plus foam. Use a horizontal slot in the carriage (±15 mm) or 0/15/30 mm spacers, plus a choice of foam thickness.
- **Strength:**
  - Torque about vertical: 100 N × ~60 mm ≈ 6 Nm. It is reacted by the tongue bearing over the ~25 mm pocket depth (~240 N on 51 × 25 mm, < 0.5 MPa) and by the plate on W4.
  - Vertical offset: ≤ 6 Nm across 2× M5 at 33 mm, about 180 N per bolt, about 5 MPa bearing in the 7 mm cheeks. That's fine for PETG.
  - **Watch points:**
    - the outer cheek is a 7 mm flap (W3);
    - the wing root is 5× M3 to the back plus 1× M3 to the arm rest, about 8 Nm at 100 N. Pull-test one wing first.
- **Swing-away:**
  - (a) A vertical hinge pin between rail and carriage, with a spring pin or knob lock. The pad swings outward and forward in front of the wing.
  - (b) Lift-out: swap the M5 SHCS for knurled thumb screws (head ≤ Ø14 to fit the Ø15 counterbore). Two screws out and the whole lateral slides forward.
- **Bolt or part:** remove the 2 M5 per side, if fitted, and refit them through the tongue. **No part removed or reprinted.**
- **Unknowns:**
  - What the pocket was designed for. Ask the original designer or Mikey.
  - Whether the printed wings have bolts or nuts in it.
  - The exact pocket height on the print (51–52 in CAD).
  - The tongue fit (print at 9.6–9.8 and test).

### B. Strap-on pad through the wing strap slots (W5)
- **What it is:** a printed saddle that fits the wing's inner arc (R ≈ 70–80), held by a 25 mm webbing loop through both slots around the 14.4 mm bar, with velcro. The pad block stands proud of the saddle.
- **Height:** the saddle can sit anywhere along the slots, z 202–272. The pad can overhang that by ±30, so **pad top z ≈ 230–300**. That misses the 2y P5 (215) and the big 5-year-old (345).
- **Width:** set by block thickness. **45–65 mm thick blocks** are needed, because the wing inner face is that far out.
- **Depth:** the wing face is at y ≈ 95–110 at the slots. The pad must cantilever 30–60 mm forward of the wing tip to reach the chest side, so the strap ends up carrying a twisting load.
- **Strength:** the lateral push goes straight into the wing (good). The forward overhang twists the saddle on its strap (meh).
- **Swing-away:** none; it's removed by velcro. **No bolts touched.**
- It conflicts with a chest strap if one runs through these slots.
- **Best use: a quick, tool-free trial pad** to find out whether a child needs laterals at all.

### C. Clip-on over the wing front edge (W4)
- **What it is:** a C-clip that wraps the tip: inner face, the 30 mm front face, and the outer face. It is clamped by a thumb screw against the outer face. A pad arm comes off the inner leg.
- The outer boss (z 213–273) interrupts the outer face, so the clip runs only in **z 280–325** or **z 180–210** windows. Alternatively it can bridge the boss and drop a pin into the pocket mouth.
- **Height:** two windows. Pad top ≈ 210–260 (low clip) or 300–350 (high clip).
- **Width:** arm length or spacers.
- **Strength:** friction plus one screw on a curved, layered shell. It can slide down under load unless it is keyed into W1, and then it is basically option A.
- **Swing-away:** the clip slides off upward. **No bolts touched.**
- Weaker version of A. Only worth it if the pocket turns out to be blocked on the real chair.

### D. Back plate on the back M5 holes (B1 + B2): symmetric single part
- **What it is:** a thin plate (4–5 mm) on the backrest **front** face, bolted with 4× M5 at (±30, 230) and (±30, 295). It has windows over the harness slots B5. Wrap-around arms leave the plate at x ±60…80 and come forward along the chest sides to y ≈ 0–40, carrying the pads.
- **Height:** vertical slots in the arms give pad top **≈ z 200–340**.
- **Width:** horizontal slots give a continuous **±20 mm** (the best width adjustment of all the options).
- **Strength:** 4× M5 plus plate bearing on the backrest. The arms are long cantilevers (~80 mm forward plus ~40 sideways), so they need a deep section and will flex.
- **Problems:**
  - (1) **The rear of B1 (z 230) is against the car wall.** It needs a flush rear fastener (sex bolt or barrel nut with a ~1.5 mm flange), or use B2 only, plus a lower hook.
  - (2) The plate sits under the child's back and over parts of the harness slots, which changes the seat depth by 4–5 mm.
  - (3) The bolt heads in the B1/B2 front counterbores end up under the plate, so the plate needs counterbores or the screws go in from the rear.
- **Swing-away:** pin-hinged arms at the plate. **Bolts:** 4 new M5 into free holes. Removing the chair from the car is needed to reach the rear of z 230.

### E. Brackets under the M3 column screws (B3): not recommended
- **What it is:** a 3–4 mm bracket clamped under two adjacent column screws on the angled corner face (x ±68.5). Pairs are available at z 165/205, 205/245, 245/285, 285/325 and 325/365, which gives **40 mm height steps**. An arm runs forward along the wing inner face to the pad.
- **Strength:** 2× M3 into PETG with a ~100 mm lever gives ~500 N per screw at 100 N on the pad. That risks pull-through, and it **loosens structural wing joints** every time it's adjusted.
- The bracket also sits right behind the shoulder blade.
- **Swing-away:** none practical. Listed only for completeness.

### F. (Small children only) post off the arm-rest wall (A7)
- A clip over the 26–34 mm arm-rest wall top (z ≈ 150) with a short post. A pad at z 155–215 suits 2-year-olds.
- It sits where the forearms and elbows rest and conflicts with the lap belt slots. Fallback only.

| | Height range (pad top) | Width adj. | Strength | Swing-away | Touches existing bolts? |
|---|---|---|---|---|---|
| **A pocket + rail** | **200–355 continuous** | 0–30 (slot/spacers) + foam | good (2× M5, bearing) | hinge, or thumb-screw lift-out | 2× M5 per side (free holes) |
| B strap-on | 230–300 | by block (45–65 thick) | OK, twists | velcro off | none |
| C edge clip | 210–260 / 300–350 | arm/spacers | weak unless keyed | slide off | none (thumb screw) |
| D back plate | 200–340 | **±20 continuous** | OK, long arms flex | hinged arms | 4× M5 (free holes; z 230 rear blocked) |
| E M3 column | 40 mm steps | arm | weak | no | **yes, structural** |

## 4. Recommendation
**A: the wing-tip receiver.**
- It is the only free, purpose-shaped, M5-clamped socket on the chair.
- It is already at the right place: the wing tip, just behind and outside the chest's mid-axillary line and behind the arm, at z 216–268, in the middle of the 215–345 pad-top range.
- It needs no new holes and no chair part off.
- Build:
  - **L/R tongue + bearing plate on W4 + vertical rail z 150–360**;
  - **pad carriage** with an M5 knob or pin ladder (height) and a ±15 slot or spacers (width);
  - pad: shell 4–5 mm + EVA/TPU foam 10–15 mm, 60–80 tall × 60–75 deep, contact face slightly concave;
  - **vertical hinge pin** at the rail for swing-away.
- Keep **B** (strap-on block) as a no-tools trial piece.
- Use **D** if a single symmetric part with fine width adjustment is preferred, and the z 230 rear-fastener issue can be solved.

## 5. Questions for Mikey before design
1. What was the wing-tip pocket with 2× M5 (W1/W2) made for? Are bolts and nuts fitted in it on the printed wings? Can it be used for laterals?
2. Were `support_*_wing` printed and snapped off? They look like print supports.
3. Is a chest strap planned through the wing slots (W5)? That decides whether B is allowed.
4. Is there any seat cushion on the pan? It raises the axilla by its thickness; I assumed seat surface z = 20.
5. Target child or children (age and size), and does a PT want laterals for posture or for containment in turns? That sets pad height and contact force.
