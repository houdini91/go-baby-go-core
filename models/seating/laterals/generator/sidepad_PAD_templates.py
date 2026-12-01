# GbG side pads r5c: the PADDING (foam + neoprene cover), templates generated from the real pad-shell geometry.
#
# The shell outline, its curve, the cover groove and the clip ring are read from the FeatureScript constants
# (featurescript/gbg_sidepad_r5c.fs: PAD_Y0/PAD_Y1/PAD_H/SE_P = the squircle outline, A_REF/B_REF/YC_REF/WRAP = the shell's
# curve round the torso, SHELL_T, GROOVE/GROOVE_D/RING/BARB/UNDERCUT), so a CAD change flows through on the next run.
# If an export with the pad shell is on disk (--stl DIR or the default r5c-x path), the outline, the groove and the ring are
# cross-checked against the mesh and the result is written to padding_numbers.json ("stl_check").
#
# Outputs (models/seating/laterals/padding/):
#   sidepad_padding_A4.pdf        1:1, A4 portrait, 3 pages: foam template, cover pattern (20 mm stack), cover pattern (22 mm stack)
#   foam_template_part_2mm.stl    printed tracing plate for the foam (both layers), FRONT notch
#   foam_bevel_guide.stl          printed 45 deg bevel stencil: lay it on the soft layer, run the blade flat on its slope
#   cover_template_part_2mm.stl   printed tracing plate for the neoprene cover (darts as notches)
#   img/*.png                     previews + the step diagrams used by PRINT_GUIDE.md / docs/sidepads/PAD_padding
#   padding_numbers.json          every number the docs quote (sizes, wrap length, dart widths, material areas)
#
# Frame: the pad seen from the CHILD side, developed flat. u = arc length along the shell's curve (y direction: front = -u,
# toward the child's chest), z = up. The pad is symmetric top/bottom, so ONE template serves the left and the right pad.
#
# Run: <venv with numpy, shapely, manifold3d, trimesh, matplotlib>/python sidepad_PAD_templates.py [--stl DIR] [--no-img]
import os, re, sys, json, math, glob
import numpy as np
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
FS = os.path.join(HERE, "..", "featurescript", "gbg_sidepad_r5c.fs")
OUT = os.path.join(HERE, "..", "padding"); IMG = os.path.join(OUT, "img")
DEFAULT_STL = [os.path.expanduser("~/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad/stl_l61"),
               os.path.join(HERE, "..", "viewer", "review_r5c", "cad", "stl_l61")]

# ---------------------------------------------------------------- CAD constants (read from the .fs) ----------------
def fs_consts(path=FS):
    src = open(path).read()
    def c(name):
        m = re.search(r"const\s+%s\s*=\s*([^;]+);" % name, src)
        if not m: raise SystemExit("constant %s not found in %s" % (name, path))
        v = m.group(1).strip()
        return json.loads(v) if v.startswith("[") else float(v)
    names = ["PAD_Y0", "PAD_Y1", "PAD_H", "SHELL_T", "A_REF", "B_REF", "YC_REF", "WRAP", "SE_P", "GROOVE", "GROOVE_D",
             "RING", "BARB", "UNDERCUT", "COVER_T", "PS_Y", "BARB_LEAD"]
    return {n: c(n) for n in names}
K = fs_consts()

# ---------------------------------------------------------------- padding design constants (this lane) -------------
LAYER_T = 10.0          # each foam layer: 10 mm (bottom = FIRM EVA ~Shore A 50, top = SOFT EVA A 25-35, formamide-free; stacked, NOT glued)
FOAM_INSET = 0.5        # foam outline = shell outline inset 0.5 (= buildCushion)
FOAM_RIM_R = 7.0        # CAD foam child-edge round (= min(10, 0.8 F + 2) - COVER_T at F 20)
BEVEL = 5.0             # 45 deg chamfer legs on the top layer's child edge: stays inside the cover's R7.5 inner rim (checked below)
SHELL_BACK_RIM = 1.5    # the shell's back-face rim round (FS lane 17)
END_SHORT = 0.5         # the cover's edge stops this far above the groove floor (never bunches under the ring)
N_DARTS = 8             # 2 per corner, at equal turning of the outline
DART_RELIEF = 1.5       # extra dart width (total) from RELIEF_FROM before the groove lip to the end: the glued seam stops on the back face,
RELIEF_FROM = 1.0       # the dart stays 1.5 mm open in the groove, so no seam bead / overlap ever sits under the clip ring (ring_fit/)
GUIDE_H, GUIDE_WALL = 8.0, 10.0
PLATE_T = 2.0

# ---------------------------------------------------------------- the shell outline, developed ---------------------
def shell_x(y):
    """the shell's child-face curve (relative x; the FS shellXi without xs - SHELL_T)"""
    t = np.abs((np.asarray(y, float) - K["YC_REF"]) / K["B_REF"])
    ex = K["A_REF"] * np.maximum(1 - t ** 3, 0) ** (1 / 3)
    return -K["WRAP"] * (K["A_REF"] - ex)
_YG = np.linspace(K["PAD_Y0"] - 10, K["PAD_Y1"] + 10, 20001)
_XG = shell_x(_YG)
_SG = np.concatenate([[0], np.cumsum(np.hypot(np.diff(_YG), np.diff(_XG)))])
Y_MID = (K["PAD_Y0"] + K["PAD_Y1"]) / 2
_SG -= np.interp(Y_MID, _YG, _SG)
def develop_y(y): return np.interp(y, _YG, _SG)

