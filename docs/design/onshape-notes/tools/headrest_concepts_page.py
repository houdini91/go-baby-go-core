# Headrest scoping: research -> 10 concept sketches -> weighted scoring -> 3 redesigned concepts (feasibility level).
# Chair coordinates (GbG_chair_forth): seat top z 20, backrest front face ~y 101-112 (reclined ~5 deg), back face ~y 133-144, top z 390.
import html, math, os

OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "concepts_v01", "index.html")

# heads (NIST AnthroKids 1977, seated): small = 2 y P5, big = 5 y P95
KIDS = {"small": dict(top=517, hh=158, hl=163, hb=125, sh=327, shb=213, lab="2 y, small"),
        "big": dict(top=685, hh=193, hl=192, hb=147, sh=453, shb=303, lab="5 y, big")}

def back_front_y(z):           # backrest front face (reclined ~5 deg)
    return 101 + (z - 150) * 0.088 if z > 150 else 101

class V:
    def __init__(self, u0, u1, v0, v1, s, side=True, pad=14):
        self.u0, self.u1, self.v0, self.v1, self.s, self.side, self.pad = u0, u1, v0, v1, s, side, pad
        self.w = (u1 - u0) * s + 2 * pad
        self.h = (v1 - v0) * s + 2 * pad
        self.o = []
    def P(self, a, z):              # side: a = y (front to the LEFT, back to the right); back view: a = x
        u = a
        return (self.pad + (u - self.u0) * self.s, self.pad + (self.v1 - z) * self.s)
    def poly(self, pts, cls):
        self.o.append(f'<polygon class="{cls}" points="{" ".join("%.1f,%.1f" % self.P(*p) for p in pts)}"/>')
    def line(self, a, b, cls):
        A, B = self.P(*a), self.P(*b)
        self.o.append(f'<line class="{cls}" x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{B[0]:.1f}" y2="{B[1]:.1f}"/>')
    def ell(self, c, rx, rz, cls):
        C = self.P(*c)
        self.o.append(f'<ellipse class="{cls}" cx="{C[0]:.1f}" cy="{C[1]:.1f}" rx="{rx * self.s:.1f}" ry="{rz * self.s:.1f}"/>')
    def circ(self, c, r, cls):
        self.ell(c, r, r, cls)
    def text(self, p, t, cls="lbl", anchor="middle"):
        P = self.P(*p)
        self.o.append(f'<text class="{cls}" x="{P[0]:.1f}" y="{P[1]:.1f}" text-anchor="{anchor}">{html.escape(t)}</text>')
    def rrect(self, a0, z0, a1, z1, r, cls):
        A, B = self.P(min(a0, a1), max(z0, z1)), self.P(max(a0, a1), min(z0, z1))
        self.o.append(f'<rect class="{cls}" x="{A[0]:.1f}" y="{A[1]:.1f}" width="{B[0] - A[0]:.1f}" height="{B[1] - A[1]:.1f}" rx="{r * self.s:.1f}"/>')
    def svg(self):
        return f'<svg viewBox="0 0 {self.w:.0f} {self.h:.0f}" width="100%" role="img">{"".join(self.o)}</svg>'

def head_y_back(k, gap):        # back of head y at ear height, with a forward gap (head not touching)
    K = KIDS[k]
    return back_front_y(K["top"] - K["hh"] * 0.55) - gap

def chair_side(v):
    v.poly([(-96, 0), (101, 0), (101, 20), (-90, 20), (-96, 12)], "chair")                 # seat pan
    v.poly([(101, 20), (back_front_y(390), 390), (144, 390), (133, 20)], "chair")          # backrest
    v.poly([(back_front_y(175) - 20, 175), (back_front_y(394) - 30, 394), (back_front_y(394), 394), (back_front_y(175), 175)], "wing")  # lateral wing (far side)
    for z in (231, 296):
        v.circ((122, z), 4, "hole")

def kid_side(v, k, gap, cls):
    K = KIDS[k]
    yb = head_y_back(k, gap)
    cz = K["top"] - K["hh"] / 2
    v.ell((yb - K["hl"] / 2, cz), K["hl"] / 2, K["hh"] / 2, cls)
    v.poly([(yb - 70, cz - K["hh"] * 0.45), (yb - 10, cz - K["hh"] * 0.45), (yb - 5, K["sh"]), (yb - 85, K["sh"])], cls)   # neck
    v.poly([(back_front_y(K["sh"]) - 2, K["sh"] + 10), (back_front_y(K["sh"]) - 120, K["sh"] + 10), (back_front_y(200) - 120, 200), (back_front_y(200) - 2, 200)], cls)  # torso (part)

def chair_back(v):
    v.poly([(-92, 20), (92, 20), (92, 390), (-92, 390)], "chair")
    for s in (-1, 1):
        v.poly([(s * 60, 175), (s * 161, 175), (s * 161, 394), (s * 60, 394)], "wing")
    for z in (231, 296):
        for x in (-30, 30):
            v.circ((x, z), 4, "hole")

def kid_back(v, k, cls):
    K = KIDS[k]
    cz = K["top"] - K["hh"] / 2
    v.ell((0, cz), K["hb"] / 2, K["hh"] / 2, cls)
    v.poly([(-K["shb"] / 2, K["sh"] - 60), (K["shb"] / 2, K["sh"] - 60), (K["shb"] / 2 - 10, K["sh"]), (30, K["sh"] + 15), (-30, K["sh"] + 15), (-K["shb"] / 2 + 10, K["sh"])], cls)

def frame_side(s=0.42):
    v = V(-140, 290, 100, 730, s)
    chair_side(v)
    return v

# ---------------------------------------------------------------- concepts (side-view thumbnails) ----------------------------------------------------------------
def c_shell(v):        # A fixed printed shell bolted to top_back, sizes S/M/L
    for zc, cls in ((440, "con2"), (560, "con")):
        v.poly([(118, 380), (118, zc + 70), (90, zc + 75), (70, zc + 50), (78, zc - 40), (98, 390)], cls)
    v.text((-130, 715), "S / L shells", "lblc", "start")

def c_twinpvc(v):      # B twin 20 mm PVC posts in a 2-row bracket, pinned
    v.rrect(140, 215, 160, 320, 3, "print")
    v.rrect(150, 300, 160, 620, 0, "pvc")
    for z in range(400, 600, 20):
        v.circ((155, z), 1.6, "pin")
    v.rrect(80, 430, 150, 470, 6, "print")
    v.rrect(62, 400, 82, 500, 8, "pad")

