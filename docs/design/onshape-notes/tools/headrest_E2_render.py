# Renders for headrest E v0.2 (stack).
import os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E2_geom as G
from manifold3d import Manifold as M
from mock3d import chair, kid, box
from zrender import ZScene as Scene

CH = "<scratchpad>/chairmesh"
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "addons", "headrest", "E_v02", "img"); os.makedirs(OUT, exist_ok=True)
STL = os.path.join(ROOT, "print", "stl", "headrest_E_v02"); os.makedirs(STL, exist_ok=True)
C = dict(cap="#24527f", ext="#2f6fb5", neck="#3d86d6", cradle="#4a90d9", foam="#3a3f47", rods="#151515", knob="#e0483b",
         steel="#9aa0a6", pvc="#e4e7eb", button="#f2b632", strap="#8e6cc0", plate="#d9dde3", clip="#f08a24")
T = G.tris

def add_assembly(s, n, H, clip=True, strap=False, side=1, reach=70, alpha=1.0, skip=()):
    P = G.assembly(n, H)
    for k, m in P.items():
        if k in skip: continue
        s.add(T(m), C[k], alpha, smooth=k in ("cradle", "foam"))
    for stem, head in G.knobs(H):
        s.add(T(stem), C["steel"], alpha); s.add(T(head), C["knob"], alpha)
    s.add(T(G.m5_bolts()), C["steel"], alpha)
    if clip:
        s.add(T(G.button_mount(n, H, side)), C["clip"], alpha)
        s.add(T(G.pvc_button(n, H, side, reach)), C["button"], alpha)
    if strap:
        s.add(G.strap(n, H), C["strap"], 1.0)
    return P

def quick(name, n, H, az, el, kidbig=None, focus=None, **kw):
    s = chair(Scene(), CH)
    if kidbig is not None: kid(s, big=kidbig, gap=0 if kidbig else 35, alpha=0.45)
    add_assembly(s, n, H, **kw)
    s.render(os.path.join(OUT, name), az=az, el=el, size=(5.4, 6.4), dpi=110, focus=focus)

if __name__ == "__main__" and len(sys.argv) == 1:
    quick("t_rear.png", 0, 50, 128, 20)
    quick("t_front.png", 0, 50, -58, 14)
    quick("t_side.png", 30, 0, 180, 3, focus=((0, 80, 420), 140))
    quick("t_cap.png", 0, 50, 140, 22, focus=((0, 150, 400), 90), clip=False)
    print("ok")

# ---------------- full set ----------------
def lbl_center(m):
    b = m.bounding_box(); return ((b[0] + b[3]) / 2, (b[1] + b[4]) / 2, (b[2] + b[5]) / 2)

def hero():
    quick("E2_big_front.png", 0, 125, -58, 14, kidbig=True, side=1, reach=70)
    quick("E2_big_rear.png", 0, 125, 128, 20, kidbig=True, side=1, reach=70)
    quick("E2_small_side.png", 30, 0, 180, 3, kidbig=False, side=-1, reach=48)
    quick("E2_small_front.png", 30, 0, -58, 14, kidbig=False, side=1, reach=48)

def exploded():
    n, H = 0, 50
    P = G.assembly(n, H)
    off = dict(cap=(0, 0, 0), ext=(0, 0, 70), rods=(0, 0, 0), neck=(0, 0, 150), cradle=(0, -70, 220), foam=(0, -150, 220))
    names = dict(cap="1  Cap (3x M5 through the chair's top holes)", ext="2  Extender (printed at the height needed)", rods="3  2x carbon rod 8 mm",
                 neck="4  Neck (reach 0/30/60)", cradle="5  Cradle (rail drops into the neck)", foam="6  EVA foam liner")
    rodm, L = G.rods(H)
    P["rods"] = rodm.translate([0, 0, -110]) if False else rodm
    s = Scene(); labels = []
    lo = dict(cap=(60, 40), ext=(70, 0), rods=(-150, 60), neck=(60, -30), cradle=(-240, -20), foam=(-200, 70))
    for k, m in P.items():
        mm = m.translate(off[k]) if k != "rods" else m.translate([0, 60, 30])
        s.add(T(mm), C[k], 1.0, smooth=k in ("cradle", "foam")); labels.append((lbl_center(mm), names[k], lo[k]))
    kn = G.knobs(H)
    for i, (stem, head) in enumerate(kn):
        o = [0, 40, off["ext"][2] if i else 0]
        s.add(T(stem.translate(o)), C["steel"]); s.add(T(head.translate(o)), C["knob"])
    labels.append((lbl_center(kn[0][1].translate([0, 40, 0])), "7  M5 star knob + captive nut (each joint)", (60, 30)))
    s.add(T(G.m5_bolts()), C["steel"])
    cl = G.button_mount(n, H, 1).translate([60, -70, 260]); s.add(T(cl), C["clip"])
    pb = G.pvc_button(n, H, 1, 70).translate([60, -70, 260]); s.add(T(pb), C["button"])
    labels.append((lbl_center(cl), "8  Button mount (2x M3 on a wing pad) + 20 mm rod + kit button", (40, -60)))
    s.render(os.path.join(OUT, "E2_exploded.png"), az=140, el=16, size=(8, 8.5), dpi=115, labels=labels)

