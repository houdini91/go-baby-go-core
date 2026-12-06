import os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_F_flow as F, headrest_K_options as K, headrest_E4_geom as G, headrest_P2_pad as P
from manifold3d import Manifold as M
from zrender import ZScene as Scene
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "F_flow", "img"); os.makedirs(OUT, exist_ok=True)
T = G.tris
ONE, PADC, MASTC, FOAMC, STEEL, ROD = "#4a90d9", "#4a90d9", "#59626d", "#3a3f47", "#c9ced4", "#111111"
def parts(k):
    if k == "K2": return K.K2_pad(), K.K2_mast(), K.foam(), K.K2_screws()
    return F.pad(k), F.mast(), F.foam(k), F.screws()
def sc(k, one=True, foam=False, apart=False, btn=False, screws=False, ghost=False):
    p, m, f, s_ = parts(k); s = Scene()
    off = [0, 0, 70] if apart else [0, 0, 0]
    s.add(T(p.translate(off)), ONE if one else PADC, 0.25 if ghost else 1.0)
    s.add(T(m), ONE if one else MASTC, 0.45 if ghost else 1.0)
    if foam: s.add(T(f.translate(off)), FOAMC)
    if screws or ghost: s.add(T(s_), STEEL)
    if ghost: s.add(T(K.rods()), ROD)
    if btn and k != "K2":
        s.add(T(F.btn_mount(1).translate(off)), "#f2b632"); s.add(T(P.btn_pvc(1).translate([0, 0, 0]).translate(off) if False else M()), "#9aa3ad") if False else None
    return s
def views(k):
    o = lambda n: os.path.join(OUT, f"{k}_{n}.png")
    sc(k).render(o("rear34"), az=140, el=30, size=(4.6, 4.4), dpi=115, focus=((0, 95, -15), 130), title=f"{k}: from behind, one colour")
    sc(k).render(o("rear"), az=90, el=8, size=(4.6, 4.4), dpi=115, focus=((0, 95, -20), 125), title="straight from behind")
    sc(k).render(o("side"), az=0.01, el=6, size=(4.6, 4.4), dpi=115, focus=((0, 75, -20), 125), title="side")
    sc(k).render(o("top"), az=150, el=60, size=(4.6, 4.4), dpi=115, focus=((0, 90, -5), 125), title="from above and behind")
    sc(k, foam=True).render(o("front"), az=-125, el=14, size=(4.6, 4.4), dpi=115, focus=((0, 70, -15), 135), title="child's side, with foam")
    sc(k, one=False, screws=True).render(o("below"), az=150, el=-35, size=(4.6, 4.4), dpi=115, focus=((0, 95, -45), 95), title="from below: chin, column, the 2 lock screws")
    if k != "K2":
        sc(k, one=False, apart=True).render(o("apart"), az=140, el=22, size=(4.6, 4.4), dpi=115, focus=((0, 90, 0), 150), title="apart (dark = mast)")
        sc(k, ghost=True).render(o("ghost"), az=140, el=14, size=(4.6, 4.4), dpi=115, focus=((0, 100, -30), 105), title="see-through: tenon, rods, angled screws + nuts")
def outlines():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=115)
    def draw(cs, col, lab, lw=2.0, ls="-"):
        for poly in cs.to_polygons():
            p = np.asarray(poly); p = np.vstack([p, p[:1]]); ax.plot(np.degrees(p[:, 0] / F.R), p[:, 1], color=col, lw=lw, ls=ls, label=lab); lab = None
    draw(P.outline(), "#9aa3ad", "K2 / P2 today", 1.6, "--")
    draw(F.outline("F1"), "#2f6fb5", "F1 (today, smoothed + chin)")
    draw(F.outline("F2"), "#c2410c", "F2 / F3 (new flowing outline)")
    ax.set_xlabel("angle around the head (deg, 0 = centre back)"); ax.set_ylabel("height (mm)"); ax.set_aspect(1.0 / (F.R * math.pi / 180)); ax.grid(alpha=.25); ax.legend(loc="lower center", fontsize=8, ncol=3)
    ax.set_title("Pad outlines, unrolled (seen from behind)", fontsize=10); fig.tight_layout(); fig.savefig(os.path.join(OUT, "outlines.png"))
if __name__ == "__main__":
    for k in sys.argv[1:]:
        (outlines() if k == "outlines" else views(k)); print("ok", k)