def c_mast(v):         # C single mast + ball joint (commercial style)
    v.rrect(140, 230, 158, 310, 3, "print")
    v.rrect(146, 300, 154, 560, 0, "pvc")
    v.line((150, 540), (95, 500), "arm")
    v.circ((95, 500), 7, "print")
    v.rrect(65, 450, 85, 550, 8, "pad")
    v.text((-130, 715), "single post: wobbles", "warn", "start")

def c_rail(v):         # D printed rail + carriage with pin detents
    v.rrect(138, 215, 162, 600, 4, "print")
    for z in range(400, 590, 15):
        v.circ((150, z), 1.6, "pin")
    v.rrect(110, 455, 165, 500, 5, "print2")
    v.rrect(80, 465, 112, 488, 4, "print2")
    v.rrect(62, 430, 82, 525, 8, "pad")

def c_tripad(v):       # E rail + tri-pad wrap with breakaway laterals
    c_rail(v)
    v.poly([(62, 440), (20, 450), (10, 510), (62, 520)], "padw")

def c_wingback(v):     # F taller wing parts (chair change)
    v.poly([(back_front_y(175) - 20, 175), (back_front_y(600) - 40, 600), (back_front_y(600), 600), (back_front_y(175), 175)], "con")
    v.text((-130, 715), "replace wings (chair change)", "warn", "start")

def c_pillow(v):       # G off-the-shelf kids U-pillow strapped to backrest
    v.ell((95, 420), 25, 40, "pad")
    v.line((95, 455), (150, 380), "strap")
    v.text((-130, 715), "strap only: slides", "warn", "start")

def c_hoop(v):         # H PVC hoop / U-frame with pipe-foam (classic GoBabyGo)
    v.rrect(140, 215, 160, 320, 3, "print")
    v.rrect(150, 300, 160, 640, 0, "pvc")
    v.rrect(80, 630, 160, 640, 0, "pvc")
    v.ell((80, 520), 14, 110, "padw")

def c_flip(v):         # I flip-down stem with detent (transfer)
    c_rail(v)
    v.o.append('<path class="arc" d="M 0 0"/>')
    v.text((-130, 715), "flips down for transfers", "lblc", "start")

def c_switch(v):       # J headrest = switch site (PVC sockets on the carriage)
    c_rail(v)
    v.rrect(40, 470, 60, 490, 3, "sw")
    v.text((-130, 715), "red = head switch on the carriage", "lblc", "start")

CONCEPTS = [
    ("A", "Printed head shell bolted to the backrest top", "Fixed curved shell (S/M/L), foam lined. No moving parts. Depth spacers for kids whose head sits forward.", c_shell, False),
    ("B", "Twin 20 mm PVC posts + crossbar carriage", "Two kit PVC posts in a printed bracket bolted at both hole rows. Height by a pin through drilled holes; pad carriage spans both posts (no twist).", c_twinpvc, False),
    ("C", "Single post + ball joint (commercial style)", "One PVC stem, printed ball joint to the pad. Most adjustable, but a lone 20 mm PVC post flexes under a heavy head.", c_mast, False),
    ("D", "Printed rail + pinned carriage", "Wide printed T-rail bolted at both hole rows; carriage locks with a pin every 15 mm; arm gives 0/30/60 mm depth.", c_rail, False),
    ("E", "Rail + tri-pad wrap", "D plus two side wings (hook-and-loop or enclosed-magnet breakaway) for children who fall sideways.", c_tripad, False),
    ("F", "Wing-back: taller side wings", "Replace the chair's lateral wings with taller ones that wrap the head. Needs new chair parts; no height adjustment.", c_wingback, True),
    ("G", "Off-the-shelf kids U-pillow, strapped", "About $11 memory-foam pillow strapped to the backrest. Cheapest, but slides, and a U around the neck is a red flag.", c_pillow, False),
    ("H", "PVC hoop with pipe foam (classic GoBabyGo)", "Two posts and a top bar with pipe-insulation foam. Zero CAD, but crude, tall and hard to clean.", c_hoop, False),
    ("I", "Flip-down stem", "Rail or posts with a hinge and detent so the pad folds down for transfers.", c_flip, False),
    ("J", "Headrest as head-switch site", "20 mm PVC sockets on the pad carriage take the kit's head-button mount (17/22 deg).", c_switch, False),
]

# weights: stability x3, reproducibility x3, function x2, adjustability x2, safety x2, switch socket x1, transfers x1, cost x1; chair change penalty -3
W = [("Stability", 3), ("Reproducibility", 3), ("Head support", 2), ("Adjustability", 2), ("Safety", 2), ("Switch socket", 1), ("Transfers", 1), ("Cost", 1)]
SCORES = {   # 1-5
    "A": [5, 5, 3, 1, 4, 2, 3, 5],
    "B": [4, 5, 4, 4, 4, 5, 3, 4],
    "C": [1, 3, 4, 5, 3, 3, 3, 4],
    "D": [5, 4, 4, 4, 4, 4, 3, 4],
    "E": [5, 4, 5, 4, 4, 4, 3, 3],
    "F": [5, 3, 4, 1, 4, 2, 2, 3],
    "G": [1, 5, 2, 1, 1, 1, 4, 5],
    "H": [3, 4, 2, 2, 2, 4, 2, 5],
    "I": [3, 3, 4, 4, 3, 4, 5, 3],
    "J": [5, 4, 4, 4, 4, 5, 3, 4],
}
NOTES = {"C": "fails the stability check (lone PVC post ~43 MPa at 20 Nm)", "G": "fails the stability check", "F": "chair change (-3)", "I": "hinge must not fold under a bump", "J": "an add-on to B/D/E, not a stand-alone design"}

def score(k):
    s = sum(SCORES[k][i] * w for i, (_, w) in enumerate(W))
    if any(c[0] == k and c[4] for c in CONCEPTS):
        s -= 3
    return s

