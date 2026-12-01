## What it is

Two side pads (lateral trunk supports) for the GbG_chair_forth seat. Each pad plugs into the chair's wing and holds the child's
trunk from the side. This is design round r5c, "mount X, Concept A": a straight push-in plug with a sliding bolt.
Sources: `viewer/review_r5c/BOM_r5c.md`, `PRINT_GUIDE.md`, `viewer/review_r5c/cad/STATE.md`.

- **Wing reprint (GBG-SP-WG-{L,R}-r5c).** It replaces the chair's wing and stays one whole part (the "lean wing" of lanes 58w-60).
  A closed socket ("the mouth") opens in the wing's front edge, with an 8 deg flare and an R1.5 lip. The bolt pocket sits in a faired
  bulge on the parent side (top about 317-320) and runs through the socket's back end; the child-side face is the original wing's.
- **Carrier (GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c).** Plug + collar + arm + tenon, one part. There are 4 carriers per side
  (short or long arm x LOW or HIGH); with the two pad-screw positions they give the six pad heights H1-H6.
- **Flush collar.** It has a flat, rounded nose and a flat top at z 320. When the kit is on, the collar follows the wing's front-face outline on all sides and sits flush with the wing.
  Collar and wing meet in one even soft seam (rounded edges, R0.5-1 in places: deviation 7; about 1.9 mm wide on the parent side, 3.4 mm elsewhere). The seam
  closes only while an adult fits the pad with the child out of the seat (owner decisions D-sp-021 / D-sp-022).
- **Connect: push straight in.** No turn. The bolt (GBG-SP-BL-r5c, 8 x 27, 30 deg lead-in) rides its lead-in and clicks into the
  pocket in the wing's bulge.
- **Button + bolt + trim ring (C2, D-sp-023).** Button and bolt work as one pair: the bolt's foot is held in the button, so the
  button follows the bolt both ways. The button is an 11 x 27 stadium cap with a smooth **domed "pillow" top** (crown 1.3 mm above
  the ring, no dish), set in a flush **trim ring (GBG-SP-TR-r5c)** in the collar's colour. The ring snaps onto the carrier and holds
  the button in (no snap arms); the bolt is hidden behind it. Each carrier has **3 springs of one type** (304 stainless 0.30 x OD 5 x 45,
  AliExpress, **sorted to ±5 %** of the design rate: test 0): **2 under the button, installed at 14.3 mm** at t' -28.2 under the ring,
  and 1 for the bolt (installed at 16.2 mm). No other spring size is in the kit. Press 11.76-13.0 N (deviation 8). Release: press the button, pull the kit straight out.
- **One orange tell, inside the button opening.** The tell strip (GBG-SP-TS-r5c) sits on the lower wall of the button opening and shows
  orange whenever the bolt is not fully home. No orange in the opening = latched. (The collar-top tell flag of the earlier drafts is gone.)
- **Two optional static pins** (M3 x 20 DIN 7991, into captive M3 nuts in the plug) lock the kit in place. Their screw rings
  (spot faces) on the parent side are concentric with the holes as seen from the parent side. When the pins are not used, two flush pin caps (GBG-SP-PC-r5c) close the holes. Spare caps park in pockets in the depth piece, under the tenon.
  Spare pins and nuts have no pocket yet: keep them in a closed bag out of the child's reach.
- **Designed weak point.** Four carbon pins (Ø2 x 22) join the tenon to the arm. In a hard side knock they shear first, before the
  plug or the wing. Spare pins come with the kit.
- **Depth piece, pad, clip ring, foam, cover** as round 5b: depth pieces D0-D3, tilt feet 0 / 8 / 15 deg, no-sew neoprene cover.
- **The turn mechanism of the earlier r5c drafts is gone:** no cams, side teeth, catch, release shaft, release arm or rear key plug.

**CAD source.** Onshape document GbG_chair_forth, branch `sidepads-r5c-main` (made from Main V16; it only adds tabs, so merging it
into Main leaves Main's chair Part Studio and assemblies untouched). The chain is one-way: **"Wing r5c" Part Studio** (a Derived of
Main V16 Part Studio 1 + `gbgSidePadWingBase` + `gbgSidePadWingLite`: the wing reprints) -> kit-only Part Studio **"Side pads – Kit r5c"**
(imports the 7 wing / chair parts and builds the kit: 49 parts) -> **"Side pads – Carriers r5c"** (all 8 carriers) and the assembly
**"Side pads – Review r5c"** (left kit latched, right kit 70 mm out). FeatureScript tabs: FS-wing and **"Side pads – FS kit r5c"**,
both generated from `featurescript/gbg_sidepad_r5c.fs`.
**Onshape versions:** the side pads are merged into Main as version **"V18 side pads r5c (short-arm parity)"** (`@@V18@@`; the first merge was V17, `c3f304eec5c9de8b1d78a4a3`); built on branch
`sidepads-r5c-main`, version "r5c X" (`0ace92ecd96010cb142a4ba6`; Kit PS microversion 54056cd0); rollback point: Main version "pre side-pads r5c
merge" (`9beb123485df6d677a29fc91`). Main's chair Part Studio is unchanged by the merge (232 features, its 6 pre-existing errors).
