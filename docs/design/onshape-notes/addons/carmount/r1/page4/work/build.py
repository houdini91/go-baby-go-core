#!/usr/bin/env python3
"""carmount r1 page 4: APPROXIMATE CONCEPT meshes of the round-3 kit + scenes with the real chair (l62 export) and the
ESTIMATE car shells (research/cars/estimates/stl). Writes ../assets/meshes.glb + ../assets/scenes.json + clash.json.

Frames: car mm, x = centreline, +y toward the dash, y 0 = rear wall / seat-back front face, z 0 = cockpit floor.
Chair frame (chair_facts.md): mm, -y front, z 0 underside. Chair -> car = T * Rx(tilt, recline = front up) * Rz(180).
Every concept part is APPROXIMATE (sized from round3/ROUND3.md + page3); cars are ESTIMATES; the bumpy seat is invented
(owner: "mostly bumpy and curves up at the ends"), amplitude about +-4 mm.
usage: <venv>/bin/python build.py"""
import json, math, os, struct, sys
import numpy as np, trimesh
import manifold3d as mf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets')
# repo paths (round 13 lane A): the chair STLs were synced from the laptop into r1/meshes/stl_l62 (V17 r5c export, ASCII, metres;
# see r1/meshes/README.md); the car estimate shells are committed under r1/research/cars/estimates/stl. Resolved from this file, not cwd.
CHAIR_DIR = os.path.normpath(os.path.join(HERE, '..', '..', 'meshes', 'stl_l62')) + '/'
CAR_DIR = os.path.normpath(os.path.join(HERE, '..', '..', 'research', 'cars', 'estimates')) + '/'
CHAIR_PARTS = ['base', 'left_arm_rest', 'right_arm_rest', 'mid_back', 'top_back', 'left_wing', 'right_wing']
CARS = {'S': ('costway_mercedes_amg_cla45_12v', 'Small: Mercedes CLA45 (Costway)'),
        'M': ('pw_jeep_wrangler_12v', 'Medium: Power Wheels Jeep Wrangler'),
        'L': ('pw_dune_racer_12v', 'Large: Power Wheels Dune Racer')}
IN = 25.4
# chair facts
HOLES = [(-45, -33.4), (45, -33.4), (-45, 54.5), (45, 54.5)]   # chair frame (x, y) A1..A4
OUTER_X = 125.0                                                # wedge hole set on the under-plate (car-fixed), same rows
CB_FLOOR = 16.0                                                # counterbore floor z
B296 = 296.0
WEDGE_MIN = 10.0                                               # wedge rear thickness / 0 deg wedge
GAP = 1.0                                                      # chair back to rim corner
SKIN = 3.0                                                     # car seat skin
FIN_T = 14.0
WALL = 0.4 * 25.4                                             # ESTIMATE shell wall thickness

MESHES = {}      # name -> trimesh
KIND = {}        # name -> chair | car | seat | part | screw | mark


# ---------------------------------------------------------------- manifold helpers
def box(x0, x1, y0, y1, z0, z1):
    return mf.Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def cyl(r, z0, z1, x=0.0, y=0.0, seg=32):
    return mf.Manifold.cylinder(z1 - z0, r, r, seg).translate((x, y, z0))


def hexprism(af, z0, z1, x=0.0, y=0.0):
    return mf.Manifold.cylinder(z1 - z0, af / math.sqrt(3), af / math.sqrt(3), 6).translate((x, y, z0))


def to_tm(m):
    me = m.to_mesh()
    return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=True)


def from_tm(t):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))


def m34(M):
    return np.asarray(M, float)[:3, :]


def xform(m, M):
    return m.transform(m34(M))


def add(name, geom, kind):
    t = to_tm(geom) if isinstance(geom, mf.Manifold) else geom
    MESHES[name] = t; KIND[name] = kind
    return name