def steps():
    """assembly sequence, same camera"""
    n, H = 0, 50
    P = G.assembly(n, H); rodm, L = G.rods(H)
    cam = dict(az=145, el=18, size=(4.4, 4.6), dpi=110, focus=((0, 110, 440), 150))
    seq = [
        ("1  Cap over the top edge, 3x M5, washers + acorn nuts", dict(cap=0), ()),
        ("2  Rods into the cap", dict(cap=0, rods=60), ()),
        ("3  Extender down over the rods, knob in", dict(cap=0, rods=0, ext=0), ("k0",)),
        ("4  Neck on top, second knob", dict(cap=0, rods=0, ext=0, neck=0), ("k0", "k1")),
        ("5  Cradle drops into the neck slot, M4 screw", dict(cap=0, rods=0, ext=0, neck=0, cradle=40, foam=40), ("k0", "k1")),
        ("6  Foam in; button mount (2x M3), strap (optional)", dict(cap=0, rods=0, ext=0, neck=0, cradle=0, foam=0), ("k0", "k1", "clip")),
    ]
    kn = G.knobs(H)
    for i, (title, parts, extra) in enumerate(seq, 1):
        s = chair(Scene(), CH)
        for k, dz in parts.items():
            m = (rodm if k == "rods" else P[k]).translate([0, 0, dz])
            s.add(T(m), C[k], 1.0, smooth=k in ("cradle", "foam"))
        s.add(T(G.m5_bolts()), C["steel"])
        for j, kk in enumerate(("k0", "k1")):
            if kk in extra and j < len(kn):
                s.add(T(kn[j][0]), C["steel"]); s.add(T(kn[j][1]), C["knob"])
        if "clip" in extra:
            s.add(T(G.button_mount(n, H, 1)), C["clip"]); s.add(T(G.pvc_button(n, H, 1, 70)), C["button"])
        s.render(os.path.join(OUT, f"E2_step{i}.png"), title=title, **cam)

def joint():
    """joint close-up: extender lifted, rods sticking up, knob out"""
    H = 50
    s = chair(Scene(), CH)
    s.add(T(G.cap()), C["cap"]); s.add(T(G.m5_bolts()), C["steel"])
    rodm, L = G.rods(H)
    s.add(T(rodm), C["rods"])
    ex = G.extender(H).translate([0, 0, 120]); s.add(T(ex), C["ext"])
    stem, head = G.knobs(H)[0]
    s.add(T(stem.translate([0, 35, 0])), C["steel"]); s.add(T(head.translate([0, 35, 0])), C["knob"])
    labels = [((0, 153, G.BASE_Z - 2), "mortise 32.6 x 12.6 x 18.5", (-200, 40)),
              ((0, 153, G.BASE_Z + 120 - 9), "tenon 32 x 12 x 18,\ncaptive M5 nut inside", (-210, -30)),
              ((10, 153.5, G.BASE_Z + 60), "2 carbon rods 8 mm run\nthrough the whole stack", (50, -40)),
              ((0, 200, G.BASE_Z - 9), "M5 star knob locks the tenon", (40, 30))]
    s.render(os.path.join(OUT, "E2_joint.png"), az=140, el=22, size=(6, 6.4), dpi=115, focus=((0, 150, 450), 120), labels=labels)

def strap_view():
    s = chair(Scene(), CH); kid(s, big=True, gap=0, alpha=0.45)
    add_assembly(s, 0, 125, strap=True, clip=False)
    zp, cy = G.cradle_frame(0, 125)
    a = math.radians(54); R = G.R_IN + 2
    sl = (R * math.sin(a), cy + R * math.cos(a), zp + 40)
    labels = [(sl, "strap slot 28 x 4.5 (both wings)", (40, -40)), ((0, 112 - 192 - 3, zp + 70), "soft band across the forehead,\nhook-and-loop ends", (-60, -70))]
    s.render(os.path.join(OUT, "E2_strap.png"), az=-35, el=16, size=(6, 5.4), dpi=115, focus=((0, 30, zp + 20), 170), labels=labels)

