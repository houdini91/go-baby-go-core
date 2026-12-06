import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_M_mast as MM, headrest_MB_base as B, headrest_MB_render as BR, headrest_E4_geom as G
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "MR_recv", "img"); os.makedirs(OUT, exist_ok=True)
v = MM.RVAR
def xsec(m, x=0.0):
    cs = m.warp_batch(lambda p: np.asarray(p)[:, [1, 2, 0]]).slice(x)
    return [np.asarray(q) for q in cs.to_polygons()]
def diagram(H=100):
    fig, ax = plt.subplots(figsize=(3.6, 4.6), dpi=120)
    def draw(m, fc, ec, lw=0.8, x=0.0, z=2):
        for q in xsec(m, x): ax.fill(q[:, 0], q[:, 1], fc=fc, ec=ec, lw=lw, zorder=z)
    tb = MM.top_back_local(); rc = B.chair("B1")
    draw(rc - tb, "#e8d9bd", "#8a7656"); draw(tb, "#c9b99c", "#8a7656")
    m = B.mast("B1", 0, H, True); draw(m, "#4a90d9", "#1f4f86", z=3)
    draw(MM.rods(0, H), "#111111", "#111111", x=16.0, z=4); draw(MM.bolts(), "#9aa3ad", "#555", z=5)
    ax.axvline(144.0, color="#c2410c", ls=":", lw=1.0); ax.text(144.6, 268, "chair back face", color="#c2410c", fontsize=7, rotation=90, va="bottom")
    bb = (rc - tb).bounding_box(); ax.annotate("", xy=(bb[4], 352), xytext=(144, 352), arrowprops=dict(arrowstyle="<->", color="#222", lw=0.8))
    ax.text(bb[4] + 2, 349, f"{bb[4] - 144:.0f} mm\nbehind the\nchair back", ha="left", fontsize=7.5, weight="bold", va="center")
    ax.axhline(bb[2], color="#555", ls="--", lw=0.6); ax.text(98, bb[2] + 2, f"lowest point z {bb[2]:.0f}", fontsize=7, color="#333")
    ax.set_xlim(95, 195); ax.set_ylim(262, 450); ax.set_aspect("equal"); ax.set_xlabel("front  ←  y (mm)  →  back", fontsize=7); ax.tick_params(labelsize=6)
    ax.set_title(f"{v}: cut through the middle (rods shown at x 16)", fontsize=8); fig.tight_layout(); fig.savefig(os.path.join(OUT, f"{v}_cut.png")); plt.close(fig)
def renders():
    o = lambda n: os.path.join(OUT, f"{v}_{n}.png")
    BR.scene("B1", 100).render(o("corner"), az=140, el=18, size=(4.4, 4.4), dpi=115, focus=(BR.j(-25), 115), title=f"{v}: back corner")
    BR.scene("B1", 100).render(o("side"), az=0.01, el=4, size=(4.4, 4.4), dpi=115, focus=(BR.j(-25, 140), 115), title=f"{v}: side")
    BR.scene("B1", 100).render(o("low"), az=110, el=-20, size=(4.4, 4.4), dpi=115, focus=(BR.j(-30), 115), title=f"{v}: from low behind")
if __name__ == "__main__":
    diagram()
    if "cut" not in sys.argv: renders()
    print("ok", v)
