import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E4_geom as G
from headrest_concepts_page import CSS
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "E_v04", "index.html")
def img(src, cap, w="100%"):
    return f'<figure style="margin:0"><img src="img/{src}" style="width:{w};border-radius:8px" alt="{cap}"><figcaption class="cap">{cap}</figcaption></figure>'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
rows = "".join(f"<tr><td>H{H}</td><td>{G.pad_above_seat(H):.0f}</td></tr>" for H in G.HEIGHTS)
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GbG headrest E v0.4 (simplified)</title><style>{CSS}
.row3{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}.row4{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}}
@media (max-width:900px){{.row3,.row4{{grid-template-columns:1fr 1fr}}}} .note{{border-left:4px solid var(--warn);padding:6px 12px;background:var(--card);border-radius:6px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:14px 0}}.tile{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px}}.tile b{{display:block;font-size:21px}}.tile span{{font-size:13px;color:var(--mut)}}
</style></head><body><main>
<h1>GbG headrest E v0.4: simplified to one receiver, one mast, one cradle</h1>
<p class="lead">Concept for GbG_chair_forth. Real solid geometry on the real chair model: collision-checked and sliced in Bambu Studio. Not printed or tested yet; strength numbers are hand estimates.</p>

<div class="card"><b>v0.4.1 (your latest comments):</b><ul>
<li><b>Side-to-side stability:</b>
  <ul><li>The mast now flares into a <b>saddle foot</b> (112 mm wide) that sits on the backrest's flat top edge between the wings.</li>
  <li>Rounded A-frame gussets rise from the foot ends to the column, and bigger rounded braces run from the column top out to the yoke ends.</li>
  <li>A 250 N side bash on the tallest mast puts about 48 Nm on the base. The foot turns that into ~480 N pressing <b>down</b> on the backrest top, so the mast no longer rocks in its socket.</li></ul></li>
