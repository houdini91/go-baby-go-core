import os, sys, math, glob, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E5_geom as G, headrest_E3_geom as E, headrest_E4_geom as G4
from mock3d import kid, box, load_stl
from zrender import ZScene as Scene
CH = "<scratchpad>/chairmesh"
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "addons", "headrest", "E_v05", "img"); os.makedirs(OUT, exist_ok=True)
STL = os.path.join(ROOT, "print", "stl", "headrest_E_v05"); os.makedirs(STL, exist_ok=True)
CC, FOAM, STEEL, BTN = "#cdb89c", "#3a3f47", "#9aa0a6", "#f2b632"
T = G.tris; _TB = {}
def chair(s):
    if "tb" not in _TB: _TB["tb"] = G.top_back_receiver()
    for f in sorted(glob.glob(os.path.join(CH, "chair_*.stl"))):
        if not f.endswith("chair_top_back.stl"): s.add(load_stl(f), CC, 1.0)
    s.add(T(_TB["tb"]), CC); return s
def add(s, n, H, mount=True, alpha=1.0):
    A = G.assembly(n, H)
    s.add(T(A["mast"]), CC, alpha); s.add(T(A["cradle"]), CC, alpha); s.add(T(A["foam"]), FOAM, alpha)
    s.add(T(G4.cross_bolts()), STEEL, alpha); s.add(T(G.glove_bolts(n, H)), STEEL, alpha)
    if mount: s.add(T(G.button_mount(n, H, 1)), CC, alpha); s.add(T(G.pvc_button(n, H, 1)), BTN, alpha)
    s.add(T(G.slot_plug(n, H, -1)), CC, alpha)
    return A
def views():
    for nm, big, n, H, az, el in (("front", True, 0, 110, -58, 14), ("rear", True, 0, 110, 128, 20), ("side", True, 0, 110, 180, 3), ("rear_low", False, 0, 25, 150, 14)):
        s = chair(Scene()); kid(s, big=big, gap=0, alpha=0.4); add(s, n, H, mount=nm != "rear_low")
        s.render(os.path.join(OUT, f"E5_{nm}.png"), az=az, el=el, size=(5.4, 6.4), dpi=115)
    s = chair(Scene()); add(s, 0, 75, mount=False)
    s.render(os.path.join(OUT, "E5_back.png"), az=155, el=12, size=(6, 6.6), dpi=115, focus=((0, 120, 490), 130))
    s = chair(Scene()); add(s, 0, 75, mount=False)
    s.render(os.path.join(OUT, "E5_back_side.png"), az=200, el=10, size=(5, 6.6), dpi=115, focus=((0, 100, 490), 130))
def glove():
    n, H = 0, 75; A = G.assembly(n, H)
    s = chair(Scene()); s.add(T(A["mast"]), CC); s.add(T(A["cradle"].translate([0, 0, 70])), CC); s.add(T(A["foam"].translate([0, 0, 70])), FOAM)
    s.add(T(G.glove_bolts(n, H).translate([-60, 0, 70])), STEEL)
    s.render(os.path.join(OUT, "E5_glove.png"), az=150, el=-8, size=(6, 6.4), dpi=115, focus=((0, 120, 520), 120),
             labels=[((0, 160, 548), "glove moulded into the cradle back\n(open at the bottom)", (30, 50)), ((0, 160, 505), "mast arm slides up into it", (40, -10)),
                     ((-60, 160, 520), "2x M4 cross-bolts", (-150, -30))])
    s = Scene(); c = G.cradle_local(); s.add(T(c), CC); f = G.foam(0, 0)
    s.render(os.path.join(OUT, "E5_cradle_back.png"), az=110, el=18, size=(6, 5), dpi=115, title="Cradle: rounded wings and edges, glove on the back")
def prints():
    import trimesh
    unrec = lambda m: m.translate([-PV[0], -PV[1], -PV[2]]).rotate([G.TH, 0, 0]).translate(list(PV))
    PV = G.PIV
    def save(m, nm):
        b = m.bounding_box(); m = m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]]); me = m.to_mesh()
        trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False).export(os.path.join(STL, f"gbg_headrest_E_v05_{nm}.stl")); return m
    for H in G.HEIGHTS:
        for n in G.REACH: save(unrec(G.mast(n, H)).rotate([-90, 0, 0]), f"mast_H{H}_R{'m' if n < 0 else ''}{abs(n)}")
    c = save(G.cradle_local(), "cradle"); save(G.top_back_receiver(), "top_back_with_receiver"); save(E.slot_plug(), "slot_plug")
    for y in E.MB_YAWS:
        for sd, nm in ((1, "R"), (-1, "L")): save(unrec(G.button_mount(0, 50, sd, y)), f"button_mount_{nm}{'m' if y < 0 else ''}{abs(y)}")
    m = save(unrec(G.mast(0, 75)).rotate([-90, 0, 0]), "mast_H75_R0")
    for nm, part in (("mast", m), ("cradle", c)):
        s = Scene(); s.add(box((-128, -128, -2), (128, 128, 0)), "#d9dde3", 1.0, smooth=False); s.add(T(part), CC)
        s.render(os.path.join(OUT, f"E5_print_{nm}.png"), az=-125, el=32, size=(4.2, 3.6), dpi=110, focus=((0, 0, 40), 160), outline=0.4)
if __name__ == "__main__":
    for w in sys.argv[1:]: globals()[w](); print("ok", w)

def wedge_view():
    n, H = 0, 75; A = G.assembly(n, H)
    zc, cy = G.frame(n, H)
    p, phi = E.ell_pose(E.MB_ANG); a = math.radians(phi); rad = np.array([math.sin(a), math.cos(a), 0])
    s = Scene(); s.add(T(A["cradle"]), CC); s.add(T(A["foam"]), FOAM)
    mt = G.button_mount(n, H, 1, -5); off = G.recline_pts(rad * 35) - G.recline_pts([0, 0, 0])
    s.add(T(mt.translate(off.tolist())), "#d8c4a6")
    s.add(T(G.slot_plug(n, H, -1)), CC)
    ctr = G.recline_pts(p + rad * 9 + np.array([0, cy, zc + 5]))
    s.render(os.path.join(OUT, "E5_wedge.png"), az=-15, el=18, size=(6.4, 5.4), dpi=115, focus=(ctr.tolist(), 70),
             labels=[(ctr.tolist(), "shallow wedge pocket, rounded edges,\nno undercut; 2 hidden M3 nuts", (-240, 60)),
                     ((ctr + off * 1.4).tolist(), "matching wedge on the mount:\ndrops in, self-centres, 2 M3 pull it tight", (30, -70))])
    s = Scene(); s.add(T(A["cradle"]), CC); s.add(T(A["foam"]), FOAM); s.add(T(G.slot_plug(n, H, -1)), CC)
    ctr2 = G.recline_pts(np.array([-p[0], p[1], 0]) + np.array([-9 * rad[0], 9 * rad[1], 0]) + np.array([0, cy, zc + 5]))
    s.render(os.path.join(OUT, "E5_plug.png"), az=-160, el=18, size=(5, 4.6), dpi=115, focus=(ctr2.tolist(), 55), title="No button: blanking wedge sits flush")
