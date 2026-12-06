import os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_P1_pad as P, headrest_E4_geom as G
from manifold3d import Manifold as M
from zrender import ZScene as Scene
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "addons", "headrest", "P1_pad", "img"); os.makedirs(OUT, exist_ok=True)
T = G.tris
C = dict(pad="#4a90d9", foam="#3a3f47", lat="#f08a24", latfoam="#55493f", head="#e8c4a8", ear="#c2410c")
def parts(lat=False):
    d = dict(pad=P.pad_local(), foam=P.foam_local())
    if lat:
        d["lat"] = P.lateral_local(1) + P.lateral_local(-1); d["latfoam"] = P.lateral_foam_local(1) + P.lateral_foam_local(-1)
    return d
def ears(s, k):
    for e in P.ear_points(k): s.add(T(M.sphere(4, 16).translate(list(e))), C["ear"])
def hero():
    for lat in (False, True):
        for k, az in (("big", -60), ("small", -60)):
            s = Scene(); d = parts(lat)
            for n, m in d.items(): s.add(T(m), C[n])
            s.add(T(P.head(k)), C["head"], 0.35); ears(s, k)
            s.render(os.path.join(OUT, f"P_hero_{'most' if lat else 'more'}_{k}.png"), az=az, el=38, size=(4.6, 4.6), dpi=110, focus=((0, 40, 0), 125),
                     title=f"{'MOST support (+ laterals)' if lat else 'MORE support (standard pad)'}, {'5 y P95' if k == 'big' else '2 y P5'} head")
def rear():
    for lat in (False, True):
        s = Scene(); d = parts(lat)
        for n, m in d.items(): s.add(T(m), C[n])
        s.render(os.path.join(OUT, f"P_rear_{'most' if lat else 'more'}.png"), az=150, el=15, size=(4.6, 4.2), dpi=110, focus=((0, 70, 0), 105))
def plan():
    for lat in (False, True):
        s = Scene(); d = parts(lat)
        cut = M.cube([400, 400, 400], True).translate([0, 0, 15 - 200])
        for n, m in d.items(): s.add(T(m ^ cut), C[n])
        def ov(ax, Pj):
            for k, col in (("big", "#c2410c"), ("small", "#7c3aed")):
                b, l, zc = P.HEADS[k]; yb = P.ELL * (P.R - P.FOAM) - 2.0
                t = np.linspace(0, 2 * np.pi, 200); pts = [Pj((b / 2 * math.cos(a), yb - l / 2 + l / 2 * math.sin(a), 15)) for a in t]
                ax.plot([p[0] for p in pts], [p[1] for p in pts], color=col, lw=1.4)
                q = Pj((0, yb - l + 8, 15)); ax.text(q[0], q[1] + (14 if k == "big" else 34), "5 y P95 head" if k == "big" else "2 y P5 head", color=col, fontsize=9, ha="center")
            s_ = Pj((0, yb - 192, 15))
        s.render(os.path.join(OUT, f"P_plan_{'most' if lat else 'more'}.png"), az=180, el=89.5, size=(5.0, 5.4), dpi=110, focus=((0, 20, 15), 125), overlay=ov,
                 title=f"Top view, cut at skull height: {'with laterals' if lat else 'standard pad'}")
def section():
    s = Scene(); d = parts(False); half = M.cube([300, 600, 600], True).translate([-150, 0, 0])
    for n, m in d.items(): s.add(T(m ^ half), C[n])
    s.add(T(P.head("big") ^ half), C["head"], 0.22)
    labels = [((0, 92, -42), "SUBOCCIPITAL ROLL: 14 mm\nunder the back of the skull", (-60, 60)), ((0, 112, 47), "top leans back 7 mm:\nno push on the crown", (-150, -40)),
              ((0, 110, 5), "contoured middle\n(oval, follows the skull)", (-170, 0))]
    s.render(os.path.join(OUT, "P_section.png"), az=0.01, el=0.01, size=(5.4, 5.4), dpi=110, focus=((0, 85, 0), 85), labels=labels,
             title="Centre-line section, 5 y head")
def side():
    s = Scene(); d = parts(True)
    for n, m in d.items(): s.add(T(m), C[n])
    s.add(T(P.head("big")), C["head"], 0.3); ears(s, "big")
    labels = [((86, 30, 0), "ear relief: the wing stays\nbehind the ear below z +30", (-40, 60)), ((84, 15, 42), "temple pad above the ear", (-30, -50))]
    s.render(os.path.join(OUT, "P_side_most.png"), az=0.01, el=5, size=(5.0, 5.0), dpi=110, focus=((40, 40, 5), 110), labels=labels, title="Side: lateral wing and the ear (5 y head)")
def parts_view():
    s = Scene()
    s.add(T(P.pad_local()), C["pad"]); s.add(T(P.foam_local().translate([0, -60, 0])), C["foam"])
    s.add(T(P.lateral_local(1).translate([90, 0, 0])), C["lat"]); s.add(T(P.lateral_local(-1).translate([-90, 0, 0])), C["lat"])
    s.add(T(P.lateral_foam_local(1).translate([110, -60, 0])), C["latfoam"]); s.add(T(P.lateral_foam_local(-1).translate([-110, -60, 0])), C["latfoam"])
    labels = [((0, 110, 40), "pad (standard, every child)", (-60, -40)), ((140, 20, 40), "lateral R (add-on)", (20, -40)), ((-140, 20, 40), "lateral L", (-90, -40)),
              ((0, -30, -40), "EVA foam 12 mm", (-40, 50)), ((0, 120, 0), "side T-slot: button mount\nor lateral slides in", (60, 50))]
    s.render(os.path.join(OUT, "P_parts.png"), az=-150, el=20, size=(7.0, 5.0), dpi=110, labels=labels, title="Parts")
if __name__ == "__main__":
    for w in sys.argv[1:]: globals()[w](); print("ok", w)
