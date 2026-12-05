# Headrest option mock-ups: real GbG_chair_forth STLs + simple shapes, 2 views each (3/4 rear, side).
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from mock3d import Scene, box, superq, cyl, cradle, chair, kid

CH = "<scratchpad>/chairmesh"
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "concepts_v01", "img")
os.makedirs(OUT, exist_ok=True)
PRINT, PRINT2, FOAM, PVC, STEEL, SW, FABRIC = "#4f7fb0", "#2f6fb5", "#2b2b2b", "#d9dde2", "#8a8f96", "#d64545", "#7b5ea7"
BACK_Y = 144          # back face of the backrest (top part)

def holes(s, x, y, zs, r=3.2):
    for z in zs:
        s.add(cyl((x, y - 0.5, z), (x, y + 0.6, z), r, n=12), "#111")

def pad_cradle(s, k, d=0.0, tilt=0.0, thick=7, foam=12, h=96, span=72):
    """printed cradle + foam liner around the back of the head, centred just below the occiput"""
    cz = k["cz"] - 28
    r_in = k["hb"] / 2 + 4
    cx, cy = 0, k["yb"] - r_in
    s.add(cradle(cx, cy, cz, r_in, foam, h, -span, span, tilt=tilt), FOAM)
    s.add(cradle(cx, cy, cz, r_in + foam, thick, h, -span, span, tilt=tilt), PRINT2)
    return cz, cy + r_in + foam + thick

def opt_R1b(s, k, d=0.0):
    s.add(box((-22, BACK_Y + 2, 160), (22, BACK_Y + 27, 625)), PRINT)                 # spine, 44 x 25 mm (bump load)
    holes(s, 0, BACK_Y + 27, range(400, 620, 15), 2.6)
    for z in (231, 296):
        for x in (-30, 30):
            s.add(cyl((x, BACK_Y + 27, z), (x, BACK_Y + 31, z), 5, n=14), STEEL)          # bolt heads
    cz, yback = pad_cradle(s, k, d)
    s.add(superq((0, BACK_Y + 15, cz), (34, 22, 28), e=0.3), PRINT2)                  # carriage wrapping the spine
    s.add(cyl((0, BACK_Y + 42, cz), (0, BACK_Y - 4, cz), 3, n=12), STEEL)              # height pin
    s.add(box((-14, yback - 2, cz - 12), (14, BACK_Y - 6, cz + 12)), PRINT2)           # arm / depth spacer
    s.add(cyl((-20, yback + 6, cz), (20, yback + 6, cz), 9, n=18), PRINT)               # serrated tilt joint

def opt_R2(s, k, d=0.0):
    s.add(box((-70, BACK_Y + 2, 215), (70, BACK_Y + 18, 330)), PRINT)                # 2-row bracket
    for sx in (-1, 1):
        s.add(cyl((sx * 45, BACK_Y + 26, 230), (sx * 45, BACK_Y + 26, 650), 10, n=22), PVC)
        holes(s, sx * 45 - 10.2, BACK_Y + 26, range(400, 640, 20), 2.2)
    cz, yback = pad_cradle(s, k, d)
    s.add(superq((0, BACK_Y + 26, cz), (62, 16, 24), e=0.3), PRINT2)                 # carriage spanning both posts
    s.add(box((-14, yback - 2, cz - 12), (14, BACK_Y + 14, cz + 12)), PRINT2)

def opt_R3(s, k, d=0.0):
    s.add(box((-60, BACK_Y + 2, 250), (60, BACK_Y + 14, 400)), PRINT)                 # bolt-on plate
    cz, yback = pad_cradle(s, k, d, h=150)
    s.add(box((-40, yback - 2, 395), (40, BACK_Y + 12, cz + 40)), PRINT)              # fixed riser

def opt_SOFT(s, k, d=0.0):
    """soft sling: printed U-frame on the R1b spine, fabric hammock stretched across it (head sinks in)"""
    s.add(box((-22, BACK_Y + 2, 160), (22, BACK_Y + 27, 625)), PRINT)
    holes(s, 0, BACK_Y + 27, range(400, 620, 15), 2.6)
    cz = k["cz"] - 15
    cy = k["yb"] - (k["hb"] / 2 + 6)
    r = k["hb"] / 2 + 26
    s.add(cradle(0, cy, cz, r, 9, 18, -95, 95), PRINT2)                               # top frame rail
    s.add(cradle(0, cy, cz - 70, r, 9, 18, -95, 95), PRINT2)                          # bottom frame rail
    s.add(cradle(0, cy + 4, cz - 35, k["hb"] / 2 + 6, 4, 62, -88, 88), FABRIC)        # sling, sagging toward the head
    s.add(superq((0, BACK_Y + 22, cz - 35), (34, 10, 26), e=0.3), PRINT2)
    s.add(box((-14, cy + r + 4, cz - 47), (14, BACK_Y + 12, cz - 23)), PRINT2)

OPTIONS = {"R1b": opt_R1b, "R2": opt_R2, "R3": opt_R3, "SOFT": opt_SOFT}

def render(name, fn, big=True, gap=0.0, tag=""):
    for view, az, el in (("front", -60, 14), ("rear", 125, 22), ("side", 180, 4)):
        s = chair(Scene(), CH)
        k = kid(s, big=big, gap=gap)
        fn(s, k, d=gap)
        s.render(os.path.join(OUT, f"mock_{name}{tag}_{view}.png"), az=az, el=el, size=(5.2, 6.2), dpi=105)

if __name__ == "__main__":
    which = sys.argv[1:] or list(OPTIONS)
    for n in which:
        render(n, OPTIONS[n], big=True, gap=0)
        render(n, OPTIONS[n], big=False, gap=35, tag="_small")
        print("rendered", n)
