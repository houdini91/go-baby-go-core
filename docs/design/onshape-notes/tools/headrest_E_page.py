# Builds addons/headrest/E_v01/index.html: concept pitch for headrest option E.
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E_geom as G
from headrest_concepts_page import CSS

OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "E_v01", "index.html")

PRINT = [  # part, what, orientation, settings, time h, g   (Bambu Studio slice, P1S, PETG, 0.28 mm, no supports)
    ("Fit test (print first)", "40 mm of rail + 50 mm of bar: checks the dovetail slide and a knob", "flat", "0.20 mm, 3 walls, 15%", 0.98, 26.6),
    ("1 Rail", "bolts to the backrest, 2 captive nuts", "floor down (nut pockets on the plate)", "3 walls, 10%", 1.00, 39.5),
    ("2 Height bar", "dovetail bar, 17-hole ladder, 2 rod channels", "on its side, diagonal (layers along the bar)", "4 walls, 20%", 2.87, 94.1),
    ("4 Neck N0 / N30 / N60", "clevis on the bar + arm over the backrest", "on its side (layers in the load plane)", "3 walls, 15%", None, None),
    ("5 Cradle", "shell, windows, strap slots, 2 button ears, receiver", "upright, bottom rim down", "3 walls, 10%", 3.45, 120.8),
]
NECK = {0: (0.81, 25.3), 30: (0.93, 33.5), 60: (1.10, 41.6)}

def heights_table():
    rows = []
    for k in range(G.NPOS):
        zp = G.zp_of(k); pad = zp + 5 - G.SEAT_Z
        who = {0: "5 y, tall (P95)", 6: "about 3-4 y", 12: "2 y, small (P5)"}.get(k, "")
        n0 = "yes" if k <= 10 else "no (sits on the backrest top)"
        rows.append(f"<tr><td>{k + 1}</td><td>{pad:.0f}</td><td>{n0}</td><td>yes</td><td>{who}</td></tr>")
    return "".join(rows)

def img(src, cap, w="100%"):
    return f'<figure style="margin:0"><img src="img/{src}" style="width:{w};border-radius:8px" alt="{cap}"><figcaption class="cap">{cap}</figcaption></figure>'

def page():
    tot_t = PRINT[1][4] + PRINT[2][4] + NECK[30][0] + PRINT[4][4]
    tot_g = PRINT[1][5] + PRINT[2][5] + NECK[30][1] + PRINT[4][5]
    prow = []
    for p, w, o, st, t, g in PRINT:
        if t is None:
            t_s = " / ".join(f"{NECK[n][0]:.1f}" for n in G.NECKS); g_s = " / ".join(f"{NECK[n][1]:.0f}" for n in G.NECKS)
        else:
            t_s, g_s = f"{t:.1f}", f"{g:.0f}"
        prow.append(f"<tr><td><b>{p}</b></td><td>{w}</td><td>{o}</td><td>{st}</td><td>{t_s}</td><td>{g_s}</td></tr>")
    zmin, zmax = G.zp_of(12) + 5 - G.SEAT_Z, G.zp_of(0) + 5 - G.SEAT_Z
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GbG headrest E: concept pitch (v0.1)</title><style>{CSS}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:14px 0}}
.tile{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px}}.tile b{{display:block;font-size:22px}}.tile span{{font-size:13px;color:var(--mut)}}
.row3{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}.row4{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}}
@media (max-width:900px){{.row3,.row4{{grid-template-columns:1fr 1fr}}}}
ol li{{margin:4px 0}} .note{{border-left:4px solid var(--warn);padding:6px 12px;background:var(--card);border-radius:6px}}
</style></head><body><main>
<h1>GbG headrest, option E: one bolted piece, knobs and a hole ladder</h1>
<p class="lead">Concept pitch v0.1 for GbG_chair_forth. Every part here is real solid geometry: printed parts exported and sliced, collisions checked against the real chair model. Not printed or tested yet. Strength numbers are hand estimates.</p>
<div class="row3">{img("E_big_front.png", "5-year-old (tall), highest setting, short neck N0, push button on the left")}
{img("E_big_rear.png", "From behind: rail on the backrest, two red star knobs, height bar, neck, cradle")}
{img("E_small_side.png", "2-year-old (small), head 35 mm forward: lowest setting, neck N30")}</div>
<div class="tiles">
<div class="tile"><b>4</b><span>printed parts, no supports</span></div>
<div class="tile"><b>{tot_t:.1f} h · {tot_g:.0f} g</b><span>PETG for a full headrest (neck N30), 0.28 mm layers</span></div>
<div class="tile"><b>{zmin:.0f}–{zmax:.0f} mm</b><span>pad centre above the seat, 13 heights, 12.5 mm steps</span></div>
<div class="tile"><b>0 / 30 / 60 mm</b><span>forward reach: print the neck the child needs</span></div>
<div class="tile"><b>no chair change</b><span>4 bolts through the backrest's existing holes</span></div>
</div>

