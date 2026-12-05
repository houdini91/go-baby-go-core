import os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E3_geom as G
import headrest_E3_render as R
from headrest_E_drawings import dim, hline
from zrender import ZScene
from mock3d import kid
from matplotlib.patches import Polygon
OUT = R.OUT; T = G.tris

def side():
    s = R.chair(ZScene()); R.add(s, 30, 0, mount=False)
    P = G.assembly(0, 150)
    for k in ("ext", "neck", "cradle", "foam"): s.add(T(P[k]), R.C[k], 0.28)
    def ov(ax, X):
        P2 = lambda y, z: X((0, y, z))
        for z, t in ((G.SEAT_Z, "seat surface"), (390, "backrest top (370 above seat)")):
            hline(ax, P2(330, z), P2(-45, z), t)
        z0, z1 = G.zp_of(0) + 5, G.zp_of(150) + 5
        hline(ax, P2(40, z0), P2(-45, z0), f"pad centre, lowest: {z0 - G.SEAT_Z:.0f} above seat", color="#1b4f7a", ls=":")
        hline(ax, P2(40, z1), P2(-45, z1), f"pad centre, highest: {z1 - G.SEAT_Z:.0f} above seat", color="#1b4f7a", ls=":")
        dim(ax, P2(-30, z0), P2(-30, z1), "extender\n0-150 mm\n25 mm steps")
        ax.add_patch(Polygon([P2(132, 0), P2(180, 0), P2(180, 260), P2(132, 260)], closed=True, fc="#9ca3af", alpha=0.35, ec="none"))
        ax.text(*P2(300, 120), "car wall / seat back\n(flush to ~2/3 height)", fontsize=8, color="#374151")
        ax.text(*P2(300, 335), "behind the chair: 8 mm + the heel,\ntop 40 mm only", fontsize=8, color="#047857", weight="bold")
        a, b = P2(123.5, 405), P2(152, 405)
        dim(ax, (a[0], a[1]), (b[0], b[1]), "28.5", fs=8)
    s.render(os.path.join(OUT, "E3_dim_side.png"), az=180, el=0.01, size=(7.2, 7.2), dpi=120, focus=((0, 90, 330), 320), overlay=ov,
             title="Side: lowest (solid: no extender, N30) and highest (faint: extender 150, N0)")

def forces():
    H = 150
    s = R.chair(ZScene()); kid(s, big=True, gap=0, alpha=0.3); R.add(s, 0, H, mount=False)
    zp = G.zp_of(H); pad = np.array([0, 112 - 10, zp + 5])
    def ov(ax, P):
        def arrow(a, b, col, lw=2.0):
            ax.annotate("", xy=P(b), xytext=P(a), arrowprops=dict(arrowstyle="-|>", color=col, lw=lw, mutation_scale=14))
        def note(at, txt, col, xy):
            ax.annotate(txt, xy=P(at), xytext=P(xy), fontsize=8.3, color=col, weight="bold", ha="left", va="center",
                        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=col, lw=0.6, alpha=0.95), arrowprops=dict(arrowstyle="-", color=col, lw=0.7))
        arrow(pad + [0, -80, 0], pad, "#c2410c"); ax.text(*np.add(P(pad + [0, -80, 0]), (-6, -12)), "head knock\n300 N", color="#c2410c", fontsize=8.5, weight="bold")
        j = np.array([0, G.ROD_Y, G.BASE_Z + 70]); note(j, "column: two 20 x 28.5 posts printed on their side\n~10 MPa at 54 Nm, plastic alone (4-5x);\ncarbon rods double it", "#1b4f7a", np.array([0, 400, G.BASE_Z + 110]))
        hl = np.array([0, G.SY1 + 8, G.BASE_Z - 15]); note(hl, "thick heel presses on the flat face\nbuilt into the backrest; key + rods locate,\nthe knob only clamps", "#0f766e", np.array([0, 400, G.BASE_Z - 40]))
        y = np.array([0, 125, zp - 5]); note(y, "yoke: curved tongue in groove\n±38° + 3x M3: no flapping", "#6d28d9", np.array([0, 390, zp + 40]))
        b = np.array([0, 140, 279]); note(b, "top/middle backrest joint (3x M3):\n~90 Nm here, check in the load test", "#b45309", np.array([0, 390, 250]))
    s.render(os.path.join(OUT, "E3_forces.png"), az=180, el=0.01, size=(7.2, 7.2), dpi=120, focus=((0, 150, 450), 260), overlay=ov,
             title="Force path, worst case: 5-year-old, extender 150")
if __name__ == "__main__":
    side(); forces(); print("ok")
