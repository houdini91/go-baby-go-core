# Builds addons/headrest/E_v02/index.html: concept pitch v0.2 (stack design).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E2_geom as G
from headrest_concepts_page import CSS
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "E_v02", "index.html")

SL = {  # Bambu Studio slices: P1S, PETG, 0.28 mm, no supports (h, g)
    "cap": (1.61, 55.9), "ext25": (0.62, 14.8), "ext50": (0.95, 23.5), "ext75": (1.28, 32.2), "ext100": (1.60, 40.9), "ext125": (1.92, 49.6),
    "ext150": (2.24, 58.2), "neck0": (0.71, 20.9), "neck30": (0.92, 30.6), "neck60": (1.13, 40.0), "cradle": (2.21, 81.5), "clip": (0.74, 15.7)}
EST = {"ext75", "ext125"}   # interpolated, not sliced

def img(src, cap, w="100%"):
    return f'<figure style="margin:0"><img src="img/{src}" style="width:{w};border-radius:8px" alt="{cap}"><figcaption class="cap">{cap}</figcaption></figure>'

def a(url, t):
    return f'<a href="{url}" target="_blank" rel="noopener">{t}</a>'

def page():
    hrow = []
    for H in G.HEIGHTS:
        ext = f"Ext-{H}" if H else "none"
        t = SL["cap"][0] + (SL[f"ext{H}"][0] if H else 0) + SL["neck0" if H else "neck30"][0] + SL["cradle"][0]
        who = {0: "2 y, small (P5)", 75: "about 3-4 y", 150: "5 y, tall (P95)"}.get(H, "")
        hrow.append(f"<tr><td>{ext}</td><td>{G.pad_above_seat(H):.0f}</td><td>{'yes' if H else 'no (cradle would sit on the backrest top)'}</td><td>yes</td><td>{81 + H}</td><td>{who}</td></tr>")
    prow = []
    rows = [("1 Cap", "cap", "clamps over the backrest top edge; first socket", "upside down (top face on the plate)"),
            ("2 Extender", "ext", "printed at the height the child needs: 25 / 50 / 75 / 100 / 125 / 150", "upside down (socket on the plate, tenon up)"),
            ("3 Neck", "neck", "reach 0 / 30 / 60 mm; slot for the cradle", "upside down (flat top on the plate)"),
            ("4 Cradle", "cradle", "foam-lined cup, rail on the back, strap slots, a button-mount slot on each wing", "upright"),
            ("5 Button mount (optional)", "clip", "slides into either wing slot, 1 screw; 20 mm PVC socket", "upright")]
    for name, key, what, orient in rows:
        if key == "ext":
            t = " · ".join(f"{h}: {SL[f'ext{h}'][0]:.1f}{'*' if f'ext{h}' in EST else ''}" for h in (25, 50, 75, 100, 125, 150)); g = f"{SL['ext25'][1]:.0f}–{SL['ext150'][1]:.0f}"
        elif key == "neck":
            t = " · ".join(f"N{n}: {SL[f'neck{n}'][0]:.1f}" for n in G.NECKS); g = f"{SL['neck0'][1]:.0f}–{SL['neck60'][1]:.0f}"
        else:
            t, g = f"{SL[key][0]:.1f}", f"{SL[key][1]:.0f}"
        prow.append(f"<tr><td><b>{name}</b></td><td>{what}</td><td>{orient}</td><td>{t}</td><td>{g}</td></tr>")
    small = SL["cap"][0] + SL["neck30"][0] + SL["cradle"][0]
    mid = SL["cap"][0] + SL["ext75"][0] + SL["neck0"][0] + SL["cradle"][0]
    big = SL["cap"][0] + SL["ext150"][0] + SL["neck0"][0] + SL["cradle"][0]
    midg = SL["cap"][1] + SL["ext75"][1] + SL["neck0"][1] + SL["cradle"][1]
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GbG headrest E v0.2: stack design</title><style>{CSS}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:14px 0}}
.tile{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px}}.tile b{{display:block;font-size:21px}}.tile span{{font-size:13px;color:var(--mut)}}
.row3{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}.row4{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}}.row6{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}}
@media (max-width:900px){{.row3,.row4,.row6{{grid-template-columns:1fr 1fr}}}}
ol li{{margin:4px 0}} .note{{border-left:4px solid var(--warn);padding:6px 12px;background:var(--card);border-radius:6px}}
.chg li{{margin:3px 0}}
</style></head><body><main>
<h1>GbG headrest E v0.2: a Lego-style stack on the backrest top</h1>
<p class="lead">Concept pitch for GbG_chair_forth, replacing v0.1. Built as real solid geometry, collision-checked against the chair model and sliced in Bambu Studio. Not printed or tested yet; strength numbers are hand estimates.</p>
<div class="card chg"><b>v0.2.1 (latest):</b>
<ul><li>The cap's front lip is now just a 12 mm hook on the edge; large washers spread the bolt load instead.</li>
<li>The push button now uses a slot on each wing plus a slide-in mount.</li></ul>
<b>What changed from v0.1 (your comments):</b><ul>
<li><b>Back of the chair stays flush:</b>
  <ul><li>Nothing sits behind the chair below z 325.</li>
  <li>Only the top 70 mm sticks out behind (22 mm), where the chair is in open air.</li>
  <li>v0.1's rail and bar reached down to z 140.</li></ul></li>
