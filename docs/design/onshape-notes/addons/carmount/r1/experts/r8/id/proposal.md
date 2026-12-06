# r8 ID / 3D: one family for the baseline mount (D-cm-030/031/032)

The sketches are APPROXIMATE SDF concept meshes (`work/parts.py`, `round8/work/sdf8.py`) on the real l62 chair; car = ESTIMATE.
`id_A_hero_overhang.png` · `id_section_side.png` (real x=45 section) · `id_family.png` · `id_back_1vs2.png`.

## Ruled out first
- **Today's parts as they look** (page10 `q_key`, `x_a`): sharp 90° boxes and separate pads per bolt. With the chair forward, the front pads sit over air.
- **One wedge block per angle at full height.** At 20–30° the strip is 81 mm deep at the nose. Use a window rounded like a pill (the same shape as the chair's own slots) instead. The page10 thick wedge was up to 93 mm.
- **Stack layers rounded on every edge.** Each layer gets R4, so the stack reads as "a pile of pillows". The layers meet on a flush skin with a 0.8 mm chamfer shadow line instead.
- **Two slotted wedges** (my runner-up B, `id_back_1vs2.png` right): 2 placements that can disagree, 2 locks, rails pushed to x ±34 beside the rod channels. Now CLOSED by D-cm-032.
- **The runner "tail" that reaches back into the gap** (my first sketch). Mech's index-row sled is better: one hole set per car, and the chair slides along it. I adopt that and give it the form below.

## The shared language (every part)
- **Plan = stadium.** Strips, spacers, foot lobes, keys and zip slots are all pills, matching the r5c pill button and the chair's slits. No corner sharper than R6 in plan.
- **Radii.**
  - R6 on every visible edge.
  - **R10** on the nose and chin (leg zone, pommel `LEG_R`).
  - R1.5 minimum on hidden edges.
  - Concave blends R3–R8.
  - The bed edge gets a 1×45° chamfer, never a fillet.
- **One key everywhere: the pill**, 26×10 with 3.5 proud and a 20° draft, so it wedges in and self-centres. A 0.4 mm click dimple (as on the headrest wedge) holds the part on the chair while the bolt goes in.
  - The chair sockets become pill-shaped.
  - The same key is used on chair↔strip, strip↔spool and layer↔layer.
- **One boss style.** DIN 7991 heads flush in a shallow spot-face, ringed by a 0.6 mm trim groove (the r5c C2 trim-ring echo). Nuts sit in hex pockets on hidden faces. Nothing proud anywhere.
- **Extras are designed in, never drilled on.** Every extra screw or zip point sits on a "station" the part already has:
  - the strip: the index row of pill stations, plus a pill zip tunnel across the rear land (the soft "exhaust-tip" mouth);
  - the foot: 2 spot-faced self-tappers per lobe plus a vertical pill zip slot between them;
  - the spool flange: one Ø4.5 spot-face.
  They all follow the part's flow line, in pairs and symmetric.

## A (pick): "Sled + Spine"
- **Sled strip** (one per side, x ±45; `id_family` left), in plain words: a long rounded ski.
  - Flat on top under the chair, with a row of pill stations at the 22 mm index.
  - Underneath: 2 lands with a 2.5 mm arched belly between them, so it sits on a bumpy seat without rocking.
  - The front ends in a **chin**: a bow-shaped keel that drops below the seat-top line in front of the skirt (mech: 30×54). It flows tangent into the underside with R10, so the overhang reads as a boat bow carrying the chair, not a cut-off block.
  - At 10/20/30° only the wedge grows; the plan, rounds and window stay the same.
- **Spool**: a Ø40 boss with a **45° cone shoulder** that self-centres in the hole-saw hole and prints boss-down, with the same pill key on top.
- **Back spine** (CLOSED one key):
  - the 5c key in the rail carries the wedge angle;
  - then mech's 11/22/44 layers: narrow pills with a pill key on the front and a socket on the back, tied with M5;
  - then a **two-lobe foot**: a soft bow, wider than the spine, with lobes at x ±60 that give 2 contacts on an uneven seat back.
  - From the side the stack reads as one tapered pill; the joints show only as shadow lines.
  - The foot face is always the same, whatever the length. That makes the stack look intentional at any gap.
- **Overhang looks intentional because** the sled visibly runs the full chair depth and ends in the chin under the chair's front radius. The chair sits *on* something all the way. The same pill window and the same nose appear on every angle.

## B (runner-up): A with no chin, using the mech 30×44 deeper strip only
B is visually quieter (no keel) but gives o ≤ 44 instead of 66. Choose it if the owner dislikes the chin in the photos.

## Print (all supportless)
| part | bed face | why |
|---|---|---|
| sled | inboard side face (hidden) | the side profile (belly, chin, wedge, window) lies in the bed plane; layers run along the length (bending); M6 bores become teardrops |
| spool | boss end | the 45° cone carries the flange; the key on top |
| key | side (x) face | T profile in plane; no T-flange overhang |
| layers / foot | rear face | keys up, sockets in the bed face, nut-pocket bridges ≤ 11 |

## What the proof must show
- **Mesh audit** on the concept STLs: no edge radius < 1.5 anywhere, ≥ 6 on visible edges, ≥ 10 on the chin and nose (R1.5 edge probe); every part watertight.
- **printcheck** for each part in the stated orientation: 0 unsupported faces, bridges ≤ 11, overhang ≤ 45° (the chin underside and the window roof are the risks).
- **Fit**: at o = 0/22/44/66 and 0–30°, the chin stays clear of the seat skirt and outside the knee/calf zone forward of y −90 (safety probe).
- **Stack**: the joints are flush within 0.3 mm. At gap 11–77 there is no visible step; the foot lobes touch on 2 bumps (ESTIMATE seat-back shape).
- **Side-by-side render vs the kit** (r5c pill, headrest pod), same light: owner-check "reads as one family".
- Risks: the chin is new visual mass (hence B); the dimple click is untested (coupon); the sketch layers are 15/30, and CAD uses mech's 11/22/44.
