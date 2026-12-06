# Generates the pommel concept review page (side + top schematic views, chair coordinates, mm).
import math, html
S = 1.05  # px per mm

def side_xy(u, z, ox=40, oz=250):  # u = forward distance from chair origin (-y), z up
    return ox + (u + 110) * S, oz - z * S

def top_xy(x, u, ox=230, ou=30):
    return ox + x * S, ou + (u + 110) * S

def pts(fn, ps):
    return " ".join("%.1f,%.1f" % fn(*p) for p in ps)

def rect_side(u0, u1, z0, z1, **kw):
    return poly_side([(u0, z0), (u1, z0), (u1, z1), (u0, z1)], **kw)

def poly_side(ps, cls="", extra=""):
    return '<polygon class="%s" points="%s" %s/>' % (cls, pts(side_xy, ps), extra)

def poly_top(ps, cls="", extra=""):
    return '<polygon class="%s" points="%s" %s/>' % (cls, pts(top_xy, ps), extra)

def line(fn, a, b, cls="", w=None):
    (x1, y1), (x2, y2) = fn(*a), fn(*b)
    sw = ' stroke-width="%.1f"' % (w * S) if w else ""
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"%s/>' % (cls, x1, y1, x2, y2, sw)

def circ(fn, c, r, cls=""):
    x, y = fn(*c)
    return '<circle class="%s" cx="%.1f" cy="%.1f" r="%.1f"/>' % (cls, x, y, r * S)

def text(fn, p, t, cls="lbl", anchor="start"):
    x, y = fn(*p)
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, anchor, html.escape(t))

def side_base():
    g = []
    g.append(rect_side(-110, 300, -60, 0, cls="keep") )
    g.append(text(side_xy, (-100, -14), "below the seat: tilt mechanism / car seat. Keep clear", "lbl warn"))
    g.append(rect_side(-99, -81, 0, 200, cls="chair"))           # backrest
    g.append(poly_side([(-81, 0), (86, 0), (96, 0), (96, 12), (90, 18), (86, 20), (-81, 20)], cls="chair"))  # pan
    g.append(rect_side(-81, 96, 20, 140, cls="ghost"))            # armrest (schematic)
    g.append(text(side_xy, (-70, 128), "armrest (behind)", "lbl dim"))
    # legs: 2 y and 5 y P50
    for knee, th, c in [(163, 80, "leg2"), (235, 92, "leg5")]:
        g.append(poly_side([(-40, 20), (knee, 20), (knee, 20 + th), (-40, 20 + th)], cls=c))
        g.append(line(side_xy, (knee - 10, 20 + th / 2), (knee + 5, -60), cls=c + "s", w=th * 0.6))
    g.append(text(side_xy, (163, 110), "2 y knee", "lbl k2", "middle"))
    g.append(text(side_xy, (235, 122), "5 y knee", "lbl k5", "middle"))
    g.append(line(side_xy, (96, -4), (96, 214), cls="edge"))
    g.append(text(side_xy, (98, 205), "seat front edge", "lbl dim"))
    return g

def top_base():
    g = []
    g.append(poly_top([(-169, -99), (169, -99), (169, -81), (-169, -81)], cls="chair"))
    for s in (-1, 1):
        g.append(poly_top([(s * 125, -81), (s * 169, -81), (s * 169, 96), (s * 125, 96)], cls="chair"))
    g.append(poly_top([(-125, -81), (125, -81), (125, 86), (122, 96), (-122, 96), (-125, 86)], cls="pan"))
    for knee, wid, c in [(163, 94, "leg2"), (235, 105, "leg5")]:
        for s in (-1, 1):
            hipx = s * 48
            kx = hipx + s * math.tan(math.radians(5)) * (knee + 20)
            g.append(line(top_xy, (hipx, -20), (kx, knee), cls=c + "t", w=wid))
    g.append(line(top_xy, (-180, 96), (180, 96), cls="edge"))
    return g

def svg(body, w, h, title):
    return '<figure><svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg><figcaption>%s</figcaption></figure>' % (w, h, html.escape(title), "".join(body), html.escape(title))

def side(over, title):
    return svg(side_base() + over, 460, 330, title)

def top(over, title):
    return svg(top_base() + over, 460, 420, title)

# ---- Concepts ----
def wedge_side(u0, u1, ztop, zbot=8):
    return [poly_side([(u0, zbot), (u1, zbot), (u1, ztop - 18), (u1 - 18, ztop), (u0 + 14, ztop - 6), (u0, ztop - 22)], cls="pom")]

def wedge_top(u0, u1, w0, w1):
    return [poly_top([(-w0 / 2, u0), (w0 / 2, u0), (w1 / 2, u1), (-w1 / 2, u1)], cls="pom"),
            poly_top([(-w0 / 2 + 4, u0 + 4), (w0 / 2 - 4, u0 + 4), (w1 / 2 - 4, u1 - 4), (-w1 / 2 + 4, u1 - 4)], cls="pomin")]