<li><b>Uses the chair's own mounts:</b> the 3 M5 holes along the backrest top (z 373). The cap sits on the top edge with a small 12 mm front lip. Large washers and acorn nuts go on the seat side.</li>
<li><b>Printed extenders instead of a long sliding bar:</b> you print the height the child needs, and nothing sticks out above it.</li>
<li><b>Lego-style joints:</b>
  <ul><li>Each joint is a tenon that plugs into a socket, with 2 carbon rods running through.</li>
  <li>One star knob per joint for guardians; acorn nuts cap the bolts that stay put.</li></ul></li>
<li><b>Push button:</b> a small mount that slides into a slot on either wing and is held by one screw. No ears printed on the cradle.</li>
<li><b>Prints flat and upright, nothing diagonal.</b> A typical headrest is about {mid:.1f} h (v0.1 was 8.3 h).</li>
<li>Clearer assembly steps and the strap path below. Metal and carbon-tube options are priced at the end.</li></ul></div>
<div class="row3">{img("E2_big_front.png", "5-year-old (tall): extender 125, neck N0, button mount on the right")}
{img("E2_big_rear.png", "From behind: cap on the top edge, extender, neck, cradle. Red = star knobs")}
{img("E2_small_side.png", "2-year-old (small), head 35 mm forward: no extender, neck N30")}</div>
<div class="tiles">
<div class="tile"><b>4 + 1</b><span>printed parts (+ optional button mount), no supports</span></div>
<div class="tile"><b>{small:.1f}–{big:.1f} h</b><span>print time, smallest to tallest (typical {mid:.1f} h, {midg:.0f} g PETG)</span></div>
<div class="tile"><b>{G.pad_above_seat(0):.0f}–{G.pad_above_seat(150):.0f} mm</b><span>pad centre above the seat, 25 mm steps</span></div>
<div class="tile"><b>22 mm</b><span>sticks out behind the chair, top 70 mm only</span></div>
<div class="tile"><b>no chair change</b><span>3 bolts through the existing top holes (option A)</span></div></div>

<h2>The parts</h2>
<div class="row2"><div class="card">{img("E2_exploded.png", "Exploded view (extender 50, neck N0)")}</div>
<div class="card"><table><thead><tr><th>Part</th><th>What it is</th><th>Print orientation</th><th>Time (h)</th><th>PETG (g)</th></tr></thead><tbody>{"".join(prow)}</tbody></table>
<div class="cap">0.28 mm layers, no supports, PETG. Walls/infill: 3 walls; 10% infill on the extender and cradle, 15% on the rest. * = estimated between real slices.</div>
<ul><li><b>Bought:</b>
  <ul><li>2 carbon rods Ø8, cut to length.</li>
  <li>M5 parts: 2 star knobs, 2 captive nuts, 3 bolts with 3 large washers and 3 acorn nuts.</li>
  <li>For the cradle: 1 M4 screw with an acorn nut, EVA foam, hook-and-loop.</li></ul></li>
<li><b>For a new child:</b> print a cap, a cradle, a neck and (if needed) one extender. When the child grows, print the next extender (about 1–2 h) and cut new rods.</li></ul></div></div>

