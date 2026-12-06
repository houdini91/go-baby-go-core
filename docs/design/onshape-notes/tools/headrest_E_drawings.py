# Dimensioned drawings for headrest E (drawn over orthographic renders of the real geometry) + section, foam pattern, forces.
import os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E_geom as G
import headrest_E_render as R
from zrender import ZScene
from mock3d import chair, kid
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyArrowPatch

OUT = R.OUT
T = G.tris
DIM = "#c2410c"

def dim(ax, p, q, txt, off=(0, 0), color=DIM, fs=8.5, rot=0):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="<->", color=color, lw=1.1, shrinkA=0, shrinkB=0))
    m = ((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1])
    ax.text(*m, txt, color=color, fontsize=fs, ha="center", va="center", rotation=rot,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9))

def hline(ax, a, b, txt=None, color="#555", ls="--", fs=8):
    ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=0.8, ls=ls)
    if txt:
        ax.text(b[0] + 4, b[1], txt, color=color, fontsize=fs, va="center")

def side_dims():
    s = chair(ZScene(), R.CH)
    R.scene_assembly(s, 30, 12, acc=False)
    hs0 = G.headset(30, 0)
    for p in ("bar", "neck", "cradle", "foam"):
        s.add(T(hs0[p]), R.C[p], 0.28)
    zp12, zp0 = G.zp_of(12), G.zp_of(0)
    def ov(ax, P):
        X = lambda y, z: P((0, y, z))
        # reference lines
        for z, t in ((G.SEAT_Z, "seat surface"), (390, "backrest top (370 above seat)")):
            a = X(260, z); b = X(-120, z); hline(ax, a, b, t)
        for z, t in ((zp12 + 5, f"pad centre, lowest: {zp12 + 5 - G.SEAT_Z:.0f} above seat"), (zp0 + 5, f"pad centre, highest: {zp0 + 5 - G.SEAT_Z:.0f} above seat")):
            hline(ax, X(30, z), X(-120, z), t, color="#1b4f7a", ls=":")
        p, q = X(-100, zp12 + 5), X(-100, zp0 + 5)
        dim(ax, p, q, f"travel {zp0 - zp12:.0f} mm\n13 positions\n12.5 mm steps", off=(0, 0))
        # rail length and knob spacing (along u)
        a = G.lu2w(0, 50, G.RAIL_U[0]); b = G.lu2w(0, 50, G.RAIL_U[1])
        dim(ax, X(a[1], a[2]), X(b[1], b[2]), "rail 145", off=(-9, 0), rot=90)
        a = G.lu2w(0, 75, G.KNOB_U[0]); b = G.lu2w(0, 75, G.KNOB_U[1])
        dim(ax, X(a[1], a[2]), X(b[1], b[2]), "knobs 50", off=(-9, 0), rot=90)
        a = G.lu2w(0, 100, G.bar_ub(12)); b = G.lu2w(0, 100, G.bar_ub(12) + G.BAR_L)
        dim(ax, X(a[1], a[2]), X(b[1], b[2]), f"bar {G.BAR_L:.0f}", off=(-9, 0), rot=90)
        # arm clearance over the backrest
        b = X(130, zp12 - G.ARM_H)
        ax.annotate(f"arm clears the backrest\ntop by {zp12 - G.ARM_H - 390:.0f} mm (lowest)", xy=b, xytext=X(300, 470), fontsize=8, color="#555",
                    arrowprops=dict(arrowstyle="-", lw=0.6, color="#777"))
        ax.text(*X(300, 120), f"rail follows the\n{math.degrees(G.TH):.1f}° recline", fontsize=8, color="#555")
    s.render(os.path.join(OUT, "E_dim_side.png"), az=180, el=0.01, size=(7.2, 7.2), dpi=120, focus=((0, -10, 330), 320), overlay=ov,
             title="Side: lowest setting (solid) and highest (faint), neck N30")

