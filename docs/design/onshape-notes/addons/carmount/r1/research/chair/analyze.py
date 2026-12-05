"""Gate-1 chair facts for the car mount + tilt add-on (carmount r1).
Read-only: loads the l62 chair STLs (ASCII, metres -> mm), writes measured.json + images here.
Run: models/seating/laterals/viewer/.venv/bin/python analyze.py
"""
import json, os, numpy as np, trimesh, shapely
from shapely.ops import unary_union
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Rectangle, Circle
from load import load, NAMES, zsec, D

HERE = os.path.dirname(os.path.abspath(__file__))
RHO = 1.27          # g/cm3 PETG
SHELL_T = 1.2       # mm: 3 perimeters x 0.4 / ~5 top-bottom layers x 0.2-0.24
INFILL = (0.20, 0.40)

M = {n: load(n) for n in NAMES}
out = {"source_dir": D, "units": "mm, chair frame: Z up, -Y front, X=0 mirror; left_* parts at +X", "parts": {}}

# ---------- envelope ----------
allm = trimesh.util.concatenate(list(M.values()))
lo, hi = allm.bounds
out["envelope"] = {"x": [round(lo[0], 1), round(hi[0], 1)], "y": [round(lo[1], 1), round(hi[1], 1)],
                   "z": [round(lo[2], 1), round(hi[2], 1)],
                   "W_D_H": [round(hi[0] - lo[0], 1), round(hi[1] - lo[1], 1), round(hi[2] - lo[2], 1)]}

# ---------- mass / CG ----------
tot_solid = np.zeros(4); tot_lo = np.zeros(4); tot_hi = np.zeros(4)
for n, m in M.items():
    V = m.volume / 1000.0                      # cm3 (signed volume; open edges = 0, winding consistent)
    A = m.area / 100.0                         # cm2
    cv = m.center_mass                         # volume centroid
    ca = (m.triangles_center * m.area_faces[:, None]).sum(0) / m.area   # surface centroid
    Vs = min(A * SHELL_T / 10.0, V)            # shell cm3
    parts = {}
    for tag, f in (("solid", None), ("infill20", INFILL[0]), ("infill40", INFILL[1])):
        if f is None:
            mass = V * RHO; cg = cv
        else:
            ms = Vs * RHO; mi = (V - Vs) * f * RHO
            # infill CG ~ volume centroid of the interior; approximate it from the solid/shell split
            ci = (cv * V - ca * Vs) / max(V - Vs, 1e-9)
            mass = ms + mi; cg = (ca * ms + ci * mi) / mass
        parts[tag] = {"mass_g": round(mass), "cg": np.round(cg, 1).tolist()}
    out["parts"][n] = {"bounds": np.round(m.bounds, 1).tolist(), "volume_cm3": round(V, 1),
                       "area_cm2": round(A, 1), "shell_cm3": round(Vs, 1), **parts}
def agg(tag):
    ms = np.array([out["parts"][n][tag]["mass_g"] for n in NAMES], float)
    cg = np.array([out["parts"][n][tag]["cg"] for n in NAMES])
    return {"mass_g": round(ms.sum()), "cg": np.round((cg * ms[:, None]).sum(0) / ms.sum(), 1).tolist()}
out["mass"] = {"density_g_cm3": RHO, "shell_mm": SHELL_T,
               "solid": agg("solid"), "infill20": agg("infill20"), "infill40": agg("infill40"),
               "volume_total_cm3": round(sum(out["parts"][n]["volume_cm3"] for n in NAMES), 1)}

# ---------- underside footprint ----------
sec = {n: unary_union(list(zsec(M[n], 0.2).polygons_full)) for n in ("base", "left_arm_rest", "right_arm_rest")}
U = unary_union([p.buffer(0.3) for p in sec.values()]).buffer(-0.3)
outline = shapely.Polygon(U.exterior)
down = 0.0
for n in ("base", "left_arm_rest", "right_arm_rest"):
    m = M[n]; sel = (m.face_normals[:, 2] < -0.999) & (np.abs(m.triangles_center[:, 2]) < 0.05)
    down += m.area_faces[sel].sum()
out["footprint"] = {"z": 0.0, "bounds_xy": np.round(outline.bounds, 1).tolist(),
                    "outline_area_mm2": round(outline.area), "flat_contact_area_mm2": round(down),
                    "base_only_xy": np.round(sec["base"].bounds, 1).tolist(),
                    "seam_base_armrest_gap_mm": round(sec["base"].distance(sec["left_arm_rest"]), 2),
                    "outline_xy": np.round(np.array(outline.simplify(0.5).exterior.coords), 1).tolist()}