<h2>How it goes together</h2>
<div class="row6">{img("E2_step1.png", "Cap sits on the backrest top edge (small front lip); 3 M5 bolts through the chair's top holes, large washers + acorn nuts on the seat side")}
{img("E2_step2.png", "Push the 2 carbon rods into the cap's socket (cut to 81 mm + extender height)")}
{img("E2_step3.png", "Extender slides down over the rods; its tenon drops into the cap socket. Tighten the star knob")}
{img("E2_step4.png", "Neck slides down the rods into the extender. Second star knob")}
{img("E2_step5.png", "Cradle's back rail drops into the neck's slot from above; 1 M4 screw stops it lifting out")}
{img("E2_step6.png", "Foam liner in; slide the button mount into either wing slot (1 screw); strap through the slots if prescribed")}</div>
<p><b>Changing the height</b> (guardian, 2 minutes): undo the cradle screw and lift the cradle off, undo the knob and lift the neck, swap the extender, change the rods. Then put it back together in the same order.</p>

<h2>The Lego joint</h2>
<div class="row2"><div class="card">{img("E2_joint.png", "One joint pulled apart: socket in the cap, carbon rods, extender with its tenon")}</div>
<div class="card">{img("E2_joint_section.png", "Joint from above and in side section (mm)")}
<ul><li><b>Tenon and socket</b> (32 × 12 × 18 mm, 0.3 mm gap): locates the parts and stops them twisting.</li>
<li><b>2 carbon rods Ø8</b> run continuously from the cap, through the extender, into the neck. They carry the bending across every joint. The plastic only has to press, so it can stay light and print fast.</li>
<li><b>M5 star knob from behind</b> into a nut trapped in the tenon. It stops the parts lifting apart and takes out any play.</li>
<li>The cradle joins the neck the same way: a dovetail rail slides down into a slot, held by 1 M4 screw with an acorn nut.</li>
<li><b>Fit test first:</b> print two Ext-25 blocks (35 min each) and plug one into the other. If the fit is wrong, change the 0.3 mm gap before printing the rest.</li></ul></div></div>

<h2>Fits the car: the back stays flush</h2>
<div class="row2"><div class="card">{img("E2_dim_side.png", "Side view: lowest (solid) and highest (faint). Grey = car wall zone")}</div>
<div class="card"><ul>
<li><b>Behind the chair</b> there is only the cap's pedestal: 22 mm deep, 42 mm wide, from z 325 to the top.</li>
<li>Below z 325 nothing is added. The car wall can sit flush up to 2/3 of the chair height and well above.</li>
<li><b>Collision check against the chair model:</b>
  <ul><li>The cap fits the top edge exactly; the backrest top is 20.5 mm thick.</li>
  <li>Every extender and neck combination clears the backrest and side wings, except neck N0 with no extender (the cradle would sit on the backrest top).</li></ul></li></ul>
<p>Two ways to mount it, with the same socket. See <b>Option B</b> below.</p></div></div>

