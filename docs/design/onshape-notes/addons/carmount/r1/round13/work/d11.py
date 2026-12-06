#!/usr/bin/env python3
"""round 11 (D-cm-046): the owner-picked design as APPROXIMATE concept meshes, plus the layout numbers.
Chair frame: mm, -y = front, z 0 = chair underside = runner top, runner centre x +-45. Runner y = chair y at position 0.
Position +25 = the chair 25 mm forward on the same runners (chair-frame shift T(0, -25, 0)).
Everything is built from round8 kit8 meshes (read-only import) + manifold booleans. Nothing here writes outside round11/work."""
import os, math
from lib12 import *
import manifold3d as mf
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union

XR = 45.0
# ---------------------------------------------------------------- the frozen layout (runner y)
L = dict(
    rail_root=12.0, rail_top=18.0, rail_h=6.0, rail_c=0.4,               # dovetail rail on the runner top
    heads=[(-47.0, 4.0), (28.0, 84.0)],                                   # rail heads (A front, B rear); open ahead of -47, spool break 4..28, stops at 84
    leadin=4.0,                                                           # tapered entry at the front end of each head
    spool_y=(16.0, 96.0), spot_d=21.0,
    teeth=[(-18.0, 0.0), (58.0, 76.0)],                                   # chair teeth TF / TR (chair y), both lips, 18 long
    drop=50.0, positions=(0.0, 25.0),                                     # drop at +50, slide back 25 -> +25 or 50 -> 0
    lock_chair=(-33.4, -8.4),                                             # chair lock holes (flat pan): -33.4 is today's chair hole
    lock_runner=(-58.4, -33.4, -8.4),                                     # runner holes (pos 0: -33.4/-8.4; +25: -58.4/-33.4)
    access=(16.0, 44.0),                                                  # chair Ø13 access holes = runner tack points (front = spool bore, rear = dedicated)
    access_d=13.0, cb_d=21.0, cb_depth=5.0, pan_top=20.0, channel_h=6.4,
    dimples=(-34.0, -9.0, 42.0, 67.0),                                    # click dimples in the rail flank = tooth centres at 0 / +25
    tooth_bump=0.4,
)
SLOT_HW = L['rail_top'] / 2 + L['rail_c']          # 9.4: the channel half-width where there is no tooth


def prof_rail(grow=0.0):
    g = grow
    return Polygon([(-L['rail_root'] / 2 - g, -0.5), (L['rail_root'] / 2 + g, -0.5), (L['rail_top'] / 2 + g, L['rail_h'] + g), (-L['rail_top'] / 2 - g, L['rail_h'] + g)])


def along_y(pg, y0, y1, xc=XR):
    m = trimesh.creation.extrude_polygon(pg, y1 - y0)
    A = np.eye(4); A[:3, :3] = [[1, 0, 0], [0, 0, 1], [0, 1, 0]]
    m.apply_transform(A); m.apply_translation((xc, y0, 0))     # det(A) < 0: trimesh already fixes the winding
    if m.volume < 0: m.invert()
    return m


def to_mf(t):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))


def to_tm(m):
    mm = m.to_mesh(); return trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=False)


def mcyl(r, z0, z1, x, y, seg=40):
    return mf.Manifold.cylinder(z1 - z0, r, r, seg).translate((x, y, z0))


def rail_heads(xc=XR, leadin=True):
    pg = prof_rail(); a = np.array(pg.exterior.coords)[:-1]
    m = None
    for y0, y1 in L['heads']:
        li = L['leadin'] if leadin else 0.0
        body = to_mf(along_y(pg, y0 + li, y1, xc))
        if li:
            b = a * [0.62, 0.6]
            P0 = np.c_[b[:, 0] + xc, np.full(len(b), y0), b[:, 1]]; P1 = np.c_[a[:, 0] + xc, np.full(len(a), y0 + li + 0.01), a[:, 1]]
            body = body + to_mf(trimesh.convex.convex_hull(np.vstack([P0, P1])))
        m = body if m is None else m + body
    # click dimples (R1.5, 0.4 deep) in both flanks at the tooth centres of both positions
    for y in L['dimples']:
        for sx in (1, -1):
            m = m - to_mf(trimesh.creation.icosphere(2, radius=1.5).apply_translation((xc + sx * (L['rail_root'] / 2 + 1.5 + 1.1), y, 3.0)))
    return m


