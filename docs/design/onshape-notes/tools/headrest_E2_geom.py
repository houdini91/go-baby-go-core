# GbG headrest E v0.2 "stack": cap on the backrest top + printed extender (height H) + neck (reach N) + cradle, Lego-style joints.
# Chair coords (mm): x lateral, y rearward, z up. Seat surface z 20, backrest top z 390 (top section y 127..144, ~4.6 deg recline).
#
#  CAP     clamps over the backrest top edge with the chair's 3 designed M5 holes (z 373, x -37/0/37); pedestal behind it holds the
#          first joint. Nothing below z 325 behind the chair.  (Option B: the same pedestal printed into the chair's top_back.)
#  EXT-H   extender printed at the height the child needs (H = 25..150, 25 mm steps; none for the smallest children)
#  NECK-N  short block with the arm forward (N = 0 / 30 / 60) and a vertical dovetail slot the cradle drops into
#  CRADLE  foam-lined cup, vertical dovetail rail on its back, strap slots
#  CLIP    snap-on push-button clip (either wing), 20 mm PVC socket
#  Joint   tenon 32 x 12 x 18 into a mortise; 2 carbon rods 8 mm run through the whole stack; 1 M5 star knob + captive nut
import math, numpy as np
from manifold3d import Manifold as M, CrossSection as CS, JoinType
from headrest_E_geom import rounded, ycyl, xcyl, zcyl, hexprism, to_world, lu2w, O, U, V, TH, tris, SEG

SEAT_Z = 20.0
TOP_Z = 390.0                     # backrest top
CAP_T = 6.0                       # cap plate over the top edge
BASE_Z = TOP_Z + CAP_T            # first joint face (z 396)
BX = 21.0                         # stack half width
SY0, SY1 = 142.0, 166.0           # stack footprint (y) behind/over the backrest top
TEN_X, TEN_Y0, TEN_Y1, TEN_L = 16.0, 147.5, 159.5, 18.0
CL = 0.3
ROD_X, ROD_Y, ROD_D = 10.0, 153.5, 8.0
KNOB_Z = 9.0                      # knob screw below each joint face (mid tenon)
NECK_H = 24.0
NECK_FRONT = 125.0                # neck front face for N0
HEIGHTS = (0, 25, 50, 75, 100, 125, 150)
NECKS = (0, 30, 60)
R_IN, PAD_R, SHELL_T, SPAN = 86.0, 74.0, 4.0, 70.0
CR_Z = (-45.0, 55.0)
DT = (16.0, 22.0, 6.0)            # cradle dovetail: front width, back width, depth
CHAIR_M5 = [(-37, 373), (0, 373), (37, 373)]

def zp_of(H):
    return BASE_Z + H + NECK_H               # arm top / reference height

def pad_above_seat(H):
    return zp_of(H) + 5 - SEAT_Z

def box(x0, x1, y0, y1, z0, z1):
    return M.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def rbox(x0, x1, y0, y1, z0, z1, r=3.0):
    """box with rounded vertical edges"""
    return rounded([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], r).extrude(z1 - z0).translate([0, 0, z0])

def tenon(ztop):
    t = rbox(-TEN_X, TEN_X, TEN_Y0, TEN_Y1, ztop - TEN_L, ztop + 0.01, 1.5)
    # chamfer the tip
    t = t - M.cube([80, 40, 8], True).rotate([0, 0, 0]).translate([0, 0, 0]).translate([0, 0, -1000])
    return t

def mortise(ztop):
    return rbox(-TEN_X - CL, TEN_X + CL, TEN_Y0 - CL, TEN_Y1 + CL, ztop - TEN_L - 0.5, ztop + 1, 1.5)

def rod_bores(z0, z1):
    return M.batch_boolean([zcyl(ROD_D + 0.3, z1 - z0, s * ROD_X, ROD_Y, z0) for s in (1, -1)], 0)

def knob_hole(ztop, y0=SY0 - 5, y1=SY1 + 5):
    return ycyl(5.4, y1 - y0, 0, y0, ztop - KNOB_Z)

