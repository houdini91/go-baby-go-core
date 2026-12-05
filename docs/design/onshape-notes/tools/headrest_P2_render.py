import os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_P2_pad as P, headrest_E4_geom as G, headrest_E3_geom as E
from manifold3d import Manifold as M
from zrender import ZScene as Scene
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "addons", "headrest", "P2_pad", "img"); os.makedirs(OUT, exist_ok=True)
T = G.tris
C = dict(pad="#4a90d9", foam="#3a3f47", head="#e8c4a8", ear="#c2410c", clip="#f08a24", button="#f2b632")
def base(s, foam=True):
    s.add(T(P.pad_local()), C["pad"])
    if foam: s.add(T(P.foam_local()), C["foam"])
def ears(s, k):
    for e in P.ear_points(k): s.add(T(M.sphere(4, 16).translate(list(e))), C["ear"])
def hero():
    for k in ("big", "small"):
        s = Scene(); base(s); s.add(T(P.head(k)), C["head"], 0.3); ears(s, k)
        s.render(os.path.join(OUT, f"P2_hero_{k}.png"), az=-60, el=34, size=(4.8, 4.6), dpi=115, focus=((0, 40, 0), 125),
                 title=f"{'5 y (P95)' if k == 'big' else '2 y (P5)'} head")
    s = Scene(); base(s)
    s.render(os.path.join(OUT, "P2_front.png"), az=-90, el=8, size=(5.4, 4.2), dpi=115, focus=((0, 60, 0), 115), title="From the child's seat")
    s = Scene(); base(s, False)
    s.render(os.path.join(OUT, "P2_rear.png"), az=140, el=18, size=(5.0, 4.4), dpi=115, focus=((0, 70, 0), 115), title="Rear: one shell, button slot on the wing")
def side():
    s = Scene(); base(s); s.add(T(P.head("big")), C["head"], 0.3); ears(s, "big")
    s.render(os.path.join(OUT, "P2_side.png"), az=0.01, el=4, size=(5.0, 4.8), dpi=115, focus=((40, 40, 5), 110), title="Side: behind-ear band, temple wing above the ear")
def section():
    s = Scene(); half = M.cube([300, 600, 600], True).translate([-150, 0, 0])
    s.add(T(P.pad_local() ^ half), C["pad"]); s.add(T(P.foam_local() ^ half), C["foam"]); s.add(T(P.head("big") ^ half), C["head"], 0.22)
    s.render(os.path.join(OUT, "P2_section.png"), az=0.01, el=0.01, size=(4.8, 4.8), dpi=115, focus=((0, 85, 0), 80), title="Centre line: roll under the skull, top leans back")
def plan():
    for zc, tag in ((-20, "neck"), (38, "temple")):
        s = Scene(); cut = M.cube([400, 400, 400], True).translate([0, 0, zc - 200])
        s.add(T(P.pad_local() ^ cut), C["pad"]); s.add(T(P.foam_local() ^ cut), C["foam"])
        def ov(ax, Pj, zc=zc):
            for k, col in (("big", "#c2410c"), ("small", "#7c3aed")):
                b, l, z0 = P.HEADS[k]; yb = P.ELL * (P.R - P.FOAM) - 2.0
                f = max(0.0, 1 - ((zc - z0) / (b / 2 * 1.05)) ** 2) ** 0.5
                t = np.linspace(0, 2 * np.pi, 200); pts = [Pj((f * b / 2 * math.cos(a), yb - l / 2 + f * l / 2 * math.sin(a), zc)) for a in t]
                ax.plot([p[0] for p in pts], [p[1] for p in pts], color=col, lw=1.4)
        s.render(os.path.join(OUT, f"P2_plan_{tag}.png"), az=180, el=89.5, size=(4.6, 4.6), dpi=115, focus=((0, 20, zc), 120), overlay=ov,
                 title=f"Top view cut at {'temple' if tag == 'temple' else 'upper-neck'} height (z {zc:+d}); red 5 y, purple 2 y")
def strap():
    s = Scene(); base(s); s.add(T(P.head("big")), C["head"], 0.3)
    s.render(os.path.join(OUT, "P2_strap.png"), az=-35, el=20, size=(4.8, 4.6), dpi=115, focus=((40, 30, 15), 95), title="Forehead-strap slot in each temple wing (20 mm strap)")
def btn():
    s = Scene(); base(s); s.add(T(P.btn_mount(1)), C["button"]); s.add(T(P.btn_pvc(1)), "#9aa3ad"); s.add(T(P.btn_screw(1)), "#555")
    s.render(os.path.join(OUT, "P2_btn_rear.png"), az=150, el=20, size=(5.4, 4.6), dpi=115, focus=((0, 70, -5), 120),
             title="Button mount B: right side clicked in, left side empty pocket")
    s = Scene(); base(s); s.add(T(P.btn_mount(1)), C["button"]); s.add(T(P.btn_pvc(1)), "#9aa3ad"); s.add(T(P.head("big")), C["head"], 0.3)
    s.render(os.path.join(OUT, "P2_btn_side.png"), az=0.01, el=6, size=(5.0, 4.6), dpi=115, focus=((60, 50, 0), 110),
             title="Side: pocket under the strap slot, rod runs forward")
    s = Scene(); s.add(T(P.pad_local()), C["pad"])
    s.render(os.path.join(OUT, "P2_btn_pocket.png"), az=60, el=8, size=(4.6, 4.4), dpi=115, focus=((62, 62, 0), 45),
             title="Empty pocket (left in place when no button)")
if __name__ == "__main__":
    for w in sys.argv[1:]: globals()[w](); print("ok", w)
