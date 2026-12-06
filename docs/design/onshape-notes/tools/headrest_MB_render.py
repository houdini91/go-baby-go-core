import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_MB_base as B, headrest_M_mast as MM, headrest_M_render as MR, headrest_E4_geom as G, headrest_SW_mount as W
from zrender import ZScene as Scene
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "MB_base", "img"); os.makedirs(OUT, exist_ok=True)
T, R, C = G.tris, G.recline, MR.C
NAMES = dict(B1="B1 Spine", B2="B2 Roll", B3="B3 Tongue (no chair reprint)")
def scene(b, H, window=True, ghost=False, apart=False, foam=True, pad=True, btn=False):
    s = Scene(); ct = MR.chair_tris(); s.add(ct["other"], C["chair"])
    s.add(T(R(B.chair(b))), C["chair"], 0.35 if ghost else 1.0)
    off = ([0, 30, 25] if b == "B3" else [0, 0, 70]) if apart else [0, 0, 0]
    m = B.mast(b, 0, H, window).translate(off)
    if pad:
        s.add(T(R(MM.pad(0, H).translate(off))), C["pad"], 0.3 if ghost else 1.0)
        if foam: s.add(T(R(MM.foam(0, H).translate(off))), C["foam"])
    s.add(T(R(m)), "#2f6fb5" if apart else C["pad"], 0.45 if ghost else 1.0)
    if ghost or apart:
        s.add(T(R(B.rods(b, 0, H).translate(off))), C["carbon"]); s.add(T(R(B.bolts(b))), C["steel"])
    if btn:
        zc, cy = MM.frame(0, H)
        s.add(T(R(W.mount("W1", 20.0, 1).translate([0, cy, zc]))), C["mount"]); s.add(T(R(W.pvc("W1", 20.0, 1, 100).translate([0, cy, zc]))), C["pvc"])
    return s
def j(dz=-10, y=150): return tuple(G.recline_pts([0, y, MM.TOP + dz]))
def views(b):
    o = lambda nm: os.path.join(OUT, f"{b}_{nm}.png")
    scene(b, 100, btn=True).render(o("hero"), az=130, el=14, size=(4.6, 6.0), dpi=115, focus=(MR.focus(100, -90), 240), title=f"{NAMES[b]}, long neck (H100)")
    scene(b, 100).render(o("back"), az=90, el=10, size=(4.6, 4.6), dpi=115, focus=(j(-15), 110), title="straight from behind")
    scene(b, 100).render(o("corner"), az=140, el=18, size=(4.6, 4.6), dpi=115, focus=(j(-15), 110), title="back corner")
    scene(b, 100).render(o("under"), az=125, el=-28, size=(4.6, 4.6), dpi=115, focus=(j(-15), 100), title="from underneath")
    scene(b, 100).render(o("side"), az=0.01, el=4, size=(4.6, 4.6), dpi=115, focus=(j(-15, 140), 110), title="side")
    scene(b, 100, ghost=True, pad=False).render(o("ghost"), az=135, el=12, size=(4.6, 4.6), dpi=115, focus=(j(-15), 120), title="see-through: socket, rods, bolts")
    scene(b, 100, apart=True, pad=False).render(o("apart"), az=135, el=16, size=(4.6, 4.6), dpi=115, focus=(j(15), 140), title="mast lifted off")
    scene(b, 50).render(o("H50"), az=130, el=14, size=(4.0, 5.0), dpi=110, focus=(MR.focus(50, -70), 200), title="H50 (no window: too short)")
if __name__ == "__main__":
    for b in sys.argv[1:]: views(b); print("ok", b, flush=True)
