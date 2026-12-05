import os, sys, math, glob, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import headrest_E4_geom as G, headrest_E3_geom as E
from manifold3d import Manifold as M
from mock3d import kid, box, load_stl
from zrender import ZScene as Scene
CH = "<scratchpad>/chairmesh"
ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "addons", "headrest", "E_v04", "img"); os.makedirs(OUT, exist_ok=True)
STL = os.path.join(ROOT, "print", "stl", "headrest_E_v04"); os.makedirs(STL, exist_ok=True)
C = dict(mast="#2f6fb5", cradle="#4a90d9", foam="#3a3f47", rods="#151515", steel="#9aa0a6", button="#f2b632", clip="#f08a24", chair="#cdb89c",
         recv="#e0b878", plate="#d9dde3", strap="#8e6cc0")
T = G.tris
_TB = {}
def chair(s, hl=True):
    if "tb" not in _TB: _TB["tb"] = G.top_back_receiver(); _TB["orig"] = E.top_back()
    for f in sorted(glob.glob(os.path.join(CH, "chair_*.stl"))):
        if f.endswith("chair_top_back.stl"): continue
        s.add(load_stl(f), C["chair"], 1.0)
    tb = _TB["tb"]
    if hl:
        add = tb - _TB["orig"]; s.add(T(tb - add), C["chair"]); s.add(T(add), C["recv"])
    else:
        s.add(T(tb), C["chair"])
    return s
def add(s, n, H, mount=True, side=1, yaw=0, alpha=1.0, strap=False):
    A = G.assembly(n, H)
    for k, m in A.items(): s.add(T(m), C[k], alpha)
    s.add(T(G.cross_bolts()), C["steel"], alpha); s.add(T(G.yoke_bolts(n, H)), C["steel"], alpha)
    if mount: s.add(T(G.button_mount(n, H, side, yaw)), C["clip"], alpha); s.add(T(G.pvc_button(n, H, side, yaw)), C["button"], alpha)
    if strap: s.add(G.strap(n, H), C["strap"], 1.0)
    return A
def lc(m): b = m.bounding_box(); return ((b[0] + b[3]) / 2, (b[1] + b[4]) / 2, (b[2] + b[5]) / 2)
def hero():
    for nm, big, n, H, az, el in (("big_front", True, 0, 110, -58, 14), ("big_rear", True, 0, 110, 128, 20), ("small_side", False, 0, 0, 180, 3), ("big_side", True, 0, 110, 180, 3)):
        s = chair(Scene()); kid(s, big=big, gap=0, alpha=0.45); add(s, n, H, mount=nm != "small_side", side=1)
        s.render(os.path.join(OUT, f"E4_{nm}.png"), az=az, el=el, size=(5.4, 6.4), dpi=110)
def receiver():
    s = chair(Scene())
    mm = G.mast(0, 50).translate([0, 0, 90]); s.add(T(mm), C["mast"])
    s.add(T(G.rods(50).translate([0, 0, 55])), C["rods"])
    s.add(T(G.cross_bolts().translate([-50, 0, 0])), C["steel"])
    labels = [((0, 150, 375), "receiver built into the backrest:\n45 mm deep socket, 6 mm walls,\nflows down the back with a gusset", (-250, 40)),
              ((0, 150, 470), "mast slides in snugly (0.2 mm)", (40, -40)), ((-60, 150, 365), "2x M5 through-bolts clamp it", (-230, -40)),
              ((0, 151, 440), "3 carbon rods (backup)", (40, 40))]
    s.render(os.path.join(OUT, "E4_receiver.png"), az=145, el=20, size=(6.2, 6.4), dpi=115, focus=((0, 145, 430), 120), labels=labels)
    s = chair(Scene()); add(s, 0, 50, mount=False)
    s.render(os.path.join(OUT, "E4_receiver_side.png"), az=180, el=0.01, size=(5, 5.6), dpi=115, focus=((0, 130, 420), 95), title="Side: mast follows the recline")
