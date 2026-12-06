#!/usr/bin/env python3
"""round 8 scenes: the D-cm-033 "Runner + Spine" kit (kit8.py SDF parts) placed with the REAL chair (l62) in the ESTIMATE car
shells (page4/page7 libraries). One function `place()` decides every pose, overhang, stack and spool height; the renders
(page11/work/assets), the section sketches and the gate-3 checks (stl dirs in chair frame) all use it.

Car frame: mm, +y toward the dash, y 0 = seat-back face (ESTIMATE shells: vertical), z 0 floor. Chair -> car = T @ Rx(theta) @ FLIP.
usage: python build11.py scenes   (meshes + scenes.json for page11)   |   python build11.py checks   (stl dirs)"""
import importlib.util, json, math, os, sys, struct, base64
import numpy as np, trimesh
import manifold3d as mf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit8 as KT
K = KT.K
R1 = os.path.abspath(os.path.join(HERE, '../..'))
spec = importlib.util.spec_from_file_location('b7', os.path.join(R1, 'page7/work/build7.py'))
B7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(B7)
P = B7.P
sys.path.insert(0, os.path.join(R1, 'round5c/work'))
import chairmod5c as C5
CM = C5.CM
Rx, FLIP, T, apply = P.Rx, P.FLIP, P.T, P.apply
CARS = {'S': ('costway_mercedes_amg_cla45_12v', 'Mercedes CLA45 (small seat, ESTIMATE)'),
        'M': ('pw_jeep_wrangler_12v', 'Jeep Wrangler (ESTIMATE)'),
        'L': ('pw_dune_racer_12v', 'Dune Racer (ESTIMATE)')}
GAP_BACK = 1.0
SPINE_S = 80.0                     # key centre: chair height along the rail
CACHE = os.path.join(HERE, 'mesh_cache'); os.makedirs(CACHE, exist_ok=True)
CTX = {}


def ctx(key):
    if key not in CTX:
        CTX[key] = B7.ctx_for(key, *CARS[key])
    return CTX[key]


def yrp(s): return 110.0 + 0.0875 * s


