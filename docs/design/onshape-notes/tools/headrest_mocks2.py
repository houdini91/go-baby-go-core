# Headrest options v2: each with its HEIGHT LOCK shown close up, and a printed "neck" in several lengths for forward reach.
# The top headrest (cradle + neck) is one printed part; print the neck length the child needs (0 / 30 / 60 mm forward).
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from mock3d import Scene, box, superq, cyl, cradle, chair, kid

CH = "<scratchpad>/chairmesh"
OUT = os.path.join(os.path.dirname(__file__), "..", "addons", "headrest", "concepts_v01", "img")
PRINT, TOP, FOAM, STEEL, KNOB, FABRIC = "#4f7fb0", "#2f6fb5", "#2b2b2b", "#9aa0a6", "#e0483b", "#7b5ea7"
BY = 144                      # backrest back face
VIEWS = (("front", -60, 14), ("rear", 125, 22), ("side", 180, 4))

def head_target(big, gap):
    top, hh, hl, hb = (685, 193, 192, 147) if big else (517, 158, 163, 125)
    return dict(cz=top - hh / 2 - 28, yb=112 - gap, hb=hb)

def plunger(s, x0, y, z, side=-1):
    """spring index plunger on the -x side: threaded body + pull knob (pin goes into the spine / post hole)"""
    s.add(cyl((x0, y, z), (x0 + side * 16, y, z), 6.5, n=16), STEEL)
    s.add(cyl((x0 + side * 16, y, z), (x0 + side * 26, y, z), 10, n=20), KNOB)

def holes_x(s, x0, x1, y, zs, r=3.4):
    for z in zs:
        s.add(cyl((x0 - 0.6, y, z), (x0 + 0.6, y, z), r, n=12), "#111")
        s.add(cyl((x1 - 0.6, y, z), (x1 + 0.6, y, z), r, n=12), "#111")

def bolts(s, y):
    for z in (231, 296):
        for x in (-30, 30):
            s.add(cyl((x, y, z), (x, y + 4, z), 5, n=14), STEEL)

def top_piece(s, t, fwd, y_mount, z_mount, alpha=1.0, sling=False):
    """printed top: cradle (+ foam) and a neck that drops to the mount and steps forward by fwd"""
    r_in = t["hb"] / 2 + 4
    cy = t["yb"] - r_in - fwd
    cz = t["cz"]
    yback = cy + r_in + 19
    if sling:
        r = t["hb"] / 2 + 26
        s.add(cradle(0, cy - 20, cz + 30, r, 9, 18, -95, 95), TOP, alpha)
        s.add(cradle(0, cy - 20, cz - 40, r, 9, 18, -95, 95), TOP, alpha)
        s.add(cradle(0, cy - 16, cz - 5, t["hb"] / 2 + 6, 4, 62, -88, 88), FABRIC, alpha)
        yback = cy - 20 + r + 9
    else:
        s.add(cradle(0, cy, cz, r_in, 12, 96, -72, 72), FOAM, alpha)
        s.add(cradle(0, cy, cz, r_in + 12, 7, 96, -72, 72), TOP, alpha)
    s.add(box((-12, yback - 2, cz - 14), (12, y_mount + 8, cz + 14)), TOP, alpha)             # neck: forward step
    s.add(box((-12, y_mount - 8, z_mount), (12, y_mount + 8, cz + 14)), TOP, alpha)           # neck: drop to the mount
    return cy

# ---------------- options ----------------
def opt_spine(s, t, fwd=0, ghosts=(), sling=False):
    """A: printed spine bolted at both hole rows; sliding holder locks with an index plunger in printed holes; top plugs into the holder"""
    s.add(box((-25, BY + 2, 160), (25, BY + 32, 400)), PRINT)                             # anchor plate (bolted, bears low at z 160)
    s.add(box((-25, BY + 2, 380), (25, BY + 32, 625)), "#5b8cc0")                          # upper rail (overlaps the anchor, 2x M6)
    for z in (390, 410):
        s.add(cyl((25, BY + 17, z), (29, BY + 17, z), 5, n=12), STEEL)
    holes_x(s, -25, 25, BY + 17, range(430, 620, 15))
    bolts(s, BY + 27)
    zh = t["cz"] - 85
    s.add(superq((0, BY + 17, zh), (36, 25, 40), e=0.25), PRINT)                           # holder: closed sleeve, 80 mm long
    plunger(s, -36, BY + 17, zh)
    top_piece(s, t, fwd, BY + 17, zh + 36, sling=sling)
    for f in ghosts:
        top_piece(s, t, f, BY + 17, zh + 36, alpha=0.28, sling=sling)
    return dict(lock=(-40, BY + 17, zh), holder=(0, BY + 17, zh))