# ---------------------------------------------------------------- poses
def Rx(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    M = np.eye(4); M[1, 1], M[1, 2], M[2, 1], M[2, 2] = c, -s, s, c
    return M


FLIP = np.diag([-1.0, -1.0, 1.0, 1.0])


def T(x, y, z):
    M = np.eye(4); M[:3, 3] = (x, y, z); return M


def chair_pose(theta, rim, zu, wall_y=0.0):
    """2D model of review 2 (fit_review2.place_rimrest / place_low) on the vertical ESTIMATE wall.
    zu = chair underside at 0 deg. Returns 4x4 chair->car and the family used."""
    R = Rx(theta) @ FLIP
    def P(t): return T(0, t[0], t[1]) @ R
    def pt(M, yc, zc): q = M @ np.array([0, yc, zc, 1.0]); return q[1], q[2]
    hw = rim - zu
    # rim-rest: chair back point at height hw touches the rim corner
    by, bz = pt(R, 110 + 0.0875 * hw, hw)
    t = (wall_y + GAP - by, rim - bz)
    M = P(t); ry, rz = pt(M, 110, 0)
    fam = 'rim-rest'
    if rz < zu - 0.01:            # place_low: rear-bottom edge on the deck, slide forward until the back clears the wall
        ry0, rz0 = pt(R, 110, 0)
        t = [wall_y + GAP - ry0, zu - rz0]
        M = P(t); intr = 0.0
        for s in np.linspace(0, 391, 400):
            y, z = pt(M, 110 + 0.0875 * s, s)
            if z <= rim: intr = max(intr, wall_y + GAP - y)
        t[0] += intr; M = P(t); fam = 'low+slide'
    return M, fam


def apply(M, p):
    return (M @ np.array([p[0], p[1], p[2], 1.0]))[:3]


# ---------------------------------------------------------------- car + seat
def load_car(cid, seat):
    m = trimesh.load(CAR_DIR + f'stl/{cid}_{"with" if seat else "without"}_seat.stl')
    return m


def car_dims(cid):
    E = json.load(open(CAR_DIR + 'estimates.json'))[cid]
    W = E['width']['v'] * IN; L = E['length_rear_wall_to_dash']['v'] * IN; sh = E['seat_above_floor']['v'] * IN
    sw = E['sidewall_above_seat']['v'] * IN; rw = E['rear_wall_above_seat']['v'] * IN
    D = min(14 * IN, 0.55 * L)
    sr = E['seat_removed']
    return dict(W=W, L=L, sh=sh, sw=sw, rw=rw, D=D, rim=sh + rw, ow=sr['opening_W']['v'] * IN, ol=sr['opening_L']['v'] * IN,
                lw=sr['ledge_width']['v'] * IN, name=E['name'], battery=E['battery']['location'])


def seat_fn(d):
    W, D, sh = d['W'], d['D'], d['sh']
    def f(x, y):
        x = np.asarray(x, float); y = np.asarray(y, float)
        b = 2.6 * np.sin(2 * np.pi * x / 170 + 0.6) * np.cos(2 * np.pi * y / 140 + 0.3) \
            + 1.3 * np.sin(2 * np.pi * x / 63) * np.sin(2 * np.pi * y / 55 + 1.0) - 1.5 * (1 - (2 * x / W) ** 2)
        fr = np.clip((y - (D - 60)) / 60, 0, None); rr = np.clip((14 - y) / 14, 0, None)
        sideb = np.clip((np.abs(x) - (W / 2 - 45)) / 45, 0, None)
        return sh + b + 24 * fr ** 2 + 16 * rr ** 2 + 14 * sideb ** 2
    return f


def heightfield_solid(xs, ys, top, zbot):
    """closed mesh: top surface z = top[j, i] over grid xs (i) ys (j), flat bottom zbot."""
    nx, ny = len(xs), len(ys)
    X, Y = np.meshgrid(xs, ys)
    vt = np.c_[X.ravel(), Y.ravel(), top.ravel()]
    vb = np.c_[X.ravel(), Y.ravel(), np.full(X.size, zbot)]
    V = np.vstack([vt, vb]); off = nx * ny
    F = []
    idx = lambda i, j: j * nx + i
    for j in range(ny - 1):
        for i in range(nx - 1):
            a, b, c, dd = idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)
            F += [[a, b, c], [a, c, dd], [a + off, c + off, b + off], [a + off, dd + off, c + off]]
    ring = [idx(i, 0) for i in range(nx)] + [idx(nx - 1, j) for j in range(1, ny)] + \
           [idx(i, ny - 1) for i in range(nx - 2, -1, -1)] + [idx(0, j) for j in range(ny - 2, 0, -1)]
    for k in range(len(ring)):
        a, b = ring[k], ring[(k + 1) % len(ring)]
        F += [[a, a + off, b + off], [a, b + off, b]]
    t = trimesh.Trimesh(V, np.array(F), process=True)
    if t.volume < 0: t.invert()
    return t


def seat_shell(d, f, step=(7.0, 5.0)):
    W, D, sh = d['W'], d['D'], d['sh']
    xs = np.linspace(-W / 2, W / 2, int(W / step[0]) + 1); ys = np.linspace(0, D, int(D / step[1]) + 1)
    X, Y = np.meshgrid(xs, ys)
    outer = from_tm(heightfield_solid(xs, ys, f(X, Y), 0.0))
    xi = np.linspace(-W / 2 + SKIN, W / 2 - SKIN, int(W / step[0]) + 1); yi = np.linspace(SKIN, D - SKIN, int(D / step[1]) + 1)
    Xi, Yi = np.meshgrid(xi, yi)
    inner = from_tm(heightfield_solid(xi, yi, f(Xi, Yi) - SKIN, -5.0))
    return outer - inner


# ---------------------------------------------------------------- hardware
def screw(L, d=6.0, head_d=10.0, head_h=6.0, washer_d=0.0, washer_t=1.6):
    """along -z from z 0 (under the head / washer). head above z 0."""
    g = cyl(d / 2, -L, 0, seg=20) + cyl(head_d / 2, washer_t if washer_d else 0, (washer_t if washer_d else 0) + head_h, seg=24)
    if washer_d: g = g + cyl(washer_d / 2, 0, washer_t, seg=32)
    return g


def nut(af=10.0, h=5.0, d=6.0):
    return hexprism(af, -h / 2, h / 2) - cyl(d / 2 * 0.85, -h, h, seg=16)


def place_axis(g, origin, axis):
    """g built along -z from origin 0; rotate so -z maps to `axis` (unit), then move to origin"""
    a = np.asarray(axis, float); a /= np.linalg.norm(a)
    z = -a; x = np.cross([0, 0, 1.0], z) if abs(z[2]) < 0.99 else np.array([1.0, 0, 0])
    x /= np.linalg.norm(x); y = np.cross(z, x)
    M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, origin
    return xform(g, M)