def nut_slot(ztop):
    """captive M5 nut in the tenon of the part above (slides in from the tenon tip)"""
    return box(-4.15, 4.15, ROD_Y - 2.2, ROD_Y + 2.2, ztop - TEN_L - 1, ztop - KNOB_Z + 4.8)

# ---------------- CAP (option A) ----------------
def cap():
    # parts in the tilted rail frame: rear wall and front lip follow the backrest faces
    u_top = (TOP_Z - O[2]) / U[2]
    rear = to_world(rounded([(-48, 0.2), (48, 0.2), (48, 5.2), (-48, 5.2)], 1.5).extrude(u_top - 108 + 8).translate([0, 0, 108]))
    lip = to_world(rounded([(-48, -26.0), (48, -26.0), (48, -21.8), (-48, -21.8)], 1.5).extrude(u_top - 154 + 8).translate([0, 0, 154]))
    top = rbox(-48, 48, 117.5, SY1, TOP_Z + 0.2, BASE_Z, 4.0)
    ped = rbox(-BX, BX, 136.0, SY1, 325.0, BASE_Z, 4.0)
    m = rear + lip + top + ped
    # keep the backrest clear: remove everything between the two faces (v 0.2 .. -17.2) below the top
    slab = to_world(M.cube([200, 22.0, 400]).translate([-100, -21.9, -100]))
    m = m - (slab - box(-200, 200, -200, 400, TOP_Z + 0.2, 999))
    m = m - mortise(BASE_Z) - rod_bores(335.0, BASE_Z) - knob_hole(BASE_Z, SY1 - 10, SY1 + 5)
    for x, z in CHAIR_M5:
        u = (z - O[2]) / U[2]
        m = m - to_world(ycyl(5.5, 60, x, -40, u))
    # tidy the pedestal bottom with a 45 deg chamfer at the rear
    m = m - M.cube([60, 30, 30], True).rotate([45, 0, 0]).translate([0, SY1 + 8, 325])
    return m

def chair_pedestal():
    """option B: the same pedestal printed into the chair's top_back (shown for comparison)"""
    ped = rbox(-BX, BX, 136.0, SY1, 335.0, TOP_Z, 4.0)
    return ped

# ---------------- EXTENDER ----------------
def extender(H, zb=BASE_Z):
    """printed at height H; sits on joint face zb"""
    body = rbox(-BX, BX, SY0, SY1, zb, zb + H, 4.0)
    m = body + tenon(zb)
    m = m - mortise(zb + H) - rod_bores(zb - TEN_L - 1, zb + H + 1)
    m = m - knob_hole(zb + H, SY1 - 10, SY1 + 5) - nut_slot(zb)
    return m

# ---------------- NECK ----------------
def neck(n, zb):
    yf = NECK_FRONT - n
    body = rbox(-BX, BX, yf, SY1, zb, zb + NECK_H, 5.0)
    m = body + tenon(zb)
    m = m - rod_bores(zb - TEN_L - 1, zb + 20) - nut_slot(zb)
    # vertical dovetail slot in the front face, open at the top, 4 mm floor
    w0, w1, d = DT[0] + 0.4, DT[1] + 0.4, DT[2] + 0.3
    slot = CS([[(-w0 / 2, yf - 1), (w0 / 2, yf - 1), (w0 / 2, yf), (w1 / 2, yf + d), (-w1 / 2, yf + d), (-w0 / 2, yf)]]).extrude(NECK_H).translate([0, 0, zb + 4])
    m = m - slot
    m = m - xcyl(4.4, 60, -30, yf + d / 2, zb + 14)            # M4 lock screw through the slot cheeks (acorn nut)
    return m

# ---------------- CRADLE ----------------
def cradle_frame(n, H):
    zp = zp_of(H)
    cy = NECK_FRONT - n - SHELL_T - R_IN        # shell outer back touches the neck front face
    return zp, cy