def align():
    s = chair(Scene()); kid(s, big=True, gap=0, alpha=0.3); add(s, 0, 110, mount=False)
    for n in (-15, 15, 30, 45):
        A = G.assembly(n, 110)
        for k in ("cradle", "foam"): s.add(T(A[k]), C[k], 0.25)
    def ov(ax, P):
        a = P((0, 123.5 - (390 - 200) * math.tan(math.radians(G.TH)), 200)); b = P((0, 123.5 + (640 - 390) * math.tan(math.radians(G.TH)), 640))
        ax.plot([a[0], b[0]], [a[1], b[1]], "--", color="#c2410c", lw=1.4)
        ax.text(b[0] + 5, b[1] + 10, "backrest line (4.6° recline)", color="#c2410c", fontsize=9)
    s.render(os.path.join(OUT, "E4_align.png"), az=180, el=0.01, size=(6, 6.4), dpi=115, focus=((0, 80, 470), 170), overlay=ov,
             title="Reach 0 on the backrest line (solid); -15 / +15 / +30 / +45 (faint)")
def exploded():
    n, H = 0, 50
    s = chair(Scene()); A = G.assembly(n, H); labels = []
    off = dict(rods=(0, 60, -20), mast=(0, 60, 80), cradle=(0, -40, 150), foam=(0, -120, 150))
    names = dict(rods="3 carbon rods Ø8 (backup)", mast="Mast: one print per child\n(height, reach)", cradle="Oval cradle", foam="EVA foam")
    lo = dict(rods=(60, 40), mast=(70, -20), cradle=(-230, -30), foam=(-200, 60))
    for k, m in A.items():
        mm = m.translate(off[k]); s.add(T(mm), C[k]); labels.append((lc(mm), names[k], lo[k]))
    bm = G.button_mount(n, H, 1).translate([70, -40, 150]); s.add(T(bm), C["clip"]); labels.append((lc(bm), "Button mount (-10/0/+10°)", (30, -50)))
    labels.append(((0, 150, 375), "Receiver in the chair", (60, 60)))
    s.render(os.path.join(OUT, "E4_exploded.png"), az=140, el=16, size=(7.2, 8.2), dpi=115, labels=labels, focus=((0, 90, 500), 240))
def steps():
    n, H = 0, 50; A = G.assembly(n, H)
    cam = dict(az=145, el=18, size=(4.4, 4.6), dpi=110, focus=((0, 100, 460), 150))
    seq = [("1  Rods into the mast", dict(rods=0)), ("2  Mast into the receiver; 2 M5 bolts", dict(rods=0, mast=0, bolts=1)),
           ("3  Cradle drops into the yoke; 3 M3", dict(rods=0, mast=0, bolts=1, cradle=0, foam=0, yb=1)), ("4  Foam on; button mount if needed", dict(rods=0, mast=0, bolts=1, cradle=0, foam=0, yb=1, bm=1))]
    for i, (t, P) in enumerate(seq, 1):
        s = chair(Scene())
        for k in ("rods", "mast", "cradle", "foam"):
            if k in P: s.add(T(A[k] if i > 1 or k != "rods" else A[k].translate([0, 0, 60])), C[k])
        if "bolts" in P: s.add(T(G.cross_bolts()), C["steel"])
        if "yb" in P: s.add(T(G.yoke_bolts(n, H)), C["steel"])
        if "bm" in P: s.add(T(G.button_mount(n, H, 1)), C["clip"]); s.add(T(G.pvc_button(n, H, 1)), C["button"])
        s.render(os.path.join(OUT, f"E4_step{i}.png"), title=t, **cam)