# ---------------------------------------------------------------- chair
def load_chair():
    out = {}
    for n in CHAIR_PARTS:
        m = trimesh.load(CHAIR_DIR + n + '.stl'); m.apply_scale(1000.0)
        out[n] = add('chair_' + n, m, 'chair')
    return out


# ---------------------------------------------------------------- concept parts (all APPROXIMATE)
def puck(h):
    g = cyl(15, 0, max(h, 0.6), seg=40) - cyl(3.3, -1, h + 1, seg=16)
    key = box(-3, 3, 9, 15, max(h, 0.6), max(h, 0.6) + 2.5)        # key tab (into a chair socket, proposed)
    return g + key


def under_plate(d, f, yr):
    """one printed plate under the seat skin; front edge + upstand bear on the front skirt; bosses up to the skin"""
    D = d['D']; x0 = min(150.0, d['W'] / 2 - SKIN - 6)
    y0, y1 = yr + 25, D - SKIN - 0.3
    xs = np.linspace(-x0, x0, 40); ys = np.linspace(y0, y1, 40)
    X, Y = np.meshgrid(xs, ys)
    zt = float((f(X, Y) - SKIN).min()) - 0.5
    g = box(-x0, x0, y0, y1, zt - 8, zt)
    up_h = float((f(xs, y1 - 8) - SKIN).min()) - 2 - zt
    g = g + box(-x0, x0, y1 - 8, y1, zt, zt + min(up_h, 25))
    holes = []
    for (hx, hy) in [(x, y) for x in (-45, 45, -OUTER_X, OUTER_X) for y in (yr + 55.5, yr + 143.4)]:
        aa = np.linspace(-11, 11, 9); AX, AY = np.meshgrid(aa + hx, aa + hy)
        top = float(f(AX, AY).min()) - SKIN - 0.3
        g = g + cyl(11, zt - 1, top, hx, hy, seg=36)
        holes.append((hx, hy))
    for hx, hy in holes:
        g = g - cyl(3.3, zt - 20, zt + 60, hx, hy, seg=16)
    return g, zt


def bridge_base(d, yr):
    W, ow, ol, lw, sh = d['W'], d['ow'], d['ol'], d['lw'], d['sh']
    ztop = sh + 10; xo = W / 2 - 2
    xi = W / 2 - lw - (W - ow) / 2          # inner edge of the side ledges in the ESTIMATE shell
    g = box(-xo, xo, 2, ol - 2, sh, ztop)
    # lightening windows outside the central spine and away from the ledges
    xin, xout = 160, xi - 30
    if xout - xin > 35:
        for s in (-1, 1):
            a, b = sorted((s * xin, s * xout))
            g = g - box(a, b, 40, ol - 60, sh - 1, ztop + 1)
    rows = (yr + 55.5, yr + 143.4)
    for ry in rows:   # keel ribs 10 x 70 hanging into the opening, ledge to ledge
        g = g + box(-xi + 1, xi - 1, ry - 5, ry + 5, sh - 70, sh)
    g = g + box(-xi + 1, xi - 1, ol - lw - 10.5, ol - lw - 0.5, sh - 10 - 30, sh)   # front face on the front wall
    for hx, hy in [(x, y) for x in (-45, 45, -OUTER_X, OUTER_X) for y in rows]:
        g = g - cyl(3.3, sh - 80, ztop + 5, hx, hy, seg=16)
    return g, ztop, rows


def wedge(Mpose, z_bot, yr, theta_label):
    """per-angle wedge: flat bottom at z_bot over the fixed footprint, top = chair underside + 6 mm socket rim"""
    bot = [(x, y, z_bot) for x in (-171, 171) for y in (yr - 6, yr + 206)]
    top = [apply(Mpose, (x, y, 0.0)) for x in (-171, 171) for y in (-96, 110)]
    g = mf.Manifold.hull_points(np.array(bot + top, float))
    n = -(Mpose[:3, :3] @ np.array([0, 0, 1.0])); p0 = apply(Mpose, (0, 0, 0))
    g = g.trim_by_plane(tuple(n), float(n @ p0))          # nothing above the chair underside plane
    rim = box(-171, 171, -96, -90, -0.5, 6) + box(-171, -165.5, -90, 0, -0.5, 6) + box(165.5, 171, -90, 0, -0.5, 6)
    g = g + xform(rim, Mpose)
    for hx in (-OUTER_X, OUTER_X):     # access pockets for the 4 wedge screws (from above, under the chair)
        for hy in (yr + 55.5, yr + 143.4):
            g = g - cyl(8, z_bot + 8, z_bot + 400, hx, hy) - cyl(3.3, z_bot - 5, z_bot + 9, hx, hy, seg=16)
    return g


def riser(z_bot, yr):
    g = box(-171, 171, yr - 6, yr + 206, z_bot, z_bot + 40)
    g = g + box(-60, -20, yr + 20, yr + 50, z_bot + 40, z_bot + 46) + box(40, 100, yr + 150, yr + 180, z_bot + 40, z_bot + 46)  # 2 unequal tenons
    for hx in (-OUTER_X, OUTER_X):
        for hy in (yr + 55.5, yr + 143.4):
            g = g - cyl(8, z_bot + 8, z_bot + 60, hx, hy) - cyl(3.3, z_bot - 5, z_bot + 9, hx, hy, seg=16)
    return g