<h2>Option B: the socket printed into the chair's backrest</h2>
<div class="row4">{img("E2B_socket.png", "The socket, highlighted, is part of the backrest piece (top_back)")}
{img("E2B_side.png", "Side view: full depth from z 332 up, a 30° gusset below it flowing into the back")}
{img("E2B_print.png", "top_back prints upright, as it does today. The socket grows in the same layers")}
{img("E2B_assembled.png", "Same extenders, neck and cradle plug straight in")}</div>
<div class="row2"><div class="card"><h3>Does it print well?</h3><ul>
<li>The backrest piece is already printed <b>upright</b>; its bolt holes are teardrops pointing up. The socket grows with it, in the <b>same layers</b>, so there is no glued-on seam between socket and backrest.</li>
<li><b>Underside:</b> a gusset sloping at about 30° from vertical, so it needs no support. The sides flare slightly into the back.</li>
<li><b>Socket, rod holes and knob hole:</b> the socket opening and the rod holes print as straight vertical holes. The one small knob hole gets a teardrop like the existing holes.</li>
<li><b>Real slices</b> (0.20 mm, 3 walls, 15%): the backrest piece goes from 4.6 h / 146 g to <b>5.5 h / 172 g</b>, +0.9 h. The cap it replaces is 1.6 h, so B saves about 0.7 h overall.</li>
<li><b>Holes left free:</b> the 2 holes at z 296 and the 2 outer holes at z 373 stay usable for other accessories. Only the middle top hole is covered.</li></ul></div>
<div class="card"><h3>Stronger or weaker than the cap?</h3>
<table><thead><tr><th></th><th>A. Bolt-on cap</th><th>B. Printed into the backrest</th></tr></thead><tbody>
<tr><td>Stiffness at the mount</td><td>3 M5 bolts clamp printed plastic. A little play or creep is possible over months</td><td><b>Better:</b> one piece, no clamp, nothing to loosen</td></tr>
<tr><td>Strength at the socket</td><td>~520 N per bolt at the worst knock; washers spread it</td><td><b>Equal or better:</b> same layers as the backrest, and the gusset spreads the load over ~42 × 100 mm (about 1 MPa)</td></tr>
<tr><td>What limits both</td><td colspan="2">The backrest piece itself and its joint to the middle back piece (3 M3 bolts, z 279). In both options the full head load (about 90 Nm at the worst knock) goes through that joint. <b>The load test must check it.</b></td></tr>
<tr><td>If it breaks</td><td>reprint the cap (1.6 h)</td><td>reprint the backrest piece (5.5 h)</td></tr>
<tr><td>Assembly</td><td>cap + 3 bolts, washers, acorn nuts</td><td>nothing: extender or neck plugs straight in</td></tr>
<tr><td>Height</td><td>stack starts 6 mm above the backrest</td><td>6 mm lower (pad 399–549 above seat)</td></tr>
<tr><td>Which chairs</td><td>any existing chair</td><td>new chairs, or reprint top_back. Every chair carries the 22 mm bump at the top rear, headrest or not</td></tr></tbody></table>
<p><b>Verdict:</b> B is the more stable mount and at least as strong, as long as it's printed upright with the gusset.</p>
<ul><li>It would be weaker only if the backrest were printed lying flat, which would make the socket a glued-on layer, or if the gusset were dropped.</li>
<li>Its real cost is repair: a cracked socket means reprinting the backrest piece.</li>
<li><b>Suggestion:</b> make B the standard for new chairs, and keep A as the retrofit for chairs already out there. Both take the same extenders, necks and cradles.</li></ul></div></div>

<h2>Heights and forward reach</h2>
<div class="row2"><div class="card"><table><thead><tr><th>Extender</th><th>Pad centre above seat (mm)</th><th>Neck N0</th><th>N30 / N60</th><th>Rod length (mm)</th><th>Typical child</th></tr></thead><tbody>{"".join(hrow)}</tbody></table>
<div class="cap">Seat-to-head data from NIST AnthroKids.
<ul><li>Need a step in between? Print a 12.5 mm extender later, or let the foam take up the difference.</li>
<li>Rods: cut 2 per height from 8 mm stock (Dremel, mask on).</li></ul></div></div>
<div class="card">{img("E2_necks.png", "Necks N0 (solid), N30 and N60 (faint) on extender 75")}</div></div>
<div class="row3">{img("E2_h0.png", "No extender, N30")}{img("E2_h75.png", "Extender 75, N0")}{img("E2_h150.png", "Extender 150, N0")}</div>

<h2>Strap and push button</h2>
<div class="row2"><div class="card">{img("E2_strap.png", "Strap path: out of one wing slot, across the forehead, into the other")}
<ul><li>Each wing has a 28 × 4.5 mm slot. A soft 25 mm band threads through both slots and closes on itself with hook-and-loop, so it can be undone with one pull.</li></ul>
<p class="note">Clinical sources warn against forehead straps in a moving car. Use it only if the child's therapist prescribes it. Never at the chin or neck, never tight, and only with an adult watching.</p></div>
<div class="card">{img("E2_clip.png", "Button mount lifted out of its slot: it slides down into either wing slot and 1 M4 screw holds it")}
<ul><li>Each wing has a short dovetail slot printed into it, open at the top.</li>
<li>The button mount is a small 45-minute print. It slides down into the slot and stops at the bottom; one M4 screw with an acorn nut holds it.</li>
<li>A short 20 mm PVC stub clamps in the mount and carries the kit's button holder beside the cheek or temple, on either side.</li>
<li>Kids who don't use a head switch just leave the slots empty.</li></ul></div></div>

