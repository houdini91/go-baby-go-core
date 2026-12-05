# Maker / engineering lessons for the push-button shuttle latch

Research date: 2026-11-18. Web only. Tags:
- **[read]** means I fetched and read the page (or a transcript summary of the video) myself.
- **[snippet]** means the claim comes only from a search-result snippet or third-party summary that I could not open.
- **[not found]** means I searched and found nothing usable.

YouTube watch pages did not render (only the title came through), and the transcript sites returned 403. So every video claim below comes from a description, a written summary, or a companion article. None comes from watching the video.

Mechanism recap: a pill button on a 5.8 x 5.8 printed rod, pushed out by a metal compression spring (OD <= 6, L 10-16). An 8 x 6 printed shuttle slides perpendicular to the rod. A Ø3 printed peg on the shuttle rides in a 45° blind slot in the rod, so 4.5 mm of button travel gives 4.5 mm of shuttle travel. The shuttle tip is chamfered so it self-latches. Clearance is 0.2 mm per side. PETG on a Bambu P1S with a 0.4 nozzle. Design pull load is 200 N, and the part must survive a car at 60-70 °C.

---

## A. From the videos you watched (priority)

### A1. Slant 3D, "Ultimate Guide to Connecting 3D Printed Parts | Pins, Fins, Slots, & Snaps" (32 min, Nov 2025)
- Repost of the description and chapters: https://makiuto.github.io/p/ultimate-guide-to-connecting-3d-printed-parts-pins-fins-slots-snaps.html **[read]**
- Chapters: pegs and holes, slab and slot, snap fits with S-brackets and C-clamps, basic/T/I tongue and slot ("I" tongue *with grip fins*), bi-directional locking tabs, horizontal pins, "Reduce overhangs with fins & slots", "Flexible fins for better tolerance", simple vertical pins, a "Stronger cruciform pin & slot", and "Micro-features for indestructible vertical pins". **[read: chapter list only]**
- Thesis (from the description): join parts "without depending on perfect tolerances, support-heavy features, or fragile pegs". It favours diamond pegs, slab and slot, *spring-loaded T-slots*, snaps and locking tabs over round pegs. **[read]**
- The repost has no numbers. I could not get the transcript.
- Applies to us: our Ø3 round peg is exactly the "fragile peg" this video argues against. Its suggested alternatives are fins or slots, a cruciform section, or a horizontally printed pin.

### A2. Slant 3D, "Vertical Pin Strength and Tolerance" / "Design Unbreakable Pins with Perfect Tolerances"
- Repost of the description: https://makiuto.github.io/p/design-unbreakable-pins-with-perfect-tolerances.html **[read]**
- Claim: "a small change in geometry" removes the weakness that makes most vertical pins break, and the pins fit "straight off the printer". The repost does not say what the change is. The related chapter titles ("cruciform pin & slot", "micro-features for indestructible vertical pins") suggest it means non-round or ribbed sections, a filleted or chamfered root, and/or splitting the pin so it flexes rather than shears. **[read description; geometry inferred, not confirmed]**
- Related Hackaday write-up of Slant 3D's pins-and-holes alternatives: https://hackaday.com/2023/04/29/alternatives-to-pins-and-holes-for-3d-printed-assemblies (video https://www.youtube.com/watch?v=xog9YlMt9UU). Chamfered pins and holes print in more orientations, are "far less likely to snap off", and chamfered *fins* can be printed vertically without supports. Fins and slots are more robust than thin pins. **[read]**
- Independent research on why vertical pins are weak: ORNL found Z (inter-layer) strength is "significantly lower" than in-plane. https://www.ornl.gov/publication/parametric-analysis-vertical-pins-strengthening-extrusion-based-printed-parts **[snippet]**

### A3. Slant 3D, "Lid Tolerance Grip Fins" / "How to design a print with better tolerances"
- Video: https://www.youtube.com/watch?v=XKrDUnZCmQQ. Summary: https://weavingwords.pages.dev/notes/2026-05-21_how-to-design-a-print-with-perfect-tolerance-every-time/ **[read]**. Hackaday write-up: https://hackaday.com/2025/08/04/how-to-design-3d-printed-parts-with-tolerance-in-mind **[read]**
- **Grip fins** are cantilevered fingers extruded into a wall, then *undercut* so each one flexes independently. They make the fit insensitive to shrinkage, printer and nozzle differences. You tune stiffness with fin length and thickness. **[read]**
- **Undercut/relief gap behind a compliant feature: at least 0.3 mm, at most about 0.5 mm.** Below 0.3 the slicer may close the gap; above 0.5 the geometry can deform. Check the STL and slice preview to confirm the gap survived. **[read]**
- **"Thumb springs"**: split U-shaped springs that press outward. Tune them by wall thickness, spread or split. **[read]**
- Round outer edges. Chamfer the bottom against elephant foot. Round the inner corners of cavities. Give the lid's leading edge an angle or fillet so it always starts into the socket. Use solid perimeters rather than solid infill. Let only the corners and flat walls make contact. Splits run parallel to layer lines, so they can delaminate if overstressed. Design only "a fraction of a millimetre" of splay. **[read]**
- Applies to us: **yes, a grip fin or thumb spring is the standard maker answer to rattle.** See lessons 11 and 12.

### A4. Slant 3D, "Design Better Holes | Improve Tolerances | Reduce Sagging"
- Repost: https://makiuto.github.io/p/design-better-holes-improve-tolerances-reduce-sagging-design-for-mass-produ.html **[snippet: chapter outline only]** The outline covers tolerance concerns for blind holes, *relief features for press fits*, and grip fins as an advanced relief. I could not get the recapio summary to load and found no numbers.
- Corroboration on hole shape: Rahix (see B6) recommends a 90° teardrop for small horizontal holes about Ø4, and a 120° teardrop for vertical holes so the seam does not distort the circle. Without it the deviation can reach about 0.4 mm. **[read]**