def outline_yz(n=1440, ins=0.0):
    """= the FS padOutlineYZ (zc = 0), finer"""
    a = 2 * np.pi * np.arange(n) / n; c, s = np.cos(a), np.sin(a)
    hy = (K["PAD_Y1"] - K["PAD_Y0"]) / 2 - ins; hz = K["PAD_H"] / 2 - ins; p = 2 / K["SE_P"]
    return np.c_[Y_MID + hy * np.sign(c) * np.abs(c) ** p, hz * np.sign(s) * np.abs(s) ** p]
def dev_outline():
    q = outline_yz(); return Polygon(np.c_[develop_y(q[:, 0]), q[:, 1]])
OUT0 = dev_outline()
def off(poly, d):
    """inset d (> 0 inward, < 0 outward), round joins"""
    return poly.buffer(-d, join_style=1, quad_segs=64)

# ---------------------------------------------------------------- cover: the wrap path (mid-surface of the neoprene) --
def wrap_path(stack=20.0, t=None):
    """the cover's mid-surface in a section normal to the edge: list of (d, h), d = inset from the shell outline (+ inward),
       h = height above the shell's child face (+ toward the child). Starts where the flat face ends."""
    t = K["COVER_T"] if t is None else t; T = K["SHELL_T"]; g0 = K["GROOVE"][0]; gd = K["GROOVE_D"]
    rf = FOAM_RIM_R; cd, ch = FOAM_INSET + rf, stack - rf
    pts = []
    for a in np.linspace(0, np.pi / 2, 40):                                    # round the foam's child edge (R rf + t/2)
        pts.append((cd - (rf + t / 2) * math.sin(a), ch + (rf + t / 2) * math.cos(a)))
    side_d = cd - (rf + t / 2)
    rb = SHELL_BACK_RIM; bc = (rb, -T + rb)
    pts.append((side_d, bc[1]))                                                # down the side (outside the shell edge)
    for a in np.linspace(0, np.pi / 2, 20)[1:]:                                # round the shell's back rim
        pts.append((bc[0] - (rb + t / 2) * math.cos(a), bc[1] - (rb + t / 2) * math.sin(a)))
    pts.append((g0, -T - t / 2))                                               # along the back face to the groove lip
    for a in np.linspace(0, np.pi / 2, 12)[1:]:                                # over the lip (sharp: mid radius t/2)
        pts.append((g0 + (t / 2) * math.sin(a), -T - (t / 2) * math.cos(a)))
    pts.append((g0 + t / 2, -T + gd - END_SHORT))                              # down the groove, stop above the floor
    p = np.array(pts); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    marks = {"face_edge": 0.0, "side_start": float(s[39]), "back_edge": float(s[40]),
             "groove_lip": float(s[np.argmin(np.abs(p[:, 0] - g0) + np.abs(p[:, 1] + T + t / 2))]), "end": float(s[-1])}
    return p, s, marks

def cover_pattern(stack=20.0):
    p, s, marks = wrap_path(stack)
    d_f = p[0, 0]
    face = off(OUT0, d_f)
    s_end = s[-1]
    outer = face.buffer(s_end, join_style=1, quad_segs=64)
    ss = np.linspace(0, s_end, 60)
    dd = np.interp(ss, s, p[:, 0])
    Lpat = np.array([face.buffer(x, join_style=1, quad_segs=64).exterior.length for x in ss])
    Ltgt = np.array([off(OUT0, x).exterior.length for x in dd])
    delta = np.maximum(Lpat - Ltgt, 0.0)
    # dart axes: points of the face edge at equal turning of its tangent, (k + 0.5) * 360 / N from the top centre
    ring = np.asarray(face.exterior.coords)[:-1]
    if Polygon(ring).exterior.is_ccw is False: ring = ring[::-1]
    i_top = int(np.argmax(ring[:, 1] - 1e-6 * np.abs(ring[:, 0])))
    ring = np.roll(ring, -i_top, 0)
    tang = np.roll(ring, -1, 0) - np.roll(ring, 1, 0)
    ang = np.unwrap(np.arctan2(tang[:, 1], tang[:, 0])); ang = ang - ang[0]
    darts, axes = [], []
    s_rel = marks["groove_lip"] - RELIEF_FROM
    relief = DART_RELIEF * np.clip((ss - s_rel) / 0.5 + 1.0, 0.0, 1.0)              # 0 before s_rel - 0.5, full from s_rel (0.5 ramp)
    for k in range(N_DARTS):
        target = (k + 0.5) * 2 * np.pi / N_DARTS
        i = int(np.argmin(np.abs(ang - target)))
        p0 = ring[i]; tv = ring[(i + 1) % len(ring)] - ring[i - 1]; tv /= np.linalg.norm(tv)
        n = np.array([tv[1], -tv[0]])                                          # outward for a ccw ring
        L, R_ = [], []
        for x, w in zip(ss, delta / N_DARTS + relief):
            rs = face.buffer(x, join_style=1, quad_segs=64).exterior if x > 1e-6 else face.exterior
            pos = rs.project(Point(p0 + n * x)); Lr = rs.length
            L.append(np.asarray(rs.interpolate((pos - w / 2) % Lr).coords[0]))
            R_.append(np.asarray(rs.interpolate((pos + w / 2) % Lr).coords[0]))
        L, R_ = np.array(L), np.array(R_)
        ext = lambda P: P[-1] + (P[-1] - P[-3]) / np.linalg.norm(P[-1] - P[-3]) * 4.0
        poly = Polygon(np.vstack([[p0], L, [ext(L)], [ext(R_)], R_[::-1]])).buffer(0)
        darts.append(poly); axes.append((p0, n, L, R_))
    pat = outer.difference(unary_union(darts))
    info = {"stack_mm": stack, "wrap_mm": round(float(s_end), 1), "marks_mm": {k: round(v, 1) for k, v in marks.items()},
            "face_edge_inset_mm": round(float(d_f), 1), "darts": N_DARTS,
            "dart_width_at_edge_mm": round(float(delta[-1] / N_DARTS + DART_RELIEF), 1),
            "dart_relief_in_groove_mm": DART_RELIEF, "seam_glued_to_wrap_mm": round(float(s_rel), 1),
            "dart_width_at_back_edge_mm": round(float(np.interp(marks["back_edge"], ss, delta) / N_DARTS), 1),
            "edge_length_after_darts_mm": round(float(Lpat[-1] - delta[-1]), 1), "groove_line_length_mm": round(float(Ltgt[-1]), 1),
            "pattern_bbox_mm": [round(float(v), 1) for v in np.ptp(np.asarray(pat.envelope.exterior.coords), axis=0)],
            "pattern_area_cm2": round(pat.area / 100, 1)}
    return dict(pattern=pat, face=face, outer=outer, darts=darts, axes=axes, path=(p, s, marks), info=info,
                curves={m: (face.buffer(v, join_style=1, quad_segs=64) if v > 0 else face) for m, v in marks.items() if m in ("face_edge", "back_edge", "groove_lip")})

