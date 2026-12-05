import os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_J_options as O, headrest_E4_geom as G
from manifold3d import Manifold as M
from zrender import ZScene as Scene
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "J_options", "img"); os.makedirs(OUT, exist_ok=True)
T = G.tris
C = dict(pad="#4a90d9", mast="#59626d", steel="#9aa3ad", foam="#3a3f47", head="#e8c4a8")
LC = dict(C, pad="#a9cdf0")
NAMES = dict(A="A: curved tenon in a channel", B="B: hang-on hinge + tilt", C="C: tapered dovetail")
def half(m): return m ^ M.cube([10, 1200, 1200], True).translate([-5, 0, 0])      # 10 mm slab on the centre line: reads as a profile
def scene(k, apart=False, foam=False, cut=False, tilt=0.0, light=False):
    fp, fm, fs, off = O.OPT[k]; s = Scene()
    p, m, sc = fp(), fm(), fs()
    if k == "B" and tilt: p = O._rot_yz(p, tilt)
    if apart: p = p.translate(list(off))
    f = O.foam().translate(list(off)) if apart else O.foam()
    if k == "B" and tilt: f = O._rot_yz(O.foam(), tilt)
    cc = LC if (cut or light) else C
    for part, col in ((p, cc["pad"]), (m, C["mast"]), (sc, C["steel"])) + (((f, C["foam"]),) if foam else ()):
        if apart and part is sc and k != "B": part = part.translate([0, -45, 0]) if k == "C" else part.translate([0, -60, 20])
        if apart and part is sc and k == "B": part = part.translate([-25, 0, 0])
        s.add(T(half(part) if cut else part), col)
    return s
F = ((0, 95, -20), 135)
def views(k):
    nm = NAMES[k]
    scene(k).render(os.path.join(OUT, f"{k}_on_rear.png"), az=150, el=22, size=(4.6, 4.4), dpi=115, focus=F, title=f"{nm}: connected, from behind")
    scene(k, apart=True).render(os.path.join(OUT, f"{k}_off_rear.png"), az=150, el=22, size=(4.6, 4.4), dpi=115, focus=((0, 90, -5), 150), title="apart, from behind")
    scene(k, apart=True).render(os.path.join(OUT, f"{k}_off_low.png"), az=125, el=-22, size=(4.6, 4.4), dpi=115, focus=((0, 90, -5), 150), title="apart, from below")
    scene(k, foam=True).render(os.path.join(OUT, f"{k}_on_side.png"), az=0.01, el=5, size=(4.6, 4.4), dpi=115, focus=((0, 70, -15), 135), title="connected, side")
    scene(k, cut=True).render(os.path.join(OUT, f"{k}_on_cut.png"), az=0.01, el=0.01, size=(4.6, 4.4), dpi=115, focus=((0, 100, -25), 80), title="centre-line cut (light = pad, dark = mast)")
    scene(k, foam=True).render(os.path.join(OUT, f"{k}_on_front.png"), az=-125, el=14, size=(4.6, 4.4), dpi=115, focus=((0, 70, -15), 135), title="connected, child's side")
    if k == "B":
        for a in (O.TILT[0], O.TILT[1]):
            scene(k, cut=True, tilt=a).render(os.path.join(OUT, f"B_tilt_{'m' if a < 0 else 'p'}{abs(int(a))}.png"), az=0.01, el=0.01, size=(4.6, 4.4), dpi=115,
                                                         focus=((0, 90, -15), 95), title=f"tilt {a:+.0f}° ({'top forward' if a > 0 else 'top back'})")
def cuts():
    for k in "ABC":
        scene(k, cut=True).render(os.path.join(OUT, f"{k}_on_cut.png"), az=0.01, el=0.01, size=(4.6, 4.4), dpi=115, focus=((0, 95, -25), 72), title="centre-line cut (light = pad, dark = mast)")
    for a in (O.TILT[0], O.TILT[1]):
        scene("B", cut=True, tilt=a).render(os.path.join(OUT, f"B_tilt_{'m' if a < 0 else 'p'}{abs(int(a))}.png"), az=0.01, el=0.01, size=(4.6, 4.4), dpi=115,
                                             focus=((0, 90, -15), 95), title=f"tilt {a:+.0f}° ({'top forward' if a > 0 else 'top back'})")
if __name__ == "__main__":
    for k in sys.argv[1:]: (cuts() if k == "cuts" else views(k)); print("ok", k)