def nose_plane(theta, M0, front_y_car, margin=2.0):
    """half-space (chair frame) that keeps car y <= chair front - margin"""
    R = M0[:3, :3]; t = M0[:3, 3]
    n = R.T @ np.array([0, 1.0, 0])                       # car +y (toward the dash = forward) in chair frame
    # point p (chair) is ok if (R p + t).y <= front - margin  <=>  n.p <= front - margin - t.y
    return n, float(front_y_car - margin - t[1])


def runner11(theta, o, M0=None, front_y_car=None, side=1, cut=True, holes=True):
    """runner mesh (chair frame): base from buildrun.py, keys sliced off, rail heads added, tack hole, nose cut to the chair front."""
    import glob
    cands = {int(os.path.basename(q).split('_')[-1][:-4]): q for q in glob.glob(os.path.join(HERE, 'cache11', f'runner11_{theta}_*.stl'))}
    p = cands[min(cands, key=lambda k: abs(k - max(0.0, o)))]
    r = trimesh.load(p)
    r = r.slice_plane((0, 0, -0.02), (0, 0, -1), cap=True)
    m = to_mf(r) + rail_heads(XR)
    if holes:
        for y in L['lock_runner']: m = m - mcyl(3.3, -30, 10, XR, y, 32)
        # rear tack hole (Ø4.5 clearance for a 4 x 35 pan head through the rail + runner); front tack = the spool bore
        m = m - mcyl(2.25, -200, 10, XR, L['access'][1], 24)
    info = {}
    if cut and M0 is not None:
        n, c = nose_plane(theta, M0, front_y_car)
        before = m.bounding_box()
        # keep n.p <= c: trim by the plane (manifold trim keeps the side the normal points to -> pass -n)
        m = m.trim_by_plane((-n[0], -n[1], -n[2]), -c)
        info['nose_plane'] = (n.tolist(), c)
    out = to_tm(m)
    if side < 0:
        out = out.copy(); out.apply_transform(np.diag([-1.0, 1, 1, 1])); out.invert()
    return out, info


# ---------------------------------------------------------------- chair (car-ready base, round 11)
def tooth_lip_pg():
    """one lip (x >= 0 side) in (x, z): what is left between the 18.8 slot wall and the dovetail channel (grown 0.4)"""
    g = L['rail_c']
    return Polygon([(L['rail_root'] / 2 + g, 0.0), (SLOT_HW, 0.0), (SLOT_HW, L['channel_h']), (L['rail_top'] / 2 + g + (L['channel_h'] - L['rail_h'] - g) * 0.5, L['channel_h'])]).buffer(0)


def teeth_mf(xc, dy=0.0):
    m = None
    pg = tooth_lip_pg(); pgm = Polygon([(-x, z) for x, z in pg.exterior.coords])
    pgm = pgm if pgm.exterior.is_ccw else Polygon(list(pgm.exterior.coords)[::-1])
    for y0, y1 in L['teeth']:
        for p in (pg, pgm):
            t = to_mf(along_y(p, y0 + dy, y1 + dy, xc))
            m = t if m is None else m + t
    return m