concepts = []

# A: carbon spine on a front-lip clamp
A_side = [poly_side([(45, 20), (104, 20), (104, -2), (96, -2), (96, 12), (90, 18), (86, 20), (45, 20)], cls="print"),
          poly_side([(45, 20), (104, 20), (104, 24), (45, 24)], cls="print"),
          rect_side(100, 240, 9, 19, cls="rod")] + wedge_side(116, 186, 85, 4) + [
          
          
          ]
A_top = [poly_top([(-35, 45), (35, 45), (35, 104), (-35, 104)], cls="print"),
         poly_top([(-5, 100), (5, 100), (5, 240), (-5, 240)], cls="rod")] + wedge_top(116, 186, 58, 70) + [
         ]
A_cap="Blue: 4 mm clamp plate on the pan front (3 existing M3) wrapping the lip, plus 2-4 screws into the pan front face. Black: 10 mm carbon rod. Orange: pommel (K23A shown)."
concepts.append(dict(id="A", cap=A_cap, name="Carbon spine on a front-lip clamp (your idea)",
    side=A_side, top=A_top,
    how=["A slim printed clamp hugs the front lip of the seat pan: a 4 mm plate on top (3 existing M3 bolts) plus 2-4 screws into the pan's front face.",
         "One 10 mm carbon rod points forward from the clamp, between the legs, just below the thighs.",
         "The pommel is a light printed shell that slides on the rod and locks with one pin. Print a size per age/need, swap in seconds, slide it off for transfers."],
    good=["Very slim; nothing under the chair, so tilt is unaffected and no seat raise",
          "One mount + one rod for every size; only the pommel is re-printed",
          "Rod strength is plenty: 300 N at 100 mm reach is ~300 MPa vs ~1,200+ for pultruded carbon, ~2 mm deflection"],
    bad=["Weak point is the clamp-to-chair joint, not the rod: the screws in the pan front face are what resist a sideways knee push",
         "Round rod: the pommel needs a pin or a flat to stop it spinning",
         "Clamp plate sits on the pan 100-150 mm from the backrest: must stay thin (≤4 mm) to keep clear of the groin"]))

# B: carbon cross-bar between the armrests
B_side = [poly_side([(-37, 2), (110, 2), (130, -6), (130, 18), (110, 22), (-37, 22)], cls="print"),
          circ(side_xy, (104, 6), 5, "rodc"), circ(side_xy, (124, 6), 5, "rodc"),
          poly_side([(98, -2), (130, -2), (140, 12), (116, 14)], cls="print")] + wedge_side(126, 196, 85, 14) + [
          
          ]
B_top = [line(top_xy, (-180, 104), (180, 104), cls="rodl", w=10), line(top_xy, (-180, 124), (180, 124), cls="rodl", w=10)]
for s in (-1, 1):
    B_top.append(poly_top([(s * 169, -37), (s * 177, -37), (s * 177, 132), (s * 169, 132)], cls="print"))
B_top += [poly_top([(-22, 98), (22, 98), (22, 130), (-22, 130)], cls="print")] + wedge_top(126, 196, 58, 70) + [
          ]
B_cap="Blue: side strap on each armrest (2 existing M5 side bolts) and the pommel clip. Black: two 10 mm carbon rods across the front of the seat. Orange: pommel (K23A shown)."
concepts.append(dict(id="B", cap=B_cap, name="Carbon cross-bar between the armrests",
    side=B_side, top=B_top,
    how=["Two slim printed straps bolt to the outside of the armrests using the existing M5 side bolts (y -76 and y +37), just longer bolts.",
         "Two 10 mm carbon rods run across the front of the seat, just below the seat-edge line, supported at both ends.",
         "The pommel clips onto both rods (two rods = no spinning) and pins in place; sizes swap the same way as A."],
    good=["Supported at both ends: the strongest and stiffest option (~2 mm sag at 300 N)",
          "Uses only existing bolt holes; nothing on the seat pan at all, nothing under the chair, tilts with the chair",
          "The pommel can sit off-centre for windswept hips (the panel asked for that)"],
    bad=["Rods cross under the backs of the thighs at the seat edge. Need to check the gap to the thigh (~10 mm), and pad them",
         "Straps add ~8 mm per side to the chair width: check against the car's seat well",
         "Two rods + two straps = more parts than A"]))

# C: soft knee spacer
C_side = [poly_side([(130, 40), (195, 40), (195, 95), (130, 95)], cls="foam"),
          line(side_xy, (162, 95), (40, 210), cls="strap")] + [
          
          ]
C_top = [poly_top([(-30, 130), (30, 130), (38, 195), (-38, 195)], cls="foam"),
         line(top_xy, (-110, 165), (110, 165), cls="strap", w=6)] + [
         ]