# ---------------------------------------------------------------- foam ----------------------------------------------
def foam_outline(): return off(OUT0, FOAM_INSET)
def bevel_line(): return off(OUT0, FOAM_INSET + BEVEL)
def screw_point():
    return np.array([float(develop_y(K["PS_Y"])), 0.0])
def bevel_check():
    """the chamfered foam corner must stay inside the cover's inner rim (R rf + 0.5, centre inset FOAM_INSET + rf, h stack - rf)"""
    rf = FOAM_RIM_R; c = np.array([FOAM_INSET + rf, 2 * LAYER_T - rf]); r_in = rf + 0.5
    pts = [np.array([FOAM_INSET, 2 * LAYER_T - BEVEL]), np.array([FOAM_INSET + BEVEL, 2 * LAYER_T]),
           np.array([FOAM_INSET + BEVEL / 2, 2 * LAYER_T - BEVEL / 2])]
    return round(float(r_in - max(np.linalg.norm(q - c) for q in pts)), 2)

# ---------------------------------------------------------------- STL cross-check ----------------------------------
def stl_check(stl_dir):
    try:
        import trimesh
    except ImportError:
        return {"status": "COULD NOT LOOK (no trimesh)"}
    f = sorted(glob.glob(os.path.join(stl_dir, "GBG-SP-PD-r5c pad shell.stl")))
    r = sorted(glob.glob(os.path.join(stl_dir, "GBG-SP-RG-r5c clip ring.stl")))
    if not f: return {"status": "COULD NOT LOOK (no pad shell STL in %s)" % stl_dir}
    m = trimesh.load(f[0]); m.apply_scale(1000.0 if m.bounds.max() < 5 else 1.0)
    b = m.bounds; zc = (b[0, 2] + b[1, 2]) / 2
    out = {"stl": f[0], "status": "LOOKED"}
    out["y_range"] = [round(b[0, 1], 2), round(b[1, 1], 2)]
    out["z_height"] = round(b[1, 2] - b[0, 2], 2)
    out["outline_ok"] = bool(abs(b[0, 1] - K["PAD_Y0"]) < 0.1 and abs(b[1, 1] - K["PAD_Y1"]) < 0.1 and abs(out["z_height"] - K["PAD_H"]) < 0.2)
    side = 1.0 if b[0, 0] > 0 else -1.0                                   # +1: right pad (child side = smaller x)
    def hit(y, z, from_child):
        """first surface along x at (y, z): from the child side (child face) or from the back (back face / groove floor)"""
        x0 = (b[0, 0] - 5) if (from_child == (side > 0)) else (b[1, 0] + 5)
        d = np.array([[1.0 if x0 < b[0, 0] else -1.0, 0, 0]])
        loc, _, _ = m.ray.intersects_location(np.array([[x0, y, z]]), d)
        if not len(loc): return np.nan
        return float(loc[np.argmin(np.abs(loc[:, 0] - x0)), 0])
    ztop = b[1, 2]
    # the groove at the pad's mid y, top edge: where the back-face ray lands 2.5 deeper than the back face
    back = hit(Y_MID, zc + 20, False)
    zz = np.arange(ztop - 12, ztop - 0.05, 0.05)
    dep = np.array([abs(hit(Y_MID, z, False) - back) for z in zz])
    ing = zz[np.abs(dep - K["GROOVE_D"]) < 0.3]
    zt_mid = np.interp(Y_MID, outline_yz()[:, 0][outline_yz()[:, 1] > 0][::-1], outline_yz()[:, 1][outline_yz()[:, 1] > 0][::-1]) + zc
    if len(ing):
        out["groove_inset_mesh_vs_fs"] = [[round(float(zt_mid - ing.max()), 2), round(float(zt_mid - ing.min()), 2)], K["GROOVE"]]
        out["groove_depth_mesh_vs_fs"] = [round(float(np.nanmax(dep)), 2), K["GROOVE_D"]]
    if r:
        rg = trimesh.load(r[0]); rg.apply_scale(1000.0 if rg.bounds.max() < 5 else 1.0)
        rb = rg.bounds
        out["ring_y_inset"] = [round(rb[0, 1] - K["PAD_Y0"], 2), round(K["PAD_Y1"] - rb[1, 1], 2)]
        out["ring_ok"] = bool(abs(out["ring_y_inset"][0] - K["RING"][0]) < 0.1)
    # the child face's curve at z = zc + 20: sag and developed (arc) length, mesh vs this generator
    yy = np.linspace(K["PAD_Y0"] + 3, K["PAD_Y1"] - 3, 83)
    xx = np.array([hit(y, zc + 20, True) for y in yy]) * side
    ok = ~np.isnan(xx)
    L_mesh = float(np.sum(np.hypot(np.diff(yy[ok]), np.diff(xx[ok]))))
    L_gen = float(develop_y(yy[ok][-1]) - develop_y(yy[ok][0]))
    out["child_face_arc_mesh_vs_gen_mm"] = [round(L_mesh, 2), round(L_gen, 2)]
    out["child_face_sag_front_mesh_vs_gen_mm"] = [round(float(xx[ok].max() - xx[ok][0]), 2), round(float(shell_x(yy[ok]).max() - shell_x(yy[ok][0])), 2)]
    return out

