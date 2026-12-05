import os, sys, math, glob, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E7_joint as J, headrest_E4_geom as G, headrest_E3_geom as E
import headrest_E4_render as R4
from manifold3d import Manifold as M
from zrender import ZScene as Scene
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "addons", "headrest", "E_v07_joint", "img"); os.makedirs(OUT, exist_ok=True)
C = R4.C; T = G.tris; lc = R4.lc
n0, H0 = 0, 50
def tb_only(s, alpha=1.0):
    s.add(T(R4._TB.setdefault("tb", G.top_back_receiver())), C["chair"], alpha); return s
def plane_cut(m, n, H, below=True, z=J.SCR_Z):
    zc, cy = G.frame(n, H)
    b = M.cube([600, 600, 600], True).translate([0, 0, zc + z + (-300 if below else 300)])
    return m ^ G.recline(b)
def half(m, keep_pos=True):
    return m ^ M.cube([300, 1200, 1200], True).translate([150 if keep_pos else -150, 0, 0])

def exploded():
    s = tb_only(Scene()); A = J.assembly(n0, H0)
    up = G.recline_pts([0, 0, 0])  # noqa
    cr = A["cradle"].translate([0, 0, 75]); s.add(T(cr), C["cradle"])
    s.add(T(A["mast"]), C["mast"]); s.add(T(G.cross_bolts()), C["steel"])
    s.add(T(J.screws(n0, H0).translate([0, -70, 75])), C["steel"])
    nuts = J.screws(n0, H0).translate([0, 0, 40]) ^ M.cube([400, 60, 400], True).translate([0, 175, 400]); s.add(T(nuts), C["steel"])
    zc, cy = G.frame(n0, H0)
    labels = [((0, 170, zc + 75 - 25), "CHANNEL in the cradle back:\nopen at the back and bottom, closed on top;\nside lips hook the tenon edges", (-300, 70)),
              ((0, 168, zc - 12), "TENON = top of the mast,\ncurved like the head (±32°, 120 mm wide)", (50, 40)),
              ((0, 172, zc + 22), "3 M3 nuts drop into slots\nin the tenon top", (60, -10)),
              ((0, 90, zc + 50), "3 M3x16 countersunk from inside\nthe cradle, under the foam", (-300, -40))]
    s.render(os.path.join(OUT, "J_exploded.png"), az=140, el=18, size=(7.0, 7.4), dpi=115, labels=labels, focus=((0, 140, zc + 25), 150),
             title="Slide the cradle DOWN over the tenon, 3 screws from inside")
def assembled():
    for nm, az, el in (("rear", 150, 16), ("front", -40, 14)):
        s = tb_only(Scene()); A = J.assembly(n0, H0)
        for k in ("mast", "cradle", "rods"): s.add(T(A[k]), C[k])
        if nm == "front": s.add(T(A["foam"]), C["foam"])
        s.add(T(G.cross_bolts()), C["steel"])
        zc, cy = G.frame(n0, H0)
        s.render(os.path.join(OUT, f"J_assembled_{nm}.png"), az=az, el=el, size=(5.2, 5.6), dpi=115, focus=((0, 120, zc - 20), 125))
def compare():
    zc, cy = G.frame(n0, H0)
    for tag, mod in (("v041", G), ("new", J)):
        s = tb_only(Scene())
        s.add(T(mod.mast(n0, H0)), C["mast"]); s.add(T(mod.cradle(n0, H0)), C["cradle"]); s.add(T(G.cross_bolts()), C["steel"])
        if mod is G: s.add(T(G.yoke_bolts(n0, H0)), C["steel"])
        s.render(os.path.join(OUT, f"J_cmp_{tag}.png"), az=165, el=12, size=(4.6, 5.0), dpi=115, focus=((0, 130, zc - 25), 115),
                 title="v0.4.1: yoke bolted on" if mod is G else "Step 1b: tenon inlaid, flush")
LC = dict(C, cradle="#a9cdf0")     # light cradle so the tenon reads in the cuts
def section_side():
    for n, nm in ((0, "R0"), (45, "R45")):
        s = Scene(); zc, cy = G.frame(n, H0); E_ = 1.28
        s.add(T(half(R4._TB.setdefault("tb", G.top_back_receiver()), False)), C["chair"])
        A = J.assembly(n, H0)
        for k in ("mast", "cradle", "foam", "rods"): s.add(T(half(A[k], False)), LC[k])
        s.add(T(half(J.screws(n, H0), False)), C["steel"])
        P = lambda r, z: tuple(G.recline_pts([0, cy + E_ * r, zc + z]))
        labels = [(P(88.5, -30), "5 mm shell = front wall\nof the pocket (head side)", (-250, 40)), (P(97, 2), "top cap of the channel:\nhead weight rests on the tenon", (60, 50)),
                  (P(97, -22), "M3x16 countersunk + nut\n(nut dropped in its slot)", (70, 10)), (P(97, -58), "tenon root shoulder:\ncradle bottom sits on it;\nweb + side braces join here", (60, -30)),
                  (P(96.5, -6), "tenon back face IS the outer surface:\nflush with the channel walls", (40, -95))]
        s.render(os.path.join(OUT, f"J_section_{nm}.png"), az=0.01, el=0.01, size=(6.0, 5.6), dpi=115, focus=(P(96, -25), 80), labels=labels,
                 title=f"Section on the centre line, reach {'+' if n > 0 else ''}{n} (dark = mast, light = cradle)")
def section_top():
    s = Scene(); A = J.assembly(n0, H0); zc, cy = G.frame(n0, H0)
    for k in ("mast", "cradle", "foam"): s.add(T(plane_cut(A[k], n0, H0)), LC[k])
    s.add(T(plane_cut(J.screws(n0, H0), n0, H0, z=J.SCR_Z + 3.5)), C["steel"])
    s.render(os.path.join(OUT, "J_section_top.png"), az=180, el=89.5, size=(6.4, 4.6), dpi=115, focus=((0, cy + 60, zc), 135),
             title="Cut at the screw line, seen from above (dark = tenon, light = cradle)")
if __name__ == "__main__":
    for w in sys.argv[1:]: globals()[w](); print("ok", w)