def rail_toolT(g=0.0):
    """page-10 back T-slot: 20 at the opening (lips 3 thick), 30 inside, 7 deep, open at the bottom, 45 deg roof at z 146"""
    hm, hh, dv, dp = 10.0 + g, 15.0 + g, 3.0, 7.0 + g
    poly = [(-hm, -3), (hm, -3), (hm, dv), (hh, dv), (hh, dp), (-hh, dp), (-hh, dv), (-hm, dv)]
    cs = mf.CrossSection([np.array(poly, float)])
    z0, z1 = -2.0, 146.0 + g
    ex = mf.Manifold.extrude(cs, z1 - z0).translate((0, 0, z0))
    roof = mf.Manifold.cube((80, 80, 80)).translate((-40, -40, 0)).transform(np.array([[1, 0, 0, 0], [0, 0.5736, 0.8192, 0], [0, -0.8192, 0.5736, z1 - 3.0]], float))   # round 13: roof descends into the slot depth at 55 deg (50 after the 5 deg lean); was rising: 7 mm flat
    return (ex - roof).transform(B.CM.SHEAR)


_CH = {}


def chair11():
    """dict: chair_base (plain, unchanged areas), chair_base_hl8 (the changed band, purple), plain (all one colour)"""
    if _CH: return _CH
    B.chair_parts()
    b = B.P.from_tm(P.MESHES['chair0_base'])
    cut = rail_toolT() + B.slot_tool8()
    env = rail_toolT(1.0) + B.slot_tool8(1.0)
    for xc in (XR, -XR):
        slot = to_mf(along_y(sbox(-SLOT_HW, -1.0, SLOT_HW, L['channel_h']), -100, 125, xc)) - teeth_mf(xc)
        cut = cut + slot
        env = env + to_mf(along_y(sbox(-14, -1, 14, 10.5), -95, 112, xc))
        for y in L['lock_chair']:                      # lock holes + Ø21 counterbores (head + Ø20 washer flush with the pan top)
            cut = cut + mcyl(3.3, -2, 40, xc, y) + mcyl(L['cb_d'] / 2, L['pan_top'] - L['cb_depth'], 40, xc, y, 48)
            env = env + mcyl(L['cb_d'] / 2 + 2, L['pan_top'] - L['cb_depth'] - 2, 40, xc, y, 48)
        for y in L['access']:
            cut = cut + mcyl(L['access_d'] / 2, -2, 60, xc, y, 48)
            env = env + mcyl(L['access_d'] / 2 + 2, -2, 60, xc, y, 48)
        # today's rear bike-seat hole (y 54.5) is filled on the car-ready base (it would leave < 4 mm to the rear access hole)
        b = b + (mcyl(10.6, 0.5, 19.9, xc, 54.5, 48) ^ B.P.from_tm(P.MESHES['chair0_base']).hull())
    _CH['chair_base'] = to_tm(b - env - cut)
    _CH['chair_base_hl8'] = to_tm((b ^ env) - cut)
    _CH['plain'] = to_tm(b - cut)
    return _CH


CHAIR_REST = ['left_arm_rest', 'right_arm_rest', 'mid_back', 'top_back', 'left_wing', 'right_wing']
LOW = ('mid_back', 'top_back', 'left_wing', 'right_wing', 'left_arm_rest', 'right_arm_rest')


def chair_items(M=np.eye(4), ghost=False, skip=(), plain=False, pos=0.0):
    c = chair11(); Mt = M @ B.T(0, -pos, 0)
    it = []
    for n in ['base', 'base_hl8'] + CHAIR_REST:
        if n in skip: continue
        nm = 'chair_' + n
        if n == 'base': m = c['plain'] if plain else c['chair_base']
        elif n == 'base_hl8':
            if plain: continue
            m = c['chair_base_hl8']
        else: m = P.MESHES[nm]
        k = 'mod' if n == 'base_hl8' else P.KIND.get(nm, 'chair')
        if ghost: k = 'ghostm' if n == 'base_hl8' else 'ghost'
        it.append((tf(deci(m, 0.4, 60000), Mt), k))
    return it