# ---------------------------------------------------------------- redesigned top concepts: side + back with both kids ----------------------------------------------------------------
def refined_side(kind):
    v = V(-150, 330, 150, 720, 0.62)
    chair_side(v)
    kid_side(v, "big", 0, "kidB")
    kid_side(v, "small", 35, "kidS")
    if kind == "R1":   # rail + carriage + depth arm + optional wings
        v.rrect(138, 215, 164, 610, 5, "print")
        for z in range(395, 600, 15):
            v.circ((151, z), 1.8, "pin")
        for zc, cls, d in ((395, "print2s", 35), (533, "print2", 0)):
            yp = back_front_y(zc) - d
            v.rrect(112, zc - 20, 168, zc + 22, 6, cls)
            v.rrect(yp + 18, zc - 9, 114, zc + 9, 4, cls)
            v.rrect(yp - 4, zc - 48, yp + 18, zc + 48, 9, "pad" if cls == "print2" else "pads")
        v.text((-145, 708), "rail: 2 bolt rows, pin every 15 mm", "lblc", "start")
        v.text((-145, 690), "depth arm 0 / 30 / 60 mm", "lblc", "start")
    elif kind == "R1b":  # Testa-inspired: long low spine + wrap-around cradle + pin height + tilt
        v.rrect(138, 160, 160, 610, 6, "print")
        for z in range(395, 600, 15):
            v.circ((149, z), 1.8, "pin")
        for z in (231, 296):
            v.circ((149, z), 3.2, "bolt")
        for zc, cls, d in ((395, "print2s", 35), (533, "print2", 0)):
            yp = back_front_y(zc) - d
            v.rrect(116, zc - 22, 166, zc + 22, 6, cls)
            v.circ((112, zc), 6, cls)
            v.poly([(yp + 18, zc - 50), (yp - 4, zc - 46), (yp - 30, zc - 30), (yp - 30, zc + 34), (yp - 4, zc + 52), (yp + 18, zc + 54), (112, zc + 8), (112, zc - 8)],
                   "pad" if cls == "print2" else "pads")
        v.text((-145, 708), "spine bolted at both hole rows, runs low", "lblc", "start")
        v.text((-145, 690), "cradle wraps the head sides; tilt hinge", "lblc", "start")
    elif kind == "R2":  # twin PVC posts + carriage
        v.rrect(140, 215, 166, 330, 4, "print")
        v.rrect(149, 300, 159, 640, 0, "pvc")
        for z in range(380, 620, 20):
            v.circ((154, z), 1.8, "pin")
        for zc, cls, d in ((395, "print2s", 35), (533, "print2", 0)):
            yp = back_front_y(zc) - d
            v.rrect(140, zc - 20, 170, zc + 22, 5, cls)
            v.rrect(yp + 18, zc - 9, 142, zc + 9, 4, cls)
            v.rrect(yp - 4, zc - 48, yp + 18, zc + 48, 9, "pad" if cls == "print2" else "pads")
        v.text((-145, 708), "2x kit 20 mm PVC, pinned", "lblc", "start")
    else:               # R3 fixed shells
        for zc, cls in ((395, "pads"), (533, "pad")):
            v.poly([(124, 382), (124, zc + 60), (back_front_y(zc) - 6, zc + 66), (back_front_y(zc) - 22, zc + 40),
                    (back_front_y(zc) - 22, zc - 40), (back_front_y(zc) - 4, zc - 55), (116, 382)], cls)
        v.text((-145, 708), "S shell / L shell, bolt-on", "lblc", "start")
    v.line((-150, 390), (330, 390), "ref")
    v.text((-145, 396), "backrest top", "lblc", "start")
    return v.svg()

def refined_back(kind):
    v = V(-190, 190, 150, 720, 0.62, side=False)
    chair_back(v)
    kid_back(v, "big", "kidB")
    kid_back(v, "small", "kidS")
    if kind == "R1":
        v.rrect(-30, 215, 30, 610, 6, "print")
        v.rrect(-80, 485, 80, 580, 14, "pad")
        for s in (-1, 1):
            v.rrect(s * 80, 500, s * 96, 570, 6, "padw")
            v.rrect(s * 98, 525, s * 116, 545, 3, "sw")
    elif kind == "R1b":
        v.rrect(-22, 160, 22, 610, 6, "print")
        for z in (231, 296):
            for x in (-30, 30):
                v.circ((x, z), 4, "bolt")
        v.poly([(-95, 500), (-80, 585), (80, 585), (95, 500), (80, 470), (-80, 470)], "pad")
        for s in (-1, 1):
            v.rrect(s * 96, 525, s * 114, 545, 3, "sw")
    elif kind == "R2":
        for s in (-1, 1):
            v.rrect(s * 45 - 5, 300, s * 45 + 5, 640, 0, "pvc")
        v.rrect(-70, 215, 70, 330, 6, "print")
        v.rrect(-80, 485, 80, 580, 14, "pad")
        for s in (-1, 1):
            v.rrect(s * 84, 525, s * 102, 545, 3, "sw")
    else:
        v.rrect(-85, 382, 85, 570, 30, "pad")
    v.line((-190, 390), (190, 390), "ref")
    return v.svg()

