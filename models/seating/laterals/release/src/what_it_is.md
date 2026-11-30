## What it is

Two side pads (lateral trunk supports) for the GbG_chair_forth seat. Each pad plugs into the chair's wing and holds the child's
trunk from the side. This is design round r5c, "mount X, Concept A": a straight push-in plug with a sliding bolt.
Sources: `viewer/review_r5c/BOM_r5c.md`, `PRINT_GUIDE.md`, `viewer/review_r5c/cad/STATE.md`.

- **Wing reprint (GBG-SP-WG-{L,R}-r5c).** It replaces the chair's wing and stays one whole part. A closed socket ("the mouth")
  opens in the wing's front edge. The bolt pocket sits in a faired bulge on the parent side; the child-side face is the original wing's.
- **Carrier (GBG-SP-AR-{L,R}-{S,L}-{LO,HI}-r5c).** Plug + collar + arm + tenon, one part. There are 4 carriers per side
  (short or long arm x LOW or HIGH); with the two pad-screw positions they give the six pad heights H1-H6.
- **Flush collar.** When the kit is on, the collar follows the wing's front-face outline on all sides and sits flush with the wing.
  Collar and wing meet in one even soft seam (rounded edges, R0.5-1 in places: deviation 7; about 1.9 mm wide on the parent side, 3.4 mm elsewhere). The seam
  closes only while an adult fits the pad with the child out of the seat (owner decisions D-sp-021 / D-sp-022).
- **Connect: push straight in.** No turn. The bolt (GBG-SP-BL-r5c, 8 x 27, 30 deg lead-in) rides its lead-in and clicks into the
  pocket in the wing's bulge.
- **Button + bolt.** Two parts that work as one pair: the bolt's foot is held in the button, so the button follows the bolt both ways.
  The button is **one 15 x 32 oval** set in the collar's smooth face, with a shallow thumb dish; the bolt is hidden behind it.
  Each carrier has **3 springs of one stock type** (Lee Spring CI 012EG 13 M): **2 under the button, installed at 14.3 mm**, and 1 for
  the bolt (installed at 16.5 mm). The two button springs sit 4 mm towards the rear (t' -24.3), inside the oval's footprint, so
  the button drops straight into its well during assembly (lane 53). No other spring size is in the kit. Release: press the button, pull the kit straight out.
- **One orange tell, in the button well.** The tell strip (GBG-SP-TS-r5c) in the well around the button shows orange whenever the
  bolt is not fully home. No orange in the well = latched. (The collar-top tell flag of the earlier drafts is gone.)
- **Two optional static pins** (M3 x 20 DIN 7991, into captive M3 nuts in the plug) lock the kit in place. Their screw rings
  (spot faces) on the parent side are concentric with the holes as seen from the parent side. When the pins are not used, two flush pin caps (GBG-SP-PC-r5c) close the holes. Spare caps park in pockets in the depth piece, under the tenon.
  Spare pins and nuts have no pocket yet: keep them in a closed bag out of the child's reach.
- **Designed weak point.** Four carbon pins (Ø2 x 22) join the tenon to the arm. In a hard side knock they shear first, before the
  plug or the wing. Spare pins come with the kit.
- **Depth piece, pad, clip ring, foam, cover** as round 5b: depth pieces D0-D3, tilt feet 0 / 8 / 15 deg, no-sew neoprene cover.
- **The turn mechanism of the earlier r5c drafts is gone:** no cams, side teeth, catch, release shaft, release arm or rear key plug.

**CAD source.** Onshape document GbG_chair_forth, branch `sidepads-r5c-x`. Three tabs hold the kit (lane 53): the FeatureScript
**"Side pads – FS kit r5c"**, the kit-only Part Studio **"Side pads – Kit r5c"** (it imports the chair's wing from the SCRATCH lane39
Part Studio, 7 chair parts, and builds the kit next to them: 47 parts in all), and the assembly **"Side pads – Review r5c (kit PS)"**.
[CHECK after final CAD: save the Onshape version "r5c X" after lane 54 and write its id and the Kit PS microversion on the cover]