<h2>How it works</h2>
<div class="row2"><div class="card">{img("E_exploded.png", "Exploded view (neck N30, middle height)")}</div>
<div class="card"><ol>
<li><b>Rail</b> bolts flat on the back of the backrest. It uses the 4 existing holes (z 231 / 296, x ±30) and follows the 4.6° recline. It holds two captive M6 nylock nuts, sealed in once the rail is bolted on.</li>
<li><b>Height bar</b> slides into the rail's <b>dovetail</b>. It has a ladder of 17 printed holes, so every build is identical and nothing is drilled.</li>
<li><b>Two carbon rods</b> (6 mm, the ones you have) run inside the bar and take the bending when the head knocks back. That lets the plastic stay light and quick to print.</li>
<li><b>Two M6 star knobs</b> go through two ladder holes into the captive nuts. To change height: undo 2 knobs, slide, refit. Each knob is also a <b>pin</b> through a hole, so even a loose knob can't let the headrest slide down. It would only rattle.</li>
<li><b>Neck</b> is a clevis that fits over the bar top (2 bolts) with an arm reaching over the backrest. You print the length the child needs: N0, N30 or N60.</li>
<li><b>Cradle</b> is a foam-lined cup that wraps ±70° round the back of the head. The neck's tongue slides into it and 2 bolts hold it.
  <ul><li>Designed in from the start: <b>strap slots</b> and a <b>button ear</b> on each side, a 20 mm PVC socket for the kit's push button.</li></ul></li>
</ol></div></div>

<h2>Heights: where the pad sits</h2>
<div class="row2"><div class="card">{img("E_dim_side.png", "Lowest setting (solid) and highest (faint), dimensions in mm")}</div>
<div class="card"><table><thead><tr><th>Hole</th><th>Pad centre above seat (mm)</th><th>Neck N0</th><th>N30 / N60</th><th>Typical child</th></tr></thead><tbody>{heights_table()}</tbody></table>
<div class="cap">Seat-to-head data from NIST AnthroKids. The pad cups just below the back of the skull.
<ul><li><b>Collision check against the chair model:</b> no part touches the backrest or the side wings at any setting, with one exception: the short neck N0 can't use holes 12–13, because the cradle would sit on the backrest top.</li>
<li>At the lowest setting the arm passes 5 mm over the backrest top.</li></ul></div></div></div>
<div class="row3">{img("E_height_k12.png", "Lowest (hole 13)")}{img("E_height_k6.png", "Middle (hole 7)")}{img("E_height_k0.png", "Highest (hole 1)")}</div>

<h2>Forward reach: print the neck, don't adjust it</h2>
<div class="row2"><div class="card">{img("E_necks.png", "Neck N0 (solid), N30 and N60 (faint). The pad moves forward; nothing slides.")}</div>
<div class="card"><ul>
<li><b>N0:</b> the head rests on the backrest line (most children).</li>
<li><b>N30 / N60:</b> for children who sit with the head forward, like in their bike seats.</li>
<li>A neck prints in about 1 hour (25–42 g). Changing it means undoing 2 bolts at the bar and 2 at the cradle. The rail, bar and cradle stay.</li>
<li>Why not a sliding forward adjustment: every sliding joint can creep and loosen under bumps. A fixed printed length can't.</li>
<li>Later, the same idea can do tilt: a neck printed with the cradle angled 10°.</li></ul></div></div>

<h2>The height lock and why it doesn't wobble</h2>
<div class="row2"><div class="card">{img("E_lock.png", "Close-up from behind: knobs through the ladder, dovetail rail")}</div>
<div class="card">{img("E_section.png", "Section through rail and bar")}
<ul>
<li><b>Dovetail (16.7° flanks, 0.25 mm gap):</b>
  <ul><li>The bar can slide up and down, but it can't pull backwards out of the rail.</li>
  <li>The flanks take the knock and the twist, so the knobs don't have to.</li></ul></li>
<li><b>Knobs:</b> they clamp the bar flat onto the rail floor, which takes out the 0.25 mm play, so it can't rattle. They're also steel pins against sliding.</li>
<li><b>Nylock nuts</b> stop the knobs from vibrating loose.</li>
<li><b>Captive nuts</b> sit in hex pockets on the side facing the backrest. They can't fall out or spin.</li>
<li><b>Fit-test piece first</b> (1 h): a short rail and bar. If the slide is too tight or too loose, change the gap before printing the long parts.</li>
</ul></div></div>