REFINED = [
    ("R1b", "Rail headrest, Testa-inspired (recommended)",
     ["One long flat printed spine bolts to the backrest back at BOTH existing hole rows and runs down low (to z ~160), like Testa's long low anchor - a long base keeps it stiff with a heavy head.",
      "A pad holder slides on the spine and locks with a spring index plunger (pull knob, slide, release) into a printed hole every 15 mm: one-handed, and positive - it can't creep in a moving car, unlike Testa's friction knob.",
      "A printed serrated (rosette) tilt joint with an M6 bolt and knob and a depth spacer (0 / 30 / 60 mm) for children whose head sits forward.",
      "Pad: a wrap-around printed cradle, cupped at the sides like Testa's, lined with 10-15 mm foam or a foaming-TPU insert, hook-and-loop so it can be washed.",
      "Later add-ons (after the mechanism is settled): 20 mm PVC side stub for the kit's head-button mount, optional side wings. Transfers: pull the plunger and lift the pad holder off the top."],
     "Feasible with printer + 4 bolts + a spring index plunger (~$3) + an M6 bolt and knob + foam. Spine 44×25 mm in PETG: ~13 MPa at a 300 N bump 200 mm above the bolts (SF ~3). Takes ideas from Testa, not geometry (commercial product)."),
    ("R1", "Rail headrest (from D + E + J + I)",
     ["A wide printed T-rail bolts to the backrest back at both existing hole rows (65 mm apart), so a heavy head is resisted by a bolt couple, not a cantilevered tube.",
      "The carriage slides up the rail and locks with a steel pin (or M6 bolt) in a hole every 15 mm: a positive lock that can't creep over bumps. Range about 150 mm covers 2 y small to 5 y big.",
      "A short depth arm has 3 pin positions: 0 / 30 / 60 mm forward, for children whose head doesn't reach the backrest.",
      "Pad: printed cupped shell + 15 mm foam or TPU gyroid insert, hook-and-loop. Optional side wings on the same carriage, and a 20 mm PVC socket on each side for the kit's head-button mount.",
      "Transfers: pull the pin and lift the whole carriage off the top of the rail (or flip-down hinge as a later option)."],
     "All printed + standard bolts/pin. Bending at the rail root ~150 N x 0.17 m = 25 Nm: a 60 x 22 mm PETG rail section ~ 3 MPa per 100 N -> very stiff. Needs the hole rows checked (what they currently hold)."),
    ("R2", "Twin-PVC headrest (from B + J)",
     ["Two kit 20 mm PVC posts in a printed 2-row clamp bracket bolted to the backrest back; posts are 90 mm apart so the carriage can't twist.",
      "Height: the carriage slides on both posts and locks with a pin through holes drilled every 20 mm in the PVC (a drilling jig is printed with the kit).",
      "Depth arm 0 / 30 / 60 mm and the same pad + side sockets as R1. Head-button mounts clamp straight onto the PVC posts with existing kit parts.",
      "Transfers: pull the pin, carriage slides up and off."],
     "Uses kit PVC most directly. Each post sees ~12 Nm -> ~27 MPa in PVC (SF ~1.8): OK but flexier than R1; a printed cross-brace between the posts at the top helps. Post holes must be drilled accurately."),
    ("R3", "Fixed head shells, sized (from A)",
     ["A one-piece printed cupped shell bolts onto the backrest top with the same two hole rows. Two or three sizes (S for ~2-3 y, L for ~4-5 y), swapped as the child grows.",
      "Depth: bolt-on spacer blocks (+20 / +40 mm) for children whose head sits forward.",
      "Foam or TPU liner with hook-and-loop. Side sockets for the head-button PVC stub can be printed into the shell."],
     "Simplest and most stable (no moving parts), but no fine height adjustment: a child between sizes gets a less exact fit, and a size swap needs a screwdriver."),
]

CSS = """
:root{--ink:#1f2328;--mut:#5b636e;--bg:#fbfaf7;--card:#fff;--line:#d9d6cf;--chair:#c9b9a4;--pom:#2f7fc1;--skin:#e7b48f;--warn:#c2410c;--pvc:#9aa5b1;--ok:#2e7d32}
@media (prefers-color-scheme:dark){:root{--ink:#e8e6e1;--mut:#a9a49b;--bg:#16181b;--card:#1e2125;--line:#3a3d42;--chair:#6b5c4a;--pom:#5aa6e6;--skin:#c48b66;--warn:#fb8a4c;--pvc:#7d8894;--ok:#66bb6a}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
main{max-width:1200px;margin:0 auto;padding:28px 20px 60px}h1{font-size:28px;margin:0 0 6px}h2{font-size:22px;margin:36px 0 8px}h3{font-size:16px;margin:4px 0}
p,li{max-width:84ch}.lead{color:var(--mut);font-size:17px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px}
.card .cap{font-size:13px;color:var(--mut)}.tag{display:inline-block;font-size:12px;font-weight:700;padding:1px 7px;border-radius:9px;background:var(--pom);color:#fff;margin-right:6px}
.tag.chg{background:var(--warn)}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media (max-width:900px){.row2{grid-template-columns:1fr}}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{border-bottom:1px solid var(--line);padding:5px 7px;text-align:center}th:first-child,td:first-child,th:nth-child(2),td:nth-child(2){text-align:left}thead th{color:var(--mut)}
tr.top td{font-weight:700}
.chair{fill:var(--chair);stroke:#8a7a66;stroke-width:1}.wing{fill:var(--chair);fill-opacity:.35;stroke:#8a7a66;stroke-dasharray:3 2}.hole{fill:#222}
.kidS{fill:var(--skin);fill-opacity:.35;stroke:#a86b45;stroke-dasharray:4 3}.kidB{fill:var(--skin);fill-opacity:.45;stroke:#a86b45}
.con{fill:var(--pom);fill-opacity:.8;stroke:#1b4f7a}.con2{fill:var(--pom);fill-opacity:.35;stroke:#1b4f7a;stroke-dasharray:3 2}
.print{fill:#6c8fb3;stroke:#2f4f6f}.print2{fill:var(--pom);stroke:#1b4f7a}.print2s{fill:var(--pom);fill-opacity:.35;stroke:#1b4f7a;stroke-dasharray:3 2}
.pvc{fill:var(--pvc);stroke:#4a5560}.pin{fill:#111}.pad{fill:#f2c94c;stroke:#9a7a14}.pads{fill:#f2c94c;fill-opacity:.4;stroke:#9a7a14;stroke-dasharray:3 2}.padw{fill:#f2c94c;fill-opacity:.75;stroke:#9a7a14}
.sw{fill:#d64545;stroke:#7a1f1f}.bolt{fill:#555;stroke:#222}.arm{stroke:#2f4f6f;stroke-width:4}.strap{stroke:#555;stroke-width:2;stroke-dasharray:4 2}.ref{stroke:var(--mut);stroke-dasharray:5 4}
.lbl{font-size:11px;fill:var(--ink)}.lblc{font-size:11px;fill:var(--mut)}.warn{font-size:11px;fill:var(--warn);font-weight:600}
.key{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;color:var(--mut)}.key span:before{content:"";display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:-2px;background:var(--c)}
"""