# ---------- profiles at x=0 / x=30 ----------
ri = trimesh.ray.ray_triangle.RayMeshIntersector(allm)
def first(o, d, k):
    loc, _, _ = ri.intersects_location([o], [d], multiple_hits=True)
    if len(loc) == 0: return None
    t = (loc - o) @ d; return round(float(loc[np.argmin(t)][k]), 1)
zs = list(range(2, 392, 4))
prof = {}
for x in (0.0, 30.0, 37.5, 59.0):
    prof[x] = {"z": zs,
               "front": [first(np.array([x, -300., z]), np.array([0, 1., 0]), 1) for z in zs],
               "rear": [first(np.array([x, 400., z]), np.array([0, -1., 0]), 1) for z in zs]}
out["profiles"] = {str(k): v for k, v in prof.items()}
json.dump(out, open(f"{HERE}/measured.json", "w"), indent=1)

# ---------- images ----------
def fillpoly(ax, g, **kw):
    gs = g.geoms if hasattr(g, "geoms") else [g]
    for q in gs:
        ax.add_patch(MPoly(np.array(q.exterior.coords), closed=True, **kw))
        for h in q.interiors:
            ax.add_patch(MPoly(np.array(h.coords), closed=True, fc="white", ec="k", lw=0.6))

# 1. underside, viewed from below (mirror X so it reads as you see it lying under the chair)
fig, ax = plt.subplots(figsize=(11, 8.2))
for n, c in (("base", "#cfd8e3"), ("left_arm_rest", "#e3dccf"), ("right_arm_rest", "#e3dccf")):
    fillpoly(ax, sec[n], fc=c, ec="k", lw=0.8)
lab = dict(fontsize=7.5, ha="left", va="center")
def mark(x, y, txt, col, r=None, dx=6, dy=0):
    if r: ax.add_patch(Circle((x, y), r, fill=False, ec=col, lw=1.6))
    ax.annotate(txt, (x, y), (x + dx, y + dy), color=col, **lab,
                arrowprops=dict(arrowstyle="-", color=col, lw=0.6) if (dx or dy) else None)
for (x, y) in ((45, -33.4), (-45, -33.4), (45, 54.5), (-45, 54.5)):
    ax.add_patch(Circle((x, y), 10, fill=False, ec="#c00", lw=0.8, ls="--"))
    mark(x, y, f"A M6 Ø6.3 thru\n({x:+.0f},{y:+.1f})\nØ20 cbore on TOP\nfloor z16", "#c00", r=3.15, dx=8 if x > 0 else -48, dy=12)
ax.add_patch(Circle((0, 34.5), 15, fill=False, ec="#c00", lw=0.8, ls="--"))
mark(0, 34.5, "A5 centre Ø6.3 thru\nØ30 cbore on TOP", "#c00", r=3.15, dx=10, dy=-14)
ax.add_patch(Rectangle((-45, -33.4), 90, 87.9, fill=False, ec="#c00", lw=0.6, ls=":"))
for y in (-45, -60, -75):
    mark(0, y, "", "#06c", r=3.2, dx=0)
ax.annotate("P pommel M3 Ø3.5\nhex nut pockets 5.5AF x2.4\n(screw tips fill them)", (0, -60), (-75, -62), color="#06c", fontsize=7.5,
            arrowprops=dict(arrowstyle="-", color="#06c", lw=0.6))
for x in (72, -72):
    for y in (-75.8, 36.7):
        ax.add_patch(Rectangle((x - 2.25, y - 4.1), 4.5, 8.2, fill=False, ec="#080", lw=1.4))
ax.annotate("N M5 nut drop-slots 4.5x8.2\n(base<->arm rest bolts, z10)", (72, 36.7), (40, 82), color="#080", fontsize=7.5,
            arrowprops=dict(arrowstyle="-", color="#080", lw=0.6))
for x, y in ((59.3, 100), (-59.3, 100), (108.5, 92.5), (-108.5, 92.5)):
    mark(x, y, "", "#808", r=3.2, dx=0)
ax.annotate("R Ø6.3 teardrop rod channels\n(open below, up the back 5° recline)", (108.5, 92.5), (100, 118), color="#808", fontsize=7.5,
            arrowprops=dict(arrowstyle="-", color="#808", lw=0.6))
ax.annotate("S strap slots 3x30 thru arm-rest floor\n(webbing passes UNDER the floor)", (102, -52.5), (95, -118), color="#a50", fontsize=7.5,
            arrowprops=dict(arrowstyle="-", color="#a50", lw=0.6))