<h2>Forces</h2>
<div class="row2"><div class="card">{img("E2_forces.png", "Worst case: 5-year-old, extender 150, 300 N backward knock")}</div>
<div class="card"><table><thead><tr><th>Where</th><th>Load (300 N knock)</th><th>Taken by</th><th>Check</th></tr></thead><tbody>
<tr><td>Lowest joint (worst)</td><td>54 Nm</td><td>2 carbon rods Ø8 bending across the joint</td><td>~540 MPa of 1200+ (about 2.5×). At a more usual 150 N: about 5×</td></tr>
<tr><td>Joint twist (side knock 150 N)</td><td>~14 Nm</td><td>tenon in socket + rods</td><td>low</td></tr>
<tr><td>Cap to chair</td><td>75 Nm about the pedestal bottom</td><td>3 M5 at z 373; large washers on the seat side</td><td>~520 N per bolt: fine for M5; ~3 MPa under each washer</td></tr>
<tr><td>Neck arm N60</td><td>150 N down, 180 mm out</td><td>neck body 42 × 24, printed flat</td><td>~7 MPa: low</td></tr>
<tr><td>Cradle on neck</td><td>knock and weight</td><td>rail bears in the slot; M4 screw only stops lifting</td><td>low</td></tr>
<tr><td>Cradle wings</td><td>100 N sideways (head rolls in a turn)</td><td>4 mm shell + rims</td><td>~16 MPa: <b>watch in the load test</b></td></tr></tbody></table>
<div class="cap">Hand estimates. The extenders print upright, so the carbon rods carry the bending and the plastic carries the compression. Load test before use: 300 N back, 150 N sideways, 150 N down. Pass = no cracks, under 3 mm movement.</div></div></div>

<h2>Foam</h2>
<div class="row2"><div class="card">{img("E2_foam.png", "Liner pattern: one 10 mm EVA sheet")}</div>
<div class="card"><ul><li>The liner is held by hook-and-loop, so it comes out to wash or replace.</li>
<li>Small heads: add a second 10 mm layer.</li>
<li>Optional stretch-fabric or 2 mm neoprene cover.</li></ul></div></div>

<h2>Printing</h2>
<div class="row4">{img("E2_print_cap.png", "Cap: upside down")}{img("E2_print_ext100.png", "Extender: upside down (tenon up)")}{img("E2_print_neck30.png", "Neck: upside down")}{img("E2_print_cradle.png", "Cradle: upright")}</div>

<h2>Shopping list (AliExpress)</h2>
<div class="card"><table><thead><tr><th>Part</th><th>Qty</th><th>What to pick</th><th>Links</th></tr></thead><tbody>
<tr><td>Carbon fibre rod Ø8, solid (pultruded)</td><td>2 per headrest (81–231 mm)</td><td>500 or 1000 mm, cut to length</td><td>{a("https://www.aliexpress.com/i/32748786308.html", "5 pcs 1–12 mm (pick 8 mm)")} · {a("https://www.aliexpress.com/w/wholesale-carbon-fiber-rod.html", "search")}</td></tr>
<tr><td>M5 star knob screw</td><td>2</td><td>male thread, 30 mm</td><td>{a("https://www.aliexpress.us/item/3256805970735008.html", "M4–M12 star knobs")} · {a("https://www.aliexpress.com/w/wholesale-m5-star-knob.html", "search")}</td></tr>
<tr><td>M5 bolts + nuts</td><td>3 bolts (35 mm) + 2 nuts</td><td>socket head, stainless</td><td>{a("https://www.aliexpress.us/item/3256804900674081.html", "M2–M5 bolt + nut kit")}</td></tr>
<tr><td>M5 acorn (cap) nuts + large washers (DIN 9021, 15 mm)</td><td>3 + 3</td><td>DIN 1587, stainless</td><td>{a("https://www.aliexpress.us/item/3256807878305310.html", "M3–M10 dome nuts")} · {a("https://www.aliexpress.us/item/3256802793770736.html", "DIN 9021 washers")}</td></tr>
<tr><td>M4 screws + acorn nuts</td><td>2</td><td>cradle lock; button mount</td><td>{a("https://www.aliexpress.us/item/3256805970735008.html", "same star knob listing, M4")}</td></tr>
<tr><td>EVA foam 10 mm</td><td>1 sheet</td><td>black</td><td>{a("https://www.aliexpress.us/item/3256802429902925.html", "35 × 100 cm sheet")}</td></tr>
<tr><td>Hook-and-loop 25 mm, self-adhesive</td><td>~1 m</td><td>black</td><td>{a("https://www.aliexpress.us/item/3256806493847507.html", "1/3/5 m rolls")}</td></tr>
<tr><td>Soft 25 mm hook-and-loop strap (optional)</td><td>1</td><td>elastic</td><td>{a("https://www.aliexpress.us/item/3256802816518394.html", "elastic hook-and-loop straps")}</td></tr>
<tr><td>20 mm PVC stub (optional)</td><td>100–130 mm</td><td>from the kit's PVC stock</td><td>hardware store</td></tr></tbody></table>
<div class="cap">Found through search: check size, thread and reviews on the listing before ordering. Prices change.</div></div>

