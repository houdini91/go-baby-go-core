import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E6_geom as G
from headrest_concepts_page import CSS
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "E_v06", "index.html")
def img(src, cap): return f'<figure style="margin:0"><img src="img/{src}" style="width:100%;border-radius:8px" alt="{cap}"><figcaption class="cap">{cap}</figcaption></figure>'
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GbG headrest E v0.6</title><style>{CSS}
.row3{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}.row4{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}}
@media (max-width:900px){{.row3,.row4{{grid-template-columns:1fr 1fr}}}}
</style></head><body><main>
<h1>GbG headrest E v0.6: one flowing piece once assembled</h1>
<p class="lead">Back to the v0.4 design you preferred (receiver, mast with saddle foot and flare, yoke), now made to read as one organic part. Real geometry on the real chair model, collision-checked and sliced. Not printed or tested yet; numbers are hand estimates.</p>
<div class="row4">{img("E6_front.png", "Front, 5-year-old (tall)")}{img("E6_rear.png", "Rear")}{img("E6_side.png", "Side: the mast follows the backrest recline")}{img("E6_rear_low.png", "Small child, low mast")}</div>

<h2>One piece when it's bolted together</h2>
<div class="row4">{img("E6_back.png", "Back: the yoke sits flush in a pocket in the cradle; the outer surface is continuous")}{img("E6_back_side.png", "Back-side")}{img("E6_back_high.png", "From above and behind")}{img("E6_pocket.png", "Cradle lifted: the pocket and its flush surround, the yoke that nests in it")}</div>
<div class="card"><ul>
<li><b>Pocket + flush surround:</b> the cradle's back has a recessed pocket between the rims, with a thickened, rounded surround that flows into the wings (to ±50°).</li>
<li><b>The yoke nests in it flush:</b> its outer face is exactly at the rim radius, and it tucks under the curve of the top rim.</li>
<li><b>Continuous from the chair up:</b> the mast's web flows straight into the yoke. From behind it reads as one surface from the backrest, up the mast, into the headrest.</li>
<li>Inside, unchanged: the curved tongue in the groove and 3 hidden M3 bolts.</li>
<li><b>Stronger wings:</b> the surround also stiffens them. A hard 250 N side bash is about 16 MPa (~3×).</li></ul></div>

<h2>Push-button mount: triangle pocket, screws from the head side</h2>
<div class="row3">{img("E6_tri.png", "Triangle pocket (5.8 mm deep, rounded, click dimples); the mount's matching triangle pulled out")}{img("E6_screws.png", "2 M3 from inside the cradle (under the foam) out into nuts in side slots of the mount, below the PVC")}{img("E6_plug.png", "No button: the blanking triangle clicks in flush")}</div>
<div class="card"><ul>
<li><b>Triangle, point down:</b> a downward push wedges it tighter, side loads go into both slanted faces, and it can't rotate. It's deeper (5.8 mm) for a solid add-on feel, and <b>clicks</b> in on two small rounded dimples.</li>
<li><b>Screws go from the head side outward:</b> 2 M3 countersunk screws go in from inside the cradle, under the foam. The nuts drop into <b>side slots</b> in the mount's base plate, easy to reach.
  <ul><li>The screws pass below the PVC socket and never touch the PVC.</li>
  <li>The PVC still pushes against a back stop with the kit's 2 small wood screws.</li></ul></li>
<li>Rounded everywhere, with no undercut and nothing sharp near the head. Angles: −10°, −5°, 0° (debossed on the part).</li></ul></div>

<h2>Unchanged from v0.4</h2>
<div class="row3">{img("E4_rods.png", "Rods: the front pair go 53 mm into the solid backrest")}{img("E4_align.png", "Reach −15 / 0 / +15 / +30 / +45 around the backrest line")}{img("E4_mount_aims.png", "Button aim −10 / −5 / 0°")}</div>
<div class="card"><ul><li>Receiver built into the backrest piece (45 mm socket, 2 M5); saddle foot and flare; 3 carbon rods.</li>
<li><b>Mast heights 0–100 mm</b> (pad centre ~{G.pad_above_seat(0):.0f}–{G.pad_above_seat(100):.0f} mm above the seat). The 125 mm mast is 281 mm long lying flat, so it doesn't fit the P1S bed. 100 mm covers a tall 5-year-old.</li>
<li><b>Print</b> (P1S, PETG, 0.28 mm, no supports): mast 3.5 h (0 mm) to ~5 h (75–100 mm); cradle 3.9 h; button mount 0.9 h; backrest piece with the receiver 5.5 h, printed once. The flush yoke and surround added material: lighten after the load test.</li>
<li><b>Still to check:</b> the load test (especially the top/middle backrest joint, 3 M3), fit tests of the receiver and pocket, head position on a few children, a PT/OT fitting.</li>
<li><b>Final look:</b> the true CAD fillets for the last 10% of smoothness belong in Onshape.</li></ul></div>
</main></body></html>"""
open(OUT, "w").write(html); print(OUT)
