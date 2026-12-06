import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import headrest_P3_button as B, headrest_E4_geom as G
from manifold3d import Manifold as M
from zrender import ZScene as Scene
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "addons", "headrest", "P3_button", "img"); os.makedirs(OUT, exist_ok=True)
T = G.tris
C = dict(pad="#4a90d9", mount="#f08a24", pvc="#f2b632", steel="#9aa0a6", foam="#3a3f47")
OPEN = dict(A=B.A_open, B=lambda m: m.translate([0, 22, 0]), C=B.C_open)
TITLE = dict(A="A  Hinge hook: hook onto the bar, swing in, click", B="B  Triangle pocket: push in, click", C="C  Rim saddle: hang on the top edge, swing down, click")
def foam():
    return B.rr(-46, 46, -B.SH - 12, -B.SH, -30, 50, 3.0)
def go():
    half = M.cube([200, 300, 300], True).translate([-100, 0, 0])
    for k, (fp, fm, sz) in B.OPTIONS.items():
        p, m = fp(), fm()
        s = Scene(); s.add(T(p), C["pad"]); s.add(T(OPEN[k](m)), C["mount"])
        s.render(os.path.join(OUT, f"{k}_1_engage.png"), az=55, el=22, size=(4.2, 4.2), dpi=110, focus=((0, 10, 14), 62), title=f"{k}: step 1")
        s = Scene(); s.add(T(p), C["pad"]); s.add(T(m), C["mount"]); s.add(T(B.pvc()), C["pvc"]); s.add(T(B.screw(sz)), C["steel"])
        s.render(os.path.join(OUT, f"{k}_2_done.png"), az=55, el=22, size=(4.2, 4.2), dpi=110, focus=((-8, 10, 14), 66), title=f"{k}: clicked + 1 M3 from inside")
        s = Scene(); s.add(T(p ^ half), C["pad"]); s.add(T(m ^ half), C["mount"]); s.add(T(B.screw(sz) ^ half), C["steel"]); s.add(T(foam() ^ half), C["foam"], 0.5)
        s.render(os.path.join(OUT, f"{k}_3_section.png"), az=0.01, el=0.01, size=(4.2, 4.2), dpi=110, focus=((0, 2, 14), 50), title=f"{k}: section (head side left, foam dark)")
if __name__ == "__main__":
    go(); print("ok")
