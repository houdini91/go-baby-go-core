import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E3_geom as G
from headrest_concepts_page import CSS
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "E_v03", "index.html")
SL = {"top_back": (5.10, 158.8), "top_back_orig": (4.55, 146.0), "ext25": (0.95, 31.5), "ext75": (1.59, 58.3), "ext150": (2.68, 99.1),
      "neck0": (1.66, 53.0), "neck30": (2.37, 75.6), "neck60": (3.13, 99.3), "cradle": (3.40, 126.7), "tilt": (1.27, 36.5),
      "bbase": (0.52, 9.5), "bhead": (0.74, 15.7), "key": (0.21, 2.7)}
COLL = "<ul><li>Collision check against the chair model: every extender and neck clears the backrest, wings and arm rests, with both button mounts. Exceptions: N0 needs at least Ext-25, and tilting the cradle back needs at least Ext-25. Tilting forward works everywhere.</li><li>Rods: 80 mm + extender height, 2 per headrest.</li></ul>"
def img(src, cap, w="100%"):
    return f'<figure style="margin:0"><img src="img/{src}" style="width:{w};border-radius:8px" alt="{cap}"><figcaption class="cap">{cap}</figcaption></figure>'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def page():
    k = SL["key"][0]
    small = SL["neck30"][0] + SL["cradle"][0] + k; mid = SL["ext75"][0] + SL["neck0"][0] + SL["cradle"][0] + 2 * k; big = SL["ext150"][0] + SL["neck0"][0] + SL["cradle"][0] + 2 * k
    hrow = "".join(f"<tr><td>{'Ext-'+str(H) if H else 'none'}</td><td>{G.pad_above_seat(H):.0f}</td><td>{'yes' if H else 'no'}</td><td>yes</td><td>{80 + H}</td></tr>" for H in G.HEIGHTS)
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GbG headrest E v0.3</title><style>{CSS}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:14px 0}}
.tile{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px}}.tile b{{display:block;font-size:21px}}.tile span{{font-size:13px;color:var(--mut)}}
.row3{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}.row4{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}}.row5{{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}}
@media (max-width:900px){{.row3,.row4,.row5{{grid-template-columns:1fr 1fr}}}}
.note{{border-left:4px solid var(--warn);padding:6px 12px;background:var(--card);border-radius:6px}} .chg li{{margin:3px 0}}
</style></head><body><main>
<h1>GbG headrest E v0.3: grows out of the backrest, hugs the head</h1>
<p class="lead">Concept pitch for GbG_chair_forth. Real solid geometry on the real chair model: collision-checked and sliced in Bambu Studio. Not printed or tested yet; strength numbers are hand estimates.</p>
<div class="card chg"><b>v0.3.1 (your latest comments):</b><ul>
<li><b>The plastic now carries the load; the rods are backup.</b>
  <ul><li>The column is 60 × 28.5 mm, as <b>two posts joined by rungs</b>, and it prints on its side so bending runs along the layers. Plastic alone: ~10 MPa at the worst knock, 4–5× margin.</li>
  <li>The 8 mm carbon rods double that and hold everything if the plastic ever cracks.</li></ul></li>
<li><b>Every joint locates by shape; screws only clamp:</b>
  <ul><li>printed keys in sockets, rods in snug bores (0.2 mm gap);</li>
  <li>a <b>thick heel</b> (14 mm) on each part seats against the part below, or against a flat face built into the backrest, and takes the push when the head goes back;</li>
  <li>a curved tongue in the yoke groove; a cold-shoe T-slot for the button mount;</li>
  <li>teeth for the button aim; the PVC pushes against a back stop.</li></ul></li>
