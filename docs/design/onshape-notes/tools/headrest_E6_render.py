import os, sys, math, glob, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E6_geom as G, headrest_E3_geom as E, headrest_E4_geom as G4
from mock3d import kid, box, load_stl
from zrender import ZScene as Scene
CH = "<scratchpad>/chairmesh"
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "addons", "headrest", "E_v06", "img"); os.makedirs(OUT, exist_ok=True)
STL = os.path.join(ROOT, "print", "stl", "headrest_E_v06"); os.makedirs(STL, exist_ok=True)
CC, FOAM, STEEL, BTN = "#cdb89c", "#3a3f47", "#9aa0a6", "#f2b632"
T = G.tris; _TB = {}
def chair(s):
    if "tb" not in _TB: _TB["tb"] = G.top_back_receiver()
    for f in sorted(glob.glob(os.path.join(CH, "chair_*.stl"))):
        if not f.endswith("chair_top_back.stl"): s.add(load_stl(f), CC, 1.0)
    s.add(T(_TB["tb"]), CC); return s
def add(s, n, H, mount=True, alpha=1.0, skip=()):
    A = G.assembly(n, H)
    for k, col in (("mast", CC), ("cradle", CC), ("foam", FOAM)):
        if k not in skip: s.add(T(A[k]), col, alpha)
    s.add(T(G4.cross_bolts()), STEEL, alpha)
    if mount: s.add(T(G.button_mount(n, H, 1)), CC, alpha); s.add(T(G.pvc_button(n, H, 1)), BTN, alpha)
    s.add(T(G.slot_plug(n, H, -1)), CC, alpha)
def views():
    for nm, big, n, H, az, el in (("front", True, 0, 110, -58, 14), ("rear", True, 0, 110, 128, 20), ("side", True, 0, 110, 180, 3), ("rear_low", False, 0, 25, 150, 14)):
        s = chair(Scene()); kid(s, big=big, gap=0, alpha=0.4); add(s, n, H, mount=nm != "rear_low")
        s.render(os.path.join(OUT, f"E6_{nm}.png"), az=az, el=el, size=(5.4, 6.4), dpi=115)
    for nm, az, el in (("back", 155, 12), ("back_side", 205, 8), ("back_high", 170, 35)):
        s = chair(Scene()); add(s, 0, 75, mount=False)
        s.render(os.path.join(OUT, f"E6_{nm}.png"), az=az, el=el, size=(6, 6.6), dpi=115, focus=((0, 120, 490), 125))
def parts():
    n, H = 0, 75
    s = chair(Scene()); A = G.assembly(n, H)
    s.add(T(A["mast"]), CC); s.add(T(A["cradle"].translate([0, 0, 85])), CC); s.add(T(A["foam"].translate([0, 0, 85])), FOAM)
    s.render(os.path.join(OUT, "E6_pocket.png"), az=150, el=12, size=(6, 6.6), dpi=115, focus=((0, 120, 540), 135),
             labels=[((0, 175, 600), "pocket in the cradle back,\nflush surround", (30, 40)), ((0, 165, 520), "yoke nests in flush;\ncurved tongue + 3 hidden M3", (40, -30))])
    zc, cy = G.frame(n, H)
    p, phi = E.ell_pose(E.MB_ANG); a = math.radians(phi); rad = np.array([math.sin(a), math.cos(a), 0])
    s = Scene(); s.add(T(A["cradle"]), CC); s.add(T(A["foam"]), FOAM)
    off = (G4.recline_pts(rad * 35) - G4.recline_pts([0, 0, 0])).tolist()
    s.add(T(G.button_mount(n, H, 1, -5).translate(off)), "#d8c4a6")
    ctr = G4.recline_pts(p + rad * 11 + np.array([0, cy, zc + 5]))
    zp3, cy3 = E.cradle_frame(0, 50)
    scr = G4._to_here(E.M.batch_boolean([E.place(E.ycyl(3.0, 15, x, E.R_IN - 1, z) + E.ycyl(5.6, 1.7, x, E.R_IN - 1.6, z), E.MB_ANG) for x, z in E.MOUNT_SCREWS], 0).translate([0, cy3, zp3]), n, H)
    s.add(T(scr), STEEL)
    s.render(os.path.join(OUT, "E6_tri.png"), az=-15, el=18, size=(6.4, 5.4), dpi=115, focus=(ctr.tolist(), 70),
             labels=[(ctr.tolist(), "triangle pocket, 5.8 mm deep, rounded,\nclick dimples", (-250, 60)),
                     ((ctr + np.array(off) * 1.3).tolist(), "2x M3 from inside the cradle (under the foam)\ninto nuts in side slots of the mount", (20, -80))])
    s = Scene(); s.add(T(A["cradle"]), CC, 0.35); s.add(T(G.button_mount(n, H, 1, -5)), "#d8c4a6"); s.add(T(G.pvc_button(n, H, 1, -5)), BTN); s.add(T(scr), STEEL)
    s.render(os.path.join(OUT, "E6_screws.png"), az=-60, el=10, size=(6, 5), dpi=115, focus=(ctr.tolist(), 60), title="Screws go head-side -> mount, below the PVC; nut slots open to the side")
    s = Scene(); s.add(T(A["cradle"]), CC); s.add(T(A["foam"]), FOAM); s.add(T(G.slot_plug(n, H, -1)), CC)
    ctr2 = G4.recline_pts(np.array([-p[0] - 11 * rad[0], p[1] + 11 * rad[1], 0]) + np.array([0, cy, zc + 5]))
    s.render(os.path.join(OUT, "E6_plug.png"), az=-160, el=18, size=(5, 4.6), dpi=115, focus=(ctr2.tolist(), 55), title="No button: blanking triangle, flush")
def prints():
    import trimesh
    PV = G4.PIV
    unrec = lambda m: m.translate([-PV[0], -PV[1], -PV[2]]).rotate([G4.TH, 0, 0]).translate(list(PV))
    def save(m, nm):
        b = m.bounding_box(); m = m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]]); me = m.to_mesh()
        trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False).export(os.path.join(STL, f"gbg_headrest_E_v06_{nm}.stl")); return m
    for H in G.HEIGHTS:
        for n in G.REACH: save(unrec(G.mast(n, H)).rotate([-90, 0, 0]), f"mast_H{H}_R{'m' if n < 0 else ''}{abs(n)}")
    save(unrec(G.cradle(0, 50)), "cradle"); save(G.top_back_receiver(), "top_back_with_receiver"); save(E.slot_plug(), "slot_plug")
    for y in E.MB_YAWS:
        for sd, nm in ((1, "R"), (-1, "L")): save(unrec(G.button_mount(0, 50, sd, y)), f"button_mount_{nm}{'m' if y < 0 else ''}{abs(y)}")
if __name__ == "__main__":
    for w in sys.argv[1:]: globals()[w](); print("ok", w)
