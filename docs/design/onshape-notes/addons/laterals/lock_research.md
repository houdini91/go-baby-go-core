# Swing-away lateral: lock mechanism research

Date: 2026-11-18. Builds on `aliexpress_scan.md`, `concepts_v03/index.html` (locks A–D) and `mech_research/*.md`. Those findings are not repeated here.
Tags: **(doc)** = read in the primary source, **(snippet)** = search excerpt only, **(inferred)** = my engineering reasoning.
AliExpress was checked 2026-11-18 in my own Chrome tab (prices in USD, he. site). Nothing was carted or bought.

## 0. Load case

- Working load: 150 N at a 60 mm lever = **9 N·m**. Failure target: 400 N × 60 mm = **24 N·m** (inferred).
- A child leaning outward pushes the pad toward *open*. The pad sits in front of a vertical axis at the back, so the lean torque always opens it. **The latch, not the stop, carries the lean load.** The positive stop only stops over-closing into the child (inferred).
- Force on a lock element at radius r from the hinge axis is F = T / r (inferred):

| r (mm) | 9 N·m working | 24 N·m failure |
|---|---|---|
| 6 (key through the axle, AEL/Metalcraft style) | 1500 N | 4000 N |
| 15 | 600 N | 1600 N |
| 20 | 450 N | 1200 N |
| 25 | 360 N | 960 N |

- A steel Ø5–6 pin in single shear holds about 5–8 kN, so it is never the weak point (inferred). **The weak point is PETG bearing** around the hole. Printed PETG gives roughly 35–50 MPa compressive yield, so use about 25 MPa allowable (inferred; no PETG pin-bearing paper found, see §4).
- Example: a Ø6 pin at r = 20 with 10 mm of engagement sees 1200 / (6 × 10) = **20 MPa at the failure load**. That works in PETG, with margin if the hole is lined with a brass or steel tube.
- A key at r ≈ 6 mm (through the axle) puts 4 kN into PETG. **It only works if the slots are metal.** That is why the commercial versions are machined aluminium (inferred).
- **Design rule:** put the latch pin far from the axis (r ≥ 18–20 mm), parallel to it, and line the hole with metal.

## 1. How commercial swing-away latches are built (patents)

All six use the same idea: **a spring-biased steel element, moving parallel to the hinge axis or radial to it, drops into a notch in the rotating knuckle.** They differ in where the element sits and what releases it.

### 1.1 US 9,717,637 B2: Lateral support assembly (Adaptive Engineering Lab, now Ki Mobility). Best "compact" template.
- Inventor R. S. Bucher. Filed 2014-10-08, granted 2017-08-01. Assigned to KI Mobility in 2023. Status: expired, fee-related (doc).
- **The button is the hinge pin.** Push-button 28 passes through the fixed attachment part 20 and the hinged part 22 and is the pivot on axis A-A. A rectangular **locking key 58 is threaded onto its lower end** and sits across facing slots 64 (fixed part) and 66 (hinged part). Spring 68 and collar 70 under the button head bias it up, so the key spans both slots and rotation is blocked (doc).
- **Release:** press the button down. The key drops fully into slot 64 and clears slot 66, and the hinged part swings about A-A, laterally outward and slightly back (doc).
- **Self-latch:** when the slots realign, the key "will snap or be biased back into the locking position" (doc). While the arm is open the key rides on the hinged part's face (inferred).
- A second, identical button-and-key joint sits at the pad end (axis B-B). Its slots are open at the bottom and the key is retained by its thread, so it is captive (doc).
- Figures: 2A exploded mounting portion; **3A–3C cross-sections locked and released**; 4A–4C the same for the pad joint (doc).
- For us: very compact and fully captive (the key is threaded to the button). **But the key works at r ≈ 5–8 mm.** In PETG it needs a steel key and **metal slots** (a steel washer or plate with a slot, captured in each knuckle) (inferred).