def fin_shape(M0, rim):
    """fin in CHAIR frame: clamp plate on the back at B296 + 14 mm blade that drops behind the seat back.
    Designed at the no-tilt pose M0 (tip 30 behind the wall face, 18 below the rim)."""
    Minv = np.linalg.inv(M0)
    def chair_yz(ycar, zcar): p = Minv @ np.array([0, ycar, zcar, 1.0]); return p[1], p[2]
    def back(z, off=0.0): return (110 + 0.0875 * z + off, z)
    plate = mf.Manifold.hull_points(np.array([(x, *back(z, o)) for x in (-45, 45) for z in (272, 322) for o in (0, 6)], float))
    # blade profile (chair y, z) -> extrude along x
    p = [back(322, 6), back(262, 6), chair_yz(-31, rim - 20), chair_yz(-33, rim - 26), chair_yz(-60, rim - 26),
         chair_yz(-63, rim - 8), chair_yz(-50, rim + 40)]
    p = [(a + 0.0, b) for a, b in p]
    cs = mf.CrossSection([np.array(p, float)])
    if cs.area() < 0: cs = mf.CrossSection([np.array(p[::-1], float)])
    bl = mf.Manifold.extrude(cs, FIN_T).translate((0, 0, -FIN_T / 2))     # extruded along z: (u=y, v=z, w=x)
    Mx = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])   # (u,v,w) -> (x=w, y=u, z=v)
    bl = xform(bl, Mx)
    g = plate + bl
    # M5 holes at x +-30 through plate, along the back normal
    for x in (-30, 30):
        y, z = back(296)
        g = g - xform(cyl(2.7, -30, 30, seg=16), T(x, y, z) @ Rx(-90 + 5.0))
    return g


def pad_shape(rim, wall_rear, ys, zp, depth=30):
    """slot pad behind the wall: slot block (top zp) + flange down the rear face to the 2 x M5, 3 bosses on the face"""
    yb0 = wall_rear - 3                    # pad front face (bosses 3 mm)
    y_back = min(ys[0] - 8, yb0 - 40)
    g = box(-26, 26, y_back, yb0, zp - depth - 8, zp)
    g = g - box(-8, 8, ys[0] - 2, min(ys[1] + 2, yb0 - 4), zp - depth, zp + 1)
    fl_bot = rim - 110
    g = g + box(-50, 50, yb0 - 8, yb0, fl_bot, zp - 10)
    for (bx, bz) in ((-38, fl_bot + 12), (38, fl_bot + 12), (0, zp - 22)):
        g = g + xform(cyl(6, 0, 3.0), T(bx, yb0, bz) @ Rx(-90))
    for bx in (-38, 38):
        g = g - xform(cyl(2.7, -20, 20, seg=16), T(bx, yb0, fl_bot + 20) @ Rx(-90))
    return g, y_back, fl_bot


# ---------------------------------------------------------------- GLB writer (positions + normals + indices, one mesh per name)
def write_glb(path, meshes):
    bufs = []; views = []; accs = []; gl_meshes = []; off = 0
    def push(arr, target):
        nonlocal off
        b = arr.tobytes(); pad = (-len(b)) % 4
        bufs.append(b + b'\0' * pad)
        views.append(dict(buffer=0, byteOffset=off, byteLength=len(b), target=target)); off += len(b) + pad
        return len(views) - 1
    for name, t in meshes.items():
        s = trimesh.graph.smooth_shade(t, angle=np.radians(32)) if KIND.get(name) == 'chair' else t
        V = np.asarray(s.vertices, np.float32); N = np.asarray(s.vertex_normals, np.float32); F = np.asarray(s.faces, np.uint32).ravel()
        if KIND.get(name) != 'chair':     # flat-ish: split by crease too
            s = trimesh.graph.smooth_shade(t, angle=np.radians(25))
            V = np.asarray(s.vertices, np.float32); N = np.asarray(s.vertex_normals, np.float32); F = np.asarray(s.faces, np.uint32).ravel()
        vp = push(V, 34962); vn = push(N, 34962); vi = push(F, 34963)
        accs += [dict(bufferView=vp, componentType=5126, count=len(V), type='VEC3', min=V.min(0).tolist(), max=V.max(0).tolist()),
                 dict(bufferView=vn, componentType=5126, count=len(N), type='VEC3'),
                 dict(bufferView=vi, componentType=5125, count=len(F), type='SCALAR')]
        a = len(accs) - 3
        gl_meshes.append(dict(name=name, extras=dict(kind=KIND[name]), primitives=[dict(attributes=dict(POSITION=a, NORMAL=a + 1), indices=a + 2)]))
    blob = b''.join(bufs)
    js = dict(asset=dict(version='2.0', generator='carmount r1 page4 build.py (APPROXIMATE CONCEPT)'), buffers=[dict(byteLength=len(blob))],
              bufferViews=views, accessors=accs, meshes=gl_meshes,
              nodes=[dict(mesh=i, name=m['name']) for i, m in enumerate(gl_meshes)], scenes=[dict(nodes=list(range(len(gl_meshes))))], scene=0)
    jb = json.dumps(js, separators=(',', ':')).encode(); jb += b' ' * ((-len(jb)) % 4)
    with open(path, 'wb') as fh:
        fh.write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(jb) + 8 + len(blob)))
        fh.write(struct.pack('<II', len(jb), 0x4E4F534A)); fh.write(jb)
        fh.write(struct.pack('<II', len(blob), 0x004E4942)); fh.write(blob)