for x in (102, -102):
    ax.add_patch(Rectangle((x - 14, -60), 28, 15, fill=False, ec="#a50", lw=1.0, ls="--"))
    ax.add_patch(Rectangle((x - 12, 52), 24, 25, fill=False, ec="#a50", lw=1.0, ls="--"))
# hidden horizontal channels (dashed)
ax.plot([-158.2, 158.2], [-17.8, -17.8], color="#555", ls="--", lw=1)
ax.text(-150, -24, "X1 Ø6.15 cross channel z10.4, open both outer walls", fontsize=7, color="#555")
for y in (-75.8, 36.7):
    ax.plot([59.4, 163], [y, y], color="#080", ls=":", lw=1); ax.plot([-163, -59.4], [y, y], color="#080", ls=":", lw=1)
for x in (12, -12):
    ax.plot([x, x], [-90, -33], color="#06c", ls=":", lw=1)
ax.text(14, -88, "pommel Ø6.5 rods z7 (from front face)", fontsize=6.5, color="#06c")
ax.plot([-90.3, 90.3], [-86, -86], color="#555", ls=":", lw=0.8)
ax.set_aspect("equal"); ax.set_xlim(-185, 185); ax.set_ylim(-130, 135)
ax.set_xlabel("x mm (+X = chair left side)"); ax.set_ylabel("y mm  (front = -Y, down the page)")
ax.set_title("Chair underside, z = 0 plane (seen from ABOVE through the seat; mirror L/R for a from-below view)\n"
             f"flat contact {down/100:.0f} cm² in one plane; outline {outline.bounds[2]-outline.bounds[0]:.1f} x {outline.bounds[3]-outline.bounds[1]:.1f} mm", fontsize=10)
ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig(f"{HERE}/underside_holes.png", dpi=150); plt.close(fig)

# 2. side profile (silhouette = union of x-projections) with mounts + keep-outs
def proj(m, drop):
    keep = [i for i in range(3) if i != drop]
    tris = m.vertices[m.faces][:, :, keep]
    ps = [shapely.Polygon(t) for t in tris if abs((t[1,0]-t[0,0])*(t[2,1]-t[0,1])-(t[1,1]-t[0,1])*(t[2,0]-t[0,0])) > 1e-3]
    return unary_union(ps)
sil = unary_union([proj(M[n], 0) for n in NAMES]).buffer(0.2)
fig, ax = plt.subplots(figsize=(9, 10))
fillpoly(ax, sil, fc="#dde3ea", ec="k", lw=0.8)
# centre section x=0
s = allm.section(plane_origin=[0, 0, 0], plane_normal=[1, 0, 0])
p, _ = s.to_2D(to_2D=np.array([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0], [0, 0, 0, 1.]]))
for q in p.polygons_full:
    ax.add_patch(MPoly(np.array(q.exterior.coords), closed=True, fc="#9fb3c8", ec="#234", lw=0.8))
ax.axhline(20, color="#06c", lw=0.8, ls="--"); ax.text(-195, 23, "seat top z 20", color="#06c", fontsize=8)
zz = np.array([0, 392]); ax.plot(90 + 0.0875 * zz, zz, color="#06c", ls="--", lw=0.8)
ax.text(40, 330, "back front plane\ny = 90 + 0.0875 z (5° recline)", color="#06c", fontsize=8)
ax.plot(110 + 0.0875 * zz, zz, color="#a00", ls="-", lw=1.4)
ax.text(140, 20, "rear plane y = 110 + 0.0875 z\nFLUSH to car wall, z 0-260", color="#a00", fontsize=8)
ax.add_patch(Rectangle((110, 0), 120, 260, fc="#f2c0c0", alpha=0.35, ec="none"))
for z, lbl in ((231, "M5 z231 x±30 (mid_back, flush zone)"), (296, "M5 z296 x±30"), (373, "M5 z373 x±37.5 (x0 lost to receiver)")):
    y = 110 + 0.0875 * z + 10
    ax.plot([y - 30, y + 2], [z, z], color="#c00", lw=2); ax.plot(y + 2, z, "o", color="#c00")
    ax.text(y + 8, z, lbl, color="#c00", fontsize=7.5, va="center")