### 1.2 US 8,578,560 B1: Locking hinge with button release (Metalcraft Industries). Explicitly for lateral thoracic pads.
- Inventors Swinehart and Witherspoon. Priority 2010-12-30, granted 2013-11-12. Lapsed 2021 (doc).
- U-shaped frame bracket with flanges 54/56. **Barrel 2** rotates on pivot bushings 3 between the flanges and carries the pad bracket. Actuation rod 4 runs up the barrel centre (doc).
- **Button 6 on top**, with spring 10 between the button and the upper bushing. At the bottom, the rod carries an **L-shaped lock plate 5 whose flange 122 passes through aperture 124 in the lower frame flange into a semi-elliptical groove 116/118 in the barrel end** (doc).
- Press the button down and the lock plate drops out of the groove. The button stays down while the flange rides on the barrel end face. **When a groove comes round, the spring snaps the flange in, so it self-latches** (doc).
- Cover 9 closes the gap between the lower flanges to stop debris and **pinching** (doc).
- The lock plate passes through a slot in the fixed flange, so the load path runs fixed flange → plate → barrel groove. The plate is in shear at the barrel radius (inferred).
- Figures: 3A exploded hinge; **3B button down / unlocked, 3C–3D button up / locked**; 4 cross-section (doc).

### 1.3 US 10,973,330 B2: Lateral support for a seat (Rolapal Ltd, NZ)
- Inventor R. M. Scarlett. Priority NZ 2017-03-13, granted 2021-04-13. Active, to about 2038 (doc).
- Bracket 1 clamps around vertical pin 5. Hinge body 2 pivots on pin 5. **Horizontal bolt 18, spring-biased by spring 23 in bore 20 of the hinge body, enters recess 19 cut into pin 5** (doc).
- Release: **turn lever 17 through 90°**. Its angled cam face 21 rides on surface 22 and draws the bolt out. Turn the lever back to relock (doc).
- **Not self-latching** as written: relocking is a manual lever turn (doc). Still in force, so don't copy it closely (inferred).
- Figures: 2/3 locked/unlocked partial-internal views; 4/5 plan views (doc).