def page():
    cards = []
    for k, t, d, fn, chg in CONCEPTS:
        v = frame_side()
        kid_side(v, "big", 0, "kidB")
        kid_side(v, "small", 35, "kidS")
        fn(v)
        cards.append(f'<div class="card"><h3><span class="tag{" chg" if chg else ""}">{k}</span>{html.escape(t)}</h3>{v.svg()}<div class="cap">{html.escape(d)}</div></div>')
    order = sorted(SCORES, key=lambda k: -score(k))
    rows = []
    for k in order:
        t = next(c[1] for c in CONCEPTS if c[0] == k)
        cells = "".join(f"<td>{s}</td>" for s in SCORES[k])
        rows.append(f'<tr class="{"top" if k in ("D", "E", "J", "B", "A") else ""}"><td>{k}</td><td>{html.escape(t)}</td>{cells}<td><b>{score(k)}</b></td><td style="text-align:left;font-size:12px">{html.escape(NOTES.get(k, ""))}</td></tr>')
    head = "".join(f"<th>{n}<br>×{w}</th>" for n, w in W)
    refined = []
    for k, t, bullets, feas in REFINED:
        refined.append(f'''<h2>{k}: {html.escape(t)}</h2>
<div class="row2"><div class="card">{refined_side(k)}<div class="cap">Side view. Solid head = 5 y big, touching the backrest; dashed = 2 y small sitting 35 mm forward. Solid / faded pad = the two settings.</div></div>
<div class="card">{refined_back(k)}<div class="cap">From behind. Red = 20 mm PVC sockets for the kit's head-button mount. Black dots = the backrest's existing hole rows (z 231 / 296).</div></div></div>
<ul>{"".join(f"<li>{html.escape(b)}</li>" for b in bullets)}</ul>
<p><b>Feasibility:</b> {html.escape(feas)}</p>''')
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GbG headrest: concepts and scoring (v0.1)</title><style>{CSS}</style></head><body><main>
<h1>Headrest for GbG_chair_forth: concepts, scoring, top 3</h1>
<p class="lead">Feasibility scoping, not a final design. Research → 10 concept sketches → weighted scoring (stability and reproducibility count triple) → three redesigned concepts drawn with a small and a big child.</p>
<h2>What the head needs (research)</h2>
<ul>
<li><b>Where:</b> the pad should cup just <b>below</b> the back of the skull. Its centre sits about <b>370 mm</b> above the seat (2 y, small) to <b>515 mm</b> (5 y, big). The backrest top is 370 mm above the seat, so the head support stands <b>at and above</b> it and must adjust ~150 mm.</li>
<li><b>Forward reach:</b> some children sit with the head forward of the backrest, so the pad must come forward 0–60 mm.</li>
<li><b>Width:</b> heads are 125–147 mm wide; side pads (if any) ~150–170 mm apart, clear of the ears. Shoulders rise to 327–453 mm, so the mount stays behind them.</li>
<li><b>Load:</b> a 2.5–3.5 kg head, bumps of 2–3 g and children with strong extensor tone → design for ~150 N on the pad, ~20–25 Nm where the mount meets the backrest. A single 20 mm PVC post is near its limit and wobbles; mounts must use both bolt rows or two posts, and adjusters must lock positively (pins, not friction).</li>
<li><b>Safety (clinical sources):</b> nothing around the neck, no forehead straps in a moving car, quick removal for transfers, magnets only fully enclosed, no hard edges near the face.</li>
<li><b>Commercial reference:</b> paediatric pads ~150×100 to 180×130 mm (Stealth Niño, Etac/R82), stem or rod mounts with clamp-locked adjustment, flip-down hardware for transfers. TPU gyroid cushions (95A at ~5%, or 85A at ~15%) are a proven printable pad. Kids U-pillows ~$11.</li>
<li><b>Kit fit:</b> the kit's head-button mount is a clamp with a 20 mm PVC socket at 17°/22°; the headrest offers a PVC socket on each side for it.</li>
<li><b>Chair:</b> the backrest already has two rows of holes (z 231 and 296, at ±30 mm) — a bolt-on is likely possible with <b>no chair change</b> (to verify what they hold today).</li>
</ul>
<div class="key"><span style="--c:var(--chair)">chair</span><span style="--c:var(--skin)">child (solid big, dashed small)</span><span style="--c:#6c8fb3">printed PETG</span><span style="--c:var(--pvc)">20 mm PVC</span><span style="--c:#f2c94c">pad (foam / TPU)</span><span style="--c:#d64545">head-switch socket</span></div>
<h2>Prior art: Testa Seat adjustable headrest (the design Mikey remembered)</h2>
<div class="row2"><div class="card"><img src="img/testa_side.png" alt="Testa headrest, side" style="width:100%;border-radius:8px"><div class="cap">Testa Seat "Shell Adjustable Headrest Set", side. Screenshot from testa-seat.com (Alexander Geht, Israel), for reference only.</div></div>
<div class="card"><img src="img/testa_back.png" alt="Testa headrest, back" style="width:60%;border-radius:8px"><div class="cap">From behind: one long flat printed spine, knob clamps, strap with buckle around the shell.</div></div></div>
<ul>
<li><b>Spine:</b> one long flat printed plate down the back of the shell, anchored <b>low</b> (knob at the shell base) and strapped to the shell back with a buckle. A long base = stable without heavy parts.</li>
<li><b>Pad:</b> printed wrap-around cradle (cupped sides) lined with black foam. It supports the back of the head and limits sideways movement.</li>
<li><b>Adjustment:</b> two knobs at the top of the spine: height in a slot, and (apparently) tilt.</li>
<li><b>For us:</b> it confirms the R1 direction (printed spine + carriage + cradle pad). Ideas to borrow: the long low anchor, the wrap-around foam-lined cradle. What we change: our heads are heavier in a moving car, so height locks with a <b>pin</b> through holes, not a friction knob, and the spine bolts to the chair's existing holes instead of straps. Commercial product, not open source: we take ideas, not geometry.</li>
</ul>
<h2>Options, round 2: how each one locks, and how it reaches forward</h2>
<p><b>Forward reach</b> (all options): the top of the headrest — cradle + neck — is one printed part, printed with the neck length the child needs: <b>0, 30 or 60 mm</b> forward (and an angled version if a therapist wants tilt). No sliding forward joint means nothing to loosen.</p>
<div class="card" style="margin:12px 0"><h3>A. Printed spine + sliding holder (recommended)</h3>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">
<figure style="margin:0"><img src="img/v2_A_rear.png" style="width:100%"><figcaption class="cap">Rear 3/4, 5-year-old</figcaption></figure>
<figure style="margin:0"><img src="img/v2_A_side.png" style="width:100%"><figcaption class="cap">Side</figcaption></figure>
<figure style="margin:0"><img src="img/v2_A_lock.png" style="width:100%"><figcaption class="cap"><b>Height lock close-up</b> (red = plunger knob)</figcaption></figure>
<figure style="margin:0"><img src="img/v2_A_necks.png" style="width:100%"><figcaption class="cap"><b>Forward reach</b>: printed necks 0 / 30 / 60 mm (faint = longer)</figcaption></figure></div>
<p><b>How it stays at height:</b> Height lock: a <b>spring index plunger</b> (M10, 6 mm steel pin, pull knob, ~$3 AliExpress) in the holder; holes are <b>printed into the spine</b> every 15 mm, so they're identical on every build. Pull, slide, release: it clicks into the next hole.</p><p><b>How it stays stable:</b> The holder is a <b>closed sleeve</b> round the 50×30 mm spine, 80 mm long, so the knock and any sideways push are carried by the sleeve walls bearing on the spine, not by the plunger. The plunger only stops it sliding down. A small printed spring tab inside the sleeve takes up play so it doesn't rattle.</p><p>Spine: lower anchor plate (bolted at both hole rows, presses on the backrest at the bottom) + upper rail with the holes, overlapped and joined with 2× M6. Each part prints lying flat (layers along its length).</p></div><div class="card" style="margin:12px 0"><h3>B. Car-headrest style: two posts in sleeves</h3>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">
<figure style="margin:0"><img src="img/v2_B_rear.png" style="width:100%"><figcaption class="cap">Rear 3/4, 5-year-old</figcaption></figure>
<figure style="margin:0"><img src="img/v2_B_side.png" style="width:100%"><figcaption class="cap">Side</figcaption></figure>
<figure style="margin:0"><img src="img/v2_B_lock.png" style="width:100%"><figcaption class="cap"><b>Height lock close-up</b> (red = plunger knob)</figcaption></figure>
<figure style="margin:0"><img src="img/v2_B_necks.png" style="width:100%"><figcaption class="cap"><b>Forward reach</b>: printed necks 0 / 30 / 60 mm (faint = longer)</figcaption></figure></div>
<p><b>How it stays at height:</b> Height lock: the same index plunger, in one of two printed <b>sleeves</b> on a bracket bolted to the backrest; the headrest's two posts (part of the printed top) have printed holes every 15 mm.</p><p><b>How it stays stable:</b> Two posts 70 mm apart can't twist; each post sees half the knock. Posts must be <b>26×20 mm</b> (a 16×14 post would be over-stressed). Sleeves 95 mm long hold them square.</p><p>Pros: nothing sticks up above the headrest when it's low; looks like a car headrest. Cons: posts are long cantilevers above the sleeves (highest stress of the options) and two sleeves must line up (print them in one piece).</p></div><div class="card" style="margin:12px 0"><h3>C. Fixed: one printed piece per size band</h3>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">
<figure style="margin:0"><img src="img/v2_C_rear.png" style="width:100%"><figcaption class="cap">Rear 3/4, 5-year-old</figcaption></figure>
<figure style="margin:0"><img src="img/v2_C_side.png" style="width:100%"><figcaption class="cap">Side</figcaption></figure>
<figure style="margin:0"><img src="img/v2_C_lock.png" style="width:100%"><figcaption class="cap"><b>Height lock close-up</b> (red = plunger knob)</figcaption></figure>
<figure style="margin:0"><img src="img/v2_C_necks.png" style="width:100%"><figcaption class="cap"><b>Forward reach</b>: printed necks 0 / 30 / 60 mm (faint = longer)</figcaption></figure></div>
<p><b>How it stays at height:</b> Height lock: <b>none needed</b> – the whole top bolts on with 4 bolts at a fixed height; a chapter prints the size for the child (and reprints as the child grows).</p><p><b>How it stays stable:</b> Simplest load path: the plate bolts to both hole rows and presses on the backrest; no sliding parts to wobble.</p><p>Best stability, least adjustable. Good for a single child or as a first prototype.</p></div><div class="card" style="margin:12px 0"><h3>D. Soft sling on mechanism A</h3>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">
<figure style="margin:0"><img src="img/v2_D_rear.png" style="width:100%"><figcaption class="cap">Rear 3/4, 5-year-old</figcaption></figure>
<figure style="margin:0"><img src="img/v2_D_side.png" style="width:100%"><figcaption class="cap">Side</figcaption></figure>
<figure style="margin:0"><img src="img/v2_D_lock.png" style="width:100%"><figcaption class="cap"><b>Height lock close-up</b> (red = plunger knob)</figcaption></figure>
<figure style="margin:0"><img src="img/v2_D_necks.png" style="width:100%"><figcaption class="cap"><b>Forward reach</b>: printed necks 0 / 30 / 60 mm (faint = longer)</figcaption></figure></div>
<p><b>How it stays at height:</b> Height lock: same as A (index plunger in printed holes).</p><p><b>How it stays stable:</b> A printed frame holds a stretched fabric sling (neoprene or mesh, AliExpress); the head sinks in. The frame carries the load into the same holder and spine as A.</p><p>A 'soft head holder' – gentle and washable; it gives a little on bumps. Nothing around the neck or forehead.</p></div>
<h2>Force path (option A, worst case: 5-year-old, 300 N head knock)</h2>
<div class="row2"><div class="card"><svg viewBox="0 0 560 520" width="100%" role="img" style="max-width:560px">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c2410c"/></marker>
<marker id="ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1b4f7a"/></marker></defs>
<rect x="250" y="250" width="40" height="250" fill="#c9b9a4" stroke="#8a7a66"/><text x="232" y="510" font-size="12" text-anchor="end">backrest</text>
<rect x="296" y="60" width="26" height="440" fill="#4f7fb0" stroke="#2f4f6f"/><text x="330" y="78" font-size="12">spine (2 printed parts)</text>
<line x1="290" y1="300" x2="300" y2="300" stroke="#000" stroke-width="3"/><line x1="290" y1="360" x2="300" y2="360" stroke="#000" stroke-width="3"/>
<text x="330" y="300" font-size="12">upper bolts: pull ~290 N each</text><text x="330" y="360" font-size="12">lower bolts: locate</text>
<line x1="345" y1="470" x2="300" y2="470" stroke="#1b4f7a" stroke-width="3" marker-end="url(#ab)"/><text x="350" y="474" font-size="12">bottom presses on backrest (compression)</text>
<rect x="288" y="180" width="42" height="64" rx="6" fill="#2f6fb5" stroke="#1b4f7a"/><text x="338" y="200" font-size="12">holder: closed sleeve, 80 mm long</text>
<text x="338" y="216" font-size="12">twist taken by the sleeve ends (~470 N)</text>
<circle cx="282" cy="212" r="7" fill="#e0483b"/><text x="80" y="238" font-size="12" text-anchor="start">plunger: vertical only (~100 N)</text>
<line x1="282" y1="225" x2="282" y2="252" stroke="#c2410c" stroke-width="2" marker-end="url(#ah)"/>
<rect x="296" y="110" width="16" height="70" fill="#2f6fb5"/><rect x="170" y="100" width="130" height="20" fill="#2f6fb5"/>
<path d="M120,60 Q150,110 120,160 L135,160 Q165,110 135,60 z" fill="#2b2b2b"/><text x="40" y="52" font-size="12">foam-lined cradle on a printed neck</text>
<line x1="60" y1="110" x2="118" y2="110" stroke="#c2410c" stroke-width="4" marker-end="url(#ah)"/><text x="20" y="98" font-size="13" fill="#c2410c" font-weight="700">head knock 300 N</text>
<text x="20" y="300" font-size="12" fill="#555">Neck socket in the holder: 60 mm deep</text><text x="20" y="316" font-size="12" fill="#555">+ 1 bolt so it can't lift out</text>
</svg></div><div class="card"><table><thead><tr><th>Where</th><th>Load</th><th>Taken by</th><th>Check</th></tr></thead><tbody>
<tr><td>Cradle → neck → holder</td><td>~38 Nm tipping</td><td>neck in a 60 mm socket; holder sleeve 80 mm long</td><td>~470 N bearing at the sleeve ends: low stress</td></tr>
<tr><td>Sideways knock 150 N</td><td>~19 Nm twist</td><td>flat sides of the 50 mm spine</td><td>~370 N side bearing: low</td></tr>
<tr><td>Up/down (weight + bumps)</td><td>~100 N</td><td>index plunger pin (6 mm steel)</td><td>~3.5 MPa shear: tiny</td></tr>
<tr><td>Spine at the upper bolts</td><td>~79 Nm</td><td>spine 50×30 mm PETG</td><td>~11 MPa vs ~40: SF ~3.5</td></tr>
<tr><td>Bolts into the chair</td><td>~79 Nm</td><td>upper bolts pull + spine bottom presses (couple 136 mm)</td><td>~290 N per bolt, use 25 mm washers</td></tr>
</tbody></table><div class="cap">Hand estimates. The rule they lead to: the lock only stops sliding; every bending and twisting load goes through long, snug printed guides and the bolted spine. Test before use: 300 N back, 150 N sideways, 100 N down, no cracking, &lt;3 mm movement.</div></div></div>
<h2>Bought parts: shopping list with AliExpress links</h2>
<p>Links to see what each part looks like. Listings change: check the size, thread and reviews before ordering. Each part has a search link in case the item link stops working.</p>
<div class="card"><table><thead><tr><th>Part</th><th>What to pick</th><th>Qty</th><th>~Price</th><th>Links</th></tr></thead><tbody>
<tr><td><b>Spring index plunger</b> (the height lock)</td><td>M10 thread, ~6 mm steel pin, pull knob. "Rest / return" type (the pin springs back into a hole by itself), not the self-locking type.</td><td>1</td><td>$1–4</td><td><a href="https://www.aliexpress.us/item/3256805646634182.html">knurled knob</a> · <a href="https://www.aliexpress.com/i/3256801561758841.html">plastic knob, M6–M16</a> · <a href="https://www.aliexpress.com/w/wholesale-index-plunger.html">search</a></td></tr>
<tr><td><b>Star knob bolt</b> (optional: swap the neck without tools)</td><td>M6 male thread, 32 mm head, about 30 mm long</td><td>1</td><td>~$1</td><td><a href="https://www.aliexpress.us/item/3256812187461923.html">8-pack M6, 32 mm head</a> · <a href="https://www.aliexpress.us/item/2255800744494219.html">5-pack M6</a> · <a href="https://www.aliexpress.com/w/wholesale-m6-knobs.html">search</a></td></tr>
<tr><td><b>Large washers</b> (spread the bolt load on the backrest)</td><td>M5 × 25 mm OD, DIN 9021, stainless</td><td>4</td><td>~$2/pack</td><td><a href="https://www.aliexpress.us/item/3256806596749952.html">304, M5×25×1.5</a> · <a href="https://www.aliexpress.us/item/3256802793770736.html">DIN 9021 packs</a> · <a href="https://www.aliexpress.com/w/wholesale-fender-washer-large.html">search</a></td></tr>
<tr><td><b>EVA foam</b> (cradle liner)</td><td>10 mm, black</td><td>1 sheet</td><td>$1–4</td><td><a href="https://www.aliexpress.us/item/3256802429902925.html">35×100 cm sheet</a> · <a href="https://www.aliexpress.us/item/3256804584961511.html">4 × 10″ squares</a></td></tr>
<tr><td><b>Self-adhesive hook-and-loop</b> (foam comes off for washing)</td><td>25 mm, black</td><td>1 m</td><td>$1–3</td><td><a href="https://www.aliexpress.us/item/3256806493847507.html">black 1/3/5 m</a> · <a href="https://www.aliexpress.us/item/3256807384922345.html">20–50 mm rolls</a></td></tr>
<tr><td><b>Neoprene</b> (option D sling only)</td><td>3 mm, fabric both sides</td><td>small piece</td><td>a few $</td><td><a href="https://www.aliexpress.us/item/2255799845057567.html">3 mm SBR</a> · <a href="https://www.aliexpress.com/w/wholesale-neoprene-fabric.html">search</a></td></tr>
<tr><td>Bolts</td><td>4× M5 (chair), 2× M6 + nuts (spine joint)</td><td></td><td></td><td>hardware store / kit stock</td></tr>
</tbody></table></div>
<h2>Round 1 mock-ups (superseded by the options above)</h2>
<p>Each option on the actual GbG_chair_forth model with a seated 5-year-old (large) and, in the last image, a 2-year-old (small) whose head sits 35 mm forward. Simple shapes, to show size and placement, not final parts. Blue = printed, grey = PVC, black = foam, purple = fabric.</p>
<div class="card" style="margin:10px 0"><h3>R1b: printed spine + pinned pad holder + foam-lined cradle (recommended)</h3>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">
<img src="img/mock_R1b_front.png" style="width:100%"><img src="img/mock_R1b_rear.png" style="width:100%"><img src="img/mock_R1b_side.png" style="width:100%"><img src="img/mock_R1b_small_rear.png" style="width:100%"></div>
<div class="cap">Front 3/4 · rear 3/4 · side · small child. The spine (44×25 mm, holes printed in) bolts to the backrest's two hole rows and runs down low; the pad holder locks with a spring index plunger; a serrated joint sets the tilt.</div></div><div class="card" style="margin:10px 0"><h3>R2: two PVC posts (demoted)</h3>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">
<img src="img/mock_R2_front.png" style="width:100%"><img src="img/mock_R2_rear.png" style="width:100%"><img src="img/mock_R2_side.png" style="width:100%"><img src="img/mock_R2_small_rear.png" style="width:100%"></div>
<div class="cap">Works, but the posts stand up behind the child, and height needs holes drilled in the PVC (not repeatable, weakens the pipe). Kept only for comparison.</div></div><div class="card" style="margin:10px 0"><h3>R3: fixed printed shell, sized</h3>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">
<img src="img/mock_R3_front.png" style="width:100%"><img src="img/mock_R3_rear.png" style="width:100%"><img src="img/mock_R3_side.png" style="width:100%"><img src="img/mock_R3_small_rear.png" style="width:100%"></div>
<div class="cap">No moving parts at all, but no height adjustment: one size per age band.</div></div><div class="card" style="margin:10px 0"><h3>Soft sling: printed frame + fabric hammock on the R1b spine</h3>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">
<img src="img/mock_SOFT_front.png" style="width:100%"><img src="img/mock_SOFT_rear.png" style="width:100%"><img src="img/mock_SOFT_side.png" style="width:100%"><img src="img/mock_SOFT_small_rear.png" style="width:100%"></div>
<div class="cap">A 'soft head holder': the head sinks into a stretched fabric sling (neoprene/mesh) held by a printed frame. Gentle, washable, gives slightly on bumps. Nothing around the neck or forehead.</div></div>
<h2>Mechanism study: what locks safely when the head bumps in a moving car</h2>
<p>Design load: a 2.5–3.5 kg head knocking back in a bump, roughly <b>200–300 N</b> on the pad, ~20–30 Nm at a joint 100 mm away (estimate). Rule: <b>no friction-only joint in the load path</b> — every adjustment locks with a pin, teeth or holes; the foam does the softening.</p>
<div class="card"><table><thead><tr><th>Mechanism</th><th>Locks by</th><th>Holds a head bump</th><th>Print / build</th><th>Cost</th><th>Verdict</th></tr></thead><tbody>
<tr><td>Printed holes + <b>spring index plunger</b> (AliExpress M10/M12, pull-knob)</td><td>steel pin in a hole</td><td>Yes: a 6 mm steel pin takes several kN; PETG around a hole ~3 MPa at 300 N</td><td>Holes printed in = identical every time; plunger screws into a printed nut pocket</td><td>~$2–4</td><td><b>Height lock (recommended)</b>, one-handed</td></tr>
<tr><td>Printed holes + loose clevis / ball-lock pin on a lanyard</td><td>pin</td><td>Yes</td><td>Easy</td><td>~$1–3</td><td>Fallback if no plunger</td></tr>
<tr><td>Printed <b>serrated (rosette) joint</b> + M6 bolt and knob</td><td>interlocking teeth</td><td>Yes (teeth can't slip while the bolt is tight)</td><td>Easy to print, steps of ~10–15°</td><td>bolt + knob</td><td><b>Tilt adjustment (recommended)</b></td></tr>
<tr><td>Printed dovetail / T-rail with carriage</td><td>guide only</td><td>Stops wobble, not sliding</td><td>Easy; tune fit once</td><td>0</td><td>Guide for the pad holder (with plunger)</td></tr>
<tr><td>Knob clamping in a slot (like Testa)</td><td>friction</td><td>Can creep under repeated bumps</td><td>Easy</td><td>knob</td><td>Not as the main lock</td></tr>
<tr><td>Ball joint: printed, or metal (RAM-type, ~$20–60)</td><td>friction</td><td>Risky: no rated hold for this torque; printed ones creep</td><td>Printed needs a metal clamp</td><td>$0–60</td><td>No</td></tr>
<tr><td>PVC post + printed clamp collar / cam lever</td><td>friction</td><td>Slides on smooth PVC</td><td>Easy</td><td>low</td><td>No</td></tr>
<tr><td>PVC post with drilled holes + pin</td><td>pin</td><td>Yes, but the holes weaken the pipe</td><td>Hand drilling is not repeatable between chapters</td><td>low</td><td>No</td></tr>
<tr><td>Spring ratchet / latch</td><td>pawl</td><td>Yes</td><td>More parts; printed springs fatigue</td><td>low</td><td>Maybe later</td></tr>
</tbody></table>
<div class="cap">Where PVC fits best: fixed straight members joined by printed fittings (how the kit already uses it), and the short side stub for the head-button mount later. Sliding/adjusting parts work better fully printed, with holes and teeth made by the printer.</div></div>
<h2>Sketch phase: 10 concepts</h2>
<div class="grid">{''.join(cards)}</div>
<h2>Scoring</h2>
<div class="card"><table><thead><tr><th></th><th>Concept</th>{head}<th>Total</th><th>Note</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
<div class="cap">1–5 per criterion, my judgement from the research and the load estimate. A chair change costs −3. Max 75.</div></div>
<h2>Redesign phase: top 3</h2>
<p>The best-scoring ideas combine: the rail (D) with tri-pad wings (E), head-switch sockets (J) and quick removal (I) becomes <b>R1</b>; the PVC posts (B) become <b>R2</b>; the fixed shell (A) stays as the simple option <b>R3</b>.</p>
<p><b>R1b</b> is R1 updated with the ideas from the Testa headrest (long low spine, wrap-around cradle, tilt), keeping our pin lock and bolt-on mount.</p>
{''.join(refined)}
<h2>Recommendation</h2>
<p><b>R1b</b> (R1 updated with the Testa ideas) is the recommendation. <b>R1 (rail headrest)</b> scores best on the two things that matter most: it is the most stable (bolted at both hole rows, positive pin lock) and fully reproducible from a printer plus a few bolts and a pin. <b>R2</b> is the closest to the existing kit (PVC) and worth keeping as the alternative. <b>R3</b> is a good no-adjustment fallback for a single child.</p>
<p>Before CAD: confirm what the backrest's two hole rows are used for today, and check the space above and behind the chair in the car (roll bar, body).</p>
</main></body></html>"""

if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w").write(page())
    print({k: score(k) for k in SCORES})
    print(os.path.abspath(OUT))