<h2>Forces: where the load goes</h2>
<div class="row2"><div class="card">{img("E_forces.png", "Worst case: 5-year-old, highest setting, 300 N knock")}</div>
<div class="card"><table><thead><tr><th>Where</th><th>Load (300 N knock)</th><th>Taken by</th><th>Check</th></tr></thead><tbody>
<tr><td>Bar where it leaves the rail</td><td>63 Nm</td><td>2 carbon rods in tension (front), PETG in compression (rear)</td><td>rods ~60 MPa of &gt;1000: large margin. Plastic alone would be ~21 MPa of ~40: about 2×</td></tr>
<tr><td>Bar inside the rail</td><td>~875 N</td><td>dovetail lips near the rail top + bar bottom pressing on the rail floor</td><td>~1.5 MPa bearing on the flanks: low</td></tr>
<tr><td>Up/down (weight + bumps)</td><td>100–150 N</td><td>2 knob shanks in ladder holes</td><td>&lt;1 MPa bearing: tiny</td></tr>
<tr><td>Sideways knock on the cradle</td><td>~12 Nm twist</td><td>dovetail flanks; clevis bolts</td><td>low</td></tr>
<tr><td>Neck arm</td><td>head weight 150 N, 130–190 mm out</td><td>arm 40 × 20, printed on its side</td><td>7–11 MPa: OK</td></tr>
<tr><td>Cradle wings</td><td>100 N on a wing (head rolling in a turn)</td><td>4 mm shell + 12 mm top and bottom rims</td><td>~16 MPa: <b>watch in the load test</b>. Rims can be made deeper</td></tr>
<tr><td>Rail to chair</td><td>82 Nm</td><td>upper bolts pull, rail bottom presses on the backrest</td><td>~500 N per upper bolt: use large washers on both sides</td></tr>
</tbody></table>
<div class="cap">Hand estimates. 300 N is a hard backward knock: a 3 kg head moving at bump speed. Load test before use: 300 N back, 150 N sideways and 150 N down on the pad. Pass = no cracks, under 3 mm movement, knobs still tight.</div></div></div>

<h2>The head unit: cradle, foam, strap and push button</h2>
<div class="row2"><div class="card">{img("E_plan.png", "Top view")}</div>
<div class="card">{img("E_accessories.png", "Optional forehead strap (purple) and the kit push button on its PVC stub")}</div></div>
<div class="row2"><div class="card"><h3>Foam</h3>{img("E_foam.png", "Liner pattern (flat), cut from one 10 mm EVA sheet")}
<ul><li>10 mm EVA bends into the shell and is held by 3 hook-and-loop strips, so it comes out to wash or replace.</li>
<li>Optional stretch-fabric or 2 mm neoprene cover.</li>
<li>Small heads (2–3 y): add a second 10 mm layer instead of printing a smaller cradle. Only one cradle size to print.</li>
<li>4 windows in the shell keep the head cooler and save print time.</li></ul></div>
<div class="card"><h3>Strap (optional) and push button</h3>
<ul><li><b>Strap:</b>
  <ul><li>A slot on each side (28 × 4.5 mm) takes a 25 mm soft elastic band with hook-and-loop ends.</li>
  <li>It runs up from the slots across the <b>forehead</b> and lets go under a firm pull.</li></ul></li></ul>
<p class="note">Clinical sources warn against forehead straps in a moving car. Use it only if the child's therapist prescribes it. Never at the chin or neck, never tight, and only with an adult watching.</p>
<ul><li><b>Push button:</b>
  <ul><li>Each side has a "button ear", a 20 mm PVC socket held 30 mm out from the cradle so the button clears the head.</li>
  <li>A 100–130 mm PVC stub clamps in it with an M4 screw (no drilling) and points forward.</li>
  <li>The kit's button holder slides along the stub to the cheek or temple, on the side the child turns to.</li>
  <li>The kit's bike-seat saddle clamp isn't needed here.</li></ul></li></ul></div></div>