### A5. Slant 3D, "Design Snap Fits for Mass Production 3D Printing" / "Joining Features | Design for Mass Production 3D Printing"
- Video https://www.youtube.com/watch?v=RTQjvYENR7w. The page title read "Joining Features | Design for Mass Production 3D Printing"; the description did not load. **[read: title only]**
- The Makers Making Change OpenAT Design Guide built its snaps from this video: https://makersmakingchange.github.io/OpenAT_Design_Guide/Design_Elements_For_3D_Printed_Parts/Snap_Fits.html **[read]**
  - **Clearance between snap fins and the hole: 0.4 mm**, "good balance between ease of assembly/disassembly and tightness".
  - **Layer lines must NOT be in-plane with the tabs** (bending across layers snaps them).
  - Tab overhangs should be at least 45° from horizontal.
  - Fillet or chamfer every sliding edge.
  - Fixed snaps: angled entry plus a flat back barb. Removable snaps: angles on both sides.
  - Short, wide tabs are stiff and strong; long, thin tabs flex more but are weaker. Iterate.
  - (This guide is aimed at assistive-tech devices like ours, which makes it a good fit.)
- A Slant 3D argument that two-way snaps concentrate stress at layer boundaries, and that four-way snaps spread it: https://www.jawstec.com/?p=75150 **[snippet; page returned 403]**

### A6. gzumwalt (Greg Zumwalt), "A 100% 3D Printed Linear Snap Action Mechanism"
- Instructables: https://www.instructables.com/100-3D-Printed-Linear-Snap-Action-Mechanism (the page body did not render). Hackaday: https://hackaday.com/2022/06/10/simple-snap-action-mechanism-is-100-3d-printed **[read]**. Mirror: https://jpralves.net/post/2022/06/16/a-100-3d-printed-linear-snap-action-mechanism.html **[read]**
- **How it works:** a housing carries two printed **leaf springs** curving toward the centre. A slide with a central **cam** pushes past them and is held at either end, which gives bistable linear hysteresis. PLA, 0.15 mm layers, 20% infill, Ultimaker S5. The spring pieces "won't work if layered up in the wrong way", so the spring must flex in the XY plane. **[read]**
- Hackaday commenters note that PLA toggles "get sloppy" with heavy use, and that compliant bistables may be more prone to fatigue. **[read: opinion only]**
- **Snap-action vs our spring:** a bistable latch would *stay open* after a press, which is the wrong behaviour. Our latch must return to locked by itself (fail-safe for a child seat). The one idea worth taking is the *detent*: a slight over-centre bump gives a tactile "click" at full lock and tells the carer it is engaged. Keep the metal spring as the restoring element. Printed leaf springs creep (see B3), and gzumwalt's device is a PLA toy, not a long-life part.