# ------------------------------------------------------------------ pose
def place(key, theta, fwd, cut_seat=False, o_override=None):
    """chair at tilt theta, `fwd` mm forward of the thinnest spine (key 4 + foot 14 against the seat back, measured at the
    key top). Returns a dict with M (chair->car), o, stack choice, spool positions, spine frame, gap numbers."""
    C = ctx(key); d = C['d']; f = C['f']; D = d['D']
    R = Rx(theta) @ FLIP
    wall = 0.0
    # spine frame point: the key top (chair height SPINE_S + 33 along the rail) on the rear plane
    s_top = SPINE_S + K['spine_h'] / 2
    pk = R @ np.array([0, yrp(s_top), s_top, 1.0])
    lean = math.radians(5.0 + theta)
    # first: the thinnest spine: key rear face at y = wall + foot_t  ->  rear plane at the key top at y = wall + foot + tmin
    G0 = K['foot_t'] + K['key_t_min']
    ty = wall + G0 - pk[1] + fwd

    def pose(ty, tz): return T(0, ty, tz) @ R
    # z: runner bottom points over the seat must sit boss_proud above the bumpy seat (spool boss = hard stop)
    xs = (-K['run_x'], K['run_x']); yy = np.linspace(K['run_nose'] + 8, K['run_tail'] - 4, 60)
    xs_l = [K['run_x'] + dx for dx in (-13, 0, 13)] + [-K['run_x'] + dx for dx in (-13, 0, 13)]
    tt = math.tan(math.radians(theta))
    zb = lambda y: -K['run_h0'] - (K['run_tail'] - y) * tt
    M0 = pose(ty, 0.0)
    fe = apply(M0, (0, -90.0, 0)); o = float(fe[1] - D)
    if o_override is not None: o = o_override
    best = -1e9
    for x in xs_l:
        for y in yy:
            if y < -90 + max(o, 0) + 0.5: continue          # over air (in front of the seat edge)
            p = apply(M0, (x, y, zb(y)))
            if p[1] > D or p[1] < 2: continue
            need = float(f(np.array([p[0]]), np.array([p[1]]))[0]) + K['boss_proud'] - p[2]
            best = max(best, need)
    M = pose(ty, best)
    # spine: gap at the key top from the rear plane to the seat back, minus key + foot -> stack choice
    pcen = M @ np.array([0, yrp(SPINE_S), SPINE_S, 1.0])
    y_top = float(pcen[1]) - (K['spine_h'] / 2) * math.tan(lean)       # rear plane at the key TOP in car height (w +33)
    G = float(y_top - wall)                                  # rear plane at the key top, to the seat back
    room = G - K['foot_t'] - K['key_t_min']
    combos = sorted({(dd, a) for dd in (0, 11, 22, 33, 44, 55, 66) for a in (0.0, K['key_thick_add'])}, key=lambda c: c[0] + c[1])
    pick = None
    for dd, a in combos:
        if dd + a <= room + 1e-6: pick = (dd, a)
    covered = room <= 66 + K['key_thick_add'] + 2.0 and pick is not None
    residual = room - (pick[0] + pick[1]) if pick else None
    if pick and covered:                                     # slide the chair back by the residual: the foot touches the seat back
        M = T(0, -residual, 0) @ M
    fe = apply(M, (0, -90.0, 0)); o = float(fe[1] - D) if o_override is None else o_override
    # spools: car positions of the runner stations; rear plate offset toward the seat front if the back curl is near
    sp = []
    for x in xs:
        for ys in K['spool_y']:
            p = apply(M, (x, ys, zb(ys)))
            sp.append((float(p[0]), float(p[1]), float(p[2])))
    # stack frame (u = -y car, v = x car, w = z car) at the key centre on the rear plane
    pc = M @ np.array([0, yrp(SPINE_S), SPINE_S, 1.0])
    y_kr = float(pc[1]) - (K['spine_h'] / 2) * math.tan(lean) - K['key_t_min'] - (pick[1] if pick else 0)
    info = dict(key=key, theta=theta, fwd=fwd, o=round(o, 1), D_seat=D, G_top=round(G, 1), room=round(room, 1),
                stack=pick[0] if pick else None, key_add=pick[1] if pick else None, residual=round(residual, 1) if residual is not None else None,
                covered=bool(covered), lift=round(best, 1), lean=lean, spools=sp, y_kr=y_kr, z_c=float(pc[2]), wall=wall)
    return M, info


# ------------------------------------------------------------------ chair changes (car-ready base, round 8)
def rail_tool8(g=0.0):
    """45 deg dovetail rail (mouth 20 at the rear face, head 30 at depth 5, floor at depth 7), z -1..146, 45 deg roof"""
    R = K
    secs = []
    hm, hh, dv, dp = K['rail_mouth'] / 2 + g, K['rail_head'] / 2 + g, K['rail_dove'] - (K['rail_head'] - K['rail_mouth']) / 2, K['rail_depth'] + g
    poly = [(-hm, -3), (hm, -3), (hm, dv), (hh, dv + (hh - hm)), (hh, dp), (-hh, dp), (-hh, dv + (hh - hm)), (-hm, dv)]
    cs = mf.CrossSection([np.array(poly, float)])
    z0, z1 = -2.0, 146.0 + g
    ex = mf.Manifold.extrude(cs, z1 - z0).translate((0, 0, z0))          # local (x, d, z)
    roof = mf.Manifold.cube((80, 80, 80)).translate((-40, -40, 0)).transform(np.array([[1, 0, 0, 0], [0, 0.7071, -0.7071, 0], [0, 0.7071, 0.7071, z1]], float))
    ex = ex - roof
    return ex.transform(CM.SHEAR)


