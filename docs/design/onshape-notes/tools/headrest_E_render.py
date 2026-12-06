# Renders, STL export and print-orientation views for headrest option E.
import os, sys, math, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E_geom as G
from manifold3d import Manifold as M
from mock3d import chair, kid, box, cyl
from zrender import ZScene as Scene

CH = "<scratchpad>/chairmesh"
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "addons", "headrest", "E_v01", "img"); os.makedirs(OUT, exist_ok=True)
STL = os.path.join(ROOT, "print", "stl", "headrest_E_v01"); os.makedirs(STL, exist_ok=True)
C = dict(rail="#24527f", bar="#2f6fb5", neck="#3d86d6", cradle="#4a90d9", foam="#3a3f47", rods="#151515", knob="#e0483b",
         steel="#9aa0a6", pvc="#e4e7eb", button="#f2b632", strap="#8e6cc0", plate="#d9dde3")
T = G.tris

def scene_assembly(s, n, k, acc=True, strap=False, side=1, alpha=1.0, reach=77):
    hs = G.headset(n, k)
    s.add(T(G.rail()), C["rail"], alpha)
    s.add(T(hs["bar"]), C["bar"], alpha)
    s.add(T(hs["neck"]), C["neck"], alpha)
    s.add(T(hs["cradle"]), C["cradle"], alpha, edge=False)
    s.add(T(hs["foam"]), C["foam"], alpha, edge=False)
    for stem, head in G.knobs(k):
        s.add(T(stem), C["steel"], alpha); s.add(T(head), C["knob"], alpha)
    if acc:
        sh = (-G.PITCH * k * G.U).tolist()
        pvc, btn = G.accessories(n, 0, side, reach)
        s.add(T(pvc.translate(sh)), C["pvc"], alpha); s.add(T(btn.translate(sh)), C["button"], alpha)
    if strap:
        st = G.strap(n, 0) + (-G.PITCH * k * G.U)
        s.add(st, C["strap"], 1.0, smooth=True)
    return hs

def kid_for(big):
    return dict(big=big, gap=0 if big else 35)

def render_views():
    # hero: 5-year-old (k 0, neck 0) and 2-year-old (k 12, neck 30)
    for tag, big, n, k in (("big", True, 0, 0), ("small", False, 30, 12)):
        for view, az, el in (("front", -58, 14), ("rear", 128, 20), ("side", 180, 3)):
            s = chair(Scene(), CH); kid(s, **kid_for(big), alpha=0.5)
            scene_assembly(s, n, k, reach=77 if big else 55)
            s.render(os.path.join(OUT, f"E_{tag}_{view}.png"), az=az, el=el, size=(5.4, 6.4), dpi=110)
    # accessories close-up: strap + button, front
    s = chair(Scene(), CH); kid(s, big=True, gap=0, alpha=0.45)
    scene_assembly(s, 0, 0, strap=True)
    s.render(os.path.join(OUT, "E_accessories.png"), az=-40, el=16, size=(6, 5.4), dpi=115, focus=((0, 40, 560), 170))
    # heights: lowest / middle / highest, no kid, side
    for k in (12, 6, 0):
        s = chair(Scene(), CH)
        scene_assembly(s, 30, k, acc=False)
        s.render(os.path.join(OUT, f"E_height_k{k}.png"), az=180, el=2, size=(3.6, 6.0), dpi=110, focus=((0, 60, 330), 230))
    # necks: 0 solid + 30 / 60 ghosted, side
    s = chair(Scene(), CH)
    scene_assembly(s, 0, 6, acc=False)
    for n in (30, 60):
        hs = G.headset(n, 6)
        for p in ("neck", "cradle", "foam"):
            s.add(T(hs[p]), C[p], 0.25, edge=False)
    s.render(os.path.join(OUT, "E_necks.png"), az=180, el=3, size=(5.4, 5.4), dpi=110, focus=((0, 70, 470), 175))
    # lock close-up, rear
    s = chair(Scene(), CH)
    scene_assembly(s, 30, 6, acc=False)
    s.render(os.path.join(OUT, "E_lock.png"), az=140, el=18, size=(5.4, 5.4), dpi=120, focus=(G.lu2w(0, 20, 95), 120))