def opt_posts(s, t, fwd=0, ghosts=()):
    """B: car-headrest style: printed bracket with 2 sleeves bolted to the backrest; the top's 2 posts slide in and lock with a plunger"""
    s.add(box((-62, BY + 2, 215), (62, BY + 14, 395)), PRINT)                              # bracket plate
    bolts(s, BY + 14)
    for sx in (-1, 1):
        s.add(box((sx * 35 - 18, BY + 10, 300), (sx * 35 + 18, BY + 38, 395)), PRINT)       # sleeves (posts 26x20)
    plunger(s, -53, BY + 24, 375)
    r_in = t["hb"] / 2 + 4
    cy = t["yb"] - r_in - fwd
    def top(f, a):
        cyy = t["yb"] - r_in - f
        s.add(cradle(0, cyy, t["cz"], r_in, 12, 96, -72, 72), FOAM, a)
        s.add(cradle(0, cyy, t["cz"], r_in + 12, 7, 96, -72, 72), TOP, a)
        yb_ = cyy + r_in + 19
        for sx in (-1, 1):
            s.add(box((sx * 35 - 13, BY + 14, 310), (sx * 35 + 13, BY + 34, t["cz"] + 12)), TOP, a)    # posts 26x20
            s.add(box((sx * 35 - 13, yb_ - 2, t["cz"] - 12), (sx * 35 + 13, BY + 34, t["cz"] + 12)), TOP, a)
            if a == 1.0:
                holes_x(s, sx * 35 - 13, sx * 35 + 13, BY + 24, range(400, int(t["cz"]) - 20, 15), 2.8)
    top(fwd, 1.0)
    for f in ghosts:
        top(f, 0.28)
    return dict(lock=(-60, BY + 24, 375), holder=(-35, BY + 24, 370))

def opt_fixed(s, t, fwd=0, ghosts=()):
    """C: fixed: one printed piece per size band, bolted with 4 bolts; no height adjustment"""
    s.add(box((-62, BY + 2, 215), (62, BY + 14, 395)), PRINT)
    bolts(s, BY + 14)
    zt = 380
    top_piece(s, t, fwd, BY + 8, zt)
    for f in ghosts:
        top_piece(s, t, f, BY + 8, zt, alpha=0.28)
    return dict(lock=(30, BY + 18, 296), holder=(0, BY + 14, 300))

def opt_sling(s, t, fwd=0, ghosts=()):
    return opt_spine(s, t, fwd, ghosts, sling=True)

OPTIONS = {"A": opt_spine, "B": opt_posts, "C": opt_fixed, "D": opt_sling}

def render_all(name):
    fn = OPTIONS[name]
    for view, az, el in VIEWS:
        s = chair(Scene(), CH); kid(s, big=True, gap=0)
        fn(s, head_target(True, 0))
        s.render(os.path.join(OUT, f"v2_{name}_{view}.png"), az=az, el=el, size=(5.2, 6.2), dpi=105)
    # small child, head 35 mm forward -> uses the 30 mm neck
    s = chair(Scene(), CH); kid(s, big=False, gap=35)
    fn(s, head_target(False, 35), fwd=0 if name == "C" else 0)
    s.render(os.path.join(OUT, f"v2_{name}_small_side.png"), az=180, el=4, size=(5.2, 6.2), dpi=105)
    # neck lengths: 0 solid, 30 / 60 ghosted (no child)
    s = chair(Scene(), CH)
    fn(s, head_target(True, 0), fwd=0, ghosts=(30, 60))
    s.render(os.path.join(OUT, f"v2_{name}_necks.png"), az=180, el=4, size=(5.2, 6.2), dpi=105, focus=((0, 60, 560), 210))
    # lock close-up (no child)
    s = chair(Scene(), CH)
    info = fn(s, head_target(True, 0))
    s.render(os.path.join(OUT, f"v2_{name}_lock.png"), az=125, el=20, size=(5.2, 5.2), dpi=115, focus=(info["holder"], 120))

if __name__ == "__main__":
    for n in (sys.argv[1:] or list(OPTIONS)):
        render_all(n); print("rendered", n)