def sock_tool8(g=0.0):
    t = None
    for x, y in CM.HOLES:
        a = mf.Manifold.cylinder(K['key_H'] + 1 + g, K['key_W'] / 2 + K['sock_c'] + g, K['key_W'] / 2 + K['sock_c'] + g, 32).translate((x - (K['key_L'] - K['key_W']) / 2, y, -1))
        b = mf.Manifold.cylinder(K['key_H'] + 1 + g, K['key_W'] / 2 + K['sock_c'] + g, K['key_W'] / 2 + K['sock_c'] + g, 32).translate((x + (K['key_L'] - K['key_W']) / 2, y, -1))
        c = mf.Manifold.cylinder(6.5 + g, 10.5 + g, 10.5 + g, 48).translate((x, y, 15.0 - g))       # counterbore 1 mm deeper (O21)
        p = mf.Manifold.hull(a + b) + c
        t = p if t is None else t + p
    return t


def slot_tool8(g=0.0):
    C5.SLOT['w'] = K['lock_slot_w']
    return C5.slot_tool(g)


def chair_parts():
    if 'chair_base' in P.MESHES and 'chair_base_hl8' in P.MESHES: return
    P.load_chair()
    base0 = P.MESHES['chair_base']
    b = P.from_tm(base0)
    tb = rail_tool8() + sock_tool8() + slot_tool8(); gb = rail_tool8(1.0) + sock_tool8(1.0) + slot_tool8(1.0)
    P.MESHES['chair0_base'] = base0; P.KIND['chair0_base'] = 'chair'
    P.add('chair_base', b - gb, 'chair')
    P.add('chair_base_hl8', (b ^ gb) - tb, 'mod')


CHAIR_SET = ['base', 'base_hl8', 'left_arm_rest', 'right_arm_rest', 'mid_back', 'top_back', 'left_wing', 'right_wing']


# ------------------------------------------------------------------ kit meshes (cached by parameters)
def cached(name, fn, h=0.55):
    p = os.path.join(CACHE, name + '.stl')
    if os.path.exists(p): return trimesh.load(p)
    f, b = fn()[:2]
    m = KT.build(f, b, h); m.export(p); return m


def runner_mesh(theta, o, side):
    o = max(0, int(math.ceil(o)))
    nm = f'runner_{theta}_{o}'
    m = cached(nm, lambda: KT.runner(theta, o, 1), 0.5)
    if side < 0:
        m = m.copy(); m.apply_transform(np.diag([-1.0, 1, 1, 1])); m.invert()
    return m


def stack_meshes(theta, D, add):
    """meshes in the stack frame (u 0 = key rear face): key, layers, foot"""
    rp_w = math.tan(math.radians(5.0 + theta))
    out = []
    km = cached(f'key_{theta}_{"thick" if add else "thin"}', lambda: KT.key_back(theta, 0, rp_w, thick=bool(add))[:2], 0.45)
    out.append(('key', km, 0.0))
    u = 0.0
    seq = {0: [], 11: [11], 22: [22], 33: [11, 22], 44: [44], 55: [11, 44], 66: [22, 44]}[int(D)]
    for t in seq:
        lm = cached(f'layer_{t}', lambda t=t: KT.layer(t), 0.45)
        out.append((f'layer{t}', lm, u)); u += t
    fm = cached('foot', KT.foot, 0.45)
    out.append(('foot', fm, u))
    return out, seq


def stack_to_car(info):
    """4x4 stack frame -> car: u = -y, v = x, w = z; origin at the key rear face (car y_kr), x 0, z at the key centre"""
    M = np.eye(4); M[:3, 0] = (0, -1, 0); M[:3, 1] = (1, 0, 0); M[:3, 2] = (0, 0, 1); M[:3, 3] = (0, info['y_kr'], info['z_c'])
    return M