def clip_view():
    n, H = 0, 50
    zp, cy = G.cradle_frame(n, H)
    a = math.radians(G.MB_ANG); rad = np.array([math.sin(a), math.cos(a), 0])
    # 1: mount pulled off the pad (exploded), screws shown
    s = Scene()
    s.add(T(G.cradle(n, H)), C["cradle"]); s.add(T(G.foam(n, H)), C["foam"])
    off = (rad * 30).tolist()
    s.add(T(G.button_mount(n, H, 1, 20).translate(off)), C["clip"])
    for x in (-G.SCREW_X, G.SCREW_X):
        sc = G.ycyl(3, 16, x, G.R_IN + 14, G.SCREW_Z).rotate([0, 0, -G.MB_ANG]).translate([0, cy, zp]).translate((rad * 45).tolist())
        s.add(T(sc), C["steel"])
    pad = rad * (G.R_IN + 8) + np.array([0, cy, zp + 5])
    labels = [(pad.tolist(), "pad + locating groove,\n2 M3 nuts hidden inside", (-200, 60)),
              ((rad * (G.R_IN + 60) + np.array([0, cy, zp + 20])).tolist(), "mount: tongue in the groove,\n2x M3 countersunk screws", (20, -60))]
    s.render(os.path.join(OUT, "E2_clip.png"), az=-25, el=20, size=(6, 5.2), dpi=115, labels=labels, focus=((rad * 105 + np.array([0, cy, zp + 15])).tolist(), 85))
    # 2: the three rod angles (20 solid, 0 and 40 faint)
    s = Scene()
    s.add(T(G.cradle(n, H)), C["cradle"]); s.add(T(G.foam(n, H)), C["foam"])
    s.add(T(G.button_mount(n, H, 1, 20)), C["clip"]); s.add(T(G.pvc_button(n, H, 1, 70, 20)), C["button"])
    for t in (0, 40):
        s.add(T(G.button_mount(n, H, 1, t)), C["clip"], 0.3); s.add(T(G.pvc_button(n, H, 1, 70, t)), C["button"], 0.3)
    s.render(os.path.join(OUT, "E2_mount_tilts.png"), az=-75, el=10, size=(6, 5.2), dpi=115, focus=((rad * 100 + np.array([0, cy - 20, zp + 50])).tolist(), 110),
             title="Rod angle: print 0°, 20° or 40° toward the face")
    # 3: print plate with the three mounts
    s = Scene(); s.add(box((-128, -128, -2), (128, 128, 0)), C["plate"], 1.0, smooth=False)
    for i, t in enumerate(G.MB_TILTS):
        m = G.button_mount(0, 0, 1, t); b = m.bounding_box()
        s.add(T(m.translate([-(b[0] + b[3]) / 2 + (i - 1) * 60, -(b[1] + b[4]) / 2, -b[2]])), C["clip"])
    s.render(os.path.join(OUT, "E2_print_clip.png"), az=-120, el=30, size=(4.2, 3.6), dpi=110, focus=((0, 0, 25), 110), outline=0.4,
             title="Mounts 0° / 20° / 40°, upright")

def heights():
    for H, n in ((0, 30), (75, 0), (150, 0)):
        s = chair(Scene(), CH); add_assembly(s, n, H, clip=False)
        s.render(os.path.join(OUT, f"E2_h{H}.png"), az=180, el=2, size=(3.6, 6.0), dpi=110, focus=((0, 70, 420), 190),
                 title=f"H {H}: pad {G.pad_above_seat(H):.0f} above seat")

def necks():
    s = chair(Scene(), CH); H = 75
    add_assembly(s, 0, H, clip=False)
    for n in (30, 60):
        P = G.assembly(n, H)
        for k in ("neck", "cradle", "foam"):
            s.add(T(P[k]), C[k], 0.25)
    s.render(os.path.join(OUT, "E2_necks.png"), az=180, el=3, size=(5.4, 5.4), dpi=110, focus=((0, 60, 470), 160))

def option_b():
    s = chair(Scene(), CH)
    ped = G.chair_pedestal() - G.mortise(G.TOP_Z) - G.rod_bores(335, G.TOP_Z)
    s.add(T(ped), "#cdb89c")
    s.render(os.path.join(OUT, "E2_optionB.png"), az=150, el=26, size=(5, 5), dpi=115, focus=((0, 150, 375), 75),
             title="Option B: socket printed into the chair")

