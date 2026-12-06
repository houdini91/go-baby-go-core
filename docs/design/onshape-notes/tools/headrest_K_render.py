import os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_K_options as K, headrest_E4_geom as G
from manifold3d import Manifold as M
from zrender import ZScene as Scene
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "K_options", "img"); os.makedirs(OUT, exist_ok=True)
T = G.tris
C = dict(pad="#4a90d9", mast="#59626d", steel="#c9ced4", foam="#3a3f47", rod="#111111")
LP = "#a9cdf0"
def slab(m): return m ^ M.cube([10, 1200, 1200], True).translate([-5 + 16, 0, 0])     # 10 mm slab through the right rod (x 11..21)
def pose(k, p, apart):
    if not apart: return p
    return K.K3_apart(p) if k == "K3" else p.translate(list(K.OPT[k][3]))
def scene(k, apart=False, foam=False, cut=False, ghost=False, rods=False, screws=True):
    fp, fm, fs, _ = K.OPT[k]; s = Scene()
    p, m, sc = pose(k, fp(), apart), fm(), fs()
    if apart: sc = sc.translate([0, -40, 0]) if k == "K1" else (sc.translate([0, 0, -25]) if k == "K3" else sc.translate([0, 0, 0]).translate([0, -10, 0]))
    if apart and k == "K2":
        sc = M.batch_boolean([sc ^ M.cube([200, 400, 400], True).translate([100, 0, 0]).translate([0, 0, 0]), sc ^ M.cube([200, 400, 400], True).translate([-100, 0, 0])], 0)
    f = pose(k, K.foam(), apart)
    parts = [(p, LP if (cut or ghost) else C["pad"], 0.22 if ghost else 1.0), (m, C["mast"], 0.4 if ghost else 1.0)]
    if screws: parts.append((sc, C["steel"], 1.0))
    if rods or cut or ghost: parts.append((K.rods(), C["rod"], 1.0))
    if foam: parts.append((f, C["foam"], 1.0))
    for part, col, al in parts:
        q = slab(part) if cut else part
        if not q.is_empty(): s.add(T(q), col, al)
    return s
NAMES = dict(K1="K1: slide down, 3 screws from inside", K2="K2: slide down, tapered wedge, 2 side screws", K3="K3: hidden hinge on top, 2 screws from below")
F = ((0, 95, -20), 135)
def views(k):
    nm = NAMES[k]; R = lambda f, **kw: os.path.join(OUT, f"{k}_{f}.png")
    scene(k).render(R("on_rear"), az=150, el=22, size=(4.6, 4.4), dpi=115, focus=F, title=f"{nm}")
    scene(k).render(R("on_seam"), az=160, el=4, size=(4.6, 4.4), dpi=115, focus=((0, 110, -45), 100), title="bottom edge from behind: one line")
    scene(k, apart=True).render(R("off_rear"), az=150, el=22, size=(4.6, 4.4), dpi=115, focus=((0, 90, -5), 150),
                                title="hanging on the knuckle, before the swing" if k == "K3" else "apart, from behind")
    scene(k, apart=True).render(R("off_low"), az=125, el=-22, size=(4.6, 4.4), dpi=115, focus=((0, 90, -5), 150), title="apart, from below")
    scene(k).render(R("on_bottom"), az=180, el=-89.5, size=(4.6, 4.0), dpi=115, focus=((0, 50, -52), 140), title="connected, from underneath")
    scene(k, foam=True).render(R("on_side"), az=0.01, el=5, size=(4.6, 4.4), dpi=115, focus=((0, 70, -15), 135), title="connected, side")
    scene(k, ghost=True, screws=True).render(R("on_ghost"), az=150, el=14, size=(4.6, 4.4), dpi=115, focus=((0, 105, -30), 105), title="see-through: mast, tenon, 2 carbon rods")
    scene(k, cut=True).render(R("on_cut"), az=0.01, el=0.01, size=(4.6, 4.4), dpi=115, focus=((0, 95, -30), 75), title="slice through a rod (light = pad, dark = mast)")
if __name__ == "__main__":
    for k in sys.argv[1:]: views(k); print("ok", k)