# ---------------------------------------------------------------- drawing helpers -----------------------------------
def _plot_poly(ax, poly, ox, oy, **kw):
    geoms = getattr(poly, "geoms", [poly])
    for g in geoms:
        x, y = g.exterior.xy; ax.plot(np.asarray(x) + ox, np.asarray(y) + oy, **kw)
        for h in g.interiors:
            x, y = h.xy; ax.plot(np.asarray(x) + ox, np.asarray(y) + oy, **kw)
def _scale_bar(ax, x0, y0):
    ax.plot([x0, x0 + 100], [y0, y0], color="k", lw=0.8)
    for x in range(0, 101, 10): ax.plot([x0 + x, x0 + x], [y0, y0 + (3 if x % 50 == 0 else 1.6)], color="k", lw=0.5)
    ax.text(x0 + 50, y0 - 3.5, "100 mm: measure this before cutting (print at 100 % / actual size)", ha="center", va="top", fontsize=6.5)
def _page(fig_w=210.0, fig_h=297.0):
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(fig_w / 25.4, fig_h / 25.4)); ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, fig_w); ax.set_ylim(0, fig_h); ax.set_aspect("equal"); ax.axis("off"); return fig, ax
def _front_arrow(ax, x, y, pts_left=True):
    ax.annotate("", xy=(x - 14, y), xytext=(x, y), arrowprops=dict(arrowstyle="-|>", lw=0.8, color="k"))
    ax.text(x - 16, y, "FRONT\n(chest)", ha="right", va="center", fontsize=6.5)

def page_foam(ax):
    f, bv = foam_outline(), bevel_line()
    c = np.asarray(f.centroid.coords[0]); ox, oy = 105 - c[0], 170 - c[1]
    _plot_poly(ax, f, ox, oy, color="k", lw=0.7)
    _plot_poly(ax, bv, ox, oy, color="#c0392b", lw=0.5, ls=(0, (3, 2)))
    zt = f.bounds[3]; zb = f.bounds[1]
    for y0, sgn in ((zt, -1), (zb, 1)):
        ax.plot([ox, ox], [y0 + oy, y0 + oy + sgn * 4], color="k", lw=0.6)
    sp = screw_point()
    ax.add_patch(__import__("matplotlib").patches.Circle((sp[0] + ox, sp[1] + oy), 5.3, fill=False, lw=0.4, ls=":", ec="#555"))
    ax.text(sp[0] + ox, sp[1] + oy - 7.5, "pad screw head\n(under the foam:\nnothing to cut)", ha="center", va="top", fontsize=5, color="#555")
    _front_arrow(ax, f.bounds[0] + ox - 3, oy + 0)
    w, h = np.ptp(np.asarray(f.envelope.exterior.coords), axis=0)
    ax.text(105, 275, "GbG side pad r5c - FOAM template (1:1)", ha="center", fontsize=11, weight="bold")
    ax.text(105, 266, "Cut 2 per pad, 4 per kit. Same template for both pads: write FRONT on each piece; that end goes to the shell's front (the end that curls in).\n"
            "Layer 1 (against the shell): 10 mm FIRM EVA (~Shore A 50).  Layer 2 (toward the child): 10 mm SOFT EVA (A 25-35, formamide-free EN71 mat).\n"
            "Do NOT glue the layers: the cover holds the stack.",
            ha="center", va="top", fontsize=7.2)
    ax.text(105, oy + zb - 12,
            "Solid line = cut, knife upright, 2-3 light passes.  Size %.0f x %.0f mm.\n"
            "Red dashed = bevel line (%.0f mm in): on LAYER 2 only, cut the 45 deg bevel from this line down to the edge\n"
            "(use the printed bevel guide). Notches = top/bottom centre line. Layer 1 keeps a square edge." % (w, h, BEVEL),
            ha="center", va="top", fontsize=7)
    _scale_bar(ax, 55, 40)