### 1.4 US 6,361,118 B1: Hinge mechanism for a trunk support apparatus (Freedom Designs)
- Melgarejo. Filed 2000, granted 2002-03-26, expired 2010 (doc).
- Pivoting **locking member 72 with a long locking head 78 drops into channel 76 under the hinge**, biased by a small compression spring 74 (0.75" free length, 0.240" OD, 0.032" wire). It self-locks when the hinge portions align. **Release by pushing an angled lever 77 under the front bracket**, angled 20–45° down (doc).
- Plates are anodised aluminium and the lever is stainless (doc).
- **Prior-art criticism that matters to us:** an older design used a spring pin in a receptacle released by lifting the hinge. "If the patient is leaning on the arm, the lock will not release" (doc).
  - That is good child-proofing: a loaded pin cannot be released.
  - It is also a carer annoyance: the carer has to take the lean off the pad first (inferred).
- It also criticises the Little toggle (§1.5): the small engagement area is weak (doc).

### 1.5 US 5,678,798: Swing away support bracket (Little; Adaptive Engineering Lab, now Ki Mobility)
- Priority 1992, granted 1997, expired (doc).
- Housing 30 rotates on axle 36. **Toggle 80**, pivoting on pin 84, carries a **tapered protrusion 94 that wedges into a tapered recess 92 machined in the axle**. Spring 100 pushes it in. Press the ridged end 106 to release (doc).
- "The taper must be shallow enough that load on the pad won't force the protrusion out." The **taper removes play, so there is no rattle** (doc).
- The same trick works for us: use a pin tip tapered about 5–7° per side, below the friction angle, so it self-holds without backlash (inferred).

### 1.6 Footrest latches: the self-latching ramp reference
- **US 4,176,879** (Everest & Jennings, 1979).
  - A plunger is biased **down** in a collar on the frame. The footrest tube has a **sloping cam surface with a receiving opening** (doc).
  - Swinging the footrest back rides the cam under the plunger, lifts it, and it **drops into the opening and locks**. A lever on the collar lifts the plunger to release (doc).
  - **This is exactly the click-on-close behaviour we want, with a plain round pin.**
- **US 3,854,774** (snippet): the swing itself cams the plunger against its bias.
- **US 4,722,572** (snippet): spring locking pin with a release lever.
- **US 7,635,142** (Ki Mobility, snippet): sliding pin retracted by a pinned-pivot lever.

### 1.7 Product manuals: behaviour to copy
- **Stealth UniLink laterals:** "Depress the quick-release button (A). The lateral will swing free through 134° on either side … will only lock in place when returned to its initial position." Self-latching, with one button (doc; Quantum/Stealth manual PDF).
- **Stealth "The World's Best Laterals":** "swing away 180° into an **open-locked** position. Depress quick release button again to return…" So it locks both closed and open (doc).
  - For us: lock-open is handy for transfers. A light ball-detent hold-open is enough; it does not need a second positive lock (inferred).
- **Spex (Medifab):** detent pin, plus a **separate locking pin for transport** to prevent accidental release (snippet; the PDF returned 403).
  - For us: an optional "belt-and-braces" screw for outdoor driving (inferred).
- **R82 Wombat / x:panda / Curo** (`mech_research/r82.md`): red push-down button on top of the hinge. Shared spare part "Lock Wombat" 9500001. Audible click.
- **Convaid Rodeo:** squeeze latch at the bottom of the lateral bar.
- **Comfort Company:** "press swing away control" (snippet; page blocked).
- **Pattern across the market (inferred):** release by a button on top of or below the hinge, or a squeeze lever behind/below. Always spring-return, always a click on close.

## 2. Off-the-shelf parts with the mechanic

### 2.1 Industrial self-latching plungers (best "buy the latch" option)
| Part | Mechanism | Size / load | Price | Embed |
|---|---|---|---|---|
| **Ganter GN 724.2 cam-action indexing plunger, chamfered pin, flange** (J.W. Winco) | Square pin with a latching face on one side and a **chamfer** on the other. "The plunger pin automatically latches into place when moved toward the latching surface." Pull the latch arm to release. A notch at the top of the cam holds it retracted (doc) | Sizes 13-20 and 20-30. Pin width 13 / 20 mm, flange square 20 / 30 mm, guide bore 6.1 / 10.1 mm. Spring 14→35 N (13-20) or 22→70 N (20-30). Hardened 431 SS pin and 316Ti spring (doc) | US $32.18 (1–49) (doc) | Flange bolts to the stalk. The chamfered square pin engages a rectangular notch in the swinging knuckle's lobe. The 13-20 is about 20 × 40 × 50 mm with the arm, so it just fits the envelope (inferred). This is the exact commercial "gate latch" mechanic. |
| GN 724.1 (weld-on) / GN 724.2 type B (arm parallel to flange) | same, chamfer position A1–A4 | (snippet) | – | Pick the chamfer position to suit the closing direction |
| GN 722.1 / 722.2 / 722.3 spring latches | Same body, **no chamfer**. Turn 180° to retract, with a notch rest (doc/snippet) | 722.1-8-20: Ø8 pin, about 135 N spring (snippet) | – | Not self-latching |
| **VEICHU VCN247 "Square cam action spring latch, lock-out, flange parallel to pin"** = GN 722.3 clone | Square pin; turn the lever 180° to lock out (doc, listing) | 20-8 … 30-20 | **US $8.12** (1005004934762914, Veich Store, 29 sold) | **Hack (inferred):** file or grind a 30–40° chamfer on one face of the square pin. It cannot rotate, so you get a GN 724 for $8. Hardened? Unknown, so test the file first. |
| VCN249 "rest type self-locking indexing plunger, flange mount" | index plunger with rest position | – | US $27.39 (1005009346371982) | dear, no chamfer |
| L-lever cam-action indexing plunger "FXVBK/PXVBK" (Misumi-style) | lever cam; rotating the lever retracts the pin | – | US $4.60 (1005012805245271, 4 sold) | round pin; add a ramp on the knuckle |
| KIPP cam-action indexing plunger K0348 | **release by turning the grip 180°** (snippet) | d5–d12 | Zoro listings | not self-latching by itself |

### 2.2 Cheap spring pin kits (the "pin + spring + knob" to put in a printed bore)
| Part | What it is | Price / ID |
|---|---|---|
| **Steel spring-loaded plunger latch, Ø6.5 × 45 mm** (crib/cabinet latch) | Ø6.5 rounded-tip pin, 17.8 mm pull knob, spring, 16 × 49 mm mounting plate with 2 screw holes, about 30 mm of pin past the plate (doc, listing drawing) | **US $2.33**, 1005007295754138 (xiebaowang Store, 5.0★ / 72 sold) |
| Uxcell plunger latches, **stainless**, Ø6/7 mm, 50/60/70 mm long | same type, stainless | US $3.65, 4000534724189 (107 sold) |
| Crib plunger pin set ×4 (pin + spring + cream plastic knob, no plate) | Bare pin, spring and knob, ideal to drop into a printed bore (inferred) | US $4.52 / 4, 1005013480738457 (Decor Delight, only 3 left) |
| CL225 304 spring-loaded pin ×2 | Chinese standard-number spring latch pin | US $2.49, 1005012940807034 |
| Index plunger M8, Ø5 pin (already in aliexpress_scan.md) | buy the **reset (non-rest) type**. With the rest type, a carer can leave it twisted retracted and it then will not relatch (inferred) | US $3.36, 1005001774599892 |
| 304 stainless micro compression spring assortment, OD 2.5–10 mm, L 5–50 mm | spare springs | US $1.60, 1005009279473234 (209 sold). 390-piece 24-size kit US $14.45, 1005010621075334 |
| Kayak/tent-pole V-spring button clips, Ø6–8 | V-spring snap button. Self-latches on a rounded head (inferred) | 1005006515523216 (US $1.50 / 10), 1005007084421566 (Ø6, US $2.39 / 10) |

**Kayak V-clips:** the button head is small (Ø6) and its bearing area is low, and a child could press a button they can see. Only use them as a hidden detent, not as the lock (inferred).

### 2.3 Whole folding/locking hinges (checked, mostly rejected)
- **Furniture self-locking folding hinges, 0/90/180°** (1005009456069828 US $6.52; 1005010539757214 US $14.09; 1005011643608152 US $7.21).
  - Pressed-steel leaf hinges, about 80–100 mm, with a sliding spring latch tab (doc photos).
  - Too big for 30 × 50 × 60. Sheet edges are exposed, and there is a scissor pinch point. Buyer reviews of a similar Amazon 180° hinge say it "only latches at 180°" (snippet).
  - **Reject.**
- **Rock West Composites push-button ratchet joint** (859090, 22 mm tube, 216° in 18° steps).
  - Plastic, 148 g, US $12.58 clearance, US shop (doc).
  - Vendor test: "ratchet fail @ 34.56 kg" at 100 mm. Their N·m figures are wrong by 10×: 339 N × 0.1 m = **34 N·m** (inferred from doc).
  - That is plenty of strength. But it is a face-ratchet that needs the button pressed to move, it does **not click shut by itself** (inferred), it is bulky for a 22 mm tube, and it will not be restocked.
  - This is the bought version of v0.3 concept D. **Reject for the lock, but useful as a strength benchmark: a plastic face-tooth joint holds about 34 N·m.**
- **Taco Marine F11-1126 / Trivantage 7/8" locking rail hinge**, 316 SS, push-button release (snippet).
  - For 22 mm tube bimini/rail. Large and costly. Could be an option if the stalk were 22 mm tube, but not otherwise (inferred).
- **Ganter indexing hinges** GN 437.4 (zinc, with detent: stainless 303 pin, spring and POM cap), GN 233.4, GN 239.4 (snippet).
  - Detent or "switch" hinges for doors. Holding torque is not published and they are sized for panels.
  - Not a lock that can take 9 N·m. **Reject** (inferred).
- **Southco C6/G6** = detent hinges; **E6** = constant torque. No lockable push-button version found (snippet). Reject.
- **McMaster** "lever-locking indexing hinges" for T-slot (snippet). Built for profile framing, too big.

### 2.4 Whole lateral hardware (second-hand donors)
- **Stealth swing-away laterals with push-button release, pair, used, US $70 on eBay** (itm 322846358945, snippet).
  - The hinge block could be cut free and embedded, giving the real mechanism with known strength.
  - The pads are adult size (8"), and availability is one-off (inferred).
- **R82 "Lock Wombat" 9500001** spare (`r82.md`): needs an Etac dealer, price unknown.
- **Invacare footrest latch housing**, US $19 right (item 1025454) (snippet). This is the US 4,176,879-style self-latching cam plunger, but sized for 22 mm footrest tubes.

## 3. Printable designs (Printables / MakerWorld / etc.)

None of these is load-tested anywhere near 9 N·m. They are all toys or concept models, but some show useful geometry.

- **Maker's Muse (Angus) indexing butt hinge**: print-in-place. A squared-off pin slides into a tapered track to lock; no metal (doc, Hackaday 2024-11-27; video t=467). Demo only.
- **Printables "Push button unlock rotation"** (166151): rotation lock freed by a push button. Proof of concept (snippet; 403).
- **Printables "Spring Loaded Lock V1.1 / V1.4"** (208480/214611), **"Spring-loaded latching mechanism"** (130253), **"Automatic latching mechanism for lids, heavy duty"** (950899): all-printed latches (snippet). Toys.
- **Printables 774238 "print-in-place hinge and locking/closure mechanism"**: 40 × 7 mm, printed on a P1S, printed coarse-screw pin (snippet). Toy.
- **MakerWorld "Spring-Axis Lock Folding Utility Knife"**: an M3 pivot, it **clicks locked when deployed**, a button unlocks it, and an optional Ø2 dowel locks the button. This is the closest "real" detent, the liner-lock family (snippet).
- **"Compact Push Latch" (MakerWorld)**: the author replaced the printed actuator arm with a **bent steel paperclip** because "plastic actuator arms tend to plastically deform over time". This independently confirms the rule: **printed springs creep, so buy the spring** (snippet).
- **Cults3D C-spring hinges**: bi-stable just past 0° and 90° (snippet). Detent only.
- **GrabCAD "Three axes hinge with lock mechanism"**: locks at 90° and flat with a key plus push button (snippet).
- **Field reports on PETG:**
  - A Winona State walker had PETG connectors **shear in static tests** and switched to CF-nylon (snippet).
  - A MakerWorld folding stool: **vertically printed hinge pins shear**, so print pins lying down (snippet).
  - A DIY PETG wheelchair side-guard mount broke after 3–4 months; ASA suggested (snippet).
  - The Make: DIY walker in PETG passed ISO 11199-1 (1500 N) by design (snippet).
- **Snap-fit design data:**
  - Fictiv/Core77 cantilever formula ε = 1.5·t·Y/L². Halve the allowable strain for Z-direction beams (snippet).
  - No PETG allowable-strain or pin-bearing data were found.
  - Khosravani 2023 (Polymers 15:1660, ASTM D5961 pin bearing) covers PLA/ABS (snippet).
  - **Conclusion:** the PETG lock must carry load in compression/bearing on metal-lined holes, never on a printed snap or printed spring (inferred).

## 4. Proposed lock designs, ranked

Common to all of them (inferred):
- Vertical hinge axle: **Ø8 steel** (M8 shoulder bolt or 8 mm stainless dowel) through two printed knuckles 15–20 mm tall. Total knuckle height 40–50 mm.
- **Concentric knuckle surfaces**, so the gaps stay constant as it swings: no scissor action, and the axial gap is ≤ 1 mm.
- Closed stop: a printed shoulder face of ≥ 10 × 15 mm, bearing face to face, plus 1 mm EVA.
- Open stop at about 80°, plus an optional ball-plunger hold-open dimple (the M5 ball plunger from aliexpress_scan.md).
- The pad edge to backrest gap is > 25 mm through the whole swing.

### Rank 1: "Ramp-latch pin": print the body, buy the pin and spring. US 4,176,879 footrest latch rotated to work along the hinge axis.
- **Sketch:**
  - The fixed stalk part carries a **vertical pin bore parallel to the hinge axis at r = 20 mm**.
  - A **Ø6 steel pin** (crib plunger latch 1005007295754138 Ø6.5, Uxcell stainless 4000534724189, or a bare Ø6 dowel + spring + printed knob) is spring-biased **upward** into the underside of a lobe on the swinging knuckle.
  - The lobe has a **brass/steel-lined hole** (Ø6 ID × Ø8 OD brass tube or a pressed stainless bush, 10 mm long).
  - Before the hole, in the opening direction, the lobe underside has a **25–30° helical ramp** about 4 mm high, rising to the hole edge.
  - Swing closed: the ramp pushes the pin down, it snaps up into the hole (click), and the shoulder stop prevents over-closing.
- **Release:**
  - The pin's lower end comes out of the **underside of the stalk**. The carer pulls a T- or ring-knob down 5 mm, or presses a lever up.
  - A child can't reach under the stalk behind the pad. Pushing on the pad loads the pin in shear, which makes friction lock it, as US 6,361,118 says.
  - Two-step in effect: unload the pad, then pull (doc + inferred).
- **Strength:**
  - 1200 N on the pin at 24 N·m. Bearing 1200 / (6 × 10) = 20 MPa on a brass liner spread over a Ø8 × 10 PETG seat, about 15 MPa (inferred).
  - The pin's fixed-side bore also bears 1200 N. Give it 15 mm of engagement in a printed boss or a second brass tube.
  - Expected PETG failure is **> 30 N·m** if printed with walls ≥ 4 perimeters and the bore axis vertical, i.e. layers perpendicular to the pin, so it loads across them in compression (inferred). **Verify with a hanging-weight test.**
- **Child-proofing:** the release is underneath and hidden, with a 20–30 N spring pull. The button is invisible from the seat.
- **Pinch:** the pin tip is hidden inside the lobe/stalk overlap. The ramp is under the lobe with a 0.5 mm gap.
- **Size:** fits 30 × 50 × 60 (axle + lobe r ≈ 26 mm).
- **Bought parts:** pin kit **US $2.33–3.65**, Ø8 dowel/shoulder bolt, brass tube Ø8/6 (generic), spring kit **US $1.60** (1005009279473234).
- **Print feasibility:** high. Two plain parts plus a ramp; no print-in-place.
- **Optional:** a tapered pin tip (5–6° per side for the last 3 mm) into a matching countersink, which takes out rattle like US 5,678,798.

### Rank 2: "GN 724-style chamfered square latch": buy the whole latch.
- **Sketch:** bolt a **GN 724.2-13-20** (US $32, J.W. Winco/Ganter) or a **VEICHU VCN247 20-8 with a ground chamfer** (US $8.12, 1005004934762914) to the stalk's back/underside, pin parallel or radial to the hinge axis.
- The square pin engages a **rectangular notch in a steel plate** (2–3 mm stainless, about 25 × 15 mm, screwed into the swinging knuckle lobe). Closing rides the chamfer and it snaps in.
- **Release:** pull the latch arm (GN 724) or turn it 180° to lock out (both).
  - Turned 180°, it stays retracted, so the carer can park it open. The risk is forgetting to unpark it.
  - Mitigation: the closed pad then has no click, and the arm stands proud as a visual flag (inferred).
- **Strength:** industrial hardened pin (13 mm wide square; other dimensions per the datasheet) bearing on steel. The weak link is the screws holding the plate into PETG: use 2× M4 into heat-set inserts (inferred). **> 40 N·m** likely.
- **Child-proofing:** the arm is behind or under the stalk. Pulling it needs a deliberate pinch-and-pull.
- **Look:** an industrial black part showing. The cover shell can hide everything except the arm.
- **Size:** 13-20 body about 20 × 20 mm flange plus the arm. Fits only just (verify the drawing).
- **Print feasibility:** trivial; the body is bought.

### Rank 3: "Button-is-the-axle key" (AEL US 9,717,637 / Metalcraft US 8,578,560). Neatest look, needs some metal machining.
- **Sketch:**
  - The hinge axle is a **Ø8 stainless rod with a push button on top** (R82 red-button look).
  - A spring under the button holds it up. At the bottom, a **3 mm stainless key plate (about 6 × 22 mm) is screwed into the rod end**.
  - The key spans a slot in the fixed lower knuckle and a slot in the swinging knuckle.
  - Push down: the key drops fully into the deeper fixed slot and the knuckle is free. Swing back: the key rides on the knuckle face and snaps up into its slot (doc mechanism).
- **Metal needed:** the slots must be **steel washers/plates (2–3 mm) with a keyway**, captured in both knuckles. The key works at r ≈ 6–10 mm, i.e. 2.4–4 kN at failure. Use a laser-cut part (SendCutSend-type) or file it from a stainless washer (inferred).
- **Child-proofing:** a button on top is reachable by a child's hand, so **flip it so the button is underneath** and pushes up, or recess the top button 3 mm flush in a shroud. Pad lean load jams the key, so it won't release under lean (inferred).
- **Captive:** the key is screwed to the rod; nothing loose.
- **Size:** the most compact. Everything lies on the axis (Ø20 × 50 mm).
- **Feasibility:** medium, because of the custom steel key and keyed washers.

### Rank 4: Screw/taper lock with handle (owner-acceptable fallback, or as a transport lock on top of Rank 1)
- An **M8 clamp-lever or plastic star knob** (aliexpress_scan.md: 1005010244625972 or 1005010239693610) drives a **tapered steel nose (M8 bolt end turned to a 60° cone) into a conical steel seat** (countersunk washer) in the knuckle lobe at r = 20 mm.
- Zero play and the strongest option. Not self-latching: the carer must screw it in every time, so it fails the "click shut" requirement.
- **Best use:** a Spex-style **"transport lock"** in addition to the Rank 1 latch.

### Buy-whole versus print-body summary
- **Buy whole mechanism:**
  - GN 724.2 (US $32, best proven self-latching part).
  - VCN247 + chamfer hack (US $8).
  - Used Stealth push-button lateral hinge blocks (US $70/pair, eBay, one-off).
  - Nothing on AliExpress is a ready swing-away lateral hinge, and the furniture folding hinges are unsuitable.
- **Print body + buy pin/spring:**
  - Rank 1 ramp-latch with a crib/Uxcell plunger pin (US $2–4) plus a brass liner.
  - Rank 3 axle key, which needs a cut steel key and keyed washers.

### Test plan (inferred)
1. Hang 15 kg (150 N) at 60 mm for 10 min. No creep beyond 1 mm at the pad.
2. Ramp to 41 kg (400 N), with no failure.
3. Do 500 open/close cycles and check the ramp for wear.
4. Lean-release check: with 50 N on the pad, the release must not be operable by a 3-year-old's finger force (~10–20 N) from the seated position.

## 5. Sources

- US 9,717,637 B2: https://patents.google.com/patent/US9717637 (PDF https://patentimages.storage.googleapis.com/73/50/09/816dee989d4ad3/US9717637.pdf)
- US 8,578,560 B1: https://patents.google.com/patent/US8578560
- US 10,973,330 B2: https://patents.google.com/patent/US10973330 (PDF https://patentimages.storage.googleapis.com/f3/3c/d8/933a3f47127d15/US10973330.pdf)
- US 6,361,118 B1: https://patents.google.com/patent/US6361118 (PDF https://patentimages.storage.googleapis.com/ba/1f/54/6c823e74db2191/US6361118.pdf)
- US 5,678,798: https://patents.google.com/patent/US5678798 (PDF https://patentimages.storage.googleapis.com/c1/d2/44/95ffea4a4e3063/US5678798.pdf)
- US 5,362,082 (Kornberg, lift-to-release articulating hinge; spring locking pin 5 for removal): https://patents.google.com/patent/US5362082
- US 4,176,879 (E&J footrest cam latch): https://patents.google.com/patent/US4176879
- US 4,722,572: https://patents.google.com/patent/US4722572 ; US 7,635,142: https://patents.justia.com/patent/7635142 ; US 3,854,774: https://uspto.report/patent/grant/3,854,774
- Stealth UniLink laterals manual: https://share.quantumrehab.com/resource/quantum/can/eng/owners-manuals/stealth-unilink-laterals
- Stealth "The World's Best Laterals" manual: https://alliedmedical.co.nz/cdn/shop/files/sp-twbl-the-worlds-best-laterals-user-manual.pdf
- Spex quick-release lateral flyer (403): https://medifab.com/wp-content/uploads/2022/10/Spex-Quick-Release-Lateral-Support-Flyer-20210604.pdf
- JAY swing-away lateral (push-button lever, $446): https://sunrisemedical.com/seating-positioning/jay-positioning-supports/upper-body-positioning/swing-away-lateral-thoracic-support
- Stealth used laterals, eBay: https://www.ebay.com/itm/322846358945
- GN 724.2 (J.W. Winco): https://jwwinco.com/en-us/products/3.1-Indexing-locking-blocking-with-pins-and-ball-shaped-elements/Cam-action-indexing-plungers/GN-724.2-Steel-Stainless-Steel-Cam-Action-Indexing-Plungers-with-Chamfered-Pin-with-Mounting-Flange
- GN 724.1 datasheet: https://reiman.pt/pub/media/technical_data/GANTER/datasheets/GN%20724.1.pdf ; GN 722.1: https://www.elesa-ganter.com/siteassets/PDF/EN/GN%20722.1.pdf
- KIPP cam-action plungers: https://kipp.es/en/products/OPERATING-PARTS/Spring-plungers-indexing-plungers-ball-lock-pins-cam-action-indexing-plungers/Cam-action-indexing-plungers/c/21015
- Ganter indexing hinges: https://ganternorm.com/en/products/3.3-Hinging-latching-locking-of-doors-and-covers/Hinges-with-indexing-function
- Rock West push-button ratchet joint: https://www.rockwestcomposites.com/859090.html
- Trivantage locking rail hinge: https://www.trivantage.com/locking-rail-hinge-push-button-release-stainless-steel-type-316-7-8-in-od-tubing-item-284278
- Hackaday / Maker's Muse indexing hinge: https://hackaday.com/2024/11/27/would-an-indexing-feature-benefit-your-next-hinge-design ; https://youtu.be/fbY7xHGaeNM?t=467
- Printables: https://printables.com/model/166151-push-button-unlock-rotation ; https://printables.com/model/208480-spring-loaded-lock-v11 ; https://www.printables.com/model/774238-print-in-place-hinge-and-lockingclosure-mechanism ; https://www.printables.com/model/950899-automatic-latching-mechanism-for-opening-lids-heav
- MakerWorld: https://makerworld.com/models/1681134 ; https://makerworld.com/models/229777 ; folding stool https://makerworld.com/models/1288784
- PETG field reports: https://educate.winona.edu/stridewarriorlite/manufacturing/ ; https://makezine.com/projects/walk-this-way-diy-mobility-walker ; https://structables.lunar.icu/DIY-Wheelchair-Side-Guards-Folding
- Snap-fit design: https://www.fictiv.com/articles/how-to-design-snap-fit-components ; https://www.core77.com/posts/65318/how-to-design-snap-fit-components
- Pin-bearing study: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10097255/
- AliExpress items: `https://www.aliexpress.com/item/<ID>.html`. IDs: 1005007295754138, 4000534724189, 1005013480738457, 1005012940807034, 1005004934762914, 1005009346371982, 1005012805245271, 1005010653808727, 1005009279473234, 1005010621075334, 1005006515523216, 1005007084421566, 1005009456069828, 1005010539757214, 1005011643608152

## 6. Most explanatory images (not downloaded)

- US 9,717,637: sheets with the button/key cross-sections FIG 3A–3C (likely D00003–D00005):
  - https://patentimages.storage.googleapis.com/92/de/62/60020fb8b87f32/US09717637-20170801-D00003.png
  - https://patentimages.storage.googleapis.com/fa/1d/b2/3a523ee47bcb56/US09717637-20170801-D00004.png
  - https://patentimages.storage.googleapis.com/5c/2e/1f/c6b1d8a44c6ef2/US09717637-20170801-D00005.png
  - exploded FIG 2A: https://patentimages.storage.googleapis.com/50/bc/f8/76496acef62004/US09717637-20170801-D00001.png
- US 8,578,560: exploded hinge and locked/unlocked views:
  - https://patentimages.storage.googleapis.com/51/04/22/06c1c0cfc15c9f/US08578560-20131112-D00002.png
  - https://patentimages.storage.googleapis.com/76/db/f7/68ef792c2c1917/US08578560-20131112-D00003.png
  - https://patentimages.storage.googleapis.com/ec/0a/02/17c66c947982e2/US08578560-20131112-D00004.png
  - section FIG 4: https://patentimages.storage.googleapis.com/2e/55/c9/87880a99199297/US08578560-20131112-D00005.png
- US 10,973,330 locked/unlocked: https://patentimages.storage.googleapis.com/74/9c/a5/e0424c94638c24/US10973330-20210413-D00001.png ; https://patentimages.storage.googleapis.com/96/a0/2f/8b11b60bb3cdfe/US10973330-20210413-D00002.png
- US 6,361,118 locking head and channel: https://patentimages.storage.googleapis.com/94/b5/78/92e48b5a5a128c/US06361118-20020326-D00004.png ; https://patentimages.storage.googleapis.com/76/aa/94/e164d81775e9bb/US06361118-20020326-D00005.png
- US 5,678,798 FIG 3 tapered toggle section: https://patentimages.storage.googleapis.com/d2/72/00/a45079e701e177/US5678798-drawings-page-3.png
- US 4,176,879 cam-plunger footrest latch: https://patentimages.storage.googleapis.com/70/61/ab/09de83dd4ccbad/US4176879-drawings-page-2.png
- Rock West ratchet joint photos: https://www.rockwestcomposites.com/dw/image/v2/bkvx_prd/on/demandware.static/-/Sites-rwc-master-catalog/default/dwa2f8eaab/hi-res/859090/859090_1f.jpg
- GN 724.2 product/sketch: the J.W. Winco page above (datasheet sketch on the page)
- AliExpress listing photos: crib plunger latch with dimension drawing (1005007295754138); VCN247 (1005004934762914)