def cradle(n, H, slots=True):
    zp, cy = cradle_frame(n, H)
    z0, z1 = CR_Z
    R = R_IN
    prof = rounded([(R, z0), (R + 12, z0), (R + 12, z0 + 4), (R + SHELL_T, z0 + 4 + 0.01), (R + SHELL_T, z1 - 12), (R + 12, z1 - 4),
                    (R + 12, z1), (R, z1)], 1.6)
    m = M.revolve(prof, 128, 2 * SPAN).rotate([0, 0, 90 - SPAN])
    for a in (-37, -16, 16, 37):
        w = rounded([(-10, -24), (10, -24), (10, 22), (-10, 22)], 9).extrude(40).rotate([-90, 0, 0]).translate([0, R - 15, 4])
        m = m - w.rotate([0, 0, a])
    # rims would hit the neck: cut a notch in both rims at the back centre
    m = m - box(-BX - 1, BX + 1, R + SHELL_T - 0.2, R + 20, -NECK_H - 2, 1)
    # vertical dovetail rail on the back (drops into the neck slot)
    w0, w1, d = DT
    rail = CS([[(-w0 / 2, R + 1), (w0 / 2, R + 1), (w0 / 2, R + SHELL_T), (w1 / 2, R + SHELL_T + d), (-w1 / 2, R + SHELL_T + d),
                (-w0 / 2, R + SHELL_T)]]).extrude(NECK_H - 4.3).translate([0, 0, -NECK_H + 4.3])
    rail = rail - xcyl(4.4, 60, -30, R + SHELL_T + d / 2, -NECK_H + 14)
    m = m + rail
    if slots:
        for s in (1, -1):
            m = m - M.cube([4.5, 30, 28], True).translate([0, R + 2, 40]).rotate([0, 0, -s * 54])
        for s in (1, -1):
            m = m + mount_pad().rotate([0, 0, -s * MB_ANG])
    if slots:
        for s in (1, -1):
            m = m - mount_pad_cuts().rotate([0, 0, -s * MB_ANG])
    m = m - M.cylinder(20, R - 0.01, R - 0.01, 128).translate([0, 0, -10])
    return m.translate([0, cy, zp])

# ---- push-button mount: small pad + groove on each wing, compact mount with a tongue, 2x M3, vertical 20 mm PVC socket ----
MB_ANG = 63.0                    # wing angle of the pad (deg from the back centre)
PAD_Z = (-20.0, 26.0)
SCREW_Z, SCREW_X = -13.0, 5.5
def mount_pad():
    R = R_IN
    return rounded([(-10, R + 2.5), (10, R + 2.5), (10, R + 8), (-10, R + 8)], 2).extrude(PAD_Z[1] - PAD_Z[0]).translate([0, 0, PAD_Z[0]])
def mount_pad_cuts():
    R = R_IN
    groove = M.cube([8.4, 2.2, PAD_Z[1] - PAD_Z[0] + 2]).translate([-4.2, R + 6.0, PAD_Z[0] - 1])
    cuts = [groove]
    for x in (-SCREW_X, SCREW_X):
        cuts.append(ycyl(3.4, 20, x, R - 5, SCREW_Z))
        cuts.append(hexprism(5.6, 2.6, x, R - 0.01, SCREW_Z))          # M3 nut pocket on the inside face (under the foam)
    return M.batch_boolean(cuts, 0)
MB_TILTS = (0, 20, 40)           # rod tilt toward the face (deg), print the one the child needs
MB_SPLAY = 10.0                  # rod leans 10 deg outward so it clears the cradle rim
def _align(m, d, p):
    """rotate a z-axis part so z points along d, then move to p"""
    d = np.asarray(d, float); d /= np.linalg.norm(d)
    z = np.array([0, 0, 1.0]); v = np.cross(z, d); c = float(z @ d)
    if np.linalg.norm(v) < 1e-9:
        R3 = np.eye(3)
    else:
        vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
        R3 = np.eye(3) + vx + vx @ vx * (1 / (1 + c))
    T = np.hstack([R3, np.asarray(p, float).reshape(3, 1)])
    return m.transform(T.tolist())