def page_cover(ax, cp, title_extra=""):
    pat = cp["pattern"]; c = np.asarray(cp["face"].centroid.coords[0]); ox, oy = 105 - c[0], 150 - c[1]
    _plot_poly(ax, pat, ox, oy, color="k", lw=0.7)
    _plot_poly(ax, cp["face"], ox, oy, color="#2f6fb5", lw=0.45, ls=(0, (4, 2)))
    _plot_poly(ax, cp["curves"]["back_edge"], ox, oy, color="#999", lw=0.35, ls=(0, (1, 1.5)))
    for p0, n, L, R_ in cp["axes"]:
        ax.plot([p0[0] + ox], [p0[1] + oy], marker="o", ms=1.6, color="#c0392b")
    _front_arrow(ax, pat.bounds[0] + ox - 3, oy)
    i = cp["info"]
    ax.text(105, 284, "GbG side pad r5c - NEOPRENE COVER pattern (1:1)%s" % title_extra, ha="center", fontsize=11, weight="bold")
    ax.text(105, 276, "3 mm neoprene (grey). Cut 1 per pad, 2 per kit (+2 for a spare set). Same pattern for both pads (FRONT to the shell's front).\n"
            "Trace on the INSIDE (rubber) face with a silver pen. Cut the outline and the %d V darts with sharp scissors or a fresh blade." % N_DARTS,
            ha="center", va="top", fontsize=7.2)
    ax.text(105, pat.bounds[1] + oy - 6,
            "Blue dashed = where the flat face ends (the foam's edge round starts): centre the foam inside it.\n"
            "Grey dotted = the shell's back edge after wrapping.  Red dots = dart tips: glue each dart shut EDGE TO EDGE (butt, never overlap)\n"
            "with Aquaseal NEO / wetsuit cement (both cut faces, 2 thin coats, tacky, pinch) up to the small step; the last %.0f mm past the step\n"
            "stays open (%.1f mm gap in the groove, under the ring). From the blue line it is %.0f mm round the edge to the shell's back edge,\n"
            "then over the back and %.1f mm down into the groove; the clip ring holds it. Stack %.0f mm foam + 3 mm cover; size %.0f x %.0f mm."
            % (i["wrap_mm"] - i["seam_glued_to_wrap_mm"], DART_RELIEF, i["marks_mm"]["back_edge"], K["GROOVE_D"] - END_SHORT, i["stack_mm"], *i["pattern_bbox_mm"]),
            ha="center", va="top", fontsize=6.8)
    _scale_bar(ax, 55, 22)

# ---------------------------------------------------------------- printed parts --------------------------------------
def _cs(poly):
    from manifold3d import CrossSection as CS
    geoms = getattr(poly, "geoms", [poly]); loops = []
    for g in geoms:
        e = np.asarray(g.exterior.coords)[:-1]
        if not LinearRingCCW(e): e = e[::-1]
        loops.append(e.tolist())
        for h in g.interiors:
            q = np.asarray(h.coords)[:-1]
            if LinearRingCCW(q): q = q[::-1]
            loops.append(q.tolist())
    return CS(loops)
def LinearRingCCW(pts):
    x, y = pts[:, 0], pts[:, 1]; return 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y) > 0
def _save(m, name):
    import trimesh
    me = m.to_mesh(); tm = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts))
    tm.export(os.path.join(OUT, name)); b = m.bounding_box()
    return {"file": name, "status": str(m.status()), "volume_cm3": round(m.volume() / 1000, 1),
            "size_mm": [round(b[3] - b[0], 1), round(b[4] - b[1], 1), round(b[5] - b[2], 1)], "watertight": bool(tm.is_watertight)}
def _front_notch(poly, depth=4.0):
    x0 = poly.bounds[0]
    return Polygon([(x0 - 1, -3), (x0 + depth, 0), (x0 - 1, 3)])