concepts.append(dict(id="C", cap="Green: foam spacer between the knees, a strap around both knees, and a tether to a belt slot.", name="Soft knee spacer (no hardware)",
    side=C_side, top=C_top,
    how=["A foam (or foam over a printed core) wedge sits between the knees, held by a soft strap around both knees and tethered to a belt slot so it can't fall.",
         "Sizes = different wedge widths."],
    good=["Zero chair load and zero mounting; works at any tilt; cheapest and fastest to try",
          "Good as a first clinical trial to find the right width before printing hardware"],
    bad=["The child (or a strong adductor squeeze) can push it out; straps around knees need PT approval",
         "Not a fixed position reference: less control than A or B"]))

# D: v0.6 for comparison
D_side = [rect_side(-68, 96, -30, 0, cls="bad"), rect_side(96, 280, -20, -10, cls="bad"),
          poly_side([(126, -30), (196, -30), (196, 70), (126, 85)], cls="bad")] + [
          ]
D_top = [poly_top([(-70, -68), (70, -68), (70, 96), (-70, 96)], cls="bad"),
         poly_top([(-40, 126), (40, 126), (40, 196), (-40, 196)], cls="bad")]
concepts.append(dict(id="D", cap="Red: 30 mm carrier under the seat (raises the chair, sits where the tilt mechanism goes), PVC pipes, solid block.", name="v0.6 PVC under-chair (for comparison, not recommended)",
    side=D_side, top=D_top,
    how=["Two 20 mm PVC pipes in a 30 mm carrier under the seat pan, chunky knee block on the end."],
    good=["PVC only, no new holes"],
    bad=["Chunky (block 480-890 cm³ solid), long pipes (312-357 mm)",
         "Sits where the tilt mechanism goes and raises the chair 30 mm",
         "Relies on the car seat to carry downward pushes"]))

ROWS = [("Tilt-safe (moves with the chair)", "yes", "yes", "yes", "no"),
        ("Nothing under the chair / no seat raise", "yes", "yes", "yes", "no"),
        ("Keeps clear of the groin", "plate ≤4 mm", "yes, nothing on pan", "yes", "yes"),
        ("Slim / fast print", "yes", "yes", "yes", "no"),
        ("Swap sizes without tools", "pin", "pin", "strap", "pin"),
        ("Strength (hand estimate)", "rod OK; joint = screws", "best", "n/a", "PVC marginal"),
        ("New holes in the chair", "2-4 small screws", "none", "none", "none"),
        ("Bought parts", "1 carbon rod", "2 carbon rods", "foam, strap", "2 PVC pipes, pins")]

css = """
:root{--bg:#fbfaf7;--ink:#1f2328;--mut:#6b7280;--line:#d8d4cc;--acc:#2f6f8f;--warm:#b45309;--card:#fff}
@media (prefers-color-scheme:dark){:root{--bg:#16181c;--ink:#e6e6e3;--mut:#9aa1ab;--line:#353a42;--acc:#7fb6d1;--warm:#f0a35a;--card:#1d2026}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 -apple-system,Segoe UI,Roboto,sans-serif}
main{max-width:1060px;margin:0 auto;padding:28px 20px 60px}h1{font-size:24px;margin:0 0 4px}h2{font-size:19px;margin:0 0 6px}
.sub{color:var(--mut);margin:0 0 18px}.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px;margin:18px 0}
.views{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:760px){.views{grid-template-columns:1fr}}
figure{margin:0}svg{width:100%;height:auto;background:var(--bg);border:1px solid var(--line);border-radius:6px}
figcaption{font-size:12px;color:var(--mut);margin-top:2px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:760px){.cols{grid-template-columns:1fr}}
ul{margin:4px 0;padding-left:18px}li{margin:2px 0}h3{font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--mut);margin:12px 0 2px}
.tag{display:inline-block;font-size:12px;padding:1px 8px;border-radius:99px;border:1px solid var(--line);color:var(--mut);margin-left:8px;vertical-align:middle}
.rec{border-color:var(--acc);color:var(--acc)}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}th{color:var(--mut);font-weight:600}
.note{color:var(--mut);font-size:13px}
.chair{fill:#c9c4ba;stroke:#8f897d;stroke-width:1}.pan{fill:#e7e2d8;stroke:#8f897d}
.ghost{fill:none;stroke:#a8a296;stroke-dasharray:4 4}.keep{fill:#c08a4a22;stroke:none}
.edge{stroke:#b45309;stroke-dasharray:3 3}.leg2{fill:#4f8fbf22;stroke:#4f8fbf88}.leg5{fill:none;stroke:#7b5fb088;stroke-dasharray:6 4}
.leg2s{stroke:#4f8fbf22;stroke-linecap:round}.leg5s{stroke:#7b5fb014;stroke-linecap:round}
.leg2t{stroke:#4f8fbf26;stroke-linecap:round}.leg5t{stroke:#7b5fb01a;stroke-linecap:round}
.print{fill:#2f6f8f;fill-opacity:.85;stroke:#1d4a60}.rod{fill:#222;stroke:#000}.rodc{fill:#222}.rodl{stroke:#222;stroke-linecap:round}
.pom{fill:#e0862f;stroke:#9a5512;stroke-width:1.2}.pomin{fill:none;stroke:#fff8;stroke-dasharray:2 2}
.foam{fill:#7fbf7f;stroke:#3f7f3f}.strap{stroke:#3f7f3f;stroke-width:3;fill:none}.bad{fill:#b9433a55;stroke:#b9433a}
.lbl{font-size:11px;fill:var(--ink)}.dim{fill:var(--mut)}.warn{fill:#b45309}.k2{fill:#4f8fbf}.k5{fill:#7b5fb0}
"""