def spool_mesh(key, X, Y, ztop, tag):
    C = ctx(key); f = C['f']
    dy = 0.0
    if Y < 34: dy = 34 - Y                                     # rear plate shifted toward the seat front near the back curl
    xs = np.linspace(X - 30, X + 30, 9)[:, None]; ys = np.linspace(Y + dy - 30, Y + dy + 30, 9)[None, :]
    zin = float((f(xs, ys) - K['skin']).min())
    fn, b, meta = KT.spool(X, Y, zin, ztop)
    if dy:
        f0 = fn
        def fn(Pp, f0=f0):
            d = f0(Pp)
            pl = KT.S.rbox(Pp, (X, Y + dy, meta['pz0'] + K['plate_t'] / 2), (30, 30, K['plate_t'] / 2), 2.5)
            return np.minimum(d, pl)
        b = (b[0], b[1], b[2], b[3], b[4] + dy, b[5])
    p = os.path.join(CACHE, f'spool_{tag}.stl')
    if os.path.exists(p): return trimesh.load(p), meta
    m = KT.build(fn, b, 0.5); m.export(p); return m, meta


# ------------------------------------------------------------------ hardware (simple, car frame via axis placement)
def m_iso7380(d, L, washer=True):
    """button head on +z of z 0 (under-head plane), shank to -L; washer under the head (z -1.6..0) if washer"""
    hd, hh = (10.5, 3.3) if d == 6 else (9.5, 2.75)
    head = trimesh.creation.icosphere(3, radius=1.0); head.apply_scale((hd / 2, hd / 2, hh)); head = head.slice_plane((0, 0, 0), (0, 0, 1), cap=True)
    sh = trimesh.creation.cylinder(radius=d / 2 * 0.92, height=L, sections=20); sh.apply_translation((0, 0, -L / 2))
    parts = [head, sh]
    if washer:
        w = trimesh.creation.annulus(r_min=d / 2 + 0.2, r_max=K['washer_d'] / 2 if d == 6 else 5.0, height=1.6, sections=40); w.apply_translation((0, 0, -0.8))
        parts = [head, sh, w]
    m = trimesh.util.concatenate(parts)
    return m


def place_axis(m, origin, axis):
    a = np.asarray(axis, float); a /= np.linalg.norm(a)
    z = a; x = np.cross([0, 1.0, 0], z) if abs(z[1]) < 0.99 else np.array([1.0, 0, 0]); x /= np.linalg.norm(x); y = np.cross(z, x)
    M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, origin
    m = m.copy(); m.apply_transform(M); return m


def nut(af=10.0, h=5.2, d=6.0):
    n = trimesh.creation.cylinder(radius=af / math.sqrt(3), height=h, sections=6)
    return n


# ------------------------------------------------------------------ one scene: every mesh in the car frame
def scene(key, theta, fwd, cut_seat=False, rubber=False, hardware=True, o_override=None):
    chair_parts()
    M, info = place(key, theta, fwd, cut_seat, o_override)
    C = ctx(key)
    items = []                                     # (name, mesh(car frame), kind, group)
    tag = f'{key}_{theta}_{fwd}{"_cut" if cut_seat else ""}'
    o = info['o']
    for s in (1, -1):
        m = runner_mesh(theta, max(o, 0), s).copy(); m.apply_transform(M)
        items.append((f'runner{"R" if s > 0 else "L"}', m, 'part', 'runner'))
    for i, (X, Y, Z) in enumerate(info['spools']):
        if Y > info['D_seat'] - 32 or Y < 8: continue      # station over air / at the curl: not used
        m, meta = spool_mesh(key, X, Y, Z, f'{tag}_{i}')
        items.append((f'spool{i}', m, 'part', 'spool'))
    D = info['stack']
    if D is not None and info['covered']:
        SM = stack_to_car(info)
        parts, seq = stack_meshes(theta, D, info['key_add'])
        for nm, m0, u in parts:
            m = m0.copy(); m.apply_transform(SM @ T(u, 0, 0)); items.append((nm, m, 'part', 'spine'))
        info['seq'] = seq
    if rubber:
        for s in (1, -1):
            x0, x1 = (K['run_x'] - 15) * s, (K['run_x'] + 15) * s
            ys = [y for y in np.linspace(K['run_tail'] - 2, -90 + max(o, 0) + 1, 40)]
            pts = [apply(M, (x, y, -K['run_h0'] - (K['run_tail'] - y) * math.tan(math.radians(theta)))) for x in (x0, x1) for y in (ys[0], ys[-1])]
            xa, xb = sorted([pts[0][0], pts[2][0]]); ya, yb = sorted([pts[0][1], pts[1][1]])
            zt = min(p[2] for p in pts)
            sh = trimesh.creation.box(extents=(xb - xa, yb - ya, K['rubber_t'] - K['rubber_squeeze']))
            sh.apply_translation(((xa + xb) / 2, (ya + yb) / 2, zt - (K['rubber_t'] - K['rubber_squeeze']) / 2))
            items.append((f'rubber{s}', sh, 'rubber', 'rubber'))
    if hardware:
        items += hardware_items(M, info, theta)
    return M, info, items