def stencils(cp20):
    from manifold3d import Manifold as M
    res = []
    f = foam_outline()
    notch = unary_union([_front_notch(f), Polygon([(-3, f.bounds[3] + 1), (3, f.bounds[3] + 1), (0, f.bounds[3] - 3.5)]),
                         Polygon([(-3, f.bounds[1] - 1), (0, f.bounds[1] + 3.5), (3, f.bounds[1] - 1)])])
    plate = f.difference(notch).difference(Point(screw_point()).buffer(2.0))             # pen hole at the pad screw
    window = off(f, 14.0)                                                                  # light: a window in the middle
    res.append(_save(_cs(plate.difference(window)).extrude(PLATE_T), "foam_template_part_2mm.stl"))
    # bevel guide: 45 deg frustum, bottom = the bevel line, rising inward; ring wall GUIDE_WALL at the top
    bv = bevel_line()
    bot = _cs(bv).extrude(0.01); top = _cs(off(bv, GUIDE_H)).extrude(0.01).translate([0, 0, GUIDE_H - 0.01])
    fr = M.batch_hull([bot, top])
    hole = _cs(off(bv, GUIDE_H + GUIDE_WALL)).extrude(GUIDE_H + 2).translate([0, 0, -1])
    fn = _cs(_front_notch(off(bv, GUIDE_H), 5.0)).extrude(GUIDE_H + 2).translate([0, 0, -1])
    g = fr - hole - fn
    r = _save(g, "foam_bevel_guide.stl")
    conv = bv.convex_hull.area / bv.area - 1
    r["note"] = "convex outline: hull exact (hull/area - 1 = %.4f)" % conv
    res.append(r)
    pat = cp20["pattern"]
    marks = unary_union([Point(p0).buffer(1.5) for p0, n, L, R_ in cp20["axes"]] + [_front_notch(pat, 5.0)])
    res.append(_save(_cs(pat.difference(marks).difference(off(cp20["face"], 12.0))).extrude(PLATE_T), "cover_template_part_2mm.stl"))
    return res

# ---------------------------------------------------------------- diagrams ------------------------------------------
COL = dict(shell="#4a90d9", ring="#e8a33d", hd="#3a3f47", soft="#8c96a3", cover="#1d6b4f", glue="#c0392b")
def section_shapes(stack=20.0):
    T = K["SHELL_T"]; g0, g1 = K["GROOVE"]; gd = K["GROOVE_D"]; R0, R1, RT = K["RING"]; uc = K["UNDERCUT"]
    W = 26.0                                                            # how far inward the section is drawn
    shell = Polygon([(0, 0), (W, 0), (W, -T), (SHELL_BACK_RIM, -T)] + [(SHELL_BACK_RIM - SHELL_BACK_RIM * math.sin(a), -T + SHELL_BACK_RIM - SHELL_BACK_RIM * math.cos(a)) for a in np.linspace(0, np.pi / 2, 10)])
    groove = Polygon([(g0, -T - 1), (g1, -T - 1), (g1, -T + gd - 1.0), (uc, -T + gd - 1.0), (uc, -T + gd), (g0, -T + gd)])
    shell = shell.difference(groove)
    bb, bl = K["BARB"], K["BARB_LEAD"]                                  # barb with its 45 deg lead-in on the inner bottom edge
    ring = Polygon([(R0, -T), (R1, -T), (R1, -T + RT), (R0, -T + RT)]).union(
        Polygon([(R0 + 0.6, -T + gd - 0.85), (R1 + bb, -T + gd - 0.85), (R1 + bb, -T + gd - 0.15 - bl), (R1 + bb - bl, -T + gd - 0.15), (R0 + 0.6, -T + gd - 0.15)]))
    hd = Polygon([(FOAM_INSET, 0), (W, 0), (W, LAYER_T), (FOAM_INSET, LAYER_T)])
    top = stack - LAYER_T
    soft = Polygon([(FOAM_INSET, LAYER_T), (W, LAYER_T), (W, stack), (FOAM_INSET + BEVEL, stack), (FOAM_INSET, stack - BEVEL)])
    p, s, marks = wrap_path(stack)
    face = [(W, p[0, 1]), tuple(p[0])]
    line = LineString(face + [tuple(q) for q in p])
    cover = line.buffer(K["COVER_T"] / 2, cap_style=2, join_style=1)
    return dict(shell=shell, ring=ring, hd=hd, soft=soft, cover=cover, W=W)

def _draw_section(ax, sh, X=lambda d: -d, alpha=1.0, labels=True, show=("shell", "ring", "hd", "soft", "cover")):
    import matplotlib.patches as mp
    for k in show:
        g = sh[k]
        for gg in getattr(g, "geoms", [g]):
            xy = np.asarray(gg.exterior.coords); xy = np.c_[X(xy[:, 0]), xy[:, 1]]
            ax.add_patch(mp.Polygon(xy, closed=True, fc=COL[k if k != "hd" else "hd"], ec="k", lw=0.4, alpha=alpha))

def img_section(stl_info):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    sh = section_shapes()
    fig, ax = plt.subplots(figsize=(7.2, 5.0), dpi=130)
    _draw_section(ax, sh)
    ax.set_aspect("equal"); ax.set_xlim(-sh["W"] + 0.5, 9); ax.set_ylim(-10, 25)
    ax.set_xlabel("mm, outward from the shell's edge  ->"); ax.set_ylabel("mm above the shell's child face")
    t = [("pad shell (PETG)", (-20, -2.6), "shell"), ("clip ring + barb", (-6.6, -9.0), "ring"),
         ("layer 1: 10 mm firm EVA", (-22, 5), "hd"), ("layer 2: 10 mm soft EVA", (-22, 15), "soft"), ("3 mm neoprene cover", (-14, 23.2), "cover")]
    for s_, xy, k in t: ax.text(*xy, s_, fontsize=8, color="w" if k in ("hd", "shell", "cover") else "k", weight="bold")
    ax.annotate("45 deg bevel, %g mm legs" % BEVEL, xy=(-(FOAM_INSET + BEVEL / 2), 20 - BEVEL / 2), xytext=(1, 13), fontsize=7.5, arrowprops=dict(arrowstyle="->", lw=0.6))
    ax.annotate("cover edge: %.1f mm into the groove,\nsqueezed 3 -> 2.4 mm by the ring" % (K["GROOVE_D"] - END_SHORT),
                xy=(-4.4, -3.4), xytext=(1, -8.6), fontsize=7.5, arrowprops=dict(arrowstyle="->", lw=0.6))
    ax.set_title("Section across the pad's edge (real CAD numbers: %s)" % os.path.basename(FS), fontsize=8.5)
    fig.tight_layout(); fig.savefig(os.path.join(IMG, "section.png")); plt.close(fig)

