# Official v0.7 design sketch: chair slot + rod bores, short (S) and long (K) pommels. Chair coordinates, mm.
import html, importlib.util, os
here = os.path.dirname(__file__)
def load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(here, n + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
c1 = load("concepts_page"); c2 = load("concepts2_page")
View = c2.View

# ---- design numbers ----
PAN_T = 20; LIP = 96            # pan z 0..20; front face at u = 96 (chair y -96)
SL_W, SL_Z0, SL_Z1, SL_D = 24, 5, 15, 60        # slot: x +-12, z 5..15, 60 deep
BORE_X, BORE_D, BORE_DEPTH = 22, 6.2, 60        # rod bores x +-22, z 10
ROD = 6
BOLTS = [45, 60, 75]
CL = 0.3                                      # clearance per side
TG_W, TG_H = SL_W - 2 * CL, (SL_Z1 - SL_Z0) - 2 * CL

def dim(v, a, b, off, label, vertical=False):
    # a, b in view coords (u, a); draws a dimension line offset perpendicular
    (x1, y1), (x2, y2) = v.xy(*a), v.xy(*b)
    if vertical:
        x1 += off; x2 += off
    else:
        y1 += off; y2 += off
    v.g.append('<line class="dim" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" marker-start="url(#ar)" marker-end="url(#ar)"/>' % (x1, y1, x2, y2))
    tx, ty = (x1 + x2) / 2, (y1 + y2) / 2
    if vertical:
        v.g.append('<text class="dimt" x="%.1f" y="%.1f" text-anchor="start">%s</text>' % (tx + 4, ty + 4, html.escape(label)))
    else:
        v.g.append('<text class="dimt" x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (tx, ty - 4, html.escape(label)))

def svg(v, cap):
    defs = '<defs><marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 2 L5 5 L0 8" class="arw"/></marker></defs>'
    return '<figure><svg viewBox="0 0 %d %d">%s%s</svg><figcaption>%s</figcaption></figure>' % (v.w, v.h, defs, "".join(v.g), html.escape(cap))

# ---------- 1. chair change ----------
def chair_front():
    # front elevation of the pan face: horizontal = x, vertical = z. Use View with u := x.
    v = View(-60, 60, -6, 26, 5.2)
    v.rect(-60, 60, 0, PAN_T, "chair")
    v.rect(-SL_W / 2, SL_W / 2, SL_Z0, SL_Z1, "cut")
    for s in (-1, 1):
        v.circ((s * BORE_X, 10), BORE_D / 2, "cutc")
    v.line((0, 20), (0, 26), "cl")
    dim(v, (-SL_W / 2, SL_Z1), (SL_W / 2, SL_Z1), -32, "slot 24")
    dim(v, (SL_W / 2, SL_Z0), (SL_W / 2, SL_Z1), 20, "10", vertical=True)
    dim(v, (-60, 0), (-60, PAN_T), -40, "pan 20", vertical=True)
    dim(v, (-BORE_X, 10), (BORE_X, 10), 70, "bores 44 apart, Ø6.2")
    dim(v, (SL_W / 2, SL_Z1), (SL_W / 2, PAN_T), 60, "wall 5", vertical=True)
    return svg(v, "Chair, front face of the seat pan (looking at the front of the chair)")

def chair_top():
    v = View(-10, 110, -70, 70, 3.6, top=True)   # u from chair y +10 back.. -110 front ; here u = -y
    v.poly([(-10, -70), (LIP, -70), (LIP, 70), (-10, 70)], "pan")
    v.rect(LIP - SL_D, LIP, -SL_W / 2, SL_W / 2, "cut")
    for s in (-1, 1):
        v.rect(LIP - BORE_DEPTH, LIP, s * BORE_X - BORE_D / 2, s * BORE_X + BORE_D / 2, "cut")
    for b in BOLTS:
        v.circ((b, 0), 3.2, "csk"); v.circ((b, 0), 1.7, "hole")
    v.rect(16, 24, -70, 70, "chan")
    v.text((20, -66), "existing channel (y≈-20): stays clear", "lbl dimt2")
    dim(v, (LIP - SL_D, 30), (LIP, 30), 0, "60 deep", vertical=True)
    dim(v, (45, -40), (75, -40), 0, "3× M3 existing, now countersunk, 15 pitch", vertical=True)
    return svg(v, "Chair, top section through the pan (front down)")

def chair_side():
    v = View(20, 110, -8, 30, 4.0)
    v.path([("M", [(20, 0)]), ("L", [(LIP, 0), (LIP, 10)]), ("C", [(LIP, 15), (92, 19), (86, 20)]), ("L", [(20, 20)]), ("Z", [])], "chair")
    v.rect(LIP - SL_D, LIP + 1, SL_Z0, SL_Z1, "cut")
    for b in BOLTS:
        v.poly([(b - 3.2, 20), (b + 3.2, 20), (b + 1.7, 18.5), (b + 1.7, 15), (b - 1.7, 15), (b - 1.7, 18.5)], "cutw")
    dim(v, (LIP - SL_D, SL_Z0), (LIP, SL_Z0), 26, "60")
    dim(v, (24, SL_Z0), (24, SL_Z1), 0, "10", vertical=True)
    dim(v, (24, SL_Z1), (24, 20), -30, "5", vertical=True)
    dim(v, (24, 0), (24, SL_Z0), -30, "5", vertical=True)
    v.text((60, 26), "pan top stays flat; M3 heads countersunk flush", "lbl", "middle")
    v.text((60, -6), "underside: plain (old nut pockets removed), free for the tilt mechanism", "lbl", "middle")
    return svg(v, "Chair, side section on the centreline")

# ---------- 2. pommels ----------
SIZES = [  # code, kind, age, need, reach_start (past lip), length, wR, wF, H
    ("S23A", "short", "2-3 y", "Alignment", 0, 75, 58, 70, 60),
    ("S23B", "short", "2-3 y", "Abduction (PT)", 0, 75, 80, 105, 60),
    ("K23A", "long", "2-3 y", "Alignment", 40, 70, 58, 70, 65),
    ("K23B", "long", "2-3 y", "Abduction (PT)", 40, 70, 80, 105, 65),
    ("K45A", "long", "4-5 y", "Alignment", 85, 70, 68, 80, 78),
    ("K45B", "long", "4-5 y", "Abduction (PT)", 85, 70, 100, 125, 78),
]

def pommel_side(kind):
    s0, L, H = (0, 75, 60) if kind == "short" else (85, 70, 78)
    v = View(20, 270, -8, 110, 1.9)
    v.path([("M", [(20, 0)]), ("L", [(LIP, 0), (LIP, 10)]), ("C", [(LIP, 15), (92, 19), (86, 20)]), ("L", [(20, 20)]), ("Z", [])], "chair")
    v.rect(LIP - SL_D, LIP, SL_Z0, SL_Z1, "cut")
    # tongue
    v.rect(LIP - 58, LIP, SL_Z0 + CL, SL_Z1 - CL, "print")
    for b in BOLTS:
        v.line((b, 20), (b, 9), "boltb")
    a, b_ = LIP + s0, LIP + s0 + L
    top = 20 + H
    if kind == "short":
        v.path([("M", [(LIP, SL_Z0 + CL)]), ("L", [(b_ - 8, SL_Z0 + CL)]), ("C", [(b_ + 4, SL_Z0 + CL), (b_ + 6, top - 20), (b_ - 4, top - 6)]),
                ("C", [(b_ - 12, top + 2), (a + 30, top + 2), (a + 22, top - 14)]), ("C", [(a + 14, 40), (a + 6, 24), (LIP, SL_Z1 - CL)]), ("Z", [])], "pom")
    else:
        for s in (0,):
            v.rect(LIP - BORE_DEPTH, a + L - 15, 7, 13, "rod")
        v.path([("M", [(LIP, SL_Z0 + CL)]), ("L", [(b_ - 8, SL_Z0 + CL)]), ("C", [(b_ + 4, SL_Z0 + CL), (b_ + 6, top - 20), (b_ - 4, top - 6)]),
                ("C", [(b_ - 12, top + 2), (a + 30, top + 2), (a + 22, top - 14)]), ("C", [(a + 10, 34), (a - 10, 19), (a - 30, 18)]),
                ("L", [(LIP + 6, 18)]), ("C", [(LIP + 2, 18), (LIP, 17), (LIP, SL_Z1 - CL)]), ("Z", [])], "pom")
        v.rect(LIP - BORE_DEPTH, a + L - 15, 7, 13, "rodo")
    v.line((LIP, -8), (LIP, 110), "edge")
    dim(v, (LIP, top + 8), (b_, top + 8), 0, ("pommel reaches 75 past the seat edge" if kind == "short" else "neck 85 + pommel 70 (K45)"))
    dim(v, (b_ + 8, 20), (b_ + 8, top), 0, "H %d above seat" % H, vertical=True)
    dim(v, (LIP - 58, 2), (LIP, 2), 14, "tongue 58")
    return svg(v, ("SHORT pommel S23 (side). One printed part, no rod." if kind == "short" else "LONG pommel K45 (side). Two 6 mm carbon rods (black) run from the chair bores through the neck."))

def pommel_top(kind):
    s0, L, wR, wF = (0, 75, 58, 70) if kind == "short" else (85, 70, 68, 80)
    v = View(20, 200 if kind == "short" else 270, -75, 75, 1.9, top=True)
    v.poly([(20, -75), (LIP, -75), (LIP, 75), (20, 75)], "pan")
    v.rect(LIP - 58, LIP, -TG_W / 2, TG_W / 2, "print")
    a, b_ = LIP + s0, LIP + s0 + L
    if kind == "short":
        v.path([("M", [(LIP, -12)]), ("C", [(LIP + 10, -16), (a + 14, -wR / 2), (a + 22, -wR / 2)]), ("L", [(b_ - 6, -wF / 2)]),
                ("C", [(b_ + 4, -wF / 2), (b_ + 4, wF / 2), (b_ - 6, wF / 2)]), ("L", [(a + 22, wR / 2)]), ("C", [(a + 14, wR / 2), (LIP + 10, 16), (LIP, 12)]), ("Z", [])], "pom")
    else:
        for s in (-1, 1):
            v.rect(LIP - BORE_DEPTH, a + L - 15, s * BORE_X - 3, s * BORE_X + 3, "rod")
        v.path([("M", [(LIP, -28)]), ("L", [(a - 20, -28)]), ("C", [(a - 6, -28), (a, -wR / 2), (a + 10, -wR / 2)]), ("L", [(b_ - 6, -wF / 2)]),
                ("C", [(b_ + 4, -wF / 2), (b_ + 4, wF / 2), (b_ - 6, wF / 2)]), ("L", [(a + 10, wR / 2)]), ("C", [(a, wR / 2), (a - 6, 28), (a - 20, 28)]), ("L", [(LIP, 28)]), ("Z", [])], "pom")
        for s in (-1, 1):
            v.rect(LIP - BORE_DEPTH, a + L - 15, s * BORE_X - 3, s * BORE_X + 3, "rodo")
    for bb in BOLTS:
        v.circ((bb, 0), 1.7, "boltb2")
    v.line((LIP, -75), (LIP, 75), "edge")
    dim(v, (a + 18, -wR / 2), (a + 18, wR / 2), 0, "%d" % wR)
    dim(v, (b_ - 8, -wF / 2), (b_ - 8, wF / 2), 0, "%d at knee" % wF)
    return svg(v, "Top view (front down)")

CSS_EXTRA = """
.cut{fill:#fff;stroke:#c33;stroke-width:1.2}.cutc{fill:#fff;stroke:#c33;stroke-width:1.2}.cutw{fill:#fff;stroke:#c33}
.csk{fill:none;stroke:#c33;stroke-dasharray:2 2}.hole{fill:#fff;stroke:#c33}.chan{fill:#8f897d33;stroke:#8f897d;stroke-dasharray:3 2}
.dim{stroke:#2f6f8f;stroke-width:1}.dimt{font-size:11px;fill:#2f6f8f}.dimt2{font-size:10px;fill:#6b7280}.arw{fill:none;stroke:#2f6f8f;stroke-width:1.2}
.cl{stroke:#888;stroke-dasharray:6 3}.rodo{fill:none;stroke:#000;stroke-dasharray:3 2}
.three{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}@media(max-width:860px){.three{grid-template-columns:1fr}}
td.num{font-variant-numeric:tabular-nums}
"""

def page():
    css = c1.css + c2.page.__globals__.get("CSS_V2", "") + """
.bore{fill:none;stroke:#555;stroke-dasharray:3 2}.bolt{stroke:#8f897d;stroke-width:1}.boltb{stroke:#c33;stroke-width:2.5}.boltb2{fill:#c33}.boltc{fill:#8f897d}
.pom{fill:#e0862f;stroke:#9a5512;stroke-width:1.2}.rod{fill:#222;stroke:#000}.fam{display:grid;grid-template-columns:1fr 1fr;gap:10px}
""" + CSS_EXTRA
    o = ['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         '<title>GbG pommel v0.7: design sketch</title><style>%s</style></head><body><main>' % css,
         '<h1>GbG pommel v0.7: design sketch for review</h1>',
         '<p class="sub">Slide-in pommel for GbG_chair_forth. Dimensions in mm, chair coordinates. Red = cut into the chair, blue = printed tongue, orange = pommel, black = carbon rod. This is the spec I will model once you approve it.</p>',
         '<div class="card"><h2>The idea in one line</h2><p>The seat pan gets a <b>slot</b> (plus two small rod holes) moulded into its front face. Every pommel has a <b>tongue</b> that slides into the slot and is held by the chair\'s <b>existing 3 M3 holes</b>. Short pommels are one printed part; long pommels add <b>two 6 mm carbon rods</b> that you cut to length. Nothing sits on the seat, nothing under the chair, and everything tilts with the chair.</p></div>',
         '<h2 style="margin-top:24px">1. Change to the chair (on a branch)</h2>',
         '<div class="card"><div class="fam">%s%s</div><div class="fam">%s<div></div></div>' % (chair_front(), chair_side(), chair_top()),
         '<ul><li><b>Slot</b> 24 wide × 10 tall × 60 deep, centred, z 5-15. Leaves <b>5 mm</b> of plastic above and below. (A 14 mm slot would leave only 3 mm walls; by my estimate they would crack under a long pommel, so the slot is 10 mm and the long pommel\'s stiffness comes from the rods.)</li>'
         '<li><b>Two rod bores</b> Ø6.2 × 60 deep at x = ±22, z = 10 (7 mm of plastic around them). Used only by long pommels; they also make the chair the anchor for the bending, which is what you asked for.</li>'
         '<li><b>The 3 existing M3 holes</b> stay where they are, get a countersink on top so the heads sit flush, and now pass through the slot. The old nut pockets under the pan are filled in, so the underside is plain.</li>'
         '<li>Slot mouth gets a 1 mm lead-in chamfer. The slot roof is a 24 mm bridge when the chair base prints flat: fine for PETG.</li>'
         '<li>Keeps 12 mm clear of the existing channel inside the pan (y≈-20).</li></ul></div>',
         '<h2 style="margin-top:24px">2. Pommels</h2>',
         '<div class="card"><h3>Short (S): small children, knees close to the seat edge</h3><div class="fam">%s%s</div>' % (pommel_side("short"), pommel_top("short")),
         '<ul><li>One printed part: the tongue flows out of the slot, over the seat edge and up into the pommel. No rod.</li><li>3 M3 nuts sit in pockets on the underside of the tongue; 3× M3×12 countersunk bolts from the top of the seat.</li><li>Prints flat on the tongue\'s underside: layers run along the tongue, no supports, walls lean inward.</li></ul></div>',
         '<div class="card"><h3>Long (K): knees further out</h3><div class="fam">%s%s</div>' % (pommel_side("long"), pommel_top("long")),
         '<ul><li>Same tongue and bolts, plus a wider, low <b>neck</b> (56 wide, below the seat line so it sits under the thighs) that carries two 6 mm carbon rods out to the pommel.</li>'
         '<li>The rods go into blind channels in the pommel, then into the chair\'s bores. Once the pommel is bolted in, the rods are trapped at both ends: they can\'t slide out.</li>'
         '<li>Reach is a parameter: print the length the PT asks for (15 mm steps).</li></ul></div>',
         '<div class="card"><h2>Sizes</h2><table><tr><th>Code</th><th>Type</th><th>Age</th><th>Use</th><th>Starts past seat edge</th><th>Contact length</th><th>Width thigh → knee</th><th>Height above seat</th><th>Carbon rods</th></tr>']
    for c, k, a, n, s0, L, wR, wF, H in SIZES:
        o.append('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td class="num">%d</td><td class="num">%d</td><td class="num">%d → %d</td><td class="num">%d</td><td>%s</td></tr>' % (c, k, a, n, s0, L, wR, wF, H, "2 × Ø6 × %d" % (60 + s0 + L - 15) if k == "long" else "none"))
    o.append('</table><p class="note">Widths and heights from the expert panel (knee-gap at ~5° per leg for alignment, ~10° for abduction). Abduction sizes only after a PT checks hip range and hip X-ray.</p></div>')
    o.append('<div class="card"><h2>Parts and assembly</h2><div class="cols"><div><h3>Per chair (once)</h3><ul><li>Chair base with the slot and bores (printed as part of the chair)</li><li>Slot plug (printed) for when no pommel is fitted</li></ul>'
             '<h3>Per pommel</h3><ul><li>1 printed pommel (PETG, flat, no supports, 3-4 walls, 25% gyroid)</li><li>3× M3×12 countersunk + 3× M3 nuts (kit hardware)</li><li>Long only: 2× 6 mm solid carbon rod, cut to length, ends sanded</li><li>10-15 mm closed-cell foam cover</li></ul></div>'
             '<div><h3>Fit</h3><ol><li>Drop 3 M3 nuts into the tongue pockets.</li><li>Long only: push the 2 rods into the pommel\'s channels.</li><li>Slide the tongue (and rods) into the chair until it stops.</li><li>3 countersunk M3 bolts from the top of the seat; 2 mm hex key.</li></ol><p class="note">Swap a size in about a minute. Not tool-free: if quick removal for transfers matters, a later option is one captive thumb-screw instead of 3 bolts.</p></div></div></div>')
    o.append('<div class="card"><h2>Strength (hand estimates, to be tested)</h2><ul>'
             '<li>Short: loads at most ~40 mm past the edge; carried by the tongue bearing on 5 mm walls over 60 mm. Comfortable.</li>'
             '<li>Long (K45, ~120 mm lever): realistic 150 N at the knee = 18 Nm. Two 6 mm carbon rods take it at ~430 MPa vs ~1,200 MPa strength (safety factor ~2.8). An adult pressing 300 N on the tip halves that (~1.4): <b>remove or don\'t lean on the long pommel during transfers</b>.</li>'
             '<li>Weak spot to test first: the 5 mm slot walls near the seat edge.</li></ul></div>')
    o.append('<div class="card"><h2>Please confirm</h2><ol><li>Slot 24×10 and two Ø6 rod bores in the seat pan front, on a branch of the chair doc.</li><li>Countersink the 3 existing M3 holes and fill the old nut pockets underneath.</li><li>6 mm carbon rods for the long pommels.</li><li>The 6 sizes above (2 short, 4 long).</li></ol></div>')
    o.append('</main></body></html>')
    return "".join(o)

if __name__ == "__main__":
    import sys
    open(sys.argv[1], "w").write(page())