def exploded():
    n, k = 30, 6
    hs = G.headset(n, k)
    s = Scene()
    names = dict(rail="1  Rail (bolts to backrest)", bar="2  Height bar", rods="3  2x carbon rod 6 mm", neck="4  Neck (0/30/60)",
                 cradle="5  Cradle", foam="6  EVA foam liner")
    parts = [("rail", G.rail(), (0, 120, -30), (50, 40)), ("bar", hs["bar"], (0, 50, 0), (60, -20)), ("rods", hs["rods"], (55, 50, -30), (60, 40)),
             ("neck", hs["neck"], (0, 50, 70), (60, -40)), ("cradle", hs["cradle"], (0, -30, 70), (-190, -50)), ("foam", hs["foam"], (0, -110, 70), (-150, 60))]
    labels = []
    for name, m, off, lo in parts:
        mm = m.translate(off)
        s.add(T(mm), C[name], 1.0, smooth=name in ("cradle", "foam"))
        b = mm.bounding_box(); labels.append((((b[0] + b[3]) / 2, (b[1] + b[4]) / 2, (b[2] + b[5]) / 2), names[name], lo))
    for i, (stem, head) in enumerate(G.knobs(k)):
        s.add(T(stem.translate([0, 180, -30])), C["steel"]); s.add(T(head.translate([0, 180, -30])), C["knob"])
        if i == 1:
            b = head.translate([0, 180, -30]).bounding_box(); labels.append(((b[0], b[4], b[5]), "7  2x M6 star knob + nylock", (50, 20)))
    pvc, btn = G.accessories(n, 0, 1)
    sh = (-G.PITCH * k * G.U + np.array([-80, -50, 70])).tolist()
    s.add(T(pvc.translate(sh)), C["pvc"]); s.add(T(btn.translate(sh)), C["button"])
    b = pvc.translate(sh).bounding_box(); labels.append(((b[0], b[1], b[5]), "8  20 mm PVC stub + kit button", (-200, -30)))
    s.render(os.path.join(OUT, "E_exploded.png"), az=135, el=16, size=(7.5, 8.5), dpi=115, labels=labels)

def print_poses():
    """each printed part as it sits on the P1S plate"""
    def flat(m):
        b = m.bounding_box(); return m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]])
    rail = flat(G.rail_local().rotate([90, 0, 0]))
    bar = flat(G.bar_local().rotate([0, 90, 0]).rotate([0, 0, 45]))
    necks = {n: flat(G.neck(n).rotate([0, 90, 0])) for n in G.NECKS}
    cr = flat(G.cradle(0))
    parts = dict(rail=rail, bar=bar, cradle=cr, **{f"neck{n}": necks[n] for n in G.NECKS})
    for name, m in parts.items():
        me = m.to_mesh(); v = np.asarray(me.vert_properties)[:, :3]; t = np.asarray(me.tri_verts)
        import trimesh
        trimesh.Trimesh(v, t, process=False).export(os.path.join(STL, f"gbg_headrest_E_v01_{name}.stl"))
        b = m.bounding_box()
        print(name, "bbox", [round(b[3] - b[0]), round(b[4] - b[1]), round(b[5] - b[2])], "vol", round(m.volume() / 1000, 1))
    for name, m, col in (("rail", rail, C["rail"]), ("bar", bar, C["bar"]), ("neck30", necks[30], C["neck"]), ("cradle", cr, C["cradle"])):
        s = Scene()
        s.add(box((-128, -128, -2), (128, 128, 0)), C["plate"], 1.0, smooth=False)
        s.add(T(m), col, 1.0, smooth=name == "cradle")
        s.render(os.path.join(OUT, f"E_print_{name}.png"), az=-125, el=32, size=(4.2, 3.6), dpi=110, focus=((0, 0, 40), 160), outline=0.4)

if __name__ == "__main__":
    what = sys.argv[1:] or ["views", "exploded", "print"]
    if "print" in what: print_poses()
    if "views" in what: render_views()
    if "exploded" in what: exploded()
    print("done")
