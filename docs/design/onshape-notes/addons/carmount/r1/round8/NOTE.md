# carmount round 8: "Runner + Spine" baseline, built and checked (page11)

**What was built** (concept SDF meshes, `work/kit8.py`; real l62 chair; ESTIMATE cars):
- **Runners:** 0/10/20/30°, one per side. Each has its own spools (y 16/96), the chair's M6 into a captive nut + Ø20 washer under 6 mm of PETG, pill keys, and a chin sized to the overhang (30–54 mm). The 0° runner has an arched belly; tilt runners get pill windows, and their spool bolts sit in teardrop wells.
- **Spool:** Ø40 boss with a 45° root cone, plate under the skin, pill key on top; the boss is the rubber hard stop.
- **Back spine:**
  - key in a 45° dovetail rail (chair change, base only), with the lock slot at 5.0;
  - layers 11/22/44;
  - a two-lobe 90 mm foot with 6 spot-faced screw points (4 + 2 spare) and zip slots.
- **Kit key:** pill 26×10, 3.5 proud, 20° draft, 0.4 click dimple. Heads flush everywhere.

**Resolved differences / changes (say-how):**
- Layers 11/22/44 (mech), not 15/30. The ID's L tail is dropped: the chin covers forward placement.
- Runner 16 tall at 0° (D-cm-033 said 12). That fits the washer + nut under 6 mm of PETG and gives the spool bolt 2.4×.
- Thin key 12 mm, not 4: the foot lobes never sit 5.5–12 mm from the chair. The stack then steps in 5.5 mm with the thick key.
- Chair M6 counterbore 1 mm deeper, so the heads go flush (−0.1).
- Rail T changed to a 45° dovetail, so the key prints and the rail has no 90° lips.
- **Stacking counts as a pinch** (D-cm-036): the layers slide down on 4 dovetail lanes. Lane order = ascending, each size once. 77 mm (11+22+44) is blocked by the screw (M5 × 80 can't reach).
- Joint: pill key + vertical M6, with the options table on page11 (D-cm-035).
- Positioning: tack screw through the lock slot (T20 bit, shaft ≤ 4.5, ≥ 75 mm), VHB as backup; runner stations act as drill guides. Foot "pips" were replaced by the screw holes: pips would lift the print bed face.

**Proved** (`PROOFS.md`, controls red):
- overhang to 66 mm at 0/20/30° (64 at 10°);
- joints ≥ 2.06×;
- back stack ≥ 2× with 4 screws to 44 mm and 6 screws to 66 mm;
- clash at 0/30° clean within mesh noise;
- gaps and flush heads pass.

**Found:**
- The rail's dovetail undercut is a 13 mm kit-off trap (FAIL; fix in CAD).
- Short seats at 20–30° put the front spool on the seat-front curl.
- Back margins rest on the 88 N self-tapper ESTIMATE; the conservative reading needs the coupon.

**Open for CAD:**
- edge and print audits on real parts;
- trap re-probes (lock slot with the slider, key front, nut slots);
- pinch S1/S2;
- coupons.