### A7. DreamOnward, "Joining 3D prints with annular joints designed in Fusion 360" — [not found]
- I found nothing from this creator. General annular-snap rule: hoop strain stretches the plastic in X/Y instead of pulling Z layers apart, which is why it suits FDM (Hackaday commenter: https://hackaday.com/2022/03/14/3d-printing-snap-fit-joints **[read]**). This does not apply directly to our latch, except as a way to retain the spring/button cap.

### A8. Ultimate Tool Changer, "SECRET Revealed to Design SNAP FIT JOINTS" — [not found]
- Nothing came up under this name.

### A9. Lost In Tech, "Why your 3d printed stuff doesn't fit together and how to fix it!" — [snippet]
- The title is confirmed (pixelsham repost dated 2024-08-26, https://www.pixelsham.com/2024/08/26/why-your-3d-printed-stuff-doesnt-fit-together-and-how-to-fix-it), but I could not read the content. Generic themes in related guides: extrusion bulges beyond the model on *both* mating surfaces, so the errors stack. Round the corners of pegs. Use XY/horizontal-expansion compensation in the slicer. **[snippet]**

### A10. Joseph Willis, twist-snap short — [snippet]
- Likely source: the 3D Sourcerer channel, "Step-by-Step Twist-Snap Design Tutorial [Q&A 5]" (https://invidious.cleberg.net/channel/UC6Fj25fhEZDsFVLJquAy8Jw). The attribution is unconfirmed. Torsion-snap rules from the snippets: a long, rectangular-section torsion bar works better than a round one, and the bar should cool fully before it is flexed. **[snippet]** Not relevant to our linear latch.

### A11. AbyssalCactus, "3D-Printed Torsion Spring Mechanism" / MakerWorld 2195270 "Ultimate Spiral Spring Flicker (Print in Place)"
- https://makerworld.com/models/2195270 (fetch returned 403). The snippet describes a spiral spring geared to a lever, "carefully tested clearances" for print-in-place, and a 0.16 mm / 2 walls / 15% profile. **[snippet]**
- A printed spiral spring is fine for a fidget toy. For us it is the wrong choice: see B3 on printed springs creeping and losing preload, especially when stored compressed and hot.

### A12. The 3D Wizard "7 Useful 3D Prints" / Holzwurm "Closure for Cardboard Boxes (Improved)" — [not found]
- I could not locate the listing. Similar box-latch designs make one relevant point (Printables 130253 spring-loaded latch, https://printables.com/model/130253-spring-loaded-latching-mechanism **[snippet]**): **"when the lid is latched closed the spring is at rest; the spring is only loaded when the latch is being pushed."** That rule is for *printed* springs. We use metal, so we can keep a small preload.

---

## B. Channels and guides from the brief

### B1. "Next Layer"
- **The Next Layer** exists. It is a 3D-printing YouTube channel run by Jonathan Levi (who also hosts the Infill Podcast), with a companion blog and a Patreon at https://www.patreon.com/c/thenextlayer. Announcement: https://manufactur3dmag.com/the-next-layer-youtube-channel-launch-website **[snippet]**
- Its content is mostly printers, reviews, tips and tutorials. **I found no Next Layer video or blog post on latches, tolerances, snap fits or mechanisms.** If the user meant a design-focused channel, the closest matches by content are Slant 3D's "Design for Mass Production 3D Printing" series (section A) and Maker's Muse.
- Second pass (the user confirmed the name):
  - https://www.youtube.com/@TheNextLayer resolves; the page title is "The Next Layer" **[read: title only; the video list did not render]**.
  - Targeted searches ("The Next Layer" + hinge, latch, tolerance, print in place, snap; thenextlayer.com + tolerances) returned **nothing from the channel or its blog** **[not found]**.
  - So I cannot say what it teaches on printed mechanisms. Its general hinge and print-in-place advice may well match the consensus below, but that is unverified.
  - The consensus from other sources: the pin fusing to the barrel is the top failure; 0.25–0.3 mm per side radial for print-in-place; hinges printed upright split under load **[snippet]**.
  - To get this properly, open the channel's video list in a browser and search it for "hinge", "tolerance" or "print in place".

### B1b. "ainfocluser" (channel about woodworking hinges in 3D print): not identified
- I tried "InfoCluster", "Info Cluster" and "infocluster" in web searches, and https://www.youtube.com/@infocluster and @InfoCluster (both **404**). Nothing matched. **Confidence that I found the right channel: low.**
- Best candidates by content:
  1. **NeedItMakeIt (Mike)**: woodworking joints adapted for 3D prints. Tapered dovetail, a "modified dovetail" that resists deformation, and a finger-joint-inspired "Drop Lock". He also uses locking beads and continuous threaded holes. Video https://youtu.be/WY8yd191qVE (via https://www.geeky-gadgets.com/3d-printing-woodworking-joints-2024/ **[read]**). No numbers given. **Most likely match for "woodworking … in 3D print" (moderate-low confidence).**
  2. **Maker's Muse hinge videos**: "6 different types" of hinges (snap-together, print-in-place, living); https://magazine.raspberrypi.com/articles/3d-printed-hinges **[read]**. An **indexing butt hinge**: a squared-off pin slides into a *tapered track* and locks the hinge in place, with no extra parts. Video https://www.youtube.com/watch?v=fbY7xHGaeNM at 7:47 (via https://hackaday.com/2024/11/27/would-an-indexing-feature-benefit-your-next-hinge-design **[read]**). Matches "hinges" well, but it is not a woodworking channel.
  3. **Slant 3D hinges/springs video**: includes the woodworking **kerf bend** as a printed living hinge. https://www.youtube.com/watch?v=TiEyFle6lTM (via https://hackaday.com/2023/05/01/hinges-live-inside-3d-prints **[read]**). A commenter says to keep flexure strain well inside the elastic range, around 10% of yield for fatigue (opinion).
  4. Others seen: Node Dojo (procedural joinery generators in Blender), WayofWood (furniture plus 3D printing) **[snippet]**.
- If the user can paste a video link, I can pin it down.

### B2. Slant 3D (general)
- Covered in A1–A5. Its consistent themes:
  - Do not rely on tight tolerances; add compliance instead (grip fins, thumb springs, flexible fins).
  - Chamfer leading edges.
  - Avoid fragile round pegs, especially vertical ones.
  - Vertical walls hold tolerance better than horizontal (layer-stepped) surfaces: Hackaday summary **[read]**.

### B3. CNC Kitchen (Stefan Hermann)
- **Layer adhesion vs nozzle temperature:** https://www.cnckitchen.com/blog/the-influence-of-extrusion-temperature-on-layer-adhesion **[read]**
  - PETG standing (Z) strength peaked at **32 MPa at 245 °C**, against about **55 MPa lying**, so Z is about 58–60% of XY.
  - PETG at 200 °C gave only 18 MPa, and at 260 °C 24 MPa.
  - Advice: print at the top of the range for strength, and keep the filament dry.
- **PLA vs PETG vs ASA (Prusament):** https://www.cnckitchen.com/blog/comparing-pla-petg-amp-asa-feat-prusament **[read]**
  - Hook loads lying: PLA 73 kg, PETG 55 kg. Standing: PLA 40 kg, **PETG 25 kg (46%)**.
  - Flexural modulus: PLA 3300 MPa, **PETG 1900 MPa**.
  - Izod impact: PETG 8.6 kJ/m², about 1.7x PLA.
  - **Loaded oven test: PLA gives at 60 °C, PETG at 80 °C, ASA at 110 °C** (each fails about 5–10 °C later).
  - PETG stretches rather than snaps.
  - No creep test in that post.
- **Annealing in plaster:** https://www.cnckitchen.com/blog/r85hx5mwi0vxk0gwdb7ko4rfj1g5y2 **[read]**
  - Standing PETG hooks went from 36 to about 100 kg, and tensile from 30 to 41 MPa.
  - **But PETG flowed and deformed:** the hollow parts collapsed.
  - PLA kept its shape and its heat resistance rose from 60 °C to more than 170 °C, but in the layer-loaded test it got *weaker*/brittle.
  - So **do not anneal precision PETG sliding parts.**
- **Beginner guide:** https://www.cnckitchen.com/blog/the-beginner-3d-printing-guide-i-wish-i-had **[read]** Walls add more strength than infill. Rule-of-thumb service temperatures: PETG about 70 °C, PLA about 50 °C, ASA/ABS about 100 °C.
- **Printed springs, PETG creep, wear, heat-set inserts:** I could not find CNC Kitchen pages on these. **[not found]** (Other sources on inserts: Embedded Computing says M3 pull-out is about 120 kg whether direct screw, insert or Helicoil **[snippet]**. That is irrelevant to the latch.)
- **Printed springs, other sources:**
  - Hackaday 2026: https://hackaday.com/2026/04/27/the-challenges-of-3d-printing-reliable-springs/ **[read]**. A PETG spiral-spring toggle with no measurements. The article calls PLA "a very poor spring material", and commenters say creep kills plastic springs within months.
  - Siraya: a printed spring left compressed slowly loses rebound. **[snippet]**
  - **Conclusion: use a metal spring (we already do).**

### B4. Prusa Knowledge Base, "Modeling with 3D printing in mind"
- https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135 **[read]**
- Zero-clearance fits usually won't assemble. Printers are accurate to about 0.2 mm. **Start moving parts like hinges at 0.3 mm or more**, and tune for size, orientation and material.
- **Chamfer, don't fillet, edges facing the bed** (a fillet starts as a steep overhang). Chamfer the edges of mating parts to ease assembly.
- Use elephant-foot compensation in the slicer.
- Perimeter widths at 0.45 extrusion: 1 wall ≈ 0.45, 2 ≈ 0.9, 3 ≈ 1.35, 4 ≈ 1.8 mm.
- Overhangs of 45–60° are OK.
- PETG reproduces fine details less well than PLA.
- The article has no specific horizontal-hole or print-in-place numbers.
- Related: UF Makerspace (Prusa MK4/XL), https://makerspace.uflib.ufl.edu/services/3dprocess/recommended-software-for-3d-printing/designing-for-3d-printing-tolerances-on-the-mk4-and-xl/ **[snippet]**
  - Sliding fit 0.20–0.25 mm, snug fit 0.15–0.20 mm.
  - Holes are best printed with their axis horizontal (parallel to XY).
  - Chamfer pegs and holes.
  - Print-in-place needs more clearance.
- A Prusa forum note says PrusaSlicer merges bodies closer than about 0.5 mm ("slice gap closing radius"). **[snippet]** Check that this does not happen in Bambu Studio for any print-in-place variant.

### B5. Bambu Lab wiki / TDS
- PETG flow ratio 0.93–0.96. Dry PETG at 65–75 °C for about 8 h. https://wiki.bambulab.com/en/knowledge-sharing/common-print-quality-problem **[snippet]**
- **HDT (ISO 75): PETG HF 62 °C at 1.8 MPa / 69 °C at 0.45 MPa. PETG-CF 68 / 74 °C. PETG Basic about 65 / 69 °C.** Reseller/TDS snippets **[snippet]**.
- **This is right at our 60–70 °C car temperature.**

### B6. Rahix, "Design for 3D-Printing" (a widely cited written guide)
- https://blog.rahix.de/design-for-3d-printing/ **[read]**
- Clearance fit: make the gap more than 2x the printer tolerance (about ±0.1 mm per surface at 0.4 nozzle / 0.2 layer). Print-in-place: at least 0.3 mm.
- Horizontal holes: 90° teardrop for small holes (about Ø4), flat roof for large ones. Vertical holes: 120° teardrop against seam distortion. Inner circles come out undersized.
- Press fits: use hex or square holes, crush ribs (one-time), or **grip fins (repeated assembly)**.
- **Chamfer edges parallel to the bed and fillet edges perpendicular to it.**
- Load in tension or bending parallel to the bed: about **3x strength** in the ideal orientation. Clips built across layers are fragile.
- Flexures: design for elastic deformation only and **add hard end-stops** against overtravel. Clips should use minimal travel with higher force.

### B7. Maker's Muse (Angus Deveson) — mostly [not found]
- Only the Clearance & Tolerance gauge came up: https://makersmuse.podia.com/clearance-and-tolerance-3d-printer-gauge. Per a roundup, V2 has gaps from 0.15 to 0.5 mm plus a centre gap of 0.4 mm. **[snippet]** Lesson: print a gauge on *your* printer, in *your* orientation and material. Watch whether a figure is per side or total.

### B8. Teaching Tech, Thomas Sanladerer, Design Prototype Test, Stuff Made Here, 3D Printing Nerd, Adam Savage — [not found / not relevant]
- I found no written or summarised content on latches or dynamic printed parts from these channels. "Design Prototype Test" did not resolve to a channel. I found no Stuff Made Here latch video.

### B9. Supporting data (non-YouTube)
- **PETG-on-PETG static friction μ ≈ 0.13–0.21** (PLA 0.12–0.38), measured on an inclined plane with printed parts. Source: 2020 study via search **[snippet]**. A 2024 Tribology in Industry paper has kinetic values: https://tribology.rs/journals/2024/2024-1/9-1546.pdf **[snippet, numbers not read]**
- **Wear:** in an FDM spur-gear study PETG was the most wear-resistant of ABS/PLA/PETG. In a block-on-disc test PETG had μ 0.071 and the lowest wear. PETG+PTFE filaments are sold for low-friction parts. **[snippet]**
- **Lubricants:** PTFE, silicone and white lithium are commonly recommended for printed plastics. No controlled test found. **[snippet]**
- **Layer-line snagging:** one designer reduced catching in a clicky cam button by printing mating parts at **different layer heights (0.16 vs 0.20 mm)** so the layer ridges do not interlock. The click improved after break-in. **[snippet]**
- **Metal pins in printed latches:** several published latches use 3 mm steel pins at the pivot and hook rather than printed pins. **[snippet]**

---

## C. Engineering checks on our mechanism (my own calculations, not from a source)

1. **The 45° wedge is not self-locking**, which is good. A wedge self-locks only when its angle is below the friction angle φ = atan μ ≈ 7–12° for μ 0.13–0.21 (or 17° at μ 0.3, dirty or worn). That is far below 45°, so it works in both directions.
   - Force efficiency per 45° wedge contact is about (1−μ)/(1+μ): **0.65–0.77** at μ 0.13–0.21, and 0.54 at μ 0.3.
   - Self-latching runs **two** wedges in series (the arm on the 45° tip chamfer, then the peg back-driving the rod through the slot). The arm needs about F_spring / (0.5–0.6) to push the shuttle in.
   - The button press needs about F_spring + (shuttle friction)/0.65. Both are fine with a light spring.
2. **Side load jams the rod.** The peg's normal force on the 45° slot wall has a component perpendicular to the rod axis. That tips the 5.8 rod in its bore (drawer-jamming), with the 0.2 mm/side clearance acting as the play.
   - Rule: guided length should be at least 1.5–2x the rod width (≥ 9–12 mm of engagement) on *both* sides of the slot if possible.
   - Keep the peg contact close to the guided region.
   - The same applies to the shuttle (8 x 6 section; engagement ≥ 12 mm).
3. **The peg must never carry the 200 N.**
   - A Ø3 peg has 7.07 mm² of section, so 200 N gives about 28 MPa in shear.
   - That is above PETG's Z (inter-layer) strength from CNC Kitchen (18–32 MPa) and close to its XY value. If the peg is printed vertically (axis along Z), it **will** shear at the layer line at its root.
   - The pull-out load must go shuttle body → channel wall. The groove face the shuttle bears on must be square (0°) or slightly undercut (negative, a few degrees). It must never have a positive draft, or the arm load would back-drive the shuttle through the peg into the rod.
4. **Rod slot walls:** a Ø3 slot (3.4 wide with clearance) in a 5.8 rod leaves (5.8−3.4)/2 = **1.2 mm per wall**, under 3 perimeters (1.35). Slicers may print it as 2 walls plus a gap fill, which is fragile. Make it a blind slot with a solid back, and/or widen the rod locally around the slot, or reduce the peg to Ø2.5 with a steel pin.

---

## Lessons for our latch

1. **Rod: print it lying down**, long axis in XY (CNC Kitchen: PETG Z strength is about 46–60% of XY; Rahix: about 3x). Open the 45° slot **upward (+Z)** so its walls are vertical perimeters, which are the most accurate (Slant 3D/Hackaday). Avoid a side-opening slot whose roof is a bridge. Make the rod's guided length ≥ 2x its width, and thicken it to ≥ 1.4 mm (3 perimeters) around the slot (C2, C4). Test: coupon C3 with 1.2 vs 1.6 mm slot walls, pressed 1,000x.
2. **45° slot:** keep 45°. It is far from self-locking (C1) and gives 1:1 stroke. Add a **0.5 mm radius / 0.3 mm chamfer at both slot ends and the entry** so the peg cannot catch an edge. Give the slot length a **≥ 0.5 mm overtravel margin** so the peg never bottoms. The *button/rod* must hit a hard end-stop first (Rahix flexure/end-stop rule), so a child's press load goes into a stop, not into the peg. If friction is high, 40° gives more force than stroke. Do not go steeper than 45° without re-checking the efficiency.
3. **Peg: the biggest red flag.** A Ø3 printed round peg on the shuttle, printed vertically, is Slant 3D's "fragile vertical pin" and fails at its root layer line (C3, A2). In order of preference:
   - (a) a **Ø3 x 8 steel dowel pin** pressed into a hex or teardrop hole in the shuttle (makers do this for pivots and hooks); or
   - (b) print the shuttle **on its side** so the peg axis lies in XY (layers run along the peg). Give the peg a 90° teardrop or flattened underside and a **root fillet r ≥ 0.5 mm** (in-plane fillet, Rahix); or
   - (c) if it must stay vertical, use a **cruciform or ribbed section** (Slant 3D) of at least Ø3.5 equivalent with a root chamfer.
   Whichever you choose, the peg carries only actuation force, never the 200 N (C3).
4. **Shuttle:** take the 200 N on the shuttle body against the channel wall. The **load face must be square or slightly undercut**; only the *entry* side gets the chamfer. Print it flat with its sliding direction in XY so both long faces are perimeters. Give it ≥ 12 mm of channel engagement (C2).
5. **Chamfers and lead-ins:** the tip chamfer is 45° on the entry side only. Keep the arm's mating lead-in at the same 45° or shallower (30° from the slide axis eases entry). Chamfer every edge that faces the bed (about 0.4–0.5 mm) to remove elephant foot from the sliding faces (Prusa, Slant 3D). Fillet edges perpendicular to the bed (Rahix). Chamfer the channel mouths so the shuttle and rod can be assembled.
6. **Clearances:** 0.2 mm/side is at the tight end of the published range for *sliding* fits. The figures: UF 0.20–0.25; Rahix >2x tolerance and 0.3 for print-in-place; Prusa 0.3+ for moving parts; OpenAT/Slant snaps 0.4.
   - **Keep 0.2 on XY-printed vertical-wall faces.** Use **0.25–0.3 on faces formed by layer steps or top/bottom skins (Z)** and on any hole printed with its axis vertical.
   - Peg in slot: 0.15–0.2/side with a steel pin; 0.2–0.25 with a printed peg.
   - Press fits (steel pin, spring seat): use −0.05 to −0.1 in a **hex hole or with crush ribs**, not a round hole.
   - Test: print the coupons at 0.15/0.20/0.25/0.30 with the real orientation, as Maker's Muse and Sovol advise.
7. **Print orientation summary:**
   - Rod lying, slot up.
   - Shuttle lying, peg axis horizontal (or a steel pin).
   - Housing/channel: the sliding direction in XY, with channel walls as vertical perimeters.
   - Button cap: its own part, printed face-down for a smooth top.
   - Mating sliding faces at **different layer heights** (0.16 vs 0.20) to stop layer ridges interlocking **[snippet]**.
   - At least 4 walls everywhere small (Prusa: walls beat infill).
8. **Material:** PETG is acceptable but **marginal at 60–70 °C**. HDT is about 62–69 °C (Bambu TDS **[snippet]**); CNC Kitchen's loaded bar began giving at 80 °C **[read]**.
   - The latch is lightly loaded, so it will probably function. But spring preload plus the 200 N load at 70 °C will creep the seats.
   - Options, best first: **ASA** (gives at 110 °C per CNC Kitchen; good UV resistance; easy on a P1S with the lid closed); **PC / PC blend**; PA-CF (strong but hygroscopic, and its dimensions vary with humidity).
   - **Do not use PLA** (gives at 60 °C).
   - **Do not anneal PETG** (CNC Kitchen: it flows and deforms).
   - Print PETG at the hot end (about 245 °C, slow fan) for layer strength (CNC Kitchen).
9. **Lubrication:** start dry. PETG already has low friction (μ 0.13–0.21). If needed, use a **dry PTFE spray** once at assembly, or a dab of **silicone grease** on the peg and slot only. Avoid sticky greases that collect grit and crumbs in a child's car. As an alternative, print the shuttle in **PETG+PTFE** filament **[snippet]**. Verify with a cycle test, not by feel.
10. **Spring:** keep a metal spring; printed springs creep and lose preload (Hackaday, Siraya).
    - Choose a spring whose **latched-position length still has ≥ 2–3 N preload**, so the shuttle is held seated and the rod does not rattle.
    - At full press (4.5 mm more compression) it must stay **≥ 1 mm from solid height**.
    - Total button force ≤ about 15–20 N, comfortable for a carer's thumb and too much for an accidental knee bump.
    - Seat the spring on a centring boss and in a pocket so it cannot buckle or rub the bore. Use stainless for the car.
11. **Rattle prevention:**
    - (a) The spring preload already pushes the rod and button out against a hard stop, so the axial rod rattle is solved.
    - (b) For the **shuttle's lateral rattle** and the **arm/tongue in the wing slot**, use Slant 3D's **grip fin or thumb spring**. Make it a small cantilever or U-flexure in the channel wall with a **0.3–0.5 mm relief gap behind it**, preloading the part about 0.1–0.2 mm against the opposite wall. Make it flex in XY (layer lines not in-plane with the bend, per OpenAT/Slant).
    - (c) Do *not* fight rattle by shrinking clearances below 0.15; that is where binding starts.
    - **The fins are well suited to the tongue/arm-in-wing-slot rattle.** For the shuttle, a fin adds friction in series with the 45° wedge, so measure the press force with and without it.
12. **Snap/detent and "is it locked?" feedback (from gzumwalt and Slant snaps):** do not make it bistable, because the latch must return to locked without help. Optionally add a tiny detent bump (about 0.2 mm) at full engagement for an audible click. That must stay well below the spring force so it never stops the shuttle from fully seating.
13. **Wear and cycle testing:**
    - (a) **10,000 presses** with a jig or a servo on the coupon (C3 + C4 in C1). Measure button force and shuttle seating depth at 0, 1k, 5k and 10k cycles. Inspect peg and slot wear and measure play.
    - (b) **Heat soak:** 2 h at 70 °C latched (spring preloaded), plus 2 h at 70 °C with a 50 N steady pull. Re-measure fit, preload and creep.
    - (c) **Static pull:** 400 N (2x the 200 N design) at room temperature, and 200 N at 60 °C. Failure must be in the shuttle body or channel, never the peg.
    - (d) **Self-latch test:** slide the arm in 100x and count misses.
    - (e) Run a dirt and crumb test with dry vs PTFE-lubricated parts.
14. **Heat (summary):** treat 70 °C as the design temperature, not an edge case.
    - PETG is at its HDT there, so prefer ASA.
    - Keep the spring preload on plastic seats low.
    - Put metal (a steel pin) where stress concentrates.
    - Give the 200 N load path generous section (shuttle 8 x 6 bearing on a ≥ 2 mm-thick channel wall).
    - Re-test after heat soak.

### Things these sources would warn against in the current design
- **A small Ø3 printed peg, especially printed vertically**: it shears or snaps along layer lines (Slant 3D, CNC Kitchen Z-strength data, Rahix). Use a steel pin or horizontal printing.
- **Any path where the 200 N reaches the peg**: about 28 MPa in shear is above PETG's inter-layer strength.
- **Thin slot walls (about 1.2 mm) in a 5.8 rod**: under 3 perimeters.
- **0.2 mm/side applied uniformly**: Z-direction and vertical-hole faces need more clearance; Prusa suggests starting at 0.3 for moving parts.
- **Rod and shuttle jamming from the peg's side load** if the guided lengths are short (C2).
- **PETG at 70 °C** sits at its HDT, so expect creep.
- **Printed springs, bistable compliant snaps or annealed PETG**: none of them suit a years-long, hot, safety-relevant latch.

### Verification gaps
- I could not read any Slant 3D transcript, so the numeric fin/pin geometry from those videos (other than the 0.3–0.5 relief gap and 0.4 snap clearance) is unknown.
- I found no specific content from DreamOnward, Ultimate Tool Changer, Lost In Tech (content), Holzwurm, Maker's Muse (beyond the gauge), Teaching Tech, Tom Sanladerer or Stuff Made Here.
- The friction figures and the PETG HDT values are snippets.

---

## Lock options for the arm

Context:
- The arm's tongue slides **forward** out of a vertical wing slot. The comb ribs carry the seat loads.
- The lock only has to stop forward sliding, at about 200 N design load (test at 400 N).
- Wants: quick one-hand release by a carer, clean look, solid with no rattle, PETG-printable (ASA preferred for heat), and one home-stock spring or none.

Scores run 1–5, higher is better. "Parts" is scored inversely: 5 means the fewest extra parts.

| # | Option | Solid | Clean look | Easy release | Printability | Parts |
|---|---|---|---|---|---|---|
| 1 | Current: printed shuttle + 45° rod slot + spring | 4* | 4 | 4 | 3 | 2 |
| 2 | Slant-style integral flexure pawl (buckle-type) | 3 | 5 | 4 | 4 | 5 |
| 3a | Woodworking: tusk-tenon / kusabi wedge key | 5 | 3 | 3 | 5 | 4 |
| 3b | Woodworking: cabinet turn-button with detent | 4 | 3 | 5 | 5 | 4 |
| 4 | Bistable snap-action slide (gzumwalt) | 2 | 4 | 4 | 3 | 4 |
| 5 | Direct spring bolt ("crutch / walker snap-button") | 5 | 5 | 4 | 4 | 4 |
| 6 | Bought stainless index plunger (pull-knob) | 5 | 3 | 4 | 5 | 4 |

\* Only after the fixes in "Lessons" 3–4 (steel peg, square load face). As currently drawn, the printed Ø3 peg scores about 2.

### 1. Current design: printed shuttle, 45° rod slot, compression spring
- **How it works:** pressing the pill button drives the rod in. The peg in the 45° slot pulls the shuttle 4.5 mm out of the tongue groove. The spring returns everything, and the chamfered shuttle tip self-latches when the tongue is pushed home.
- **Pros:**
  - The button can sit away from the bolt (the stroke is redirected 90°), so it can be placed where the carer's thumb is.
  - It self-latches and fails safe (spring to locked).
  - One home-stock spring.
- **Cons:**
  - The most parts and the most precision of any option: two sliding fits plus a peg and slot, each with 0.2 mm/side to tune.
  - The small peg is the weak point (lessons 3–4).
  - Three sliding interfaces can rattle.
  - Wedge friction in series means a firmer button.
  - Heat creep of the small features.
- **Child-proofing:** the same as any button. It needs a deliberate press, and with a recessed button and a firm spring a child is unlikely to manage it.
- **Print:** rod lying with the slot up; shuttle on its side, or a steel dowel peg.
- **Source:** our own design. Cam/slot rules from Rahix and Slant 3D (fins, chamfers); peg-strength warnings from CNC Kitchen Z-strength data.

### 2. Slant-style integral flexure pawl ("side-release buckle" inside the wing)
- **How it works:** a cantilever beam is cut into the wing's side wall. Make it at least 25–30 mm long for about 1.5 mm of tooth travel, flexing in XY, with a 0.3–0.5 mm relief gap around it. Its square-faced tooth drops into a notch in the tongue.
  - Entry ramp of 30–45°: the tongue cams the pawl out as it slides in, then the pawl clicks home.
  - Release: press a thumb pad on the beam, then slide the arm forward.
  - Load path: the tongue bears on the tooth's square face, so the tooth is in shear and bearing, not beam bending. Add a hard stop behind the beam so overload goes into the wing, not the flexure (Rahix end-stop rule).
- **Pros:**
  - Zero extra parts.
  - Cleanest look: a flush pad.
  - Quick release.
  - It is exactly what Slant 3D, OpenAT and Rahix teach.
- **Cons:**
  - The beam holds strain for years *only while the arm is being inserted or released*. At rest it is unstrained, which is good.
  - PETG at 70 °C plus repeated flexing: fatigue and set mean the tooth may not fully re-seat after years. Keep strain at or below about 1.5–2% and test 10k cycles hot.
  - A broken beam means reprinting the whole wing (the integral part is not replaceable). That is serious unless the pawl is a separate screwed-in insert.
  - Tooth shear area must carry 400 N: at about 10 MPa allowable in layer shear, that needs at least 40 mm² of tooth root. Feasible.
- **Print:** the wing's orientation must put the beam's bending in the XY plane (layer lines *not* in-plane with the bend, per OpenAT/Slant).
- **Sources:**
  - Slant 3D snap-fits video https://www.youtube.com/watch?v=RTQjvYENR7w, via the OpenAT guide.
  - Slant 3D tolerance/grip-fin video https://www.youtube.com/watch?v=XKrDUnZCmQQ.
  - Rahix R4.x.

### 3a. Woodworking: tusk-tenon / kusabi wedge key
- **How it works:** a tapered key (wedge about 1:8 to 1:10, roughly 6–7°, well under the friction angle so it stays put) drops vertically through a slot in the wing and a matching slot in the tongue. Like a tusk tenon's wedge, it draws the tongue *back* into the slot and takes up all the play. A small printed bump or retaining lip on the key's head stops vibration lifting it, and a cord tether means it can't be lost.
- **Pros:**
  - Strongest and simplest: a 6 x 10 key has a large shear area, and there is no spring at all.
  - **Removes rattle completely**: the wedge preloads the joint, which is the woodworkers' reason for it.
  - Tolerant of print variation and heat-proof in function.
  - The vertical wedge orientation resists working loose (Woodsmith).
- **Cons:**
  - Two hands, or at least two motions (lift key, slide arm). Not self-latching.
  - A loose part (needs a tether).
  - Visible.
  - A child could pull it out unless the head is low, recessed, or behind the seat.
  - PETG creep at 70 °C relaxes the wedge preload over time, but it stays locked, only less tight.
- **Print:** key lying flat, with the taper in XY.
- **Sources:**
  - Woodsmith, "Loose wedge mortise & tenon joints – basic tusk tenon": https://www.woodsmith.com/article/loose-wedge-mortise-tenon-joints-basic-tusk-tenon/ **[snippet]**
  - Kusabi / jigoku-kusabi reference via tusk-tenon pages **[snippet]**
  - Printed tsugite (Japanese joinery) models exist, e.g. https://www.printables.com/model/756860-kawai-tsugite-joint **[snippet]**

### 3b. Woodworking: cabinet turn-button
- **How it works:** a printed button (lever) pivots on a screw on the wing face. Turning it 90° puts its end across the tongue's front face, or into a notch, blocking forward slide. A small bump and dimple give a detent at 0° and 90°, and a wave washer or printed spring washer gives the click.
- **Pros:**
  - Very quick one-hand release.
  - No spring needed.
  - Large bearing area: 200 N goes into the screw and the wing.
  - Cheap and replaceable.
  - Easy to print.
- **Cons:**
  - Not self-latching; the carer must remember to turn it.
  - Vibration can rotate it without a good detent.
  - A child can turn it.
  - Looks "cabinet hardware" rather than integrated.
  - The detent bump wears and the pivot can rattle unless spring-washered.
- **Sources:**
  - Parametric "button turn latch": https://www.printables.com/model/90529-button-turn-latch **[snippet]**
  - Quarter-turn latch with no springs on MakerWorld (https://makerworld.com/models/3070853) **[snippet]**

### 4. Bistable snap-action slide (gzumwalt)
- **How it works:** a slide bolt with a central cam passes between two printed leaf springs and snaps into either "locked" or "unlocked", staying there.
- **Pros:**
  - Crisp tactile states with an obvious position.
  - All printed.
- **Cons:**
  - **Not fail-safe.** It stays unlocked until someone pushes it back, so the arm can be left unlatched. That is unacceptable for a child seat.
  - Printed leaf springs creep and fatigue, especially PETG in a hot car (Hackaday spring commentary).
  - PLA versions "get sloppy".
  - Bistability depends on spring preload, which degrades.
- **Sources:**
  - https://www.instructables.com/100-3D-Printed-Linear-Snap-Action-Mechanism
  - https://hackaday.com/2022/06/10/simple-snap-action-mechanism-is-100-3d-printed **[read]**
- **Use only its detent idea.**

### 5. Direct spring bolt: "crutch / walker snap-button" (new candidate)
- **How it works:** the bolt *is* the button.
  - A stepped pin (printed ASA/PETG with a Ø6–8 body, or a Ø6 steel dowel with a printed cap) sits in a blind bore in the **tongue**, pushed outward by the home-stock compression spring.
  - Its domed or chamfered head pokes 1.5–2 mm through a round hole in the **wing** wall. Pressing it flush frees the tongue to slide forward.
  - When the arm is pushed back in, a ramp at the slot mouth depresses the button, which then pops out into the hole with a click.
  - Variant: put the bolt in the wing, spring-loaded into a hole in the tongue, with the button on the outside. That is the same as the current design without the 90° shuttle.
  - Load path: 200 N in single shear on the bolt across the wing wall/tongue interface. A Ø6 printed pin in XY gives about 7 MPa; a steel dowel is trivial.
- **Pros:**
  - The same mechanism adaptive walkers, crutches and tent poles use for years outdoors.
  - Fewest moving parts that still self-latch: one pin plus one spring.
  - No 45° wedge, so the lightest press for a given spring.
  - The button *is* the visible lock indicator: proud means locked.
  - Clean round button.
  - Rattle: spring preload plus a grip fin on the tongue.
- **Cons:**
  - The button must be where the tongue sits when engaged, which may not be the best thumb spot.
  - The hole in the wing is a pinch point for small fingers, so keep the hole small and the button domed.
  - The bolt's axial play in its bore can tick; fix it with the spring preload and a tight 0.15–0.2 mm fit.
  - A child can press it as easily as option 1. Recess it (flush when pressed, sitting in a 1 mm counterbore) for parity.
- **Print:**
  - Tongue bore horizontal: use a teardrop or flat roof (Rahix), or print the tongue so the bore is vertical and ream it.
  - Pin lying flat, or steel.
- **Source:** common adaptive-equipment and tent-pole practice (my engineering note, no specific maker video). Fits the Slant 3D principle of using compliance and simple features rather than precision, and Rahix's clearance and teardrop rules.

### 6. Bought stainless spring index plunger (pull-knob), as a benchmark
- **How it works:** an M8–M10 index plunger with a knob, threaded into a heat-set insert or printed nut trap in the wing. Its steel pin drops into a hole in the tongue. Pull the knob to release; many have a rest-position lock that holds it open.
- **Pros:**
  - Metal pin and spring: heat-proof and fatigue-proof.
  - Tiny printed geometry.
- **Cons:**
  - A purchase, not home stock.
  - Industrial look.
  - The flat nose won't self-latch unless the tongue has a ramp and the plunger has a chamfered or domed nose.
  - A pull action is less intuitive than a push.
- Useful as the benchmark to beat.

### Recommendation
**Prototype option 5 (direct spring snap-button bolt) first. Keep option 1 only if the button genuinely has to sit away from the tongue.**

Why:
- It keeps everything good about the current concept: one home-stock spring, self-latching, fail-safe to locked, one-thumb release, and a clean round button that doubles as a "locked" indicator.
- It deletes the parts the research flags as risky: the Ø3 printed peg, the thin-walled 45° slot, a second sliding fit, and the wedge friction that stiffens the press.
- The 200 N goes through a fat pin in shear (or a steel dowel), not a peg.
- Fewer sliding interfaces means less to rattle. Add a Slant-3D grip fin on the tongue sides to take up the remaining play in the wing slot.

If the thumb position forces the bolt to be remote from the button, keep option 1 with the fixes:
- steel peg;
- square groove load face;
- rod slot walls ≥ 1.4 mm;
- guided lengths ≥ 2x width;
- ASA.

Option 2 (integral flexure) is the most elegant and has the fewest parts. It is a good *second* coupon, but a broken beam means reprinting the wing, and hot-car fatigue is the unknown. Run it through the 10k-cycle / 70 °C test before trusting it.

Option 3a (wedge key) is the strongest and quietest. It is the fallback if self-latching is not required, or as a belt-and-braces "transport lock". Option 4 (bistable) is rejected because it is not fail-safe.

Coupon suggestion: add **C6 = snap-button tongue + wing-wall stub** (Ø6 domed bolt, Ø6 hole, 30° ramp at the slot mouth, two hole clearances of 0.15 and 0.25). Test it next to C1–C5 for press force, latch reliability over 100 inserts, and play.
