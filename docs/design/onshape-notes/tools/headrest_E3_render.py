# Renders for headrest E v0.3.
import os, sys, math, glob, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E3_geom as G
from manifold3d import Manifold as M
from mock3d import kid, box, load_stl
from zrender import ZScene as Scene
CHB = "<scratchpad>/chairmesh_b"
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "addons", "headrest", "E_v03", "img"); os.makedirs(OUT, exist_ok=True)
STL = os.path.join(ROOT, "print", "stl", "headrest_E_v03"); os.makedirs(STL, exist_ok=True)
C = dict(keys="#1f4e8c", ext="#2f6fb5", neck="#3d86d6", cradle="#4a90d9", foam="#3a3f47", rods="#151515", pins="#151515", knob="#e0483b", tilt="#2a5f9e",
         steel="#9aa0a6", button="#f2b632", strap="#8e6cc0", plate="#d9dde3", clip="#f08a24", chair="#cdb89c", socket="#e8c48a")
T = G.tris
def chair(s, highlight=True):
    for f in sorted(glob.glob(os.path.join(CHB, "chair_*.stl"))):
        s.add(load_stl(f), C["chair"], 1.0, smooth=True)
    return s
def add(s, n, H, tilt=None, mount=True, strap=False, side=1, mtilt=20, alpha=1.0):
    P = G.assembly(n, H, tilt)
    for k, m in P.items():
        s.add(T(m), C[k], alpha, smooth=k in ("cradle", "foam"))
    Hn = H + (G.TILT_H if tilt is not None else 0)
    pv = (0.0, G.ROD_Y, G.BASE_Z + H + G.TILT_H)
    rot = (lambda m: G._rot_about(m, tilt, pv)) if tilt is not None else (lambda m: m)
    for i, (stem, head) in enumerate(G.knobs(H)):
        s.add(T(stem), C["steel"], alpha); s.add(T(head), C["knob"], alpha)
    if tilt is not None:
        st, hd = G.knobs(Hn)[-1]; s.add(T(rot(st)), C["steel"], alpha); s.add(T(rot(hd)), C["knob"], alpha)
    s.add(T(rot(G.yoke_bolts(n, Hn))), C["steel"], alpha)
    if mount:
        s.add(T(rot(G.button_mount(n, Hn, side))), C["clip"], alpha); s.add(T(rot(G.pvc_button(n, Hn, side))), C["button"], alpha)
    if strap:
        st = G.strap(n, Hn)
        s.add(st, C["strap"], 1.0)
    return P
def r(name, n, H, az, el, kidbig=None, focus=None, size=(5.4, 6.4), title=None, labels=(), **kw):
    s = chair(Scene())
    if kidbig is not None: kid(s, big=kidbig, gap=0 if kidbig else 35, alpha=0.45)
    add(s, n, H, **kw)
    s.render(os.path.join(OUT, name), az=az, el=el, size=size, dpi=110, focus=focus, title=title, labels=labels)
def lc(m):
    b = m.bounding_box(); return ((b[0] + b[3]) / 2, (b[1] + b[4]) / 2, (b[2] + b[5]) / 2)

def hero():
    r("E3_big_front.png", 0, 125, -58, 14, kidbig=True)
    r("E3_big_rear.png", 0, 125, 128, 20, kidbig=True)
    r("E3_small_side.png", 30, 0, 180, 3, kidbig=False, side=-1)
    r("E3_back_flush.png", 0, 50, 150, 12, mount=False, focus=((0, 130, 360), 150), title="Nothing behind the chair but the knobs")