def page():
    out = ['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
           '<title>GbG pommel: mounting concepts for review</title><style>%s</style></head><body><main>' % css,
           '<h1>GbG pommel: mounting concepts for review</h1>',
           '<p class="sub">GbG_chair_forth, children 2-5. Schematic side and top views, to scale (mm) from the chair model; legs are typical (P50) 2 y and 5 y. Orange = pommel, blue = printed mount, black = carbon rod.</p>',
           '<div class="card"><h2>What the length has to do</h2><p>The knees sit <b>58-177 mm past the seat front edge</b>, so the pommel must reach there. Only the last ~70 mm (the knee contact) needs to be pommel; everything between the seat and that is just a <b>slim rod</b>. That is why v0.6 looked long and chunky: the PVC pipe ran all the way back under the chair, and the block was solid. All new concepts mount <b>to the chair itself</b> (so they tilt with it) and leave the underside free.</p></div>']
    for c in concepts:
        tag = '<span class="tag rec">recommended to prototype</span>' if c["id"] in ("A", "B") else ""
        out.append('<div class="card"><h2>%s. %s%s</h2>' % (c["id"], html.escape(c["name"]), tag))
        out.append('<div class="views">%s%s</div><p class="note">%s</p>' % (side(c["side"], "Side view (front to the right). Blue thigh = 2 y, dashed = 5 y"), top(c["top"], "Top view (front down)"), html.escape(c["cap"])))
        out.append('<h3>How it works</h3><ul>%s</ul>' % "".join("<li>%s</li>" % html.escape(x) for x in c["how"]))
        out.append('<div class="cols"><div><h3>Good</h3><ul>%s</ul></div><div><h3>Watch out</h3><ul>%s</ul></div></div></div>' % (
            "".join("<li>%s</li>" % html.escape(x) for x in c["good"]), "".join("<li>%s</li>" % html.escape(x) for x in c["bad"])))
    out.append('<div class="card"><h2>Side by side</h2><table><tr><th></th><th>A. Carbon spine</th><th>B. Carbon cross-bar</th><th>C. Soft spacer</th><th>D. v0.6 PVC</th></tr>')
    for r in ROWS:
        out.append("<tr>%s</tr>" % "".join(("<th>%s</th>" if i == 0 else "<td>%s</td>") % html.escape(v) for i, v in enumerate(r)))
    out.append('</table></div>')
    out.append('<div class="card"><h2>The pommel itself (same for A and B)</h2><ul>'
               '<li>A light printed shell, not a solid block: two thin curved side faces angled 5° (alignment) or 10° (abduction) per leg, joined by a narrow spine with the rod socket. Covered with 10-15 mm foam.</li>'
               '<li>Sizes from the panel: K23A 58→70 mm, K23B 80→105, K45A 68→80, K45B 100→125 (thigh→knee width); height 65 / 78 mm above the seat.</li>'
               '<li>Fore-aft: 3-5 pin holes along the rod, 15 mm apart.</li></ul>'
               '<p class="note">Strength numbers are hand estimates (solid pultruded carbon rod: ~1,200+ MPa flexural, E ~120 GPa). Nothing is load-tested yet. A PT should check the fit on a real child.</p></div>')
    out.append('<div class="card"><h2>Questions for you</h2><ul>'
               '<li>A (one rod, screws into the pan front) or B (two rods across the front, existing bolts only)? Or both: B for strong high-tone kids, A for the rest?</li>'
               '<li>What does the tilt mechanism look like, and how far forward under the seat does it reach? That decides how low B\'s rods can sit.</li>'
               '<li>Is ~8 mm extra width per side OK in the cars you fit?</li></ul></div>')
    out.append('</main></body></html>')
    return "".join(out)

if __name__ == "__main__":
    import sys
    open(sys.argv[1], "w").write(page())