# ---------------------------------------------------------------- scene assembly
def inst(mesh, M=None, label=None, explode=(0, 0, 0), group=None, clip=None):
    return dict(mesh=mesh, m=(np.eye(4) if M is None else M).T.ravel().round(4).tolist(), explode=list(map(float, explode)),
                label=label, group=group, clip=clip)


def main():
    chair = load_chair()
    configs = {}; facts = {}; clash = {}
    for key, (cid, title) in CARS.items():
        d = car_dims(cid); f = seat_fn(d); rim = d['rim']
        facts[key] = dict(title=title, cid=cid, **{k: (round(v, 1) if isinstance(v, float) else v) for k, v in d.items()})
        # ---- car meshes
        body_in = load_car(cid, True)
        comps = body_in.split(only_watertight=False)
        keep = [c for c in comps if not (abs(c.bounds[0][1]) < 0.5 and abs(c.bounds[1][1] - d['D']) < 0.5 and abs(c.bounds[1][2] - d['sh']) < 0.5)]
        add(f'car_{key}_body', trimesh.util.concatenate(keep), 'car')
        add(f'car_{key}_out', load_car(cid, False), 'car')
        add(f'seat_{key}', seat_shell(d, f), 'seat')
        # ---- no-tilt seat-in: chair underside z0 just clears every hump under the footprint
        hwa = rim - d['sh']
        yr = 0.0875 * hwa + GAP          # first guess for the footprint
        xs = np.linspace(-172, 172, 87); ys = np.linspace(yr - 7, yr + 207, 55); X, Y = np.meshgrid(xs, ys)
        z0 = float(f(X, Y).max()) + 0.6
        MA, _ = chair_pose(0, rim, z0)
        yr = apply(MA, (0, 110, 0))[1]
        plate, zt = under_plate(d, f, yr)
        add(f'plate_{key}', plate, 'part')
        pucks_in = []
        def puck_at(hx, hy, top):
            ys_ = np.linspace(hy - 15.5, hy + 15.5, 11); xs_ = np.linspace(hx - 15.5, hx + 15.5, 11); XX, YY = np.meshgrid(xs_, ys_)
            fb = float(f(XX, YY).max()); h = top - fb
            n = add(f'puck_{key}_{hx:+.0f}_{hy:.0f}_{top:.0f}', puck(h).translate((hx, hy, fb)), 'part')
            return n, h, fb
        chair_holes_car = [apply(MA, (hx, hy, 0)) for hx, hy in HOLES]
        for p in chair_holes_car:
            n, h, fb = puck_at(p[0], p[1], z0); pucks_in.append((n, round(h, 1), p))
        # screws + nuts (no-tilt seat-in): from the chair counterbore floor to under the plate
        s_len = (z0 + CB_FLOOR) - (zt - 8) + 8
        add(f'm6_in_{key}', screw(s_len, washer_d=20), 'screw')
        add('nut_m6', nut(), 'screw'); add('nut_m5', nut(8, 4, 5), 'screw')
        # ---- fin/pad: design at no-tilt, size the slot over every pose that uses this car (seat-in)
        tilt_poses = {}
        z_w = z0                                 # wedge bottom sits on pucks at the outer holes, same level
        for th in (0, 10, 20, 30):
            tilt_poses[th] = chair_pose(th, rim, z_w + WEDGE_MIN)
        base, ztop, rows = bridge_base(d, yr)
        z0b = ztop + 2.0
        MB, _ = chair_pose(0, rim, z0b)
        Mr, famr = chair_pose(20, rim, ztop + 2 + 40 + WEDGE_MIN)
        finc = fin_shape(MA, rim)
        fin_name = add(f'fin_{key}', finc, 'part')
        # slot sweep per mounting mode: the pad is car-fixed, so it is sized over every pose that mode uses
        def make_pad(tag, poses):
            lows = {nm: xform(finc, M).bounding_box()[2] for nm, M in poses}
            zp = max(lows.values()) + 14.0                       # >= 14 mm of fin in the slot in every pose
            depth = zp - min(lows.values()) + 4.0
            yspan = []
            for nm, M in poses:
                sl = xform(finc, M).trim_by_plane((0, 0, -1), -zp).trim_by_plane((0, 0, 1), zp - depth)
                if not sl.is_empty(): bb = sl.bounding_box(); yspan += [bb[1], bb[4]]
            ys_ = (min(yspan), max(yspan))
            g, yback, flb = pad_shape(rim, -WALL, ys_, zp, depth)
            for nm, M in poses:                               # chamfer: keep the pad behind the chair back (+2 mm) in every pose
                nc = np.array([0, 1.0, -0.0875]); nc /= np.linalg.norm(nc)
                nw = M[:3, :3] @ nc; pw = apply(M, (0, 110 + 2.0, 0))
                g = g.trim_by_plane(tuple(nw), float(nw @ pw))
            n = add(f'pad_{key}_{tag}', g, 'part')
            return n, flb, dict(slot_top_vs_rim=round(zp - rim, 1), slot_depth=round(depth, 1), slot_len=round(ys_[1] - ys_[0] + 4, 1),
                                fin_in_slot={nm: round(zp - lo, 1) for nm, lo in lows.items()})
        tiltB = {th: chair_pose(th, rim, ztop + 2 + 40 + WEDGE_MIN)[0] for th in (0, 10, 20, 30)}
        pads = {'in': make_pad('in', [('no-tilt', MA)] + [(f'{th} deg', tilt_poses[th][0]) for th in (0, 10, 20, 30)]),
                'out': make_pad('out', [('no-tilt', MB)]),
                'outH40': make_pad('outH40', [(f'H40 {th} deg', tiltB[th]) for th in (0, 10, 20, 30)])}
        pad_info = {k: v[2] for k, v in pads.items()}
        add('m5_pad', screw(26, d=5, head_d=8.5, head_h=5, washer_d=12), 'screw')
        add('m5_fin', screw(30, d=5, head_d=8.5, head_h=5, washer_d=0), 'screw')
        add('penny', cyl(12.5, 0, 1.5) - cyl(2.7, -1, 3), 'screw')
        yrow = yr + 143.4
        facts[key]['prof_front'] = [[round(float(x), 1), round(float(f(x, yrow)), 2)] for x in np.arange(-d['W'] / 2 + SKIN, d['W'] / 2 - SKIN + 0.1, 2.0)]
        facts[key].update(z0=round(z0, 1), yr=round(yr, 1), plate_top=round(zt, 1), pucks_in=[p[1] for p in pucks_in],
                          pads=pad_info,
                          tilt_family={th: tilt_poses[th][1] for th in tilt_poses})

        def pad_insts(mode='in', ex=(0, -90, 0), clip=None):
            pn, flb, _ = pads[mode]
            L = [inst(pn, label='slot pad (screwed to the back of the seat back)', explode=ex, group='pad', clip=clip)]
            for bx in (-38, 38):
                o = (bx, -WALL - 3 - 8, flb + 20)
                L.append(inst('m5_pad', T(*o) @ Rx(90) @ np.eye(4), explode=(ex[0], ex[1] - 60, ex[2]), group='pad'))
                L.append(inst('penny', T(bx, 0.0, flb + 20) @ Rx(-90), explode=(0, 40, 0), group='pad'))
                L.append(inst('nut_m5', T(bx, 3.5, flb + 20) @ Rx(-90), explode=(0, 60, 0), group='pad'))
            return L

        def fin_insts(M, ex=(0, -60, 60)):
            L = [inst(f'fin_{key}', M, label='back fin (on the chair\'s z296 screw pair)', explode=ex, group='fin')]
            for x in (-30, 30):
                y, z = 110 + 0.0875 * 296, 296
                # M5 from the child side (head in the chair counterbore) along +y chair (to the rear)
                Ms = M @ T(x, y - 15.6, z) @ Rx(85)
                L.append(inst('m5_fin', Ms, explode=(0, 60, 40), group='fin'))
                L.append(inst('nut_m5', M @ T(x, y + 8.5, z) @ Rx(85), explode=(ex[0], ex[1] - 40, ex[2]), group='fin'))
            return L

        def chair_insts(M, ex=(0, 0, 190), label=True):
            return [inst('chair_' + n, M, label=('the chair (real CAD, l62)' if (label and n == 'base') else None), explode=ex, group='chair') for n in CHAIR_PARTS]

        def chair_screws(M, mesh, ex=(0, 0, 330), nut_z=None):
            L = []
            for hx, hy in HOLES:
                L.append(inst(mesh, M @ T(hx, hy, CB_FLOOR), explode=ex, group='m6',
                              label=('4 x M6 (the chair\'s own bottom holes)' if (hx, hy) == HOLES[1] else None)))
            return L

        # ---- (a) no-tilt seat-in
        A = [inst(f'car_{key}_body', label=None, group='car', clip='car'), inst(f'seat_{key}', label='car seat (bumpy, hollow)', group='seat', clip='car')]
        A += chair_insts(MA)
        A += chair_screws(MA, f'm6_in_{key}')
        for i, (n, h, p) in enumerate(pucks_in):
            A.append(inst(n, label=(f'levelling pucks ({min(x[1] for x in pucks_in):.0f}-{max(x[1] for x in pucks_in):.0f} mm here)' if i == 1 else None), explode=(0, 0, 80), group='puck'))
        A.append(inst(f'plate_{key}', label='under-plate (inside the seat; front edge on the front skirt)', explode=(0, 0, -130), group='plate', clip='plate'))
        for p in chair_holes_car:
            A.append(inst('nut_m6', T(p[0], p[1], zt - 8 - 3), explode=(0, 0, -200), group='nut'))
        A += fin_insts(MA); A += pad_insts()
        configs[f'a_{key}'] = dict(scene='a', car=key, insts=A, cam=cam_default(d, 'a'), title=f'No tilt, seat in — {title}')
        # ---- (c) tilt with wedge, seat-in
        for th in (0, 10, 20, 30):
            M, fam = tilt_poses[th]
            wn = add(f'wedge_{key}_{th}', wedge(M, z_w, yr, th), 'part')
            facts[key].setdefault('wedge_front', []).append(round(float(MESHES[wn].bounds[1][2] - z_w), 1))
            C = [inst(f'car_{key}_body', group='car', clip='car'), inst(f'seat_{key}', label='car seat', group='seat', clip='car')]
            C += chair_insts(M, ex=(0, 0, 230))
            # chair M6 into captive nuts in the wedge (40 long)
            C += chair_screws(M, 'm6_wedge', ex=(0, 0, 370))
            for hx, hy in HOLES:
                C.append(inst('nut_m6', M @ T(hx, hy, -18), explode=(0, 0, 90), group='nut'))
            C.append(inst(wn, label=f'tilt wedge {th}° (keyed socket, one per angle)', explode=(0, 0, 90), group='wedge'))
            for i, hx in enumerate((-OUTER_X, OUTER_X)):
                for hy in (yr + 55.5, yr + 143.4):
                    n, h, fb = puck_at(hx, hy, z_w)
                    C.append(inst(n, explode=(0, 0, 30), group='puck', label=('pucks under the wedge screws' if (hx > 0 and hy > yr + 100) else None)))
                    C.append(inst(f'm6_wout_{key}', T(hx, hy, z_w + 8), explode=(0, 0, 200), group='m6'))
                    C.append(inst('nut_m6', T(hx, hy, zt - 8 - 3), explode=(0, 0, -200), group='nut'))
            C.append(inst(f'plate_{key}', label='same under-plate (outer holes)', explode=(0, 0, -130), group='plate', clip='plate'))
            C += fin_insts(M); C += pad_insts()
            configs[f'c_{key}_{th}'] = dict(scene='c', car=key, angle=th, insts=C, cam=cam_default(d, 'c'),
                                            title=f'Tilt {th}° with the wedge, seat in — {title}', family=fam)
        add('m6_wedge', screw(40, washer_d=20), 'screw')
        add(f'm6_wout_{key}', screw(8 + (z_w - (zt - 8)) + 6, washer_d=0), 'screw')
        # ---- (b) no-tilt seat-out
        yrb = yr
        add(f'base_{key}', base, 'part')
        yrb2 = apply(MB, (0, 110, 0))[1]
        add('puck2', puck(2.0), 'part')
        add('m6_base', screw(16 + 2 + 10 + 14, washer_d=20), 'screw')
        add('m5_ledge', screw(10 + 10 + 6 + 6, d=5, head_d=8.5, head_h=5, washer_d=12), 'screw')
        add('backbar', box(-20, 20, -10, 10, -6, 0), 'part')
        B = [inst(f'car_{key}_out', label='car with the seat taken out (ledges + opening)', group='car', clip='car')]
        B += chair_insts(MB); B += chair_screws(MB, 'm6_base')
        holes_b = [apply(MB, (hx, hy, 0)) for hx, hy in HOLES]
        for i, p in enumerate(holes_b):
            B.append(inst('puck2', T(p[0], p[1], ztop), explode=(0, 0, 60), group='puck'))
            B.append(inst('nut_m6', T(p[0], p[1], ztop - 14), explode=(0, 0, -150), group='nut'))
        B.append(inst(f'base_{key}', label='bridge base (2 keel ribs 10 x 70 in the opening)', explode=(0, 0, -60), group='base', clip='plate'))
        sx = d['W'] / 2 - (d['lw'] + (d['W'] - d['ow']) / 2) / 2
        for x in (-sx, sx):
            for y in (60.0, d['ol'] - 60):
                B.append(inst('m5_ledge', T(x, y, ztop), explode=(0, 0, 120), group='m5'))
                B.append(inst('backbar', T(x, y, d['sh'] - WALL - 0.05), explode=(0, 0, -150), group='bar',
                              label=('backing bar under the ledge' if (x > 0 and y > 100) else None)))
        B += fin_insts(MB); B += pad_insts('out')
        configs[f'b_{key}'] = dict(scene='b', car=key, insts=B, cam=cam_default(d, 'b'), title=f'No tilt, seat out — {title}')
        facts[key].update(z0_out=round(z0b, 1), base_top=round(ztop, 1), ribs_span=round(2 * (d['W'] / 2 - d['lw'] - (d['W'] - d['ow']) / 2) - 2, 0))
        # seat-out tilt 20 with the H40 riser
        add(f'riser_{key}', riser(ztop + 2, yrb), 'part')
        wr = add(f'wedgeR_{key}_20', wedge(Mr, ztop + 2 + 40, yrb, 20), 'part')
        BR = [inst(f'car_{key}_out', group='car', clip='car')] + chair_insts(Mr) + chair_screws(Mr, 'm6_wedge')
        BR += [inst(wr, label='wedge 20°', explode=(0, 0, 80), group='wedge'),
               inst(f'riser_{key}', label='H40 riser (2 unequal tenons)', explode=(0, 0, 30), group='riser'),
               inst(f'base_{key}', label='bridge base', explode=(0, 0, -60), group='base', clip='plate')]
        BR += fin_insts(Mr) + pad_insts('outH40')
        configs[f'b_{key}_H40_20'] = dict(scene='b', car=key, angle=20, insts=BR, cam=cam_default(d, 'b'),
                                          title=f'Seat out, 20° wedge on the H40 riser — {title}')
        # ---- (e) install sequence (seat in, no tilt)
        if key == 'M':
            configs.update(install_frames(key, d, MA, A, z0, yr, f))
        # ---- clash checks (concept parts vs car, wedge vs seat, fin vs car)
        clash[key] = clash_checks(key, configs, d)
    # ---- (g) puck close-up uses a_M (camera only); (f) fin close-up uses a_M / c_M_30 (camera only)
    os.makedirs(OUT, exist_ok=True)
    write_glb(os.path.join(OUT, 'meshes.glb'), MESHES)
    json.dump(dict(configs=configs, facts=facts, kinds=KIND), open(os.path.join(OUT, 'scenes.json'), 'w'), separators=(',', ':'))
    json.dump(dict(facts=facts, clash=clash), open(os.path.join(HERE, 'facts.json'), 'w'), indent=1, default=str)
    print(json.dumps(dict(facts=facts, clash=clash), indent=1, default=str))
    print('meshes', len(MESHES), 'tris', sum(len(t.faces) for t in MESHES.values()), 'glb MB', os.path.getsize(os.path.join(OUT, 'meshes.glb')) / 1e6)


