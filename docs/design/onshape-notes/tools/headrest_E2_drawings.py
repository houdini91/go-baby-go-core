# Drawings for headrest E v0.2 (stack), overlaid on orthographic renders.
import os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E2_geom as G
import headrest_E2_render as R
from headrest_E_drawings import dim, hline, DIM
from zrender import ZScene
from mock3d import chair, kid
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyBboxPatch
OUT = R.OUT; T = G.tris

def side():
    s = chair(ZScene(), R.CH)
    R.add_assembly(s, 30, 0, clip=False)
    P = G.assembly(0, 150)
    for k in ("ext", "neck", "cradle", "foam"):
        s.add(T(P[k]), R.C[k], 0.28)
    def ov(ax, X):
        P2 = lambda y, z: X((0, y, z))
        for z, t in ((G.SEAT_Z, "seat surface"), (390, "backrest top (370 above seat)")):
            hline(ax, P2(330, z), P2(-110, z), t)
        z0, z1 = G.zp_of(0) + 5, G.zp_of(150) + 5
        hline(ax, P2(40, z0), P2(-45, z0), f"pad centre, lowest: {z0 - G.SEAT_Z:.0f} above seat", color="#1b4f7a", ls=":")
        hline(ax, P2(40, z1), P2(-45, z1), f"pad centre, highest: {z1 - G.SEAT_Z:.0f} above seat", color="#1b4f7a", ls=":")
        dim(ax, P2(-30, z0), P2(-30, z1), "extender\n0-150 mm\n25 mm steps")
        # car wall zone
        ax.add_patch(Polygon([P2(132, 0), P2(180, 0), P2(180, 260), P2(132, 260)], closed=True, fc="#9ca3af", alpha=0.35, ec="none"))
        ax.text(*P2(300, 120), "car wall / seat back\n(flush to ~2/3 height)", fontsize=8, color="#374151", ha="left")
        hline(ax, P2(132, 260), P2(330, 260), None, color="#374151")
        a, b = P2(144, 330), P2(166, 330)
        dim(ax, (a[0], a[1] + 14), (b[0], b[1] + 14), "22", fs=8)
        ax.text(*P2(300, 300), "only the top 70 mm\nsticks out behind\n(22 mm), above z 325", fontsize=8, color="#555")
        ax.text(*P2(300, 200), "nothing behind\nthe chair here", fontsize=8, color="#047857", weight="bold")
    s.render(os.path.join(OUT, "E2_dim_side.png"), az=180, el=0.01, size=(7.2, 7.2), dpi=120, focus=((0, 90, 330), 320), overlay=ov,
             title="Side: lowest (solid: no extender, neck N30) and highest (faint: extender 150, N0)")

