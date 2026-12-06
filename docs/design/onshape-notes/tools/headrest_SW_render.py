import os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_SW_mount as W, headrest_SW_angles as SA, headrest_F_flow as F, headrest_P1_pad as P1, headrest_E4_geom as G
from manifold3d import Manifold as M
from zrender import ZScene as Scene
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "SW_mount", "img"); os.makedirs(OUT, exist_ok=True)
T = G.tris
C = dict(pad="#4a90d9", mount="#7fb3e8", pvc="#e8e8e8", btn="#f2b632", conn="#d0d4d9", foam="#3a3f47", head="#e8c4a8", mast="#4a90d9")
ROD = {12: 113, 20: 100, 28: 80}
def base(s, var, foam=True, mast=True):
    s.add(T(W.pad(var)), C["pad"])
    if mast: s.add(T(F.mast()), C["mast"])
    if foam: s.add(T(F.foam(W.K)), C["foam"])
def fit(s, var, yaw, side=1, sw=True):
    s.add(T(W.mount(var, yaw, side)), C["mount"]); s.add(T(W.pvc(var, yaw, side, ROD[yaw])), C["pvc"])
    if sw:
        c, b = W.switch_at(var, yaw, side, ROD[yaw]); s.add(T(c), C["conn"]); s.add(T(b), C["btn"])
def renders(var):
    o = lambda n: os.path.join(OUT, f"{var}_{n}.png")
    s = Scene(); base(s, var, foam=False); fit(s, var, 20, 1, sw=False); s.add(T(W.blank(-1, var)), C["mount"])
    s.render(o("rear"), az=140, el=24, size=(4.8, 4.4), dpi=115, focus=((10, 60, 0), 135), title=f"{var}: mount on the right (20°), blank plug on the left")
    s = Scene(); base(s, var, foam=False); fit(s, var, 20, 1, sw=False)
    s.render(o("close"), az=55, el=12, size=(4.8, 4.4), dpi=115, focus=((100, 45, 5), 70), title="close-up: the pod flows out of the side")
    s = Scene(); base(s, var, foam=False)
    s.render(o("bare"), az=55, el=12, size=(4.8, 4.4), dpi=115, focus=((100, 45, 5), 70), title="no button: the pocket" + (" and the lane" if var == "W2" else ""))
    s = Scene(); base(s, var, foam=False); s.add(T(W.blank(1, var)), C["pad"])
    s.render(o("blank"), az=55, el=12, size=(4.8, 4.4), dpi=115, focus=((100, 45, 5), 70), title="no button: blank plug fitted (same colour)")
    s = Scene(); base(s, var); fit(s, var, 20, 1); s.add(T(P1.head("big")), C["head"], 0.35)
    s.render(o("child"), az=-50, el=18, size=(4.8, 4.4), dpi=115, focus=((40, 20, 5), 140), title="with a 5 y head: switch beside the temple")
    s = Scene(); base(s, var, foam=False)
    for y in W.YAWS: fit(s, var, y, 1, sw=False)
    s.render(o("three"), az=180, el=89.5, size=(4.8, 4.4), dpi=115, focus=((70, 20, 0), 120), title="the three angles (12°, 20°, 28°) from above")