def _mount_frame(tilt):
    """world-relative (cradle frame) base point and rod direction for the right-hand (x > 0) mount"""
    R = R_IN; a = math.radians(MB_ANG)
    rad = np.array([math.sin(a), math.cos(a), 0.0])
    p = rad * (R + 26.0) + np.array([0, 0, 2.0])
    t, o = math.radians(tilt), math.radians(MB_SPLAY)
    d = np.array([0.0, -math.sin(t), math.cos(t)]) * math.cos(o) + rad * math.sin(o)   # toward the face, splayed 10 deg out
    return p, d / np.linalg.norm(d), rad
def button_mount_local(tilt=20):
    """sleek mount in the cradle frame: plate + tongue on the pad, blended socket for a 20 mm rod at the chosen tilt"""
    R = R_IN
    plate = rounded([(-10, R + 8.2), (10, R + 8.2), (10, R + 11.5), (-10, R + 11.5)], 1.2).extrude(PAD_Z[1] - PAD_Z[0]).translate([0, 0, PAD_Z[0]])
    tongue = M.cube([7.8, 1.9, PAD_Z[1] - PAD_Z[0] - 2]).translate([-3.9, R + 6.4, PAD_Z[0] + 1])
    base = (plate + tongue).rotate([0, 0, -MB_ANG])
    p, d, rad = _mount_frame(tilt)
    shell = _align(M.cylinder(28, 14.2, 14.2, 64), d, p)
    web = M.cube([18, 3, 34]).translate([-9, R + 9.0, -6]).rotate([0, 0, -MB_ANG])
    body = M.batch_hull([shell, web]) + base
    bore = _align(M.cylinder(40, 10.2, 10.2, 64), d, p + 3 * d)
    body = body - bore
    for x in (-SCREW_X, SCREW_X):
        body = body - ycyl(3.4, 20, x, R + 5, SCREW_Z).rotate([0, 0, -MB_ANG])
        body = body - M.cylinder(1.9, 1.7, 3.4, 16).rotate([90, 0, 0]).translate([x, R + 11.51, SCREW_Z]).rotate([0, 0, -MB_ANG])
    # keep the screw heads reachable: clear the socket body right in front of them
    for x in (-SCREW_X, SCREW_X):
        body = body - ycyl(7.0, 30, x, R + 11.6, SCREW_Z).rotate([0, 0, -MB_ANG])
    return body, (p, d)
def button_mount(n, H, side=1, tilt=20):
    zp, cy = cradle_frame(n, H)
    m, _ = button_mount_local(tilt)
    m = m.translate([0, cy, zp])
    return m if side > 0 else m.mirror([1, 0, 0])
def pvc_button(n, H, side=1, reach=70, tilt=20):
    """20 mm rod in the socket, kit button holder on its end facing the side of the head"""
    zp, cy = cradle_frame(n, H)
    p, d, rad = _mount_frame(tilt)
    L = 75.0 if tilt != 20 else 90.0
    pvc = _align(M.cylinder(L, 10, 10, 48), d, p + 3 * d)
    end = p + (3 + L) * d
    holder = _align(M.cylinder(24, 13, 13, 32), d, end - 12 * d)
    inward = -rad
    disc = _align(M.cylinder(14, 32, 32, 48), inward, end + inward * 16 - inward * 7)
    m = (pvc + holder + disc).translate([0, cy, zp])
    return m if side > 0 else m.mirror([1, 0, 0])

def foam(n, H):
    zp, cy = cradle_frame(n, H)
    prof = rounded([(PAD_R, CR_Z[0] + 4), (R_IN - 0.5, CR_Z[0] + 4), (R_IN - 0.5, CR_Z[1] - 4), (PAD_R, CR_Z[1] - 4)], 4.0)
    return M.revolve(prof, 128, 2 * (SPAN - 2)).rotate([0, 0, 90 - SPAN + 2]).translate([0, cy, zp])

