import os, sys, glob, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_M_mast as MM, headrest_E4_geom as G, headrest_SW_mount as W, headrest_F_flow as F
from manifold3d import Manifold as M
from zrender import ZScene as Scene
from mock3d import load_stl
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "M_mast", "img"); os.makedirs(OUT, exist_ok=True)
T = G.tris; R = G.recline
C = dict(pad="#4a90d9", foam="#3a3f47", chair="#c9b99c", carbon="#1b1b1b", steel="#c9ced4", pvc="#e8e8e8", mount="#4a90d9", head="#e8c4a8")
CH = "<scratchpad>/chairmesh/"
_CHAIR = {}
def chair_tris():
    if not _CHAIR:
        _CHAIR["other"] = np.concatenate([load_stl(f) for f in glob.glob(CH + "*.stl") if "top_back" not in f and "base" not in f and "arm" not in f])
        _CHAIR["tb"] = T(R(MM.receiver_chair()))
    return _CHAIR
def focus(H, dz=-40, n=0):
    zc, cy = MM.frame(n, H); p = G.recline_pts([0, cy + 110, zc + dz]); return tuple(p)
def scene(k, H, n=0, foam=True, chair=True, ghost=False, apart=False, btn=False, one=True):
    s = Scene(); m = MM.build(k, n, H)
    up = np.array([0, 0, 0.0])
    padoff = [0, 0, 55] if apart else [0, 0, 0]
    mastoff = [0, 0, 0]
    if chair:
        ct = chair_tris(); s.add(ct["other"], C["chair"]); s.add(ct["tb"], C["chair"])
    s.add(T(R(MM.pad(n, H).translate(padoff))), C["pad"], 0.3 if ghost else 1.0)
    if foam: s.add(T(R(MM.foam(n, H).translate(padoff))), C["foam"])
    if k == "M2":
        fp, hp = MM.m2_parts(n, H)
        hoff = [0, 0, 30] if apart else [0, 0, 0]
        s.add(T(R(hp.translate(hoff))), C["pad"] if one else "#2f6fb5", 0.35 if ghost else 1.0)
        s.add(T(R(fp)), C["pad"] if one else "#2f6fb5", 0.35 if ghost else 1.0)
        s.add(T(R(MM.tubes(n, H).translate([0, 0, 15] if apart else [0, 0, 0]))), C["carbon"])
    else:
        s.add(T(R(m)), C["pad"] if one else "#2f6fb5", 0.35 if ghost else 1.0)
        if ghost or apart: s.add(T(R(MM.rods(n, H))), C["carbon"])
    if ghost: s.add(T(R(MM.bolts() + MM.lock_screws(n, H))), C["steel"])
    if btn:
        zc, cy = MM.frame(n, H)
        mt = W.mount("W1", 20.0, 1).translate([0, cy, zc]); pv = W.pvc("W1", 20.0, 1, 100).translate([0, cy, zc])
        s.add(T(R(mt)), C["mount"]); s.add(T(R(pv)), C["pvc"])
    return s
NAMES = dict(M1="M1 Stem", M2="M2 Twin carbon posts", M3="M3 High back")
def views(k, H=50, only=None):
    o = lambda nm: os.path.join(OUT, f"{k}_{nm}.png")
    t = NAMES[k]
    scene(k, H, btn=True).render(o("hero"), az=128, el=16, size=(5.2, 5.6), dpi=115, focus=(focus(H, -55), 175), title=f"{t} (H{H}), from behind")
    scene(k, H).render(o("rear"), az=90, el=4, size=(4.4, 4.8), dpi=115, focus=(focus(H, -70), 150), title="straight from behind")
    scene(k, H).render(o("side"), az=0.01, el=4, size=(4.4, 4.8), dpi=115, focus=(focus(H, -70, ), 150), title="side")
    zc, cy = MM.frame(0, H); j = tuple(G.recline_pts([0, 150, MM.TOP - 10]))
    scene(k, H).render(o("low"), az=145, el=8, size=(4.4, 4.8), dpi=115, focus=(j, 95), title="where it meets the chair")
    scene(k, H).render(o("under"), az=120, el=-30, size=(4.4, 4.8), dpi=115, focus=(j, 95), title="from underneath: no ledges in the air")
    scene(k, H, foam=False, ghost=True, chair=False).render(o("ghost"), az=125, el=12, size=(4.4, 4.8), dpi=115, focus=(focus(H, -90), 140), title="see-through: carbon, bolts, screws")
    scene(k, H, apart=True, one=False).render(o("apart"), az=130, el=18, size=(4.4, 4.8), dpi=115, focus=(focus(H, -50), 185), title="apart")
def long(k, H=100):
    import headrest_P1_pad as P1
    o = lambda nm: os.path.join(OUT, f"{k}_long_{nm}.png")
    def sc(head=False):
        s_ = scene(k, H, btn=True)
        if head:
            zc, cy = MM.frame(0, H); s_.add(T(R(P1.head("big").translate([0, cy, zc]))), C["head"], 0.35)
        return s_
    sc().render(o("rear34"), az=130, el=14, size=(4.8, 6.2), dpi=115, focus=(focus(H, -90), 240), title=f"{NAMES[k]}: long neck (H{H})")
    sc().render(o("side"), az=0.01, el=4, size=(4.0, 6.2), dpi=115, focus=(focus(H, -110), 250), title="side")
    sc(True).render(o("child"), az=-140, el=12, size=(4.8, 6.2), dpi=115, focus=(focus(H, -90), 260), title="with a 5-year-old head, from the front corner")
def heights(k):
    for H in (0, 50, 100):
        if MM.build(k, 0, H) is None: continue
        scene(k, H).render(os.path.join(OUT, f"{k}_H{H}.png"), az=120, el=10, size=(3.3, 4.6), dpi=110, focus=(focus(50, -60), 175), title=f"H{H}")
if __name__ == "__main__":
    for a in sys.argv[1:]:
        k, _, what = a.partition(":")
        {"H": heights, "L": long}.get(what, views)(k); print("ok", a, flush=True)
