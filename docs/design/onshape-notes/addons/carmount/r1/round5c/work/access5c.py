#!/usr/bin/env python3
"""round 5c ACCESS (copy of round5b/work/access.py, changed sites): the FRONT LOCK screw at x 0, head flush in the
child face of the base, head centre s 62..122 (the slot). Can a screwdriver (hex key) reach it, with the side pads and headrest fitted?
Chair-frame parts: real l62 chair (base, arm rests, mid/top back, wings) + side-pad kit (pad shells, foam, depth pieces,
carriers, both sides) + headrest envelope (ESTIMATE box x+-88, y 60..130, z 300..420) + pommel envelope (ESTIMATE box
x+-27.4, y -90..-47, z 18.5..83: the keep-low rule puts its tall part >= 145 mm in front of the backrest).
Back cushion off (it goes on after). Car: Jeep, seat in and seat out, 0/10/20/30 (page 8 poses, chair 2 mm forward).
Driver along the screw axis (square to the back, from the head): shaft r 3.5, handle r 18 (100 long), fist r 35 round the handle.
  standard: shaft 100 + handle 100;  stubby: shaft 25 + handle 60.
Clash = manifold overlap > 1 mm3. CONTROLS (must clash): the driver moved to x 80 (into the side pad); a driver tilted 45 deg outward."""
import importlib.util, json, os, sys, math
import numpy as np, trimesh
import manifold3d as mf
HERE = os.path.dirname(os.path.abspath(__file__)); R1 = os.path.abspath(os.path.join(HERE, '../..'))
D = os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/')
spec = importlib.util.spec_from_file_location('b7', os.path.join(R1, 'page7/work/build7.py'))
B7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(B7); P = B7.P


def man(t): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))


def load(n):
    t = trimesh.load(D + n + '.stl'); t.apply_scale(1000.0); return t


PARTS = {}
for n in ['base', 'left_arm_rest', 'right_arm_rest', 'mid_back', 'top_back', 'left_wing', 'right_wing']:
    PARTS[n] = man(load(n))
for f in sorted(os.listdir(D)):
    if any(k in f for k in ('pad shell', 'foam 20', 'depth piece', 'carrier')) and f.endswith('.stl'):
        PARTS['sidepad: ' + f[:-4]] = man(load(f[:-4]))
PARTS['headrest (ESTIMATE box)'] = P.box(-88, 88, 60, 130, 300, 420)
PARTS['pommel (ESTIMATE box)'] = P.box(-27.4, 27.4, -90, -47, 18.5, 83)
print('parts', len(PARTS), flush=True)


def inner_y(s, x=30.0):
    m = trimesh.load(D + 'base.stl') if False else None
    return None


BASE_T, MID_T = load('base'), load('mid_back')


def head_point_5b(x, s):
    """screw head seat on the child-side face at (x, s): ray forward from the rear plane"""
    mesh = BASE_T if s < 150 else MID_T
    o = [x, 110 + 0.0875 * s - 1.0, s]
    loc, _, _ = mesh.ray.intersects_location([o], [[0, -1.0, 0]])
    ys = sorted(np.asarray(loc).reshape(-1, 3)[:, 1])
    yi = [y for y in ys if y < o[1]]
    return np.array([x, max(yi) - 5.0, s])            # washer 2 + head 3


def cylinder(p0, d, L, r, seg=24):
    c = mf.Manifold.cylinder(L, r, r, seg)
    z = np.array([0, 0, 1.0]); d = d / np.linalg.norm(d); v = np.cross(z, d); s = np.linalg.norm(v); c_ = float(z @ d)
    if s < 1e-9: R = np.eye(3)
    else:
        K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); R = np.eye(3) + K + K @ K * ((1 - c_) / s ** 2)
    M = np.zeros((3, 4)); M[:, :3] = R; M[:, 3] = p0
    return c.transform(M)


def driver(p, d, kind):
    sh, hd = (100.0, 100.0) if kind == 'standard' else (25.0, 60.0)
    d = d / np.linalg.norm(d)
    g = cylinder(p, d, sh, 3.5) + cylinder(p + d * sh, d, hd, 18.0) + cylinder(p + d * (sh + 10), d, hd - 20, 35.0)
    return g


def head_point(x, s):
    """5c: flush countersunk head on the child face at (x 0, s)"""
    o = [x, 110 + 0.0875 * s - 1.0, s]
    loc, _, _ = BASE_T.ray.intersects_location([o], [[0, -1.0, 0]])
    ys = sorted(np.asarray(loc).reshape(-1, 3)[:, 1]); yi = [y for y in ys if y < o[1]]
    return np.array([x, max(yi), s])


AX = np.array([0, -1.0, 0.0875])


def clashes(g, parts):
    out = []
    for n, m in parts.items():
        v = (g ^ m).volume()
        if v > 1.0: out.append(n)
    return out


SITES = [62, 92, 122]
res = {'chair': {}, 'car': {}, 'controls': {}}
for s in SITES:
    for kind in ('standard', 'stubby'):
        hits = []
        for x in (0.0,):
            hits += clashes(driver(head_point(x, s), AX, kind), PARTS)
        res['chair'][f's{s} {kind}'] = sorted(set(hits))
        print('chair', s, kind, sorted(set(hits)), flush=True)
# controls
c1 = clashes(driver(head_point(0.0, 92) + np.array([80.0, 0, 0]), AX, 'stubby'), PARTS)
th = math.radians(45); c2 = clashes(driver(head_point(0.0, 92), np.array([math.sin(th), -math.cos(th), 0.0]), 'standard'), PARTS)
res['controls']['driver at x 80 (side pad) must clash'] = dict(hits=c1, ok=bool(c1))
res['controls']['driver tilted 45 deg outward must clash'] = dict(hits=c2, ok=bool(c2))
print('controls', res['controls'], flush=True)
# car (Jeep): the driver in the car poses (chair frame -> car), against the car body (seat in) / car without seat (seat out)
cid = 'pw_jeep_wrangler_12v'; d = P.car_dims(cid); f = P.seat_fn(d); rim = d['rim']
MA0 = B7.pose_low(0, rim, 0.0)
z0 = max(float(f(np.linspace(p[0] - 15, p[0] + 15, 7)[:, None], np.linspace(p[1] - 15, p[1] + 15, 7)[None, :]).max()) for p in [P.apply(MA0, (x, y, 0)) for x, y in B7.PADS]) + 2.0
zc = d['sh'] + 4 + 30 + 30 + B7.LINK_CAP
for mode, zu, seat in (('A', z0, True), ('B', zc, False)):
    car = man(P.load_car(cid, seat))
    for th in (0, 10, 20, 30):
        M = (B7.pose_low(0, rim, zu) if th == 0 else B7.tilt_pose(th, rim, zu)); M = B7.shift(M, 2.0)
        A = np.asarray(M[:3, :4])
        hits = []
        for s in SITES:
            for x in (0.0,):
                g = driver(head_point(x, s), AX, 'standard').transform(A)
                if (g ^ car).volume() > 1.0: hits.append(s)
        res['car'][f'{mode}{th}'] = sorted(set(hits))
        if th == 0:
            g = driver(head_point(0.0, 92), -AX, 'standard').transform(A)
            v = (g ^ car).volume(); res['controls'][f'car {mode}0: driver pointed rearward into the seat back must clash'] = dict(mm3=round(v), ok=bool(v > 1.0))
        print('car', mode, th, sorted(set(hits)), flush=True)
    del car
json.dump(res, open(os.path.join(HERE, 'access5c.json'), 'w'), indent=1)