def joint_views():
    # socket in the backrest top, rods going in, extender lifted
    s = chair(Scene()); H = 50
    rodm, L = G.rods(H); s.add(T(rodm.translate([0, 0, 40])), C["rods"]); s.add(T(G.key_part(G.BASE_Z).translate([0, 0, 40])), C["keys"])
    s.add(T(G.extender(H).translate([0, 0, 130])), C["ext"])
    st, hd = G.knobs(H)[0]; s.add(T(st.translate([0, 30, 130])), C["steel"]); s.add(T(hd.translate([0, 30, 130])), C["knob"])
    labels = [((0, G.ROD_Y, G.BASE_Z), "socket, 2 rod holes and a flat\nbearing face built into the backrest", (-240, 40)),
              ((G.ROD_X, G.ROD_Y, G.BASE_Z + 70), "2 carbon rods Ø8\n(60 mm inside the backrest)", (40, -10)),
              ((0, G.ROD_Y, G.BASE_Z + 52), "printed key", (-150, 0)),
              ((0, G.SY1 + 8, G.BASE_Z + 130 - 20), "extender: thick heel seats\non the back, 1 M5 knob clamps it", (40, -40))]
    s.render(os.path.join(OUT, "E3_joint.png"), az=140, el=22, size=(6, 6.4), dpi=115, focus=((0, 135, 450), 125), labels=labels)
def yoke_views():
    n, H = 0, 50
    zp, cy = G.cradle_frame(n, H)
    s = Scene()
    s.add(T(G.neck(n, H)), C["neck"]); s.add(T(G.cradle(n, H).translate([0, 0, 70])), C["cradle"]); s.add(T(G.foam(n, H).translate([0, 0, 70])), C["foam"])
    s.add(T(G.extender(H)), C["ext"])
    labels = [((0, cy + G.ELL * (G.R_IN + G.SHELL_T + 6), zp + 15), "curved groove in the yoke\n(wraps ±38° of the cradle)", (40, 20)),
              ((0, cy + G.ELL * (G.R_IN + 7), zp + 70), "curved tongue on the cradle\ndrops into the groove", (-230, -40)),
              ((0, G.ROD_Y, zp - 12), "gussets flow from the column\ninto the yoke", (40, 50))]
    s.render(os.path.join(OUT, "E3_yoke.png"), az=150, el=26, size=(6.4, 6), dpi=115, focus=((0, cy + 90, zp + 20), 120), labels=labels)
    s = Scene(); s.add(T(G.neck(n, H)), C["neck"]); s.add(T(G.cradle(n, H)), C["cradle"]); s.add(T(G.foam(n, H)), C["foam"])
    s.add(T(G.yoke_bolts(n, H)), C["steel"]); s.add(T(G.extender(H)), C["ext"])
    s.render(os.path.join(OUT, "E3_yoke_top.png"), az=-90, el=89.9, size=(6, 5), dpi=115, focus=((0, cy + 60, zp), 120),
             labels=[((0, cy + G.ELL * (G.R_IN + G.SHELL_T + G.YOKE_T), zp), "3x M3 into nuts hidden under the foam", (40, 30))],
             title="Top view: oval cup, yoke hugs the back")
def tilt_views():
    s = chair(Scene())
    add(s, 0, 50, tilt=0, mount=False)
    for a in (-15, 15):
        P = G.assembly(0, 50, a)
        for k in ("neck", "cradle", "foam"):
            s.add(T(P[k]), C[k], 0.28)
    s.render(os.path.join(OUT, "E3_tilts.png"), az=180, el=2, size=(5.4, 5.4), dpi=115, focus=((0, 70, 500), 150), title="Tilt block 0° (solid); 15° turned either way (faint)")
    s = Scene(); s.add(box((-128, -128, -2), (128, 128, 0)), C["plate"], 1.0, smooth=False)
    for i, a in enumerate(G.TILTS):
        m = G.tilt_block(a, 0).rotate([180, 0, 0]); b = m.bounding_box()
        s.add(T(m.translate([-(b[0] + b[3]) / 2 + (i - 1) * 55, -(b[1] + b[4]) / 2, -b[2]])), C["tilt"])
    s.render(os.path.join(OUT, "E3_print_tilt.png"), az=-120, el=30, size=(4.2, 3.6), dpi=110, focus=((0, 0, 20), 100), outline=0.4, title="Tilt blocks 0° / 8° / 15°")