<h2>Printing: orientation, settings, time</h2>
<div class="row4">{img("E_print_rail.png", "Rail: floor down")}{img("E_print_bar.png", "Bar: on its side, diagonal (276 mm)")}{img("E_print_neck30.png", "Neck: on its side")}{img("E_print_cradle.png", "Cradle: upright")}</div>
<div class="card" style="margin-top:10px"><table><thead><tr><th>Part</th><th>What</th><th>Orientation</th><th>Walls / infill</th><th>Time (h)</th><th>PETG (g)</th></tr></thead><tbody>{"".join(prow)}</tbody></table>
<div class="cap">Real Bambu Studio slices (P1S, PETG, textured plate). All parts are 0.28 mm with <b>no supports</b>; only the fit test is at 0.20 mm.
<ul><li>All four parts are designed to print support-free: 45° rims, a teardrop underside on the button ears, holes bridged or teardrop.</li>
<li>Each part is oriented so its main load runs along the layers.</li>
<li>The rail and bar print once and stay on the car. As the child grows, only the knob holes change, or occasionally the neck (~1 h).</li>
<li>Full headrest with neck N30: <b>{tot_t:.1f} h, {tot_g:.0f} g</b>.</li></ul></div></div>

<h2>Assembly (about 20 minutes)</h2>
<div class="card"><ol>
<li>Push 2 M6 nylock nuts into the rail's hex pockets on the backrest side.</li>
<li>Bolt the rail to the backrest: 4× M6 countersunk bolts from behind, with a large washer and nylock on the seat side, under the seat pad. Check nothing presses into the child's back.</li>
<li>Push the 2 carbon rods (Ø6 × 266 mm) into the bar from the bottom until they stop.</li>
<li>Fit the neck over the bar top: 2× M6 × 45 bolts and nylocks.</li>
<li>Slide the neck tongue into the cradle receiver: 2× M6 × 35 vertical bolts and nylocks.</li>
<li>Stick the hook strips inside the cradle and press the foam liner in.</li>
<li>Slide the bar down into the rail, line up the holes for the child's height, and screw in both star knobs by hand.</li>
<li>Optional: thread the strap through its slots; clamp a PVC stub in a button ear and fit the kit button.</li>
<li>Load test by hand (see Forces). Have the child's PT/OT check the height and forward reach.</li>
</ol></div>

<h2>Shopping list</h2>
<div class="card"><table><thead><tr><th>Part</th><th>Qty</th><th>Notes / links</th></tr></thead><tbody>
<tr><td>M6 star knob, male thread ~40 mm</td><td>2</td><td><a href="https://www.aliexpress.us/item/3256812187461923.html">8-pack M6, 32 mm head</a> · <a href="https://www.aliexpress.com/w/wholesale-m6-knobs.html">search</a></td></tr>
<tr><td>Carbon rod Ø6 mm</td><td>2 × 266 mm</td><td>the rods you already have (cut with a Dremel, mask on)</td></tr>
<tr><td>M6 countersunk bolts + nylocks + large washers</td><td>4</td><td>chair mount; length = backrest thickness + ~14 mm. <a href="https://www.aliexpress.us/item/3256802793770736.html">DIN 9021 washers</a></td></tr>
<tr><td>M6 bolts + nylocks (or 4 more star knobs for tool-free neck swaps)</td><td>2× 45 mm, 2× 35 mm</td><td>neck</td></tr>
<tr><td>M6 nylock (captive, for the knobs)</td><td>2</td><td>rail</td></tr>
<tr><td>EVA foam 10 mm</td><td>1 sheet</td><td><a href="https://www.aliexpress.us/item/3256802429902925.html">35 × 100 cm</a></td></tr>
<tr><td>Hook-and-loop 25 mm, self-adhesive</td><td>~1 m</td><td><a href="https://www.aliexpress.us/item/3256806493847507.html">black, 1/3/5 m</a></td></tr>
<tr><td>Optional: 25 mm soft elastic band (strap), 20 mm PVC stub, M4 × 30 + nut</td><td>1 each</td><td>strap and push button</td></tr>
</tbody></table></div>

<h2>Still to check before the first print</h2>
<ul>
<li><b>Backrest holes:</b> what do the Ø10 holes at z 231 and 296 hold today? Are they free, and can the nuts sit flat under the seat pad?</li>
<li><b>Space behind the chair in the car:</b> the rail, bar and knobs need about 60 mm behind the backrest. At the lowest setting the bar reaches down to about 140 mm above the chair base.</li>
<li><b>Kit button holder:</b> confirm it clamps on a 20 mm PVC stub.</li>
<li><b>Fit test:</b> dovetail slide and knob fit; the 0.25 mm gap is a starting value for the P1S.</li>
<li><b>Load test</b> (above), especially the cradle wings. Then a PT/OT fitting on a child before regular use.</li>
<li>Next step after your OK: move this into Onshape as a FeatureScript Part Studio (parametric: neck length, cradle radius, gap, hole count) on a branch, like the pommel.</li>
</ul>
</main></body></html>"""
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w").write(html)
    return OUT

if __name__ == "__main__":
    print(page())