def img_previews(cp20):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(9, 4.6), dpi=120)
    ax = axs[0]; f = foam_outline(); _plot_poly(ax, f, 0, 0, color="k", lw=1); _plot_poly(ax, bevel_line(), 0, 0, color=COL["glue"], lw=0.8, ls="--")
    ax.set_title("foam: cut 2 per pad (red = bevel line, soft layer)", fontsize=9); ax.set_aspect("equal"); ax.axis("off")
    ax.annotate("", xy=(f.bounds[0] - 14, 0), xytext=(f.bounds[0] - 2, 0), arrowprops=dict(arrowstyle="-|>")); ax.text(f.bounds[0] - 15, 4, "FRONT", fontsize=7, ha="right")
    ax = axs[1]; _plot_poly(ax, cp20["pattern"], 0, 0, color="k", lw=1); _plot_poly(ax, cp20["face"], 0, 0, color=COL["shell"], lw=0.8, ls="--")
    for p0, n, L, R_ in cp20["axes"]: ax.plot(*p0, "o", ms=3, color=COL["glue"])
    ax.set_title("neoprene cover: %d darts, glue each shut" % N_DARTS, fontsize=9); ax.set_aspect("equal"); ax.axis("off")
    fig.tight_layout(); fig.savefig(os.path.join(IMG, "templates.png")); plt.close(fig)