<li><b>Rods all the way through:</b> the front pair run from <b>53 mm down inside the solid backrest</b>, through the socket and up the whole column. The rear rod stops in the socket floor. Each mast size has its own rod set (H0: 108/108/65 mm … H125: 233/233/190 mm).</li>
<li><b>Button mount sunk into the wing:</b> the T-slot is now inside the wing, so the mount sits flush and hugs the wing, about 15 mm closer to the head. Angles: −10°, −5°, 0° (toe-in isn't needed this close).</li>
<li><b>Reach set</b> for the mast: −15 / 0 / +15 / +30 / +45 mm. Default for most children: 0 to +15.</li></ul></div>
<h2>Design review: what was wrong with v0.3 and what changed</h2>
<div class="card"><table><thead><tr><th>v0.3 problem</th><th>v0.4 answer</th></tr></thead><tbody>
<tr><td>A tiny key, rod holes, a pad and a nut pocket in the chair: four small features, and nothing really holding the column.</td><td><b>A real receiver built into the backrest:</b> a 45 mm deep socket with 6 mm walls, flowing down the back with a gusset. The mast slides in snugly (0.2 mm) and 2 M5 through-bolts clamp it.</td></tr>
<tr><td>Stack joints (key + rods + heel + knob + nut) at every level: weak and fussy.</td><td><b>No stack.</b> One printed <b>mast per child</b>: the column and the yoke are one piece, printed at the child's height and reach. One joint only, in the receiver.</td></tr>
<tr><td>The column went straight up while the backrest is reclined 4.6°, so the pad drifted ahead of the backrest line as it rose.</td><td><b>The mast follows the recline.</b> In the base model the pad sits <b>on the backrest line</b> at every height.</td></tr>
<tr><td>Pointy gussets, flat-cut yoke ends, sharp box edges.</td><td>Every block is rounded (6 mm on all edges), the yoke ends are rounded, and one broad web joins the column to the yoke.</td></tr>
<tr><td>The plastic relied on the rods.</td><td>The plastic carries the load (see below). <b>3 carbon rods</b> in a triangle are the backup.</td></tr>
<tr><td>10+ printed parts, ~10 screws</td><td><b>2 printed parts</b> + the chair piece, + an optional button mount. Screws: 2 M5 + 3 M3 (+1 M3 + 2 wood screws for the button)</td></tr></tbody></table></div>
<div class="row4">{img("E4_big_front.png", "5-year-old (tall): mast H110, reach 0")}{img("E4_big_rear.png", "From behind: receiver (tan) in the backrest, mast, cradle")}{img("E4_big_side.png", "Side: the mast follows the backrest recline")}{img("E4_small_side.png", "2-year-old: mast H0")}</div>
<div class="tiles"><div class="tile"><b>2 + 1</b><span>printed parts (mast, cradle) + the backrest piece with the receiver</span></div>
<div class="tile"><b>~5.5–7.7 h</b><span>mast 2.1–4.3 h + cradle 3.4 h (backrest piece 5.2 h, once)</span></div>
<div class="tile"><b>{G.pad_above_seat(0):.0f}–{G.pad_above_seat(125):.0f}</b><span>pad centre above the seat (mm)</span></div>
<div class="tile"><b>~3×</b><span>margin in the plastic alone at a hard knock; rods are backup</span></div></div>

<h2>The receiver and the mast</h2>
<div class="row4">{img("E4_receiver.png", "Mast lifted out of the receiver: socket, 3 rods, 2 cross bolts")}{img("E4_rods.png", "Backrest see-through: the front rods go 53 mm into the solid backrest")}{img("E4_braces.png", "From behind: saddle foot, A-frame gussets, braces up to the yoke")}{img("E4_exploded.png", "Parts")}</div>
<ul><li><b>Receiver</b> (printed as part of the top backrest piece, upright, as today):
  <ul><li>a 45 mm deep socket; the front wall is the backrest itself;</li>
  <li>6 mm side and back walls, sitting 12–14 mm behind the backrest and only in its top 50 mm, flowing down into the back with a gusset;</li>
  <li>about 0.6 h extra print time.</li></ul></li>
<li><b>Mast</b> (one per child, printed lying on its back so bending runs along the layers):
  <ul><li>a 56 × 26 column. The free part is lightened with rounded windows, which leaves posts and rungs;</li>
  <li>one broad web flows into the yoke, and the yoke cups the cradle's lower half across ±38°;</li>
  <li>it sits about 5 mm further back than the backrest front face, to leave room for the −15 reach.</li></ul></li>
<li><b>Fixing:</b> the mast slides in and locates on all four walls. 2 M5 bolts go straight through the receiver and the mast, with the nut captured, and squeeze the socket tight. The fit holds it in place; the bolts tighten it.</li>
<li><b>3 carbon rods Ø8</b> in a triangle (2 front, 1 back), running the full column. The front pair continue 53 mm down into the solid backrest, so the chair grips the rods directly.</li>
<li><b>Saddle foot + A-frame gussets:</b> the foot sits on the flat top edge (±56 mm, clear of the wings) and sets how deep the mast sits. Side loads become downward pressure on the backrest.</li></ul>

<h2>Where the head should sit</h2>
<div class="row2"><div class="card">{img("E4_align.png", "Reach 0 on the backrest line (solid); −15 / +15 / +30 / +45 (faint)")}</div>
<div class="card"><ul>
<li><b>No hard standard.</b> Seating practice: cup the back of the skull with the head upright and level, and never push the head forward.</li>
<li><b>Most children:</b> with the back against the backrest, the back of the head sits on or a little in front of the backrest line, about <b>0 to +20 mm</b> (estimate), because of the upper-back curve and shoulder blades.
  <ul><li>Low tone or a forward head posture: +30 to +45.</li>
  <li>Sitting reclined or arching back: −15.</li>
  <li>Check on 2–3 children with a ruler laid along the backrest.</li></ul></li>
<li><b>What changes per child: the mast</b> (height, reach, later tilt). The cradle is one size, with an extra foam layer for small heads. The button mount comes in 3 angles. The receiver never changes.</li>
<li><b>Base model:</b> pad exactly on the backrest line, at every height, because the mast follows the 4.6° recline.</li>
<li><b>Printed reach options:</b> −15, 0, +15, +30, +45 mm, plus heights H0–H125 in 25 mm steps. All are parameters of the same mast print. In Onshape this becomes one FeatureScript with "height" and "reach" inputs.</li>
<li>The cradle sits on top of the mast, so the column is never behind the cradle and any reach works at any height.</li></ul>
<table><thead><tr><th>Mast</th><th>Pad centre above seat (mm)</th></tr></thead><tbody>{rows}</tbody></table></div></div>

<h2>Strength (hand estimates, worst case: H125, 300 N knock)</h2>
<div class="card"><table><thead><tr><th>Where</th><th>Load</th><th>Check</th></tr></thead><tbody>
<tr><td>Mast at the receiver mouth</td><td>57 Nm</td><td>solid section ~9 MPa; at the windows ~14 MPa, printed so bending runs along the layers. <b>~3× on the plastic alone</b>; rods add more</td></tr>
<tr><td>Receiver socket</td><td>57 Nm over 45 mm</td><td>~1.9 kN bearing couple, ~2.3 MPa on the walls: low</td></tr>
<tr><td>Cradle on the yoke</td><td>300 N back</td><td>pressed into the yoke over ±38°; the bottom rim also sits in a pocket on the web</td></tr>
<tr><td>Side bash 250 N on a wing (H125)</td><td>~48 Nm sideways</td><td>the foot presses ~480 N down on the backrest top; mast sideways ~3.5 MPa; wings ~16 MPa (3×)</td></tr>
<tr><td>Chair: top/middle backrest joint (3 M3)</td><td>~90 Nm</td><td><b>check in the load test</b></td></tr></tbody></table></div>

<h2>Cradle, push button, strap, foam</h2>
<div class="row4">{img("E3_yoke_top.png", "Oval cradle, yoke ±38°")}{img("E4_mount.png", "Button mount: T-slot sunk into the wing, the mount sits flush and hugs it; 1 M3")}{img("E4_mount_aims.png", "Button aim from above: −10° / −5° / 0°")}{img("E3_strap.png", "Strap slots")}</div>
<ul><li><b>Push button:</b> pick one of the three printed angles (−10°, −5°, 0°), each with its angle debossed on it. The T-slot is sunk into the wing, so the mount sits flush and closer to the head. The PVC pushes against a back stop and 2 small wood screws hold it, like the kit's mounts.</li>
<li><b>Foam:</b> stick-on hook-and-loop, straps through 6 rim slots, or zip ties through 6 hole pairs.</li></ul>
<p class="note">Strap: use only if the child's therapist prescribes it. Forehead only, never tight, an adult watching.</p>

<h2>Printing and assembly</h2>
<div class="row4">{img("E4_print_mast_H75.png", "Mast: lying on its back")}{img("E4_print_top_back_with_receiver.png", "Backrest piece: upright, as today")}{img("E3_print_cradle.png", "Cradle: upright")}{img("E4_step3.png", "Assembly: rods into the mast; mast into the receiver, 2 M5; cradle into the yoke, 3 M3")}</div>
<div class="cap">Real slices (P1S, PETG, 0.28 mm, no supports):
<ul><li>mast H0 2.1 h / 61 g; H75 3.5 h / 105 g; H125 4.3 h / 132 g; H75 at +45 reach 4.7 h;</li>
<li>cradle 3.4 h / 124 g; button mount 0.8 h / 14 g;</li>
<li>backrest piece with the receiver 5.2 h / 165 g (0.20 mm).</li></ul>
To change the height: undo 2 bolts, print the next mast with its rod set, move the cradle across.</div>

<h2>Shopping list</h2>
<div class="card"><ul><li>Carbon rod Ø8, 3 per mast (cut to the mast's rod set, 65–233 mm): {a("https://www.aliexpress.com/i/32748786308.html", "5 pcs 1–12 mm (pick 8 mm)")}</li>
<li>M5 × 70 bolts + nuts (2), M3 × 16 bolts + nuts (4): {a("https://www.aliexpress.us/item/3256804900674081.html", "M2–M5 bolt + nut kit")}</li>
<li>EVA foam 10 mm: {a("https://www.aliexpress.us/item/3256802429902925.html", "sheet")} · hook-and-loop 25 mm: {a("https://www.aliexpress.us/item/3256806493847507.html", "roll")} · strap (optional): {a("https://www.aliexpress.us/item/3256802816518394.html", "elastic straps")}</li>
<li>20 mm PVC + 2 small wood screws (kit stock) for the button.</li></ul></div>

<h2>Still to check</h2>
<ul><li>Top/middle backrest joint (3 M3) in the load test: the whole headrest load passes through it.</li>
<li>A fit test of the receiver socket: print a 30 mm slice of the mast end and of the receiver.</li>
<li>Kit button holder on the 20 mm rod; PT/OT fitting.</li>
<li>Next: Onshape on a chair branch: the receiver in top_back, plus a mast FeatureScript with height, reach and tilt inputs.</li></ul>
</main></body></html>"""
open(OUT, "w").write(html); print(OUT)