def hardware_items(M, info, theta):
    out = []
    R = M[:3, :3]; up = R @ np.array([0, 0, 1.0])
    for x, y in CM.HOLES:                                          # chair M6: ISO 7380 + O20 washer, flush in the 1 mm deeper counterbore
        m = m_iso7380(6, 25); m.apply_transform(M @ T(x, y, 15.0 + 1.6)); out.append(('m6c', m, 'screw', 'm6'))
    for x in (-K['run_x'], K['run_x']):
        for ys in K['spool_y']:
            m = m_iso7380(6, 30); m.apply_transform(M @ T(x, ys, -K['spot_depth'] + 1.6)); out.append(('m6s', m, 'screw', 'm6'))
    return out


# ------------------------------------------------------------------ GLB (positions + normals + indices)
def write_glb(path, meshes):
    bufs = []; views = []; accs = []; gl = []; off = 0
    def push(arr, target):
        nonlocal off
        b = arr.tobytes(); pad = (-len(b)) % 4; bufs.append(b + b'\0' * pad)
        views.append(dict(buffer=0, byteOffset=off, byteLength=len(b), target=target)); off += len(b) + pad
        return len(views) - 1
    for name, (t, kind) in meshes.items():
        s = trimesh.graph.smooth_shade(t, angle=np.radians(38 if kind in ('part', 'mod') else 32))
        V = np.asarray(s.vertices, np.float32); N = np.asarray(s.vertex_normals, np.float32); F = np.asarray(s.faces, np.uint32).ravel()
        a = len(accs)
        accs += [dict(bufferView=push(V, 34962), componentType=5126, count=len(V), type='VEC3', min=V.min(0).tolist(), max=V.max(0).tolist()),
                 dict(bufferView=push(N, 34962), componentType=5126, count=len(N), type='VEC3'),
                 dict(bufferView=push(F, 34963), componentType=5125, count=len(F), type='SCALAR')]
        gl.append(dict(name=name, extras=dict(kind=kind), primitives=[dict(attributes=dict(POSITION=a, NORMAL=a + 1), indices=a + 2)]))
    blob = b''.join(bufs)
    js = dict(asset=dict(version='2.0', generator='carmount r8 build11 (APPROXIMATE CONCEPT)'), buffers=[dict(byteLength=len(blob))],
              bufferViews=views, accessors=accs, meshes=gl, nodes=[dict(mesh=i) for i in range(len(gl))], scenes=[dict(nodes=list(range(len(gl))))], scene=0)
    jb = json.dumps(js, separators=(',', ':')).encode(); jb += b' ' * ((-len(jb)) % 4)
    with open(path, 'wb') as fh:
        fh.write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(jb) + 8 + len(blob)))
        fh.write(struct.pack('<II', len(jb), 0x4E4F534A)); fh.write(jb)
        fh.write(struct.pack('<II', len(blob), 0x004E4942)); fh.write(blob)


if __name__ == '__main__':
    for key in ('S', 'M'):
        for th in (0, 10, 20, 30):
            for fwd in (0, 30, 60):
                M, info = place(key, th, fwd)
                print(key, th, fwd, {k: info[k] for k in ('o', 'G_top', 'room', 'stack', 'key_add', 'residual', 'covered', 'lift')})