def img_steps(cp20):
    """seven simple step sketches, all drawn from the same real section / pattern"""
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.patches as mp
    sh = section_shapes(); fig, axs = plt.subplots(2, 4, figsize=(13, 6.6), dpi=115); axs = axs.ravel()
    def sec(ax, show, xl=(-26, 9), yl=(-14, 36)):
        _draw_section(ax, sh, show=show); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off")
    # 1 cut
    ax = axs[0]; f = foam_outline(); _plot_poly(ax, f, 0, 0, color="k", lw=1.2)
    ax.add_patch(mp.Rectangle((f.bounds[0] - 8, f.bounds[1] - 8), np.ptp([f.bounds[0], f.bounds[2]]) + 16, np.ptp([f.bounds[1], f.bounds[3]]) + 16, fc=COL["soft"], alpha=0.25))
    ax.plot([f.bounds[2] - 6, f.bounds[2] + 10], [f.bounds[3] - 20, f.bounds[3] + 6], color="k", lw=2.2); ax.text(f.bounds[2] + 10, f.bounds[3] + 8, "knife upright", fontsize=7)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title("1  Trace + cut 2 layers", fontsize=9)
    # 2 bevel
    ax = axs[1]; sec(ax, ("hd", "soft"), yl=(-8, 32))
    gx = [-(FOAM_INSET + BEVEL), -(FOAM_INSET + BEVEL + GUIDE_H), -(FOAM_INSET + BEVEL + GUIDE_H + GUIDE_WALL), -(FOAM_INSET + BEVEL + GUIDE_H + GUIDE_WALL)]
    ax.add_patch(mp.Polygon([(gx[0], 20), (gx[1], 20 + GUIDE_H), (gx[2], 20 + GUIDE_H), (gx[3], 20)], fc=COL["ring"], ec="k", lw=0.4))
    ax.plot([-(FOAM_INSET + BEVEL) + 6, -(FOAM_INSET - 1) - 8], [14 + 0, 14 + 0], alpha=0)
    ax.plot([-(FOAM_INSET) + 1, -(FOAM_INSET + BEVEL + GUIDE_H) - 3], [20 - BEVEL - 1, 20 + GUIDE_H + 3], color="k", lw=1.6)
    ax.text(-25, -1.5, "printed guide (orange) on layer 2;\nblade flat on its 45 deg slope", fontsize=7, va="top")
    ax.set_title("2  Bevel the soft layer", fontsize=9)
    # 3 glue layers
    ax = axs[2]; sec(ax, ("shell", "hd", "soft"))
    ax.text(-25, 35, "firm layer on the shell, soft layer\n(bevel up) on top. NO glue: not\nbetween the layers, not to the shell;\nthe cover holds the stack", fontsize=7, va="top")
    ax.set_title("3  Stack (no glue)", fontsize=9)
    # 4 glue darts
    ax = axs[3]; pat = cp20["pattern"]; _plot_poly(ax, pat, 0, 0, color="k", lw=0.8)
    p0, n, L, R_ = cp20["axes"][1]; ax.fill(np.r_[p0[0], L[:, 0], R_[::-1, 0]], np.r_[p0[1], L[:, 1], R_[::-1, 1]], color=COL["glue"], alpha=0.6)
    ax.annotate("Aquaseal NEO on both cut faces,\ntacky, pinch EDGE TO EDGE;\nstop at the step (end stays open)", xy=L[len(L) // 2], xytext=(-20, -10), fontsize=7, arrowprops=dict(arrowstyle="->", lw=0.6))
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title("4  Glue the %d darts shut" % N_DARTS, fontsize=9)
    # 5 wrap
    ax = axs[4]; sec(ax, ("shell", "hd", "soft", "cover"))
    ax.annotate("", xy=(-4.4, -4.0), xytext=(4, -9), arrowprops=dict(arrowstyle="-|>", lw=1.0)); ax.text(-25, -13.5, "pad face-down in the cover;\ntuck the edge into the groove", fontsize=7)
    ax.set_title("5  Wrap", fontsize=9)
    # 6 clip
    ax = axs[5]; sec(ax, ("shell", "hd", "soft", "cover", "ring"))
    ax.annotate("", xy=(-6.6, -4.5), xytext=(-6.6, -9.5), arrowprops=dict(arrowstyle="-|>", lw=1.2)); ax.text(-25, -13.5, "press the ring in all round\nuntil the barb clicks", fontsize=7)
    ax.set_title("6  Clip the ring", fontsize=9)
    # 7 remove
    ax = axs[6]; sec(ax, ("shell", "hd", "soft", "cover", "ring"))
    ax.annotate("", xy=(-6.6, -12), xytext=(-6.6, -5.0), arrowprops=dict(arrowstyle="-|>", lw=1.2, color=COL["glue"])); ax.text(-25, -13.5, "small flat screwdriver in the\nring's notch (top/bottom centre):\ntwist, lift, run it round", fontsize=7)
    ax.set_title("7  Remove to wash", fontsize=9)
    ax = axs[7]; ax.axis("off")
    ax.text(0, 0.95, "Cover GLUED to the ring (contact\ncement, once): one unit comes off.\nHand-wash the unit at 30 C, mild soap\n(PETG ring is fine); dry flat in the\nshade (no dryer / heater / sun).\nWipe the EVA. Refit when fully dry.\n\nNew cover: air it several days in a\nventilated room (cement smell gone)\nbefore the child uses it.\n\nHeat: keep pads off the dash and\nrear shelf (PETG softens ~70 C).", va="top", fontsize=7.5)
    fig.tight_layout(); fig.savefig(os.path.join(IMG, "steps.png")); plt.close(fig)

# ---------------------------------------------------------------- main -----------------------------------------------
def main():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages
    args = sys.argv[1:]
    stl_dir = args[args.index("--stl") + 1] if "--stl" in args else next((d for d in DEFAULT_STL if os.path.isdir(d)), None)
    os.makedirs(IMG, exist_ok=True)
    cp20, cp22 = cover_pattern(20.0), cover_pattern(22.0)
    with PdfPages(os.path.join(OUT, "sidepad_padding_A4.pdf")) as pdf:
        fig, ax = _page(); page_foam(ax); pdf.savefig(fig); fig.savefig(os.path.join(IMG, "page1_foam.png"), dpi=60); plt.close(fig)
        fig, ax = _page(); page_cover(ax, cp20, " - 20 mm foam (standard)"); pdf.savefig(fig); fig.savefig(os.path.join(IMG, "page2_cover20.png"), dpi=60); plt.close(fig)
        fig, ax = _page(); page_cover(ax, cp22, " - 22 mm foam (12 mm soft layer)"); pdf.savefig(fig); plt.close(fig)
    parts = stencils(cp20)
    f = foam_outline()
    fw, fh = np.ptp(np.asarray(f.envelope.exterior.coords), axis=0)
    nums = {"source_fs": os.path.relpath(FS, os.path.join(HERE, "..")), "fs_constants": K,
            "foam": {"outline_mm": [round(float(fw), 1), round(float(fh), 1)], "area_cm2": round(f.area / 100, 1), "layers": 2, "layer_t_mm": LAYER_T,
                     "bevel_mm": BEVEL, "bevel_margin_inside_cover_rim_mm": bevel_check(),
                     "front_curl_mm": round(float(shell_x(K["PAD_Y1"]) - shell_x(K["PAD_Y0"])), 1),
                     "developed_vs_projected_length_mm": [round(float(develop_y(K["PAD_Y1"]) - develop_y(K["PAD_Y0"])), 2), K["PAD_Y1"] - K["PAD_Y0"]]},
            "cover_20": cp20["info"], "cover_22": cp22["info"], "printed_parts": parts,
            "stl_check": stl_check(stl_dir) if stl_dir else {"status": "COULD NOT LOOK (no export dir found)"}}
    if "--no-img" not in args:
        img_section(nums["stl_check"]); img_previews(cp20); img_steps(cp20)
    docs = os.path.join(HERE, "..", "..", "..", "..", "docs", "sidepads", "PAD_padding", "img")       # the review page's copies
    if os.path.isdir(os.path.dirname(docs)) and "--no-img" not in args:
        import shutil; os.makedirs(docs, exist_ok=True)
        for n in ("section.png", "steps.png", "templates.png", "page1_foam.png", "page2_cover20.png"): shutil.copy(os.path.join(IMG, n), docs)
    with open(os.path.join(OUT, "padding_numbers.json"), "w") as fh_:
        json.dump(nums, fh_, indent=1, default=float)
    print(json.dumps({k: nums[k] for k in ("foam", "cover_20", "cover_22", "printed_parts", "stl_check")}, indent=1, default=float))

if __name__ == "__main__":
    main()