def section():
    fig, ax = plt.subplots(figsize=(6.4, 4.6), dpi=120)
    def poly(cs, **kw):
        for p in cs.to_polygons():
            ax.add_patch(Polygon(np.array(p), closed=True, **kw))
    # rail (floor + walls), bar, rods, knob bolt, backrest
    rl = G.rail_local()
    sl = rl.slice(60.0)          # cross-section at u = 60
    poly(sl, fc="#24527f", ec="#0f2a44", lw=0.8)
    poly(G.bar_profile(), fc="#4f8fd6", ec="#1b4f7a", lw=0.8)
    for d in (1, -1):
        ax.add_patch(Circle((d * G.ROD_X, G.ROD_V), G.ROD_D / 2, fc="#151515"))
    ax.add_patch(Polygon([(-60, -14), (60, -14), (60, 0), (-60, 0)], fc="#cdb89c", ec="#8a7a66"))
    ax.text(0, -7, "backrest (rear face)", ha="center", va="center", fontsize=8)
    ax.add_patch(Polygon([(-3, -1), (3, -1), (3, 52), (-3, 52)], fc="#9aa0a6", alpha=0.85))
    ax.add_patch(Polygon([(-16, 37), (16, 37), (16, 49), (-16, 49)], fc="#e0483b", ec="#7a1f17"))
    ax.add_patch(Polygon([(-5.1, 0.5), (5.1, 0.5), (5.1, 6.5), (-5.1, 6.5)], fc="#6b7078"))
    kw = dict(fontsize=8)
    dim(ax, (-G.FOOT_W0 / 2, 5), (G.FOOT_W0 / 2, 5), "32", off=(0, -3.5), fs=7.5)
    dim(ax, (24, G.BAR_V[0]), (24, G.BAR_V[2]), "28", off=(4, 0), fs=7.5)
    dim(ax, (34, 0), (34, G.FLOOR), "8", off=(4, 0), fs=7.5)
    dim(ax, (-40, -18), (40, -18), "80 (bolt ears, lower part)", off=(0, -4), fs=7.5)
    notes = [((G.ROD_X, G.ROD_V), "2x carbon rod Ø6\n(carry the bending)", (40, 20)),
             ((-14.8, 12), "dovetail flank 16.7°\n0.25 mm gap: slides,\ncan't pull out", (-70, 30)),
             ((0, 3.5), "captive M6 nylock\n(pocket faces the backrest)", (-75, -2)),
             ((10, 43), "M6 star knob", (30, 52)),
             ((0, 26), "ladder hole Ø6.5", (32, 34))]
    for xy, t, xt in notes:
        ax.annotate(t, xy=xy, xytext=xt, fontsize=7.5, arrowprops=dict(arrowstyle="-", lw=0.7, color="#333"),
                    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#aaa", lw=0.5))
    ax.set_xlim(-95, 95); ax.set_ylim(-26, 60); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("Section A-A: rail + height bar (looking down the rail), mm\nbar: foot 32 → 26 wide, body 22 wide, 28 deep · rail: walls 7, floor 8", fontsize=9.5)
    fig.savefig(os.path.join(OUT, "E_section.png"), bbox_inches="tight", facecolor="white"); plt.close(fig)

def plan():
    s = ZScene()
    hs = G.headset(0, 6)
    for p in ("cradle", "foam", "neck", "bar"):
        s.add(T(hs[p]), R.C[p], 1.0)
    pvc, btn = G.accessories(0, 0, 1, 77); sh = (-G.PITCH * 6 * G.U).tolist()
    s.add(T(pvc.translate(sh)), R.C["pvc"]); s.add(T(btn.translate(sh)), R.C["button"])
    zp = G.zp_of(6); cy = 38.0 + 0 * 1
    cyy = hs["cradle"].bounding_box()
    c = np.array([0, 38.0, zp + 60])
    def ov(ax, P):
        o = P(c)
        for r, t, col, ang in ((G.PAD_R, "pad surface R74\n(head 147 wide)", "#1b4f7a", 25), (G.R_IN, "shell R86", DIM, -30)):
            a = math.radians(ang); q = P(c + np.array([r * math.sin(a), r * math.cos(a), 0]))
            ax.annotate("", xy=q, xytext=o, arrowprops=dict(arrowstyle="->", color=col, lw=1))
            ax.text(q[0] + 4, q[1] + (8 if r < 80 else -4), t, fontsize=8, color=col)
        ax.plot(*o, "+", color="#333")
        ax.text(o[0] - 60, o[1] + 4, "cradle wraps ±70°", fontsize=8, color="#333")
        e = P(c + np.array([-G.EAR_R * math.sin(math.radians(66)), G.EAR_R * math.cos(math.radians(66)), 0]))
        ax.annotate("button ear: 20 mm PVC socket\n(left or right), M4 clamp", xy=e, xytext=(e[0] - 40, e[1] - 120), fontsize=8,
                    arrowprops=dict(arrowstyle="-", lw=0.7), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#aaa", lw=0.5))
        sl = P(c + np.array([(G.R_IN + 2) * math.sin(math.radians(66)), (G.R_IN + 2) * math.cos(math.radians(66)), 0]))
        ax.annotate("strap slot 28 x 4.5\n(both sides)", xy=sl, xytext=(sl[0] + 20, sl[1] - 120), fontsize=8,
                    arrowprops=dict(arrowstyle="-", lw=0.7), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#aaa", lw=0.5))
        n = P(c + np.array([0, 130, 0]))
        ax.annotate("neck tongue in the receiver,\n2x M6 vertical bolts", xy=n, xytext=(n[0] + 30, n[1] + 30), fontsize=8,
                    arrowprops=dict(arrowstyle="-", lw=0.7), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#aaa", lw=0.5))
        ax.text(o[0] - 40, o[1] + 120, "FRONT (child faces this way)", fontsize=8, color="#555")
    s.render(os.path.join(OUT, "E_plan.png"), az=-90, el=89.9, size=(6.4, 6.4), dpi=120, focus=((0, 70, zp), 175), overlay=ov,
             title="Top view: cradle, foam, button ear, strap slots")

def foam_pattern():
    L = 2 * math.radians(G.SPAN - 2) * (G.PAD_R + G.R_IN) / 2; H = (G.CR_Z[1] - 4) - (G.CR_Z[0] + 4)
    fig, ax = plt.subplots(figsize=(6.4, 3.6), dpi=120)
    from matplotlib.patches import FancyBboxPatch
    ax.add_patch(FancyBboxPatch((0, 0), L, H, boxstyle="round,pad=0,rounding_size=12", fc="#3a3f47", ec="#111"))
    for y in (12, H / 2 - 12.5, H - 37):
        ax.add_patch(FancyBboxPatch((15, y), L - 30, 25, boxstyle="round,pad=0,rounding_size=3", fc="#b9a37a", ec="#6b5a3a", alpha=0.9))
    ax.text(L / 2, H / 2, "loop side (back of the foam)", color="#222", ha="center", va="center", fontsize=8)
    dim(ax, (0, -10), (L, -10), f"{L:.0f} mm", color=DIM)
    dim(ax, (L + 12, 0), (L + 12, H), f"{H:.0f}", color=DIM, rot=90)
    ax.text(0, H + 34, "EVA 10 mm, corners R12. Bends into the R86 shell. 3 strips of 25 mm hook-and-loop.", fontsize=8.5)
    ax.text(0, H + 22, "Optional cover: stretch fabric / 2 mm neoprene wrapped and glued on the back (washable sleeve later).", fontsize=8.5)
    ax.text(0, H + 10, "Small heads (2-3 y): add a second 10 mm layer (pad R64).", fontsize=8.5)
    ax.set_xlim(-10, L + 40); ax.set_ylim(-25, H + 45); ax.set_aspect("equal"); ax.axis("off")
    fig.savefig(os.path.join(OUT, "E_foam.png"), bbox_inches="tight", facecolor="white"); plt.close(fig)

def forces():
    s = chair(ZScene(), R.CH); kid(s, big=True, gap=0, alpha=0.3)
    R.scene_assembly(s, 0, 0, acc=False)
    zp = G.zp_of(0); pad = np.array([0, 112 - 10, zp + 5])
    def ov(ax, P):
        def arrow(a, b, col, lw=2.2):
            ax.annotate("", xy=P(b), xytext=P(a), arrowprops=dict(arrowstyle="-|>", color=col, lw=lw, mutation_scale=14))
        def note(at, txt, col, xy_txt):
            ax.annotate(txt, xy=P(at), xytext=P(xy_txt), fontsize=8.3, color=col, weight="bold", ha="left", va="center",
                        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=col, lw=0.6, alpha=0.95),
                        arrowprops=dict(arrowstyle="-", color=col, lw=0.7))
        arrow(pad + [0, -80, 0], pad, "#c2410c"); ax.text(*np.add(P(pad + [0, -80, 0]), (-6, -10)), "head knock\n300 N", color="#c2410c", fontsize=8.5, weight="bold")
        arrow(pad + [0, -25, 60], pad + [0, -25, 8], "#c2410c", 1.6); ax.text(*np.add(P(pad + [0, -25, 60]), (6, 0)), "100-150 N down", color="#c2410c", fontsize=8)
        ru = G.lu2w(0, G.BAR_V[2], G.RAIL_U[1])
        note(ru, "bar leaves the rail: 62 Nm\nrods take the tension,\nplastic the compression", "#1b4f7a", np.array([0, 385, ru[2] + 80]))
        top = G.lu2w(0, G.BAR_V[0], G.RAIL_U[1] - 12)
        arrow(top, top + G.V * 28, "#6d28d9", 1.6)
        note(top + G.V * 28, "dovetail lips hold\nthe bar in (~860 N)", "#6d28d9", np.array([0, 385, top[2] + 10]))
        bot = G.lu2w(0, G.BAR_V[0], G.bar_ub(0) + 4)
        arrow(bot + G.V * 28, bot, "#6d28d9", 1.6)
        note(bot + G.V * 28, "bar bottom presses\non the rail floor", "#6d28d9", np.array([0, 385, bot[2] - 45]))
        b1 = np.array([0, 140, 296]); arrow(b1 + [0, 0, 0], b1 + [0, 0, 0] + G.V * 30, "#0f766e", 1.6)
        note(b1 + G.V * 30, "upper bolts pull\n~500 N each\n(large washers)", "#0f766e", np.array([0, 385, b1[2] - 110]))
        b0 = G.lu2w(0, 0, G.RAIL_U[0] + 4); arrow(b0 + G.V * 30, b0, "#0f766e", 1.6)
        note(b0 + G.V * 30, "rail bottom presses\non the backrest", "#0f766e", np.array([0, 385, b0[2] - 45]))
    s.render(os.path.join(OUT, "E_forces.png"), az=180, el=0.01, size=(7.2, 7.2), dpi=120, focus=((0, 120, 400), 270), overlay=ov,
             title="Force path, worst case: 5-year-old, highest setting")

if __name__ == "__main__":
    what = sys.argv[1:] or ["side", "section", "plan", "foam", "forces"]
    for w in what:
        dict(side=side_dims, section=section, plan=plan, foam=foam_pattern, forces=forces)[w](); print("ok", w)