def joint_section():
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.6), dpi=120)
    # left: plan section through a joint (x-y)
    a = ax[0]
    a.add_patch(FancyBboxPatch((G.SY0, -G.BX), G.SY1 - G.SY0, 2 * G.BX, boxstyle="round,pad=0,rounding_size=4", fc="#2f6fb5", ec="#1b4f7a"))
    a.add_patch(FancyBboxPatch((G.TEN_Y0 - G.CL, -G.TEN_X - G.CL), G.TEN_Y1 - G.TEN_Y0 + 2 * G.CL, 2 * (G.TEN_X + G.CL), boxstyle="round,pad=0,rounding_size=1.5", fc="white", ec="#1b4f7a"))
    a.add_patch(FancyBboxPatch((G.TEN_Y0, -G.TEN_X), G.TEN_Y1 - G.TEN_Y0, 2 * G.TEN_X, boxstyle="round,pad=0,rounding_size=1.5", fc="#7fb0e6", ec="#1b4f7a"))
    for sgn in (1, -1):
        a.add_patch(Circle((G.ROD_Y, sgn * G.ROD_X), G.ROD_D / 2, fc="#151515"))
    a.add_patch(Polygon([(G.ROD_Y - 2.2, -4.6), (G.ROD_Y + 2.2, -4.6), (G.ROD_Y + 2.2, 4.6), (G.ROD_Y - 2.2, 4.6)], fc="#6b7078"))
    a.add_patch(Polygon([(G.ROD_Y, -1.3), (G.SY1 + 14, -1.3), (G.SY1 + 14, 1.3), (G.ROD_Y, 1.3)], fc="#9aa0a6"))
    a.add_patch(Polygon([(G.SY1 + 4, -15), (G.SY1 + 15, -15), (G.SY1 + 15, 15), (G.SY1 + 4, 15)], fc="#e0483b"))
    a.add_patch(Polygon([(123.5, -40), (144, -40), (144, 40), (123.5, 40)], fc="#cdb89c", alpha=0.5, ec="#8a7a66"))
    a.text(133.7, 34, "backrest\n(below)", ha="center", fontsize=7.5)
    dim(a, (G.SY0, -G.BX - 6), (G.SY1, -G.BX - 6), "24", fs=8)
    dim(a, (G.SY0 - 6, -G.BX), (G.SY0 - 6, G.BX), "42", fs=8, rot=90)
    for xy, t, xt in (((G.ROD_Y, G.ROD_X), "carbon rod Ø8 (x2)", (105, 32)), ((G.TEN_Y1, 0), "tenon 32 x 12", (170, 32)),
                      ((G.ROD_Y, 3), "captive M5 nut", (100, -36)), ((G.SY1 + 10, 10), "M5 star knob", (172, -36))):
        a.annotate(t, xy=xy, xytext=xt, fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.7), bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#aaa", lw=0.5))
    a.set_xlim(95, 200); a.set_ylim(-48, 44); a.set_aspect("equal"); a.axis("off"); a.set_title("Joint seen from above (y →, rear to the right)", fontsize=9.5)
    # right: side section of a joint (y-z)
    b = ax[1]
    zj = 0
    b.add_patch(Polygon([(G.SY0, -40), (G.SY1, -40), (G.SY1, 0), (G.SY0, 0)], fc="#24527f", ec="#0f2a44"))
    b.add_patch(Polygon([(G.TEN_Y0 - .3, -18.5), (G.TEN_Y1 + .3, -18.5), (G.TEN_Y1 + .3, 0), (G.TEN_Y0 - .3, 0)], fc="white"))
    b.add_patch(Polygon([(G.SY0, 0.3), (G.SY1, 0.3), (G.SY1, 40), (G.SY0, 40)], fc="#2f6fb5", ec="#1b4f7a"))
    b.add_patch(Polygon([(G.TEN_Y0, -18), (G.TEN_Y1, -18), (G.TEN_Y1, 0.3), (G.TEN_Y0, 0.3)], fc="#7fb0e6", ec="#1b4f7a"))
    b.add_patch(Polygon([(G.ROD_Y - 4, -40), (G.ROD_Y + 4, -40), (G.ROD_Y + 4, 40), (G.ROD_Y - 4, 40)], fc="#151515", alpha=0.85))
    b.add_patch(Polygon([(G.ROD_Y + 4, -10.3), (G.SY1 + 14, -10.3), (G.SY1 + 14, -7.7), (G.ROD_Y + 4, -7.7)], fc="#9aa0a6"))
    b.add_patch(Polygon([(G.SY1 + 4, -24), (G.SY1 + 15, -24), (G.SY1 + 15, 6), (G.SY1 + 4, 6)], fc="#e0483b"))
    dim(b, (G.SY0 - 6, -18), (G.SY0 - 6, 0), "18", fs=8, rot=90)
    b.text(G.SY0 + 1, -36, "lower part\n(cap or extender)", fontsize=7.5, color="white")
    b.text(G.SY0 + 1, 30, "upper part", fontsize=7.5, color="white")
    b.text(G.ROD_Y + 5, 20, "rods pass\nthrough", fontsize=7.5, color="white")
    b.set_xlim(125, 200); b.set_ylim(-46, 46); b.set_aspect("equal"); b.axis("off"); b.set_title("Joint side section: tenon in mortise, rods across, knob locks", fontsize=9.5)
    fig.savefig(os.path.join(OUT, "E2_joint_section.png"), bbox_inches="tight", facecolor="white"); plt.close(fig)

def forces():
    H = 150
    s = chair(ZScene(), R.CH); kid(s, big=True, gap=0, alpha=0.3)
    R.add_assembly(s, 0, H, clip=False)
    zp = G.zp_of(H); pad = np.array([0, 112 - 10, zp + 5])
    def ov(ax, P):
        def arrow(a, b, col, lw=2.0):
            ax.annotate("", xy=P(b), xytext=P(a), arrowprops=dict(arrowstyle="-|>", color=col, lw=lw, mutation_scale=14))
        def note(at, txt, col, xy):
            ax.annotate(txt, xy=P(at), xytext=P(xy), fontsize=8.3, color=col, weight="bold", ha="left", va="center",
                        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=col, lw=0.6, alpha=0.95), arrowprops=dict(arrowstyle="-", color=col, lw=0.7))
        arrow(pad + [0, -80, 0], pad, "#c2410c"); ax.text(*np.add(P(pad + [0, -80, 0]), (-6, -12)), "head knock\n300 N", color="#c2410c", fontsize=8.5, weight="bold")
        j = np.array([0, 154, G.BASE_Z]); note(j, "lowest joint: 54 Nm\n2x Ø8 carbon rods bend\n(~540 MPa of 1200+)", "#1b4f7a", np.array([0, 390, G.BASE_Z + 90]))
        b = np.array([0, 150, 373]); arrow(b, b + [0, 30, 0], "#0f766e", 1.6)
        note(b + [0, 30, 0], "3x M5 at z 373 pull ~420 N each\n(clamped front and back)", "#0f766e", np.array([0, 390, 360]))
        p = np.array([0, 160, 330]); arrow(p + [0, 30, 0], p, "#0f766e", 1.6)
        note(p + [0, 30, 0], "pedestal presses on\nthe backrest", "#0f766e", np.array([0, 390, 300]))
    s.render(os.path.join(OUT, "E2_forces.png"), az=180, el=0.01, size=(7.2, 7.2), dpi=120, focus=((0, 150, 450), 260), overlay=ov,
             title="Force path, worst case: 5-year-old, extender 150")

if __name__ == "__main__":
    for w in sys.argv[1:] or ["side", "joint_section", "forces"]:
        globals()[w](); print("ok", w)