def mount_views():
    n, H = 0, 50
    zp, cy = G.cradle_frame(n, H)
    p, phi = G.ell_pose(G.MB_ANG); a = math.radians(phi); rad = np.array([math.sin(a), math.cos(a), 0])
    s = Scene(); s.add(T(G.cradle(n, H)), C["cradle"]); s.add(T(G.foam(n, H)), C["foam"])
    mt = G.button_mount(n, H, 1, yaw=10).translate([0, 0, 40]); s.add(T(mt), C["clip"])
    shoe = (p + rad * 8 + np.array([0, cy, zp + 5])).tolist()
    s.render(os.path.join(OUT, "E3_mount.png"), az=math.degrees(math.atan2(rad[1], rad[0])) - 5, el=12, size=(6, 5.6), dpi=115,
             focus=((p + rad * 28 + np.array([0, cy, zp + 30])).tolist(), 70),
             labels=[(shoe, "cold-shoe T-slot on each wing\n(1 M3 lock screw)", (-230, 60)),
                     (lc(mt), "one printed mount per angle,\nangle debossed on the side: R +10°", (20, -70))])
    s = Scene(); kid(s, big=True, gap=0, alpha=0.35)
    s.add(T(G.cradle(n, 125)), C["cradle"]); s.add(T(G.foam(n, 125)), C["foam"])
    for y in G.MB_YAWS:
        al = 1.0 if y == 0 else 0.35
        s.add(T(G.button_mount(n, 125, 1, yaw=y)), C["clip"], al); s.add(T(G.pvc_button(n, 125, 1, yaw=y)), C["button"], al)
    zp2, cy2 = G.cradle_frame(n, 125)
    s.render(os.path.join(OUT, "E3_mount_tilts.png"), az=-90, el=89.9, size=(6, 6), dpi=115, focus=((40, cy2 - 30, zp2), 130),
             title="Top view: mounts -10°, 0° (solid), +10°")
    s = Scene(); s.add(box((-128, -128, -2), (128, 128, 0)), C["plate"], 1.0, smooth=False)
    for i, y in enumerate(G.MB_YAWS):
        m = G.button_mount(0, 0, 1, yaw=y); b = m.bounding_box()
        s.add(T(m.translate([-(b[0] + b[3]) / 2 + (i - 1) * 60, -(b[1] + b[4]) / 2, -b[2]])), C["clip"])
    s.render(os.path.join(OUT, "E3_print_mount.png"), az=-60, el=25, size=(4.2, 3.6), dpi=110, focus=((0, 0, 20), 100), outline=0.4, title="Mounts -10° / 0° / +10°")

def strap_view():
    s = chair(Scene()); kid(s, big=True, gap=0, alpha=0.45); add(s, 0, 125, strap=True, mount=False)
    zp, cy = G.cradle_frame(0, 125)
    a = math.radians(54); R = G.R_IN + 2
    sl = (R * math.sin(a), cy + G.ELL * R * math.cos(a), zp + 40)
    s.render(os.path.join(OUT, "E3_strap.png"), az=-35, el=16, size=(6, 5.4), dpi=115, focus=((0, 30, zp + 20), 170),
             labels=[(sl, "strap slot (both wings)", (40, -40)), ((0, 112 - 192 - 3, zp + 70), "soft band across the forehead", (-60, -70))])
def heights():
    for H, n in ((0, 30), (75, 0), (150, 0)):
        s = chair(Scene()); add(s, n, H, mount=False)
        s.render(os.path.join(OUT, f"E3_h{H}.png"), az=180, el=2, size=(3.6, 6.0), dpi=110, focus=((0, 60, 420), 190), title=f"Ext {H}: pad {G.pad_above_seat(H):.0f} above seat")
def exploded():
    n, H = 0, 50
    P = G.assembly(n, H)
    off = dict(ext=(0, 0, 60), rods=(75, 0, 0), keys=(-75, 0, 30), neck=(0, 0, 130), cradle=(0, -60, 200), foam=(0, -140, 200))
    names = dict(ext="2  Extender: two posts + rungs (height)", rods="1  2x carbon rod Ø8", keys="Keys (printed pins) at each joint", neck="3  Neck with yoke (reach 0/30/60)", cradle="4  Oval cradle (tongue on the back)", foam="5  EVA foam liner")
    lo = dict(ext=(60, 0), rods=(50, 30), keys=(-200, 20), neck=(60, -40), cradle=(-230, -30), foam=(-200, 60))
    s = chair(Scene()); labels = []
    for k, m in P.items():
        mm = m.translate(off[k]); s.add(T(mm), C[k], 1.0, smooth=k in ("cradle", "foam")); labels.append((lc(mm), names[k], lo[k]))
    bm = G.button_mount(n, H, 1).translate([60, -60, 200]); s.add(T(bm), C["clip"]); labels.append((lc(bm), "6  Button mount, printed at -10° / 0° / +10° (optional)", (30, -60)))
    labels.append(((0, G.ROD_Y, G.BASE_Z), "socket in the backrest top", (60, 50)))
    s.render(os.path.join(OUT, "E3_exploded.png"), az=140, el=16, size=(7.5, 8.5), dpi=115, labels=labels, focus=((0, 80, 520), 260))