def diagrams():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon as Pg, Ellipse
    var = "W1"; z = 8.0
    fig, ax = plt.subplots(figsize=(8.6, 7.0), dpi=110)
    def sl(m, col, a=1.0, lw=0.8):
        for poly in m.slice(z).to_polygons():
            ax.add_patch(Pg(np.asarray(poly), closed=True, fc=col, ec="#333", lw=lw, alpha=a))
    sl(W.pad(var), "#4a90d9"); sl(F.foam(W.K), "#3a3f47", 0.9); sl(W.mount(var, 20), "#7fb3e8")
    for k, col in (("big", "#c2410c"), ("small", "#7c3aed")):
        b, l, zc = SA.HEADS[k]; yb = SA.yb; f = math.sqrt(max(0, 1 - ((z - zc) / (b / 2 * 1.05)) ** 2))
        ax.add_patch(Ellipse((0, yb - l / 2), f * b, f * l, fc="none", ec=col, lw=1.6, label=f"{'5' if k == 'big' else '2'} y head"))
        e = P1.ear_points(k)[0]; ax.plot(e[0], e[1], "o", color=col, ms=5)
    cols = {12: "#16a34a", 20: "#0f766e", 28: "#0369a1"}
    for y in W.YAWS:
        E, d = W.axis(var, y); L = ROD[y]; A = E - d * W.SOCK; B = E + d * L
        nrm = np.array([-d[1], d[0]]); nrm /= np.linalg.norm(nrm)
        ax.add_patch(Pg(np.array([A[:2] + nrm * 10, B[:2] + nrm * 10, B[:2] - nrm * 10, A[:2] - nrm * 10]), fc=cols[y], alpha=0.25, ec=cols[y], lw=1.2))
        ax.plot([A[0], B[0]], [A[1], B[1]], color=cols[y], lw=1.0, ls="--")
        ax.annotate(f"{y:.0f}°", B[:2] + d[:2] * 8, color=cols[y], fontsize=10, weight="bold")
    # example switch: 20 deg, 2 y, 25 mm in front of the ear
    for yaw, k, fw in ((20, "small", 25), (28, "big", 10)):
        E, d = W.axis(var, yaw); r = SA.solve(E, k, "V", dy_fwd=fw); Sx = r["S"]; n = r["n"]
        ax.plot(Sx[0], Sx[1], "x", color="k", ms=8, mew=2)
        inward = np.array([-1.0, 0, 0]); inward -= d * np.dot(inward, d); inward /= np.linalg.norm(inward)
        P_end = E + d * (np.dot(r["P"] - E, d))
        c0 = P_end + inward * (SA.V_AX + SA.PLATE_H)
        t = np.array([d[0], d[1]]); t /= np.linalg.norm(t); iv = inward[:2] / np.linalg.norm(inward[:2])
        box = [c0[:2] + t * 32.5, c0[:2] - t * 32.5, c0[:2] - t * 32.5 + iv * SA.STACK, c0[:2] + t * 32.5 + iv * SA.STACK]
        ax.add_patch(Pg(np.array(box), fc="#f2b632", ec="#8a6d1d", alpha=0.8, lw=1))
    E0, _ = W.axis(var, 20); d37 = np.array([math.sin(math.radians(37)), -math.cos(math.radians(37))])
    ax.plot([E0[0], E0[0] + d37[0] * 120], [E0[1], E0[1] + d37[1] * 120], color="#999", lw=1.5, ls=":", label="old socket direction (37°)")
    ax.plot([], [], "x", color="k", label="skin target (temple, in front of the ear)"); ax.add_patch(Pg([[0, 0]], fc="#f2b632", label="65 mm switch (kit), facing the head"))
    ax.set_xlim(-20, 200); ax.set_ylim(-80, 140); ax.set_aspect("equal"); ax.grid(alpha=.2)
    ax.set_xlabel("x: sideways from the centre (mm)"); ax.set_ylabel("y: toward the back (mm)   (face is down the page)")
    ax.set_title("Top view at rod height (z +8): rods at 12° / 20° / 28° outward, right side", fontsize=11)
    ax.legend(loc="upper right", fontsize=8); fig.tight_layout(); fig.savefig(os.path.join(OUT, "diag_top.png")); plt.close(fig)
    # why outward: stack diagram
    fig, ax = plt.subplots(figsize=(8.0, 2.6), dpi=110)
    segs = [("skin", 0, 0, "#e8c4a8"), ("gap 15", 0, 15, "#ffffff"), ("button + cap + base + mount 35", 15, 50, "#f2b632"), ("connector plate + half the ring 17.5", 50, 67.5, "#d0d4d9")]
    for lab, a, b, col in segs[1:]:
        ax.add_patch(Pg([[a, 0], [b, 0], [b, 1], [a, 1]], fc=col, ec="#555")); ax.text((a + b) / 2, 0.5, lab, ha="center", va="center", fontsize=9)
    ax.add_patch(Pg([[-12, -0.2], [0, -0.2], [0, 1.2], [-12, 1.2]], fc="#e8c4a8", ec="#555")); ax.text(-6, 0.5, "head", ha="center", va="center", fontsize=9, rotation=90)
    ax.plot([67.5, 67.5], [-0.3, 1.3], color="#0f766e", lw=2); ax.text(67.5, 1.4, "PVC rod axis", ha="center", fontsize=9, color="#0f766e")
    ax.set_xlim(-15, 80); ax.set_ylim(-0.5, 1.8); ax.set_yticks([]); ax.set_xlabel("mm out from the skin")
    ax.set_title("Why the rod points OUTWARD: the switch stack puts the rod ~67 mm from the skin", fontsize=10)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "diag_stack.png")); plt.close(fig)
    # side view: rod height vs ear, wing, strap slot
    fig, ax = plt.subplots(figsize=(7.0, 5.2), dpi=110)
    sec = W.pad(var) ^ M.cube([20, 600, 600], True).translate([80, 0, 0])
    xs = []
    for poly in sec.project().to_polygons(): pass
    pr = W.pad(var).rotate([0, 0, 90]).project()     # outline seen from the side (y, z)
    for poly in pr.to_polygons():
        p = np.asarray(poly); ax.add_patch(Pg(np.c_[-p[:, 0], p[:, 1]], fc="#4a90d9", ec="#333", lw=0.6, alpha=0.6))
    for k, col in (("big", "#c2410c"), ("small", "#7c3aed")):
        b, l, zc = SA.HEADS[k]; ax.add_patch(Ellipse((SA.yb - l / 2, zc), l, b * 1.05, fc="none", ec=col, lw=1.4, label=f"{'5' if k == 'big' else '2'} y head"))
        e = P1.ear_points(k)[0]; ax.plot(e[1], e[2], "o", color=col)
    for y in W.YAWS:
        E, d = W.axis(var, y); A = E - d * W.SOCK; B = E + d * ROD[y]
        ax.plot([A[1], B[1]], [A[2], B[2]], color="#0f766e", lw=6, alpha=0.35, solid_capstyle="round")
    ax.axhspan(F.P.STRAP_Z[0], F.P.STRAP_Z[1], color="#999", alpha=0.15); ax.text(150, F.P.STRAP_Z[1] - 4, "strap slot height", fontsize=8)
    ax.set_xlim(-120, 160); ax.set_ylim(-90, 90); ax.set_aspect("equal"); ax.grid(alpha=.2); ax.invert_xaxis()
    ax.set_xlabel("y (mm, face to the left)"); ax.set_ylabel("z (mm)"); ax.set_title("Side view: the rod runs at ear/temple height, under the temple wing and the strap", fontsize=10)
    ax.legend(loc="lower left", fontsize=8); fig.tight_layout(); fig.savefig(os.path.join(OUT, "diag_side.png")); plt.close(fig)
if __name__ == "__main__":
    for a in sys.argv[1:]: (diagrams() if a == "diag" else renders(a)); print("ok", a)
