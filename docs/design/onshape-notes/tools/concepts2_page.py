# Pommel v0.7 concept sketches: rod socketed into the chair + modular short / long pommels.
import html, math

class View:
    def __init__(s, u0, u1, a0, a1, sc, top=False):
        s.u0, s.u1, s.a0, s.a1, s.sc, s.top = u0, u1, a0, a1, sc, top
        s.w = ((a1 - a0) if top else (u1 - u0)) * sc + 20
        s.h = ((u1 - u0) if top else (a1 - a0)) * sc + 20
        s.g = []
    def xy(s, u, a):  # side: a = z ; top: a = x (drawn horizontally), u drawn down
        if s.top:
            return 10 + (a - s.a0) * s.sc, 10 + (u - s.u0) * s.sc
        return 10 + (u - s.u0) * s.sc, s.h - 10 - (a - s.a0) * s.sc
    def P(s, ps):
        return " ".join("%.1f,%.1f" % s.xy(u, a) for u, a in ps)
    def poly(s, ps, cls):
        s.g.append('<polygon class="%s" points="%s"/>' % (cls, s.P(ps)))
    def rect(s, u0, u1, a0, a1, cls):
        s.poly([(u0, a0), (u1, a0), (u1, a1), (u0, a1)], cls)
    def path(s, cmds, cls):
        # cmds: list of (op, [(u,a),...]) with op in M L C Z
        d = []
        for op, ps in cmds:
            d.append(op + " ".join("%.1f %.1f" % s.xy(u, a) for u, a in ps))
        s.g.append('<path class="%s" d="%s"/>' % (cls, " ".join(d)))
    def line(s, a, b, cls, w=None):
        (x1, y1), (x2, y2) = s.xy(*a), s.xy(*b)
        sw = ' stroke-width="%.1f"' % (w * s.sc) if w else ""
        s.g.append('<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"%s/>' % (cls, x1, y1, x2, y2, sw))
    def circ(s, c, r, cls):
        x, y = s.xy(*c)
        s.g.append('<circle class="%s" cx="%.1f" cy="%.1f" r="%.1f"/>' % (cls, x, y, r * s.sc))
    def text(s, p, t, cls="lbl", anchor="start"):
        x, y = s.xy(*p)
        s.g.append('<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, anchor, html.escape(t)))
    def svg(s, cap):
        return '<figure><svg viewBox="0 0 %d %d">%s</svg><figcaption>%s</figcaption></figure>' % (s.w, s.h, "".join(s.g), html.escape(cap))

RZ = 9      # rod axis height (pan is z 0..20; front lip rounds down)
BOLTS = [45, 60, 75]

def chair_side(v, legs=True):
    v.rect(v.u0, v.u1, v.a0, 0, "keep")
    v.path([("M", [(v.u0, 0)]), ("L", [(86, 0), (96, 0), (96, 10)]), ("C", [(96, 15), (92, 19), (86, 20)]), ("L", [(v.u0, 20)]), ("Z", [])], "chair")
    if v.u0 < -81:
        v.rect(-99, -81, 0, v.a1, "chair")
    for b in BOLTS:
        v.line((b, 0), (b, 20), "bolt")
    v.line((96, v.a0), (96, v.a1), "edge")
    if legs:
        for knee, th, c in [(163, 80, "leg2"), (235, 92, "leg5")]:
            v.poly([(v.u0, 20), (knee, 20), (knee, 20 + th), (v.u0, 20 + th)], c)

def chair_top(v):
    v.poly([(v.u0, -125), (86, -125), (96, -122), (96, 122), (86, 125), (v.u0, 125)], "pan")
    for s in (-1, 1):
        v.poly([(v.u0, s * 125), (96, s * 125), (96, s * 169), (v.u0, s * 169)], "chair")
    for b in BOLTS:
        v.circ((b, 0), 1.7, "boltc")
    v.line((96, v.a0), (96, v.a1), "edge")

# ---------- mounting options (close-ups) ----------
def opt_views(kind):
    sv = View(20, 160, -25, 45, 2.6)
    chair_side(sv, legs=False)
    tv = View(20, 160, -70, 70, 2.6, top=True)
    chair_top(tv)
    if kind == 1:   # one centre socket, bolts pin the rod
        sv.rect(36, 96, RZ - 5, RZ + 5, "bore")
        sv.rect(38, 150, RZ - 5, RZ + 5, "rod")
        for b in BOLTS:
            sv.line((b, -3), (b, 24), "boltb")
        sv.path([("M", [(32, 20)]), ("L", [(84, 20)]), ("C", [(94, 20), (99, 19), (104, 15)]), ("C", [(110, 10), (110, 4), (104, -1)]), ("L", [(96, -1), (96, 10)]), ("C", [(96, 15), (92, 19), (86, 23)]), ("L", [(32, 23)]), ("Z", [])], "print")
        tv.rect(36, 96, -5, 5, "bore")
        tv.rect(38, 150, -5, 5, "rod")
        tv.path([("M", [(32, -12)]), ("C", [(32, -18), (40, -18), (50, -18)]), ("L", [(84, -16)]), ("C", [(96, -14), (106, -11), (108, 0)]), ("C", [(106, 11), (96, 14), (84, 16)]), ("L", [(50, 18)]), ("C", [(40, 18), (32, 18), (32, 12)]), ("Z", [])], "print")
        for b in BOLTS:
            tv.circ((b, 0), 2.5, "boltb2")
    elif kind == 2:  # twin sockets beside the bolt row
        for s in (-1, 1):
            tv.rect(36, 96, s * 15 - 5, s * 15 + 5, "bore")
            tv.rect(38, 150, s * 15 - 5, s * 15 + 5, "rod")
        sv.rect(36, 96, RZ - 5, RZ + 5, "bore")
        sv.rect(38, 150, RZ - 5, RZ + 5, "rod")
        sv.path([("M", [(32, 20)]), ("L", [(84, 20)]), ("C", [(94, 20), (99, 19), (104, 15)]), ("C", [(110, 10), (110, 4), (104, -1)]), ("L", [(96, -1), (96, 10)]), ("C", [(96, 15), (92, 19), (86, 23)]), ("L", [(32, 23)]), ("Z", [])], "print")
        tv.path([("M", [(32, -14)]), ("C", [(32, -24), (40, -26), (50, -26)]), ("L", [(84, -26)]), ("C", [(98, -26), (108, -24), (108, -15)]), ("L", [(108, 15)]), ("C", [(108, 24), (98, 26), (84, 26)]), ("L", [(50, 26)]), ("C", [(40, 26), (32, 24), (32, 14)]), ("Z", [])], "print")
        for b in BOLTS:
            tv.circ((b, 0), 2.5, "boltb2")
    else:  # no drilling: socket lives in a lip clamp
        sv.path([("M", [(32, 20)]), ("L", [(84, 20)]), ("C", [(94, 20), (99, 19), (100, 15)]), ("L", [(100, 0)]), ("L", [(132, -3)]), ("C", [(140, 0), (140, 20), (132, 22)]), ("C", [(110, 26), (96, 25), (86, 24)]), ("L", [(32, 24)]), ("Z", [])], "print")
        sv.rect(104, 150, RZ - 5, RZ + 5, "rod")
        for z in (5, 14):
            sv.line((92, z), (104, z), "screw")
        tv.path([("M", [(32, -40)]), ("L", [(96, -60)]), ("L", [(104, -60)]), ("C", [(120, -40), (136, -20), (136, 0)]), ("C", [(136, 20), (120, 40), (104, 60)]), ("L", [(96, 60)]), ("L", [(32, 40)]), ("Z", [])], "print")
        tv.rect(104, 150, -5, 5, "rod")
        for x in (-45, -15, 15, 45):
            tv.line((90, x), (100, x), "screw")
        for b in BOLTS:
            tv.circ((b, 0), 2.5, "boltb2")
    return sv.svg("Side close-up of the seat front (front to the right)"), tv.svg("Top close-up (front down)")

OPTS = [
    (1, "1. One rod, socketed on the centreline, pinned by the 3 existing bolts",
     ["Drill one 10 mm hole ~60 mm deep straight into the front face of the seat pan, on the centreline, 9 mm up.",
      "That hole crosses the 3 existing M3 bolt holes, so the 3 bolts go through matching holes in the rod and lock it in. They also clamp the thin base cover.",
      "The pan carries the rod over 60 mm of socket. The bolts only stop it pulling out."],
     ["Strongest and cleanest: the load goes into 60 mm of solid pan, not into screws",
      "Uses the holes the chair already has for the pommel"],
     ["The rod needs 3 small cross-holes (Ø3.4). They weaken it at the point of highest bending; a drilling jig is needed",
      "Drilling the chair: a printed drill guide that bolts on the 3 M3 holes makes it repeatable",
      "Is the pan solid there? It's printed. Best long-term fix: the next chair revision adds this socket in the model"]),
    (2, "2. Two rods, socketed either side of the bolt row",
     ["Two 10 mm (or 8 mm) holes ~60 mm deep into the pan front, 15 mm each side of the centreline, so they miss the M3 holes.",
      "The 3 M3 bolts clamp the base cover; two rods mean the pommel cannot spin.",
      "The rods aren't drilled at all."],
     ["No holes in the rods; two rods are twice as strong and lock rotation for free",
      "Off-centre pommels for windswept hips are easy (block slides on both rods)"],
     ["Two holes to drill; the base cover is wider (~52 mm) at the lip",
      "Rods slightly closer to the thighs' inner edges at the seat lip (still between the legs)"]),
    (3, "3. No drilling: the socket lives in a lip clamp",
     ["The base clamps over the front lip: 3 existing M3 bolts on top plus 4 screws into the pan front face. The rod socket is in the clamp, just in front of the pan.",
      "For when a chapter can't or won't drill the chair."],
     ["No holes in the chair beyond small screws; reversible"],
     ["Weakest: the clamp and its screws carry all the bending (the rod's root is outside the chair)",
      "Bulkier nose at the seat lip"]),
]

# ---------- modular family (short / long) ----------
def family_side(cfg):
    v = View(0, 270, -30, 120, 1.55)
    chair_side(v)
    # base cover + nose collar (common)
    base = [("M", [(32, 20)]), ("L", [(84, 20)]), ("C", [(94, 20), (99, 19), (104, 17)]), ("L", [(112, 17)]),
            ("L", [(112, 1)]), ("L", [(100, -1)]), ("L", [(96, -1), (96, 10)]), ("C", [(96, 15), (92, 19), (86, 23)]), ("L", [(32, 23)]), ("Z", [])]
    v.rect(36, 96, RZ - 5, RZ + 5, "bore")
    if cfg == "short":
        v.rect(38, 168, RZ - 5, RZ + 5, "rod")
        v.path(base, "print")
        # short pommel docks on the nose and rises in one sweep
        v.path([("M", [(112, 1)]), ("L", [(112, 17)]), ("C", [(122, 19), (128, 40), (138, 62)]), ("C", [(146, 74), (168, 74), (176, 60)]),
                ("C", [(182, 46), (182, 10), (172, 1)]), ("Z", [])], "pom")
        v.text((150, 82), "short pommel (S)", "lbl", "middle")
    else:
        v.rect(38, 252, RZ - 5, RZ + 5, "rod")
        v.path(base, "print")
        # extension sleeve: slim neck that keeps the line flowing
        v.path([("M", [(112, 1)]), ("L", [(112, 17)]), ("C", [(135, 18), (150, 18), (170, 20)]), ("L", [(170, 0)]), ("C", [(150, 0), (135, 0), (112, 1)]), ("Z", [])], "ext")
        v.path([("M", [(170, 0)]), ("L", [(170, 20)]), ("C", [(178, 26), (184, 70), (196, 90)]), ("C", [(206, 102), (232, 102), (240, 86)]),
                ("C", [(248, 70), (248, 12), (236, 0)]), ("Z", [])], "pom")
        v.text((210, 110), "knee pommel (K45 shown)", "lbl", "middle")
        v.text((140, 30), "extension", "lbl", "middle")
    v.text((60, 30), "base", "lbl", "middle")
    v.text((163, 104), "2y knee", "lbl k2", "middle")
    v.text((235, 116) if cfg == "short" else (262, 75), "5y knee", "lbl k5", "middle")
    return v.svg(("SHORT: base + short rod + short pommel (small 2-3 y)" if cfg == "short" else "LONG: base + long rod + extension + knee pommel (bigger 3-5 y)"))

def family_top(cfg):
    v = View(0, 270, -175, 175, 1.2, top=True)
    chair_top(v)
    v.rect(36, 96, -5, 5, "bore")
    base = [("M", [(32, -12)]), ("C", [(32, -18), (40, -18), (50, -18)]), ("L", [(84, -16)]), ("C", [(96, -14), (104, -11), (112, -11)]),
            ("L", [(112, 11)]), ("C", [(104, 11), (96, 14), (84, 16)]), ("L", [(50, 18)]), ("C", [(40, 18), (32, 18), (32, 12)]), ("Z", [])]
    if cfg == "short":
        v.rect(38, 168, -5, 5, "rod")
        v.path(base, "print")
        v.path([("M", [(112, -11)]), ("C", [(124, -14), (132, -26), (140, -29)]), ("L", [(176, -35)]), ("C", [(184, -35), (184, 35), (176, 35)]),
                ("L", [(140, 29)]), ("C", [(132, 26), (124, 14), (112, 11)]), ("Z", [])], "pom")
    else:
        v.rect(38, 252, -5, 5, "rod")
        v.path(base, "print")
        v.path([("M", [(112, -11)]), ("C", [(140, -10), (160, -10), (170, -10)]), ("L", [(170, 10)]), ("C", [(160, 10), (140, 10), (112, 11)]), ("Z", [])], "ext")
        v.path([("M", [(170, -10)]), ("C", [(176, -20), (180, -32), (186, -34)]), ("L", [(240, -40)]), ("C", [(250, -40), (250, 40), (240, 40)]),
                ("L", [(186, 34)]), ("C", [(180, 32), (176, 20), (170, 10)]), ("Z", [])], "pom")
    for knee, wid, c in [(163, 94, "leg2t"), (235, 105, "leg5t")]:
        for s in (-1, 1):
            hx = s * 48
            kx = hx + s * math.tan(math.radians(5)) * (knee + 20)
            v.line((-20 if v.u0 < -20 else v.u0, hx), (knee, kx), c, w=wid)
    return v.svg("Top view (front down)")

CSS = open(__file__.replace("concepts2_page.py", "concepts_css.txt")).read() if False else None

def page():
    import importlib.util, os
    spec = importlib.util.spec_from_file_location("c1", os.path.join(os.path.dirname(__file__), "concepts_page.py"))
    c1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(c1)
    css = c1.css + """
.bore{fill:none;stroke:#555;stroke-dasharray:3 2}.bolt{stroke:#8f897d;stroke-width:1}.boltb{stroke:#c33;stroke-width:2.5}.boltb2{fill:#c33}.boltc{fill:#8f897d}
.screw{stroke:#c33;stroke-width:2.5}.ext{fill:#e0862f;fill-opacity:.55;stroke:#9a5512;stroke-dasharray:4 2}
.pom{fill:#e0862f;stroke:#9a5512;stroke-width:1.2}.rod{fill:#222;stroke:#000}
.fam{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:760px){.fam{grid-template-columns:1fr}}
"""
    o = ['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         '<title>GbG pommel v0.7: rod into the chair + short / long pommels</title><style>%s</style></head><body><main>' % css,
         '<h1>GbG pommel v0.7: rod into the chair, short and long pommels</h1>',
         '<p class="sub">Builds on concept A. Schematic, to scale (mm) from GbG_chair_forth. Blue = printed base, orange = pommel, light orange = optional extension, black = carbon rod, dashed = socket inside the seat pan, red = bolts/screws.</p>',
         '<div class="card"><h2>What rod?</h2><ul>'
         '<li><b>10 mm solid carbon-fibre rod</b> (pultruded, the kind sold for kites, RC models and drone frames). Not a pipe. Solid is the one to use: about 1,200+ MPa bending strength and very stiff.</li>'
         '<li>A 10 × 8 mm carbon <i>tube</i> is lighter but only ~60% as strong in bending; not worth it at these lengths.</li>'
         '<li>Two lengths cover everything: <b>short ≈ 130 mm</b> (60 in the chair + 70 out) and <b>long ≈ 215 mm</b> (60 in + 155 out). Cut with a fine saw, ends sanded and sealed with a printed cap.</li>'
         '<li>Loads go into the 60 mm socket in the seat pan: a 300 N push at 100 mm out spreads to ~3-4 MPa on the pan plastic. That is the big win over any clamp.</li></ul></div>',
         '<h2 style="margin-top:26px">How the rod goes into the chair (3 options)</h2>']
    for k, title, how, good, bad in OPTS:
        s, t = opt_views(k)
        tag = '<span class="tag rec">my pick</span>' if k == 2 else ''
        o.append('<div class="card"><h2>%s%s</h2><div class="views">%s%s</div>' % (html.escape(title), tag, s, t))
        o.append('<h3>How</h3><ul>%s</ul><div class="cols"><div><h3>Good</h3><ul>%s</ul></div><div><h3>Watch out</h3><ul>%s</ul></div></div></div>' % (
            "".join("<li>%s</li>" % html.escape(x) for x in how), "".join("<li>%s</li>" % html.escape(x) for x in good), "".join("<li>%s</li>" % html.escape(x) for x in bad)))
    o.append('<h2 style="margin-top:26px">One base, short or long pommel</h2>')
    o.append('<div class="card"><p>The <b>base</b> is always fitted: a thin (≤4 mm) cover over the 3 bolts that flows over the seat lip into a small rounded nose around the rod. Nothing tall sits on the seat itself, so the groin stays clear. Then either:</p>')
    o.append('<div class="fam">%s%s</div>' % (family_side("short"), family_top("short")))
    o.append('<ul><li><b>Short pommel (S sizes):</b> slides on the short rod and docks onto the nose, so base + pommel read as one flowing shape that rises from the seat lip. For the smallest children, whose knees are only ~60-100 mm past the seat edge. This is your "first attempt" shape, but it now starts thin at the screws and sweeps up off the lip instead of being a flat-bottomed block on the seat.</li></ul>')
    o.append('<div class="fam">%s%s</div>' % (family_side("long"), family_top("long")))
    o.append('<ul><li><b>Long version:</b> longer rod + a slim <b>extension</b> sleeve that docks to the same nose and carries the line forward + a knee pommel (K23/K45 sizes) that docks onto the extension. The extension is optional; take it off and the short pommel fits the same base again.</li>'
             '<li>Every pommel slides on the rod and locks with one pin, so swapping S ↔ long is tool-free; the base and the socket never change.</li></ul></div>')
    o.append('<div class="card"><h2>What I think</h2><ul>'
             '<li>Yes: the rod <b>socketed into the pan</b> is the right structure, and one base with short / long pommels is the right product shape: one hole pattern, printed sizes, nothing under the chair, tilts with the chair.</li>'
             '<li>Pick option <b>2 (two rods beside the bolts)</b>: no holes in the carbon, no spinning, twice the strength. Option 1 is cleaner looking but drilling 3 holes through a carbon rod at its most loaded point is the wrong trade.</li>'
             '<li>Short pommels must still keep their tall part past the seat edge (≥145 mm from the backrest for 2-3 y) so they never touch the groin.</li>'
             '<li>Best long-term: ask the chair maintainers to add the two rod sockets to the base model, so no one has to drill.</li></ul>'
             '<p class="note">Hand estimates, not load-tested. Shapes are concept sketches, not the final CAD.</p></div>')
    o.append('<div class="card"><h2>Questions for you</h2><ul><li>Option 1, 2 or 3 for the socket?</li><li>Is the seat pan printed solid (or high infill) at the front? That decides whether drilling into it is safe.</li><li>OK to propose adding the sockets to the chair model itself (I won\'t touch it without your go-ahead)?</li></ul></div>')
    o.append('</main></body></html>')
    return "".join(o)

if __name__ == "__main__":
    import sys
    open(sys.argv[1], "w").write(page())