# ---------------------------------------------------------------- back: key in the chair rail, docks onto the stack
def key11(theta, thick=False):
    """round-8 key with its rear lanes open top AND bottom (docks horizontally onto the stack's tongues)"""
    name = f'key11_{theta}_{"thick" if thick else "thin"}'
    p = os.path.join(HERE, 'cache11', name + '.stl')
    if os.path.exists(p): return trimesh.load(p)
    w0 = KT.K['lane_w0']; KT.K['lane_w0'] = -60.0
    try:
        f, b = KT.key_back(theta, 0, math.tan(math.radians(5.0 + theta)), thick=thick)[:2]
        m = KT.build(f, b, 0.5)
    finally:
        KT.K['lane_w0'] = w0
    m.export(p); return m


# ---------------------------------------------------------------- one scene (car frame)
def scene11(key, theta, pos=0.0, drop_h=None, hardware=True, spools=True, back=True):
    """pos = 0 or 25 (chair forward on the fixed runners); drop_h: chair lifted by this (at the drop position +50)."""
    B.chair_parts(); fwd0 = {0: 0.0, 15: 1.0, 30: 4.5}[theta]
    M0, info0 = B.place(key, theta, fwd0)
    _, info25 = B.place(key, theta, fwd0 + 25)
    front0 = max(float(tf(P.MESHES['chair_' + n], M0).vertices[:, 1].max()) for n in ('base', 'left_arm_rest', 'right_arm_rest'))
    o0 = info0['o']
    items = []
    rr, rinfo = runner11(theta, max(o0, 0), M0, front0, 1)
    rl = rr.copy(); rl.apply_transform(np.diag([-1.0, 1, 1, 1]))   # trimesh flips the winding itself (det < 0)
    for nm, m in (('runnerR', rr), ('runnerL', rl)):
        items.append((nm, tf(m, M0), 'part', 'runner'))
    if spools:
        _, _, it0 = B.scene(key, theta, fwd0, hardware=False)
        items += [(n, m, k, g) for n, m, k, g in it0 if g == 'spool']
    # chair pose
    p = pos if drop_h is None else L['drop']
    Mc = M0 @ B.T(0, -p, 0)
    if drop_h: Mc = B.T(0, 0, drop_h) @ Mc
    if back:
        inf = info0 if pos == 0 else info25
        SM = B.stack_to_car(inf)
        parts, seq = B.stack_meshes(theta, inf['stack'], inf['key_add'])
        # stack (layers + foot) stays on the seat back; the key goes with the chair
        res = 0.0 if pos == 0 else (inf['residual'] or 0.0)
        for nm, m0, u in parts:
            if nm == 'key':
                km = key11(theta, bool(inf['key_add']))
                m = km.copy(); m.apply_transform(SM)
                dy = (res if pos else 0.0) + ((L['drop'] - pos) if drop_h else 0.0)     # the key rides with the chair
                m.apply_translation((0, dy, drop_h or 0.0))
                items.append(('key', m, 'part', 'key'))
            else:
                m = m0.copy(); m.apply_transform(SM @ B.T(u, 0, 0)); items.append((nm, m, 'part', 'spine'))
    if hardware:
        for s in (1, -1):
            for y in L['lock_chair']:
                if drop_h: continue
                m = B.m_iso7380(6, 30); m.apply_transform(Mc @ B.T(s * XR, y, L['pan_top'] - L['cb_depth'] + 1.6)); items.append(('m6lock', m, 'screw', 'm6'))
            for y in L['spool_y']:
                m = B.m_iso7380(6, 30); m.apply_transform(M0 @ B.T(s * XR, y, -B.K['spot_depth'] + 1.6)); items.append(('m6s', m, 'screw', 'm6'))
    info = dict(M0=M0, Mc=Mc, o0=o0, front0=front0, info0=info0, info25=info25, rinfo=rinfo, fwd0=fwd0)
    return info, items


def lock_runner_y(pos):
    return [y - pos for y in L['lock_chair']]