<li><b>Standard screws only:</b> M5 star knobs, M3 bolts with hidden nuts, and the kit's small wood screws for the PVC.</li>
<li><b>Button aim is horizontal</b> (toward or away from the face), in 10° steps on a ring of 36 teeth. The rod sits in a blind socket like the kit's mounts.</li>
<li><b>Foam fixing options:</b> hook-and-loop strap slots near both rims plus zip-tie holes, as well as stick-on hook-and-loop.</li></ul>
<b>What changed since v0.2 (your comments):</b><ul>
<li><b>Nothing sticks out behind the chair.</b> The socket and both carbon rods now go <b>inside</b> the backrest top, which is 20.5 mm of solid plastic: rods 60 mm deep. Only the star knobs sit behind, above the top edge.</li>
<li><b>Column:</b> two posts on the backrest top. It pokes out 8 mm behind the backrest plane, above the top edge only.</li>
<li><b>Chair-style joints everywhere:</b> tongue-in-groove + M3 bolts into hidden captive nuts, gussets, teardrop holes, the same family as the chair's own back sections.</li>
<li><b>Neck to cradle is no longer a single centre rail.</b> The neck flares into a curved <b>yoke</b> that hugs ±38° of the cradle's back. A curved tongue on the cradle drops into its groove and 3 M3 bolts lock it, so it can't flap.</li>
<li><b>Oval cup</b> matching a head from above (1.28 : 1), with an <b>occipital lip</b> curving in under the back of the skull, deeper 18 mm rims and a 5 mm shell. Built for a child bashing their head into it.</li>
<li><b>Printable angles:</b> a tilt block (0°, 8°, 15°, turned either way).</li>
<li><b>Bolt-on cap dropped:</b> existing chairs swap in the new top backrest piece (4.8 h print) instead.</li></ul></div>
<div class="row4">{img("E3_big_front.png", "5-year-old (tall): extender 125, neck N0, button rod at 20°")}{img("E3_big_rear.png", "From behind: column grows out of the backrest top")}
{img("E3_small_side.png", "2-year-old (small), head 35 mm forward: no extender, neck N30")}{img("E3_back_flush.png", "The back of the chair stays flush")}</div>
<div class="tiles">
<div class="tile"><b>{small:.1f}–{big:.1f} h</b><span>headrest print, smallest to tallest (typical {mid:.1f} h)</span></div>
<div class="tile"><b>+0.6 h</b><span>to build the socket into the top backrest piece ({SL['top_back_orig'][0]:.1f} → {SL['top_back'][0]:.1f} h)</span></div>
<div class="tile"><b>{G.pad_above_seat(0):.0f}–{G.pad_above_seat(150):.0f} mm</b><span>pad centre above the seat, 25 mm steps</span></div>
<div class="tile"><b>4–5×</b><span>margin in the plastic column alone; rods are backup</span></div>
<div class="tile"><b>~3–4×</b><span>margin on the cradle wings at a hard side bash</span></div></div>

<h2>Parts and assembly</h2>
<div class="row2"><div class="card">{img("E3_exploded.png", "Exploded view (extender 50, neck N0)")}</div>
<div class="card"><table><thead><tr><th>Part</th><th>Print</th><th>Time (h)</th><th>PETG (g)</th></tr></thead><tbody>
<tr><td><b>Top backrest piece with socket</b> (chair part)</td><td>upright, as today</td><td>{SL['top_back'][0]:.1f}</td><td>{SL['top_back'][1]:.0f}</td></tr>
<tr><td><b>Extender</b> 25–150 (pick one): two posts + rungs</td><td>on its side</td><td>{SL['ext25'][0]:.1f}–{SL['ext150'][0]:.1f}</td><td>{SL['ext25'][1]:.0f}–{SL['ext150'][1]:.0f}</td></tr>
<tr><td><b>Neck + yoke</b> N0 / N30 / N60</td><td>upside down</td><td>{SL['neck0'][0]:.1f} / {SL['neck30'][0]:.1f} / {SL['neck60'][0]:.1f}</td><td>{SL['neck0'][1]:.0f}–{SL['neck60'][1]:.0f}</td></tr>
<tr><td><b>Oval cradle</b></td><td>upright</td><td>{SL['cradle'][0]:.1f}</td><td>{SL['cradle'][1]:.0f}</td></tr>
<tr><td>Keys (1 per joint, print several)</td><td>on its side</td><td>{SL['key'][0]:.1f}</td><td>{SL['key'][1]:.0f}</td></tr>
<tr><td>Tilt block 0° / 8° / 15° (optional)</td><td>upside down</td><td>{SL['tilt'][0]:.1f}</td><td>{SL['tilt'][1]:.0f}</td></tr>
<tr><td>Button mount: shoe base + rod socket (optional)</td><td>upright / upside down</td><td>{SL['bbase'][0] + SL['bhead'][0]:.1f}</td><td>{SL['bbase'][1] + SL['bhead'][1]:.0f}</td></tr></tbody></table>
<div class="cap">Bambu Studio, P1S, PETG, 0.28 mm (0.20 for the chair part), 3 walls, 10–15% infill, no supports. Full headrest (extender 75, N0): {mid:.1f} h.</div></div></div>
<div class="row5">{img("E3_step1.png", "Key and two carbon rods into the socket in the backrest top")}{img("E3_step2.png", "Extender down the rods; its heel seats on the flat back face; 1 star knob clamps it")}
{img("E3_step3.png", "Neck + yoke down the rods; star knob")}{img("E3_step4.png", "Cradle drops into the yoke; 3 M3 from behind")}{img("E3_step5.png", "Foam on; the button mount slides into the shoe if needed")}</div>
<p><b>Changing height</b> (guardian, a few minutes):
<ol><li>Undo the 3 yoke screws and lift the cradle off.</li>
<li>Undo the knob and lift the neck.</li>
<li>Swap the extender and the rods.</li>
<li>Put it back the same way. Every part only fits one way.</li></ol></p>