def prints():
    import trimesh
    unrec = lambda m: m.translate([-G.PIV[0], -G.PIV[1], -G.PIV[2]]).rotate([G.TH, 0, 0]).translate(list(G.PIV))
    def flat(m):
        b = m.bounding_box(); return m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]])
    parts = {}
    for H in G.HEIGHTS:
        for n in G.REACH:
            parts[f"mast_H{H}_R{'m' if n < 0 else ''}{abs(n)}"] = flat(unrec(G.mast(n, H)).rotate([-90, 0, 0]))      # on its back
    parts["cradle"] = flat(unrec(G.cradle(0, 50)))
    parts["top_back_with_receiver"] = flat(G.top_back_receiver())
    for name, m in parts.items():
        me = m.to_mesh(); trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False).export(os.path.join(STL, f"gbg_headrest_E_v04_{name}.stl"))
    for y in E.MB_YAWS:
        for sd, nm in ((1, "R"), (-1, "L")):
            parts[f"button_mount_{nm}{'m' if y < 0 else ''}{abs(y)}"] = flat(unrec(G.button_mount(0, 50, sd, y)))
    for name, col in (("mast_H75_R0", C["mast"]), ("top_back_with_receiver", C["recv"])):
        m = parts[name]; b = m.bounding_box(); print(name, [round(b[3] - b[0]), round(b[4] - b[1]), round(b[5] - b[2])])
        s = Scene(); s.add(box((-128, -128, -2), (128, 128, 0)), C["plate"], 1.0, smooth=False); s.add(T(m), col)
        s.render(os.path.join(OUT, f"E4_print_{name}.png"), az=-125, el=32, size=(4.2, 3.6), dpi=110, focus=((0, 0, 40), 160), outline=0.4)
if __name__ == "__main__":
    for w in sys.argv[1:]: globals()[w](); print("ok", w)

