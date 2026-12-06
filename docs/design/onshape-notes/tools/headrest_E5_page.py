import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E5_geom as G
from headrest_concepts_page import CSS
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "E_v05", "index.html")
def img(src, cap): return f'<figure style="margin:0"><img src="img/{src}" style="width:100%;border-radius:8px" alt="{cap}"><figcaption class="cap">{cap}</figcaption></figure>'
rows = "".join(f"<tr><td>H{H}</td><td>{G.pad_above_seat(H):.0f}</td></tr>" for H in G.HEIGHTS)
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GbG headrest E v0.5</title><style>{CSS}
.row3{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}.row4{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}}
@media (max-width:900px){{.row3,.row4{{grid-template-columns:1fr 1fr}}}} .note{{border-left:4px solid var(--warn);padding:6px 12px;background:var(--card);border-radius:6px}}
</style></head><body><main>
<h1>GbG headrest E v0.5: the cradle wears the mast like a glove</h1>
<p class="lead">Concept for GbG_chair_forth, rendered in the chair's colour. Real solid geometry on the real chair model: collision-checked and sliced in Bambu Studio. Not printed or tested yet; strength numbers are hand estimates.</p>
<div class="row4">{img("E5_front.png", "5-year-old (tall), mast H110")}{img("E5_rear.png", "From behind")}{img("E5_side.png", "Side: the mast follows the backrest recline")}{img("E5_rear_low.png", "Small child, low mast")}</div>

<h2>What changed in v0.5</h2>
<div class="row4">{img("E5_back.png", "Back: the glove is moulded into the cradle; the mast arm disappears into it")}{img("E5_back_side.png", "Side-back: the cradle and mast read as one piece")}{img("E5_glove.png", "Cradle lifted: the glove opens at the bottom; the arm slides up into it, 2 M4 cross-bolts")}{img("E5_cradle_back.png", "Cradle on its own: rounded wing tips, glove blended into the back")}</div>
<div class="card"><ul>
<li><b>Glove joint (your idea):</b> a rectangular socket (44 × 20, 45 mm deep) is moulded into the cradle's back, open at the bottom and blended into the shell. The mast's arm slides up into it and fits snugly. 2 M4 cross-bolts with captive nuts tighten it.
  <ul><li>It replaces the yoke, the curved tongue and groove, and the 3 M3 bolts.</li>
  <li>From outside it's seamless: the cradle covers the end of the mast.</li></ul></li>
<li><b>Reach</b> (−15 / 0 / +15 / +30 / +45) is now a short, smooth crank in the mast's arm. The cradle never changes.</li>
<li><b>Rounded cradle:</b> the wing tips have 16 mm rounded corners at top and bottom instead of 90° corners, and the profile edges are rounded.</li>
<li><b>Button mount joint, redone:</b> the awkward T-slot dovetail is gone.
  <ul><li>Each wing has a <b>shallow wedge-shaped pocket</b> (wide at the top, narrow at the bottom) in a smooth pad, with rounded edges and no undercut, so nothing can catch.</li>
  <li>The mount has a matching wedge on its back. It drops in, the taper centres it and stops it sliding down, and <b>2 M3 screws</b> into hidden nuts pull it tight.</li>
  <li>No button? A <b>blanking wedge</b> sits flush in the pocket.</li></ul></li>
<li>Unchanged: the receiver in the chair, the saddle foot and flare, rods running through into the backrest, and the foam slots.</li></ul></div>
<div class="row3">{img("E5_wedge.png", "Wedge pocket in the wing (left) and the mount's matching wedge, pulled out")}{img("E5_plug.png", "No button: the blanking wedge sits flush, 2 countersunk M3")}{img("E4_mount_aims.png", "Button mount angles: −10 / −5 / 0°")}</div>

<h2>Numbers (hand estimates)</h2>
<div class="card"><table><thead><tr><th>Where</th><th>Check</th></tr></thead><tbody>
<tr><td>Mast at the receiver (H125, 300 N knock)</td><td>~9–14 MPa along the layers: ~3×. 3 carbon rods as backup, the front pair 53 mm into the backrest</td></tr>
<tr><td>Arm in the glove (300 N)</td><td>~5 MPa: low; the cradle presses onto the whole front face of the arm</td></tr>
<tr><td>Side bash on a wing</td><td>150 N ≈ 15 MPa (3×); a hard 250 N ≈ 25 MPa (<b>~1.8×</b>). Lower than v0.4, because the wing is now supported only at the centre glove. <b>To improve in Onshape:</b> a wider glove blend or deeper rims</td></tr>
<tr><td>Side bash on the base</td><td>saddle foot presses ~480 N down on the backrest top</td></tr>
<tr><td>Chair: top/middle backrest joint (3 M3)</td><td>~90 Nm: <b>check in the load test</b></td></tr></tbody></table>
<div class="cap">Pad centre above the seat: H0 {G.pad_above_seat(0):.0f} → H125 {G.pad_above_seat(125):.0f} mm.
<ul><li>Print: mast 1.9 h (H0) / 3.3 h (H75) / 4.0 h (H125), cradle 3.9 h (PETG, 0.28 mm, no supports).</li>
<li>The backrest piece with the receiver is 5.5 h, printed once.</li></ul></div></div>

<h2>Unchanged details</h2>
<div class="row4">{img("E4_rods.png", "Front rods go 53 mm into the backrest")}{img("E4_align.png", "Reach options around the backrest line")}{img("E4_mount.png", "Button mount (wedge joint from v0.5 on)")}</div>

<h2>Honest note on the look</h2>
<p>This is as far as I can push the shape with my current tools: booleans and convex hulls in Python. The part-to-part flow and the joints are right. Truly seamless blends need real CAD fillets and tangent lofts: variable fillets where the glove meets the shell, the flare into the column, the top rim into the wing tips. That's the strength of Onshape.</p>
<p><b>Recommended next step:</b> rebuild v0.5 in Onshape on a chair branch, using this geometry as the reference:
<ul><li>the receiver in top_back;</li>
<li>a FeatureScript mast with height, reach and tilt inputs;</li>
<li>the cradle with the glove;</li>
<li>a fillet pass for the final look.</li></ul></p>
<h2>Still to check</h2><ul><li>Load test, especially the wings and the top/middle backrest joint.</li>
<li>Glove and receiver fit tests (short slices first).</li>
<li>Head position on 2–3 children (to confirm the 0 to +15 mm default reach).</li>
<li>PT/OT fitting.</li></ul>
</main></body></html>"""
open(OUT, "w").write(html); print(OUT)