<h2>Joints: the chair's own joint family</h2>
<div class="row3">{img("E3_joint.png", "Socket and rod holes printed into the backrest top; extender lifted")}{img("E3_yoke.png", "Yoke: curved groove; the cradle's curved tongue drops in (cradle lifted)")}{img("E3_yoke_top.png", "From above: the yoke supports the cradle across ±38°")}</div>
<ul><li><b>Stack joints</b> (backrest → extender → neck): each part locates in three ways:
  <ul><li>a printed <b>key</b> in two sockets;</li>
  <li>two carbon rods in snug bores;</li>
  <li>a thick <b>heel</b> that seats against the back of the part below, or against a flat face built into the backrest.</li></ul>
  When the head pushes back, the heel presses on that face. One M5 star knob through the heel into a captive nut just clamps it. Turn it loose and the parts still can't fall apart.</li>
<li><b>Neck to cradle:</b> a curved tongue in the yoke's curved groove (±38°), like the chair's own tongue-in-groove back sections, plus 3 M3 bolts into nuts hidden in the cradle.</li>
<li><b>Button mount:</b> a <b>cold-shoe</b> T-slot in a small boss on each wing. The mount slides down onto a stop; 1 M3 screw locks it.</li>
<li><b>Click-in parts?</b> Snap fits are good for locating, but in PETG they wear and can let go under repeated knocks. So every joint is located by its shape and screws only tighten.</li></ul>

<h2>Shape and angles: what's standard?</h2>
<div class="row3">{img("E3_tilts.png", "Tilt block: 0° (solid), 15° turned either way (faint)")}{img("E3_mount_tilts.png", "Button aim from above: −20° to +10° in 10° steps (0° solid)")}{img("E3_mount.png", "Button mount pulled apart: shoe, teeth, rod socket, knob")}</div>
<ul><li><b>No geometry standard.</b> As far as I know, ISO 16840 covers seating terms and measurements, not headrest shape. Common practice for paediatric headrests is a <b>contoured cup</b>, side wings that stop <b>behind the ears</b>, and tilt adjustment of roughly ±15–20°. I'm going by practice here, not a standard.</li>
<li><b>Oval, not round:</b> seen from above, a head is about 1.3 times longer than it is wide. An oval cup touches the back of the head evenly instead of only at the middle and sides. The wings stop about 35 mm behind the ear: the head can still turn and the ears stay free.</li>
<li><b>Not a 90° wall:</b>
  <ul><li>The lower 30 mm curves 8 mm inward under the back of the skull (occipital lip), so the head can't slide down.</li>
  <li>The tilt block sets the whole cup back or forward to match how the child sits.</li></ul></li>
<li><b>Angle between neck and arm:</b> the arm stays horizontal so the column carries the load straight down. The angle is set by the tilt block between the extender and the neck, a part you print, so nothing can slip.</li>
<li><b>Push-button aim:</b> the angle that matters is horizontal, toward or away from the face. At the end of a 100 mm rod, 10° moves the button about 17 mm.
  <ul><li>The rod socket sits on a ring of 36 teeth (10° steps): loosen the knob underneath, turn a tooth, tighten.</li>
  <li>The rod pushes against a back stop and is held with 2 small wood screws, like the kit's own PVC mounts.</li>
  <li>Reach is set by the rod length.</li></ul></li></ul>

<h2>Built for a child who bashes their head</h2>
<div class="row2"><div class="card">{img("E3_forces.png", "Force path, worst case")}</div><div class="card"><table><thead><tr><th>Where</th><th>Load</th><th>Check</th></tr></thead><tbody>
<tr><td>Cradle wing, sideways</td><td>150 N / hard 250 N, 45 mm from the yoke</td><td>~10 / ~16 MPa vs ~45: <b>3–4×</b></td></tr>
<tr><td>Cradle on the yoke</td><td>300 N knock from behind</td><td>pressed into the yoke over ±38°: low</td></tr>
<tr><td>Column (two posts 20 × 28.5, printed on their side)</td><td>54 Nm (300 N, extender 150)</td><td><b>~10 MPa, plastic alone: 4–5×.</b> The rods double it</td></tr>
<tr><td>Lowest joint (backrest top)</td><td>54 Nm</td><td>the heel presses on the flat backrest face; key + rods (60 mm inside the backrest) locate</td></tr>
<tr><td>Top/middle backrest joint (3 M3, z 279)</td><td>~90 Nm</td><td><b>the chair's own joint is now the limit: check it in the load test</b></td></tr></tbody></table>
<div class="cap">Hand estimates.
<ul><li>The 10 mm EVA foam softens the hits. PETG bends and whitens before it cracks.</li>
<li>Load test before use: 300 N back, 250 N sideways on a wing, 150 N down. Pass = no cracks, under 3 mm movement.</li></ul></div></div></div>