def rods_view():
    s = Scene()
    for f in sorted(glob.glob(os.path.join(CH, "chair_*.stl"))):
        if f.endswith("chair_top_back.stl"): continue
        s.add(load_stl(f), C["chair"], 1.0)
    if "tb" not in _TB: _TB["tb"] = G.top_back_receiver(); _TB["orig"] = E.top_back()
    s.add(T(_TB["tb"]), C["recv"], 0.35)
    A = G.assembly(0, 50)
    s.add(T(A["rods"]), C["rods"]); s.add(T(A["mast"]), C["mast"], 1.0); s.add(T(G.cross_bolts()), C["steel"])
    def ov(ax, P):
        for x, y in G.RODS[:2]:
            a = P(G.recline_pts([x, y, G.ROD_LOW[(x, y)]]))
        ax.annotate("front rods go 53 mm into the\nsolid backrest below the socket", xy=P(G.recline_pts([16, 139, 300])), xytext=P((0, 260, 260)),
                    fontsize=8.5, arrowprops=dict(arrowstyle="-", lw=0.8), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#aaa", lw=0.5))
        ax.annotate("socket: mast held on 4 walls\nover 45 mm, 2 M5 clamp", xy=P(G.recline_pts([0, 150, 365])), xytext=P((0, 260, 420)),
                    fontsize=8.5, arrowprops=dict(arrowstyle="-", lw=0.8), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#aaa", lw=0.5))
    s.render(os.path.join(OUT, "E4_rods.png"), az=150, el=12, size=(6, 6.2), dpi=115, focus=((0, 140, 380), 110), overlay=ov, title="Backrest shown see-through")
def brace_view():
    s = chair(Scene()); add(s, 0, 75, mount=True)
    s.render(os.path.join(OUT, "E4_braces.png"), az=165, el=8, size=(6, 6), dpi=115, focus=((0, 120, 500), 120), title="From behind: side braces carry side knocks into the column")
def mount_views():
    n, H = 0, 75
    s = Scene(); A = G.assembly(n, H)
    s.add(T(A["cradle"]), C["cradle"]); s.add(T(A["foam"]), C["foam"])
    s.add(T(G.button_mount(n, H, 1, 0).translate([0, 0, 45])), C["clip"])
    s.add(T(G.button_mount(n, H, -1, -10)), C["clip"]); s.add(T(G.pvc_button(n, H, -1, -10)), C["button"])
    s.render(os.path.join(OUT, "E4_mount.png"), az=-30, el=22, size=(6.4, 5.4), dpi=115, title="Right: mount lifted out of its sunk slot. Left: fitted (-10°)")
    s = Scene(); kid(s, big=True, gap=0, alpha=0.35); A = G.assembly(n, 110)
    s.add(T(A["cradle"]), C["cradle"]); s.add(T(A["foam"]), C["foam"])
    for y in E.MB_YAWS:
        al = 1.0 if y == -5 else 0.35
        s.add(T(G.button_mount(n, 110, 1, y)), C["clip"], al); s.add(T(G.pvc_button(n, 110, 1, y)), C["button"], al)
    zc, cy = G.frame(n, 110)
    s.render(os.path.join(OUT, "E4_mount_aims.png"), az=-90, el=89.9, size=(6, 6), dpi=115, focus=((40, 60, 600), 130), title="From above: mounts -10°, -5° (solid), 0°")

def sleek():
    CC = "#cdb89c"
    def addc(s, n, H, mount=True, side=1, yaw=-5, plug=True):
        A = G.assembly(n, H)
        s.add(T(A["mast"]), CC); s.add(T(A["cradle"]), CC); s.add(T(A["foam"]), C["foam"])
        s.add(T(G.cross_bolts()), C["steel"]); s.add(T(G.yoke_bolts(n, H)), C["steel"])
        if mount:
            s.add(T(G.button_mount(n, H, side, yaw)), CC); s.add(T(G.pvc_button(n, H, side, yaw)), C["button"])
        if plug:
            p = E.place(E.slot_plug(), E.MB_ANG)
            if mount: p = p.mirror([1, 0, 0]) if side > 0 else p
            s.add(T(G._to_here(p.translate([0, E.cradle_frame(0, 50)[1], E.zp_of(50)]), n, H)), CC)
    for nm, big, n, H, az, el in (("front", True, 0, 110, -58, 14), ("rear", True, 0, 110, 128, 20), ("side", True, 0, 110, 180, 3), ("rear_low", False, 0, 25, 150, 14)):
        s = chair(Scene(), hl=False); kid(s, big=big, gap=0, alpha=0.4); addc(s, n, H)
        s.render(os.path.join(OUT, f"E4s_{nm}.png"), az=az, el=el, size=(5.4, 6.4), dpi=115)
    s = chair(Scene(), hl=False); addc(s, 0, 75, mount=False)
    s.render(os.path.join(OUT, "E4s_mast.png"), az=150, el=14, size=(6, 6.4), dpi=115, focus=((0, 130, 470), 120), title="Flowing mast: saddle foot, flare, relief slots, yoke")
    s = chair(Scene(), hl=False); addc(s, 0, 75, mount=False)
    s.render(os.path.join(OUT, "E4s_mast_side.png"), az=190, el=8, size=(5, 6.4), dpi=115, focus=((0, 110, 470), 120))
    # slot: soft edges + plug
    s = Scene(); A = G.assembly(0, 75); s.add(T(A["cradle"]), CC); s.add(T(A["foam"]), C["foam"])
    p = E.place(E.slot_plug(), E.MB_ANG).translate([0, E.cradle_frame(0, 50)[1], E.zp_of(50)])
    s.add(T(G._to_here(p, 0, 75).translate([0, 0, 40])), "#b98f58")
    zc, cy = G.frame(0, 75); pp, phi = E.ell_pose(E.MB_ANG)
    s.render(os.path.join(OUT, "E4s_slot.png"), az=-25, el=20, size=(6, 5.2), dpi=115, focus=(G.recline_pts([pp[0] + 10, cy + pp[1] + 5, zc + 25]).tolist(), 55),
             title="Slot with rounded mouth; blanking plug when there is no button")