<h2>Alternatives: metal or carbon tube instead of printed extenders</h2>
<p>A bought tube or bar of the right length would replace the extender and the two rods. The cap and neck would get a matching socket instead of the tenon.</p>
<div class="card"><table><thead><tr><th>Option</th><th>Price (AliExpress)</th><th>Stress at 300 N (worst case)</th><th>Gains</th><th>Costs</th></tr></thead><tbody>
<tr><td><b>Printed extender + 2 carbon rods</b> (proposed)</td><td>rods ~$2–5</td><td>rods ~540 MPa of 1200+</td><td>all printed, Lego joints, no cutting except rods</td><td>24 × 42 mm column; 0.6–2.2 h print per height</td></tr>
<tr><td>Carbon tube 20 × 18 mm</td><td>~$11 per 500 mm ({a("https://www.aliexpress.us/item/3256809216809497.html", "OD20 ID18")}, {a("https://www.aliexpress.us/item/3256805067261442.html", "2-pack 500 mm")})</td><td>~200 MPa of ~500 (about 2.5×)</td><td>slim round 20 mm column; <b>same size as the kit's 20 mm PVC</b>, so kit PVC fittings and clamps fit it; ~25 g; no extender prints</td><td>cut to length (mask on); tube bottoms out in both sockets so it can't slide, and a clamp screw stops it lifting. No drilling</td></tr>
<tr><td>Aluminium square tube 20 × 20 × 2</td><td>~$4–6 per 500 mm ({a("https://www.aliexpress.us/item/3256803575727253.html", "6063 square tube")})</td><td>~70 MPa of ~110–145 (about 1.8×)</td><td>slim, square so it can't twist, cheap, hacksaw cut</td><td>heavier (~100 g/500 mm); 6063 has a smaller margin, so pick 6061 or 2.5 mm wall</td></tr>
<tr><td>Aluminium flat bar 40 × 8</td><td>~$5–10 per 300 mm ({a("https://www.aliexpress.us/item/3256809556087015.html", "flat bar 3–8 × 40")})</td><td>~125 MPa of ~240 (about 1.9×)</td><td><b>thinnest: 8 mm</b> behind the chair; could even replace the cap pedestal</td><td>sharp edges to round off; flat bar sources vary (confirm the alloy)</td></tr></tbody></table>
<div class="cap">Gains are against the proposed printed stack. All of these still use the printed cap, neck and cradle.
<ul><li>My pick if we go this way: the <b>20 mm carbon tube</b>. It keeps the kit's 20 mm system and avoids drilling.</li>
<li>Steel was left out: heavy, rusts, and harder to cut.</li></ul></div></div>

<h2>Still to check</h2>
<ul><li>That the 3 top M5 holes are free on the chairs in use, and that acorn nuts on the seat side don't press on the child. They sit at the very top, above the shoulders.</li>
<li>Kit button holder on a 20 mm PVC stub.</li>
<li>Fit test (two Ext-25), then the load test, then a PT/OT fitting.</li>
<li>After your OK: Onshape FeatureScript Part Studio on a branch with parameters (extender height, neck reach, gap), like the pommel.</li></ul>
</main></body></html>"""
    os.makedirs(os.path.dirname(OUT), exist_ok=True); open(OUT, "w").write(html); return OUT

if __name__ == "__main__":
    print(page())