<h2>Heights, reach, strap, foam</h2>
<div class="row2"><div class="card">{img("E3_dim_side.png", "Lowest (solid) and highest (faint)")}</div>
<div class="card"><table><thead><tr><th>Extender</th><th>Pad centre above seat</th><th>Neck N0</th><th>N30 / N60</th><th>Rod length</th></tr></thead><tbody>{hrow}</tbody></table>
<div class="cap">{COLL}</div></div></div>
<div class="row3">{img("E3_h0.png", "No extender, N30")}{img("E3_h75.png", "Extender 75, N0")}{img("E3_h150.png", "Extender 150, N0")}</div>
<div class="row2"><div class="card">{img("E3_strap.png", "Strap path through the wing slots")}<p class="note">Clinical sources warn against forehead straps in a moving car. Use it only if the child's therapist prescribes it: never at the chin or neck, never tight, and only with an adult watching.</p></div>
<div class="card">{img("E3_foam.png", "Foam liner: 10 mm EVA. It follows the oval and the lip")}
<ul><li><b>Three ways to hold the foam:</b>
  <ul><li>stick-on hook-and-loop inside;</li>
  <li>hook-and-loop straps through 6 slots near the top and bottom rims (22 × 3.5 mm), wrapping a foam cover round the shell edge;</li>
  <li>zip ties through 6 pairs of small holes.</li></ul></li></ul></div></div>

<h2>Printing</h2>
<div class="row4">{img("E3_print_ext100.png", "Extender: upside down")}{img("E3_print_neck30.png", "Neck + yoke: upside down")}{img("E3_print_cradle.png", "Oval cradle: upright")}{img("E3_print_tilt.png", "Tilt blocks")}</div>

<h2>Shopping list (AliExpress)</h2>
<div class="card"><table><thead><tr><th>Part</th><th>Qty</th><th>Links</th></tr></thead><tbody>
<tr><td>Carbon fibre rod Ø8, solid</td><td>2 per headrest (80–230 mm)</td><td>{a("https://www.aliexpress.com/i/32748786308.html", "5 pcs 1–12 mm (pick 8 mm)")} · {a("https://www.aliexpress.com/w/wholesale-carbon-fiber-rod.html", "search")}</td></tr>
<tr><td>M5 star knob screws, 30–40 mm</td><td>2 (+1 for the button aim)</td><td>{a("https://www.aliexpress.us/item/3256805970735008.html", "M4–M12 star knobs")}</td></tr>
<tr><td>M3 × 16–20 bolts + M3 nuts; M5 nuts</td><td>4 + 4; 3</td><td>{a("https://www.aliexpress.us/item/3256804900674081.html", "M2–M5 bolt + nut kit")}</td></tr>
<tr><td>EVA foam 10 mm</td><td>1 sheet</td><td>{a("https://www.aliexpress.us/item/3256802429902925.html", "35 × 100 cm sheet")}</td></tr>
<tr><td>Hook-and-loop 25 mm, self-adhesive</td><td>~1 m</td><td>{a("https://www.aliexpress.us/item/3256806493847507.html", "1/3/5 m rolls")}</td></tr>
<tr><td>Soft 25 mm strap (optional)</td><td>1</td><td>{a("https://www.aliexpress.us/item/3256802816518394.html", "elastic hook-and-loop straps")}</td></tr>
<tr><td>20 mm PVC rod (optional, button) + 2 small wood screws</td><td>~100 mm</td><td>kit stock</td></tr></tbody></table>
<div class="cap">Found through search: check sizes and reviews on the listing before ordering.</div></div>

<h2>Alternatives considered</h2>
<ul><li><b>Bolt-on cap</b> (v0.2) using the 3 top M5 holes: dropped. It added 22 mm behind the chair and 3 bolts. Swapping the top backrest piece does more for an existing chair.</li>
<li><b>Carbon tube 20 × 18</b> (~$11 per 500 mm) or <b>aluminium 20 × 20 tube</b> (~$5) instead of extender + rods: slimmer, but needs cutting and a matching socket. Still possible later, since the socket can take a tube.</li></ul>

<h2>Still to check</h2>
<ul><li>The top/middle backrest joint (3 M3) under the load test: it now carries the headrest load.</li>
<li>Kit button holder on the 20 mm rod; fit test of the socket (print an Ext-25 first, 30 min).</li>
<li>PT/OT fitting, then: Onshape FeatureScript on a branch (top_back socket + parametric headrest parts).</li></ul>
</main></body></html>"""
    open(OUT, "w").write(html); return OUT
if __name__ == "__main__":
    print(page())