def strap(n, H, kid_hl=192, kid_yb=112.0):
    zp, cy = cradle_frame(n, H)
    a = math.radians(54); R = R_IN + 2
    sx, sy = R * math.sin(a), cy + R * math.cos(a)
    fy = kid_yb - kid_hl - 3; b = sy - fy
    ts = np.linspace(math.pi, 2 * math.pi, 64)
    pts = [(sx * math.cos(t), sy + b * math.sin(t)) for t in ts]
    zc = lambda t: zp + 40 + 30 * math.sin(t - math.pi) ** 1.5
    out = []
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]; a0, a1 = zc(ts[i]), zc(ts[i + 1])
        out += [[(x0, y0, a0 - 12), (x1, y1, a1 - 12), (x1, y1, a1 + 12)], [(x0, y0, a0 - 12), (x1, y1, a1 + 12), (x0, y0, a0 + 12)]]
    return np.array(out, float)

def rods(H):
    z0 = 335.0; z1 = BASE_Z + H + 20
    return M.batch_boolean([zcyl(ROD_D, z1 - z0, s * ROD_X, ROD_Y, z0) for s in (1, -1)], 0), z1 - z0

def knobs(H):
    out = []
    for zt in ([BASE_Z] + ([BASE_Z + H] if H else [])):
        stem = ycyl(5, 30, 0, SY1 - 22, zt - KNOB_Z)
        head = ycyl(30, 11, 0, SY1, zt - KNOB_Z)
        out.append((stem, head))
    return out

def m5_bolts():
    out = []
    for x, z in CHAIR_M5:
        u = (z - O[2]) / U[2]
        out.append(to_world(ycyl(9, 4, x, 5.2, u)))          # heads on the rear wall
        out.append(to_world(ycyl(15, 1.5, x, -23.3, u)))     # large washer on the seat side
        out.append(to_world(ycyl(9, 5, x, -28.3, u)))        # acorn nut
    return M.batch_boolean(out, 0)

def assembly(n, H):
    zb = BASE_Z + H
    parts = dict(cap=cap(), neck=neck(n, zb), cradle=cradle(n, H), foam=foam(n, H))
    if H:
        parts["ext"] = extender(H)
    parts["rods"] = rods(H)[0]
    return parts

if __name__ == "__main__":
    for H in HEIGHTS:
        print("H", H, "zp", zp_of(H), "pad above seat", pad_above_seat(H), "rod length", round(rods(H)[1]))
    for name, m in (("cap", cap()), ("ext50", extender(50)), ("ext150", extender(150)), ("neck0", neck(0, BASE_Z)), ("neck30", neck(30, BASE_Z)),
                    ("cradle", cradle(0, 50)), ("clip", clip(0, 50))):
        print(name, round(m.volume() / 1000, 1), "cm3", m.status(), [round(v) for v in m.bounding_box()])

# ---------------- Option B: socket printed into the chair's top_back (printed upright like the rest of that part) ----------------
BASE_Z_B = TOP_Z                      # stack starts right on the backrest top (6 mm lower than with the cap)
def pedestal_b():
    """flowing pedestal on the top_back rear face: full depth from z 330 up, a 30 deg gusset below, flared sides"""
    top = rbox(-BX, BX, 138.0, SY1, 332.0, TOP_Z, 5.0)
    foot = rbox(-23, 23, 134.0, 140.5, 286.0, TOP_Z, 3.0)          # pad on the rear face; narrow enough to leave the z 296 (x +-30) holes free
    p = M.batch_hull([top, foot])
    p = p - mortise(BASE_Z_B) - rod_bores(330.0, BASE_Z_B + 1) - knob_hole(BASE_Z_B, SY1 - 10, SY1 + 5)
    return p

def top_back_with_socket(path):
    import trimesh
    from mock3d import load_stl
    t = load_stl(path); V = t.reshape(-1, 3)
    tm = trimesh.Trimesh(V, np.arange(len(V)).reshape(-1, 3), process=True)
    from manifold3d import Mesh
    tb = M(Mesh(vert_properties=np.asarray(tm.vertices, np.float32), tri_verts=np.asarray(tm.faces, np.uint32)))
    ped = pedestal_b()
    # keep the backrest's own volume intact: the pedestal only adds material behind / at the rear face
    out = tb + ped
    out = out - mortise(BASE_Z_B) - rod_bores(330.0, BASE_Z_B + 1) - knob_hole(BASE_Z_B, SY1 - 10, SY1 + 5)
    return tb, out