def steps():
    n, H = 0, 50
    P = G.assembly(n, H); rodm, L = G.rods(H)
    cam = dict(az=145, el=18, size=(4.4, 4.6), dpi=110, focus=((0, 100, 450), 150))
    seq = [("1  Key + rods into the backrest socket", dict(rods=40, keys=40)), ("2  Extender: heel seats on the back, knob", dict(rods=0, keys=0, ext=0)),
           ("3  Neck + yoke down the rods, knob", dict(rods=0, keys=0, ext=0, neck=0)), ("4  Cradle drops into the yoke, 3x M3", dict(rods=0, keys=0, ext=0, neck=0, cradle=50, foam=50)),
           ("5  Foam on; button mount slides into the shoe", dict(rods=0, keys=0, ext=0, neck=0, cradle=0, foam=0))]
    kn = G.knobs(H)
    for i, (title, parts) in enumerate(seq, 1):
        s = chair(Scene())
        for k, dz in parts.items():
            s.add(T(P[k].translate([0, 0, dz])), C[k], 1.0, smooth=k in ("cradle", "foam"))
        if "ext" in parts: s.add(T(kn[0][0]), C["steel"]); s.add(T(kn[0][1]), C["knob"])
        if "keys" in parts and "ext" not in parts: pass
        if "neck" in parts: s.add(T(kn[1][0]), C["steel"]); s.add(T(kn[1][1]), C["knob"])
        if i >= 4: s.add(T(G.yoke_bolts(n, H).translate([0, 0, parts["cradle"]])), C["steel"])
        if i == 5: s.add(T(G.button_mount(n, H, 1)), C["clip"]); s.add(T(G.pvc_button(n, H, 1)), C["button"])
        s.render(os.path.join(OUT, f"E3_step{i}.png"), title=title, **cam)
def print_poses():
    import trimesh
    def flat(m):
        b = m.bounding_box(); return m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]])
    flip = lambda m: m.rotate([180, 0, 0])
    parts = {"cradle": flat(G.cradle(0, 50))}
    for H in (25, 50, 75, 100, 125, 150): parts[f"ext{H}"] = flat(G.extender(H).rotate([0, 90, 0]))      # on its side
    parts["key"] = flat(G.key_part(0).rotate([0, 90, 0]))
    for n in G.NECKS: parts[f"neck{n}"] = flat(flip(G.neck(n, 50)))
    for a in G.TILTS: parts[f"tilt{a}"] = flat(flip(G.tilt_block(a, 0)))
    for y in G.MB_YAWS:
        for sd, nm in ((1, "R"), (-1, "L")):
            parts[f"button_mount_{nm}{'+' if y > 0 else ''}{y}"] = flat(G.button_mount(0, 50, sd, yaw=y))
    for name, m in parts.items():
        me = m.to_mesh(); trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False).export(os.path.join(STL, f"gbg_headrest_E_v03_{name}.stl"))
        b = m.bounding_box(); print(name, [round(b[3] - b[0]), round(b[4] - b[1]), round(b[5] - b[2])], round(m.volume() / 1000, 1))
    for name, col in (("ext100", C["ext"]), ("neck30", C["neck"]), ("cradle", C["cradle"])):
        s = Scene(); s.add(box((-128, -128, -2), (128, 128, 0)), C["plate"], 1.0, smooth=False); s.add(T(parts[name]), col, 1.0)
        s.render(os.path.join(OUT, f"E3_print_{name}.png"), az=-125, el=32, size=(4.2, 3.6), dpi=110, focus=((0, 0, 40), 160), outline=0.4)
if __name__ == "__main__":
    for w in sys.argv[1:]:
        globals()[w](); print("ok", w)