def print_poses():
    import trimesh
    def flat(m):
        b = m.bounding_box(); return m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]])
    flip = lambda m: m.rotate([180, 0, 0])
    parts = {"cap": flat(flip(G.cap())), "cradle": flat(G.cradle(0, 50))}
    for t in G.MB_TILTS:
        parts[f"button_mount_{t}deg"] = flat(G.button_mount(0, 50, 1, t))
    for H in (25, 50, 75, 100, 125, 150):
        parts[f"ext{H}"] = flat(flip(G.extender(H)))
    for n in G.NECKS:
        parts[f"neck{n}"] = flat(flip(G.neck(n, G.BASE_Z)))
    for name, m in parts.items():
        me = m.to_mesh()
        trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False).export(os.path.join(STL, f"gbg_headrest_E_v02_{name}.stl"))
        b = m.bounding_box(); print(name, [round(b[3] - b[0]), round(b[4] - b[1]), round(b[5] - b[2])], round(m.volume() / 1000, 1))
    for name, col in (("cap", C["cap"]), ("ext100", C["ext"]), ("neck30", C["neck"]), ("cradle", C["cradle"])):
        s = Scene(); s.add(box((-128, -128, -2), (128, 128, 0)), C["plate"], 1.0, smooth=False)
        s.add(T(parts[name]), col, 1.0, smooth=name == "cradle")
        s.render(os.path.join(OUT, f"E2_print_{name}.png"), az=-125, el=32, size=(4.2, 3.6), dpi=110, focus=((0, 0, 40), 160), outline=0.4)

if __name__ == "__main__" and len(sys.argv) > 1:
    for w in sys.argv[1:]:
        globals()[w](); print("ok", w)

def option_b_full():
    import glob
    from mock3d import load_stl
    tb, out = G.top_back_with_socket(os.path.join(CH, "chair_top_back.stl"))
    add = out - tb; base = out - add
    HL = "#e8c48a"
    def chair_b(s, wings=True):
        for f in sorted(glob.glob(os.path.join(CH, "chair_*.stl"))):
            if f.endswith("chair_top_back.stl"): continue
            if not wings and ("wing" in f or "arm" in f): continue
            s.add(load_stl(f), "#cdb89c", 1.0, smooth=True)
        s.add(T(base), "#cdb89c", 1.0, smooth=True); s.add(T(add), HL, 1.0, smooth=True)
        return s
    s = chair_b(Scene())
    s.render(os.path.join(OUT, "E2B_socket.png"), az=150, el=24, size=(5, 5), dpi=115, focus=((0, 150, 345), 80),
             labels=[((0, 166, 318), "30° gusset: prints\nwithout support", (-210, 50)), ((0, 153, 390), "same socket + rod\nholes as the cap", (-210, -40))],
             title="Socket printed into the backrest (highlighted)")
    s = chair_b(Scene())
    zb = G.BASE_Z_B; H = 50; n = 0; dz = zb - G.BASE_Z
    s.add(T(G.extender(H, zb)), C["ext"]); s.add(T(G.neck(n, zb + H)), C["neck"])
    s.add(T(G.cradle(n, H).translate([0, 0, dz])), C["cradle"], smooth=True); s.add(T(G.foam(n, H).translate([0, 0, dz])), C["foam"])
    for stem, head in G.knobs(H):
        s.add(T(stem.translate([0, 0, dz])), C["steel"]); s.add(T(head.translate([0, 0, dz])), C["knob"])
    s.render(os.path.join(OUT, "E2B_assembled.png"), az=135, el=18, size=(5, 6), dpi=110, focus=((0, 100, 420), 170), title="Option B with extender 50")
    s = chair_b(Scene(), wings=False)
    s.render(os.path.join(OUT, "E2B_side.png"), az=180, el=0.01, size=(4, 5), dpi=115, focus=((0, 140, 340), 70), title="Side (wings hidden)")
    b = out.bounding_box(); sh = [-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]]
    s = Scene(); s.add(box((-128, -128, -2), (128, 128, 0)), C["plate"], 1.0, smooth=False)
    s.add(T(base.translate(sh)), "#cdb89c", 1.0); s.add(T(add.translate(sh)), HL, 1.0)
    s.render(os.path.join(OUT, "E2B_print.png"), az=50, el=25, size=(4.2, 3.6), dpi=110, focus=((0, 0, 60), 150), outline=0.4,
             title="top_back printed upright, as today")