ax.add_patch(Rectangle((140, 330), 25, 61, fill=False, ec="#808", lw=1, ls="--"))
ax.text(168, 345, "headrest receiver lens\n(to y 160, z 330-391)\n+ M5 knobs behind", color="#808", fontsize=7.5)
ax.add_patch(Rectangle((100, 391), 70, 160, fill=False, ec="#808", lw=1, ls="--"))
ax.text(172, 470, "headrest mast/pad\n(above z 391)", color="#808", fontsize=7.5)
ax.add_patch(Rectangle((-27, 132), 134, 188, fill=False, ec="#a50", lw=1, ls="--"))
ax.text(-25, 140, "side pads + carriers\n(x ±60-162)", color="#a50", fontsize=7.5)
ax.add_patch(Rectangle((-245, 14), 217, 90, fill=False, ec="#080", lw=1, ls="--"))
ax.text(-243, 90, "pommel (x ±40) + child legs\nforward of pan front y -90", color="#080", fontsize=7.5)
ax.annotate("Ø6.15 cross channel\ny -17.8 z 10.4", (-17.8, 10.4), (-120, -30), fontsize=7.5, arrowprops=dict(arrowstyle="-"))
ax.annotate("side M5 heads (Ø9 cbore)\ny -75.8 / 36.7, z 10", (-75.8, 10), (-200, -55), fontsize=7.5, arrowprops=dict(arrowstyle="-"))
ax.plot([-75.8, 36.7], [10, 10.7], "s", color="#080", ms=4)
ax.plot([-17.8], [10.4], "o", color="#555", ms=4)
cg = out["mass"]["infill20"]["cg"]
ax.plot(cg[1], cg[2], marker="P", color="k", ms=11); ax.text(cg[1] + 6, cg[2] - 10, f"chair CG ({cg[1]:.0f}, {cg[2]:.0f})", fontsize=8)
ax.set_aspect("equal"); ax.set_xlim(-260, 260); ax.set_ylim(-70, 560)
ax.set_xlabel("y mm  (front = left)"); ax.set_ylabel("z mm")
ax.set_title("Side profile (silhouette, dark = x 0 section): existing mounts and keep-outs", fontsize=10)
ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig(f"{HERE}/side_profile_mounts.png", dpi=150); plt.close(fig)

# 3. footprint + plan silhouette
plan = unary_union([proj(M[n], 2) for n in NAMES]).buffer(0.2)
fig, ax = plt.subplots(figsize=(9, 7.5))
fillpoly(ax, plan, fc="#eef1f5", ec="#888", lw=0.6)
ax.add_patch(MPoly(np.array(outline.exterior.coords), closed=True, fill=False, ec="#c00", lw=2))
b = outline.bounds
ax.annotate("", (b[0], b[1] - 12), (b[2], b[1] - 12), arrowprops=dict(arrowstyle="<->"))
ax.text(0, b[1] - 20, f"{b[2]-b[0]:.1f} (z 0 footprint)", ha="center", fontsize=8)
ax.annotate("", (b[2] + 10, b[1]), (b[2] + 10, b[3]), arrowprops=dict(arrowstyle="<->"))
ax.text(b[2] + 14, 0, f"{b[3]-b[1]:.1f}", rotation=90, va="center", fontsize=8)
P = plan.bounds
ax.text(P[0], P[3] + 6, f"plan envelope x {P[0]:.1f}..{P[2]:.1f}, y {P[1]:.1f}..{P[3]:.1f} (top_back receiver reaches y {P[3]:.0f})", fontsize=8, color="#555")
for (x, y) in ((45, -33.4), (-45, -33.4), (45, 54.5), (-45, 54.5), (0, 34.5)):
    ax.plot(x, y, "o", color="#c00")
ax.add_patch(Rectangle((-45, -33.4), 90, 87.9, fill=False, ec="#c00", lw=0.8, ls=":"))
ax.text(0, -40, "M6 pattern 90 x 87.9", color="#c00", ha="center", fontsize=8)
ax.plot(out["mass"]["infill20"]["cg"][0], out["mass"]["infill20"]["cg"][1], "P", color="k", ms=10)
ax.set_aspect("equal"); ax.set_xlim(-200, 200); ax.set_ylim(-125, 185)
ax.set_xlabel("x mm"); ax.set_ylabel("y mm (front = -Y, down)"); ax.grid(alpha=0.25)
ax.set_title("Footprint (red, z = 0 contact outline) over plan silhouette (grey)", fontsize=10)
fig.tight_layout(); fig.savefig(f"{HERE}/footprint.png", dpi=150); plt.close(fig)
print(json.dumps({k: out[k] for k in ("envelope", "mass")}, indent=1))
print(json.dumps({k: v for k, v in out["footprint"].items() if k != "outline_xy"}, indent=1))