def cam_default(d, s):
    return dict(target=[0, 150, d['sh'] + 150], pos=[-950, 1050, d['sh'] + 650])


def install_frames(key, d, MA, A, z0, yr, f):
    out = {}
    lift = T(0, 0, 330)
    def chair_set(M, ex=(0, 0, 0), nom6=False):
        L = [i for i in A if i['group'] in (('chair', 'fin') if nom6 else ('chair', 'm6', 'fin'))]
        return [dict(i, m=(M @ np.linalg.inv(MA) @ np.array(i['m']).reshape(4, 4).T).T.ravel().round(4).tolist()) for i in L]
    base = [i for i in A if i['group'] in ('car', 'seat')]
    pucks = [i for i in A if i['group'] == 'puck']
    pad = [i for i in A if i['group'] == 'pad']
    plate = [i for i in A if i['group'] in ('plate', 'nut')]
    # mark outline (thin red loop on the seat around the footprint) + tack screws
    fp = [apply(MA, (x, y, 0)) for x, y in [(-165, -90), (165, -90), (152, 60), (80, 110), (-80, 110), (-152, 60)]]
    loop = None
    for a, b in zip(fp, fp[1:] + fp[:1]):
        seg = []
        for t_ in np.linspace(0, 1, 30):
            p = a + (b - a) * t_; seg.append((p[0], p[1], float(f(p[0], p[1])) + 0.4))
        for p, q in zip(seg, seg[1:]):
            c = mf.Manifold.hull_points(np.array([p, (p[0], p[1], p[2] + 1.2), q, (q[0], q[1], q[2] + 1.2),
                                                  (p[0] + 1.5, p[1] + 1.5, p[2]), (q[0] + 1.5, q[1] + 1.5, q[2])], float))
            loop = c if loop is None else loop + c
    add('mark_M', loop, 'mark')
    add('tack', screw(20, d=4, head_d=8, head_h=3), 'mark')
    marks = [inst('mark_M', label='pen line around the chair')]
    tacks = [inst('tack', T(0, -WALL - 3 - 15, d['rim'] - 4 - 20) @ Rx(90), label='tack screw in the pad')]
    mk = lambda L: [dict(i, explode=[0, 0, 0]) for i in L]
    steps = [
        ('1 Put the whole assembled chair in the car: pucks, fin and pad already on it', base + chair_set(MA) + pucks + pad),
        ('2 Check it sits flat (swap pucks where it rocks), draw round it, one tack screw in the pad', base + chair_set(MA) + pucks + pad + marks + tacks),
        ('3 Undo the 4 M6 and lift the chair straight up: the fin leaves the slot, pucks and pad stay', base + chair_set(lift @ MA, nom6=True) + pucks + pad + marks + tacks),
        ('4 Drill through each part\'s own holes; fit the under-plate below the seat skin and screw the pad on', base + pucks + pad + marks + plate),
        ('5 Put the chair back: fin into the slot, 4 M6 into the plate', base + chair_set(MA) + pucks + pad + plate),
    ]
    for i, (txt, L) in enumerate(steps):
        out[f'e_{key}_{i + 1}'] = dict(scene='e', car=key, step=i + 1, insts=mk(L), title=txt, cam=cam_default(d, 'e'))
    return out


def clash_checks(key, configs, d):
    """volume of intersection between concept parts (manifold) and the car body / seat (manifold) per config"""
    res = {}
    def man(name, M):
        t = MESHES[name].copy(); t.apply_transform(M)
        try: return from_tm(t)
        except Exception: return None
    for cn, c in configs.items():
        if c.get('car') != key or cn.startswith('e_'): continue
        parts = [(i['mesh'], np.array(i['m']).reshape(4, 4).T) for i in c['insts'] if KIND[i['mesh']] == 'part']
        envs = [(i['mesh'], np.array(i['m']).reshape(4, 4).T) for i in c['insts'] if KIND[i['mesh']] in ('car', 'seat') or i['mesh'].startswith('pad_')]
        out = {}
        for pn, pm in parts:
            a = man(pn, pm)
            if a is None or a.is_empty(): out[pn] = 'not manifold'; continue
            for en, em in envs:
                if en == pn: continue
                b = man(en, em)
                if b is None: continue
                v = (a ^ b).volume()
                if v > 1.0: out[f'{pn} x {en}'] = round(v, 1)
        res[cn] = out
    return res


if __name__ == '__main__':
    main()
