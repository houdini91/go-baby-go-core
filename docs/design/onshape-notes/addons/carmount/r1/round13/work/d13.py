#!/usr/bin/env python3
"""round 13 fix pass (D-cm-052/053 lead decisions) on top of round 12 (D-cm-050, all accepted changes) as APPROXIMATE concept meshes. Base: round11 d11.py (copied here), round8 kit8 SDF.
Chair frame: mm, -y = front, z 0 = chair underside = runner top, runners at x +-45. Runner y = chair y at position 0.
Changes vs round 11 (numbers = D-cm-050 item):
 1 lock: chair counterbore Ø20.4 x 6.6 deep, 2 Ø20 washers under the M6 head; runner nut pocket 10.2 wide (nut flats bear)
 2 park: detent lip at the bottom of the chair Ø6.6 hole (z 6.4-7.4) holds an unscrewed bolt lifted ~20 (tip above the rail)
 5 tacks: rear tack through the runner's spare lock bore y -58.4 (front through the spool bore 16); no Ø4.5 hole at 44;
   chair Ø13 access holes at y -58.4 / 16; today's chair hole 54.5 stays open; tilt runners: a Ø10 x 6 recess in the bottom
   strip under -58.4 (screw stood in it through the window W1) so one 4.5 x 30 pan head reaches the seat at 0/15/30
 6 rail 12/18/6 with a 45 deg lip + 3 mm straight top (print on the side); chair teeth = what is left of the 18.8 slot
 7 windows: 15/30 long window W1 under the nut band, 30 rear window W2, 0 arched belly; 25 and 44 layers get a side window
 8 M6 everywhere (stack screw M6, nut in the foot), nuts in pockets on the INNER face; one wood-screw type 4.5 x 30 pan head
 9 back M5 lock removed (see proofs12 back_lock); 10 layers 11/25/44; 11 key = T in the chair T-slot + 20 deg tapered tongue
 12 marks 0 / 25 / DROP on the runner outer face (chair rear-bottom edge lines up); 13 labels (angle, L/R, FRONT arrow);
 14 Ø13 x 3 flare at the top of every runner lock bore."""
import os, sys, math, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from d11 import *                     # lib12 (B, P, KT, G, K, tf, deci, np, trimesh), along_y, to_mf, to_tm, mcyl, rail_toolT, nose_plane
import d11
# ---- round 13: runner / rail / lock bolts / spools move inboard to x 41.5 (the 24-top rail's channel corner keeps 4.47 mm to the
#      chair's side M5 bores at y 36.7 / -75.8, measured inner end x 58.05; at x 45 it was 1.77)
XR = 41.5; d11.XR = XR; KT.K['run_x'] = XR
import manifold3d as mf
from shapely.geometry import Polygon, Point, LineString, box as sbox, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
from place12 import place12, fwd0_for, SEQS, DEPTHS
S = KT.S
C12 = os.path.join(HERE, 'cache12')
_ss = KT._ss
_ssub = KT._ssub

L = dict(d11.L)
L.update(
    heads=[(-47.0, 4.0), (31.0, 84.0)],                                   # round 12: head B starts at 31 (lead-in clear of the front spool well, setup lane)
    channel_y=(-51.0, 125.0),                                             # round 13: channel only where a rail head can be (chair y -47..134), front closed
    rail_prof=[(-6.0, -0.5), (6.0, -0.5), (6.0, 0.0), (12.0, 6.0), (-12.0, 6.0), (-6.0, 0.0)],     # round 13: 45 deg all the way, 12 root / 24 top / 6 (lead pick 1)
    access=(16.0,),   # round 13: rear tack = rear spool bore 96 (chair off); the -58.4 Ø13 is gone
    cb_d=18.4, cb_depth=6.6, washers=2, washer_t=1.6, washer_d=18.0,
    flare_d=13.0, flare_h=3.0, nut_slot_y=10.2, washer_slot_y=18.6,
    click_bump=0.7, dimple_d=0.6, tooth_leadin=1.5, key_front_gap=0.4,
    park_lift=20.0, detent=(6.4, 7.4, 5.8),
    tack=dict(d=4.5, L=45.0, head_d=9.0, head_h=3.0), tack_recess=(10.0, 6.0), tack_floor=4.0, chin_tack_below=15.0,   # round 13: one 4.5 x 45 everywhere
    layers=(11.0, 25.0, 44.0),
    tongue={0: (8.4, 1.8), 15: (6.8, 3.2), 30: (5.2, 4.6)}, taper=20.0, tongue_w=(-45.0, 3.0), groove_w=(-40.0, 17.0),
    stack_screw_w=24.0, marks={'0': 110.0, '25': 85.0, 'DROP': 60.0},
    zt_n=-6.0,
)
L['zb_n'] = L['zt_n'] - 1.6 - 5.2                     # nut bottom -12.8 (washer -6..-7.6, nut -7.6..-12.8)
SLOT_HW = 12.0 + L['rail_c']                           # 12.4 (24.8 slot)
CB_FLOOR = L['pan_top'] - L['cb_depth']                # 13.4
UNDER_HEAD = CB_FLOOR + L['washers'] * L['washer_t']   # 16.6 (head flush: 16.6 + 3.3 = 19.9)


def ztb(theta, y):
    return -K['run_h0'] - (K['run_tail'] - y) * math.tan(math.radians(theta))


# ================================================================ runner (SDF base, kit8 style) + manifold details
_NL = {}
SPOOL_SOCKET = True      # False only for the socket check's red control (proofs13_l.py)
PRINT_FIX = True         # lane A print pass (proofs13_l.py); False rebuilds the round-13 laptop geometry (before numbers)
ROUND_NUT_POCKET = False # True only for the foot nut anti-spin check's red control
BORE_FILL = 'bands'      # D-cm-054 x-axis bore fill in the car-ready base: 'bands' | 'full' | 'none' (red control); see chair12
BORE_BAND_HW = 18.0      # half-width of the filled band around each runner axis. 16 left the bore stub 3.72 from the channel side
                         # (slot half-width 12.4; proofs13_l.borefill, 6 Dec); 18 -> 5.6 (>= 4)
NO_REAR_GROOVES = False  # True only for proofs13_l.tentwall: the layer without its rear domino grooves (the air around them)
TD_BETA = 40.0           # teardrop flank angle from the print-up axis: 50 deg from the bed plane (45 deg read 43-47 on the meshes)
BED_CH_FIX = 35.0        # lane A: bed (elephant-foot) chamfer angle for the runner and the foot: its face 55 deg from the bed, not 50
                         # (the 40 deg kit value put the 1 mm chamfer at 41-43 deg on the marching-cube meshes: foot 64 mm2)


def teardrop13(p, cx, cy, r, z0, z1, peak=(1.0, 0.0), cap=None, beta=TD_BETA):
    """lane A: a TRUE teardrop (convex hull of the circle and the apex), flanks `beta` from the peak axis.
    kit8.teardrop_z keeps every point with u + |v| <= 2r (u >= 0): its 'triangle' is not tangent to the circle, so a vertical
    hole is 4r wide at its centre line (the spool well Ø21 was a 42 mm notch there, the spool bore 13.2 wide) and the capped
    well roof was 17.6 flat. This is the shape the docstring describes."""
    d = S.cyl_z(p, (cx, cy), r, z0, z1)
    u = (p[:, 0] - cx) * peak[0] + (p[:, 1] - cy) * peak[1]; v = -(p[:, 0] - cx) * peak[1] + (p[:, 1] - cy) * peak[0]
    sb, cb = math.sin(math.radians(beta)), math.cos(math.radians(beta))
    tri = np.maximum(np.maximum(u * sb + np.abs(v) * cb - r, np.abs(v) * sb - u * cb), np.maximum(z0 - p[:, 2], p[:, 2] - z1))
    if cap is not None: tri = np.maximum(tri, u - cap)
    return np.minimum(d, tri)


def mteardrop(r, z0, z1, x, y, cap=None, beta=TD_BETA, seg=48):
    """manifold prism along z: the teardrop13 section (peak +x), for the lock bores / flares (horizontal holes in print)"""
    pg = Point(0, 0).buffer(r, seg // 4)
    pg = unary_union([pg, Polygon([(0, 0), (r * math.sin(math.radians(beta)), r * math.cos(math.radians(beta))), (r / math.sin(math.radians(beta)), 0.0),
                                    (r * math.sin(math.radians(beta)), -r * math.cos(math.radians(beta)))])])
    if cap is not None: pg = pg.intersection(sbox(-2 * r, -2 * r, cap, 2 * r))
    from shapely.geometry.polygon import orient
    pg = orient(pg, 1.0)
    cs = mf.CrossSection([np.asarray(pg.exterior.coords)[:-1]])
    return mf.Manifold.extrude(cs, z1 - z0).translate((x, y, z0))


NOSE_SOURCE = {}
CHAIR_FACTS = os.path.join(R1, 'research', 'chair', 'chair_facts.json')


def nose_lines_facts(theta, o, margin=2.0):
    """lane A (round 13): the same planes from the committed chair_facts.json, for hosts without the chair STLs.
    nose_plane gives c = max over the chair (base + arm rests) of n . p - margin, with n = (Rx(theta) FLIP)^T y_car: it depends on
    theta only (the placement translation cancels). For theta >= 0, n_y < 0 and n_z <= 0, so over the chair envelope (y >= y_min,
    z >= z_min) n . p <= n_y y_min + n_z z_min, and the footprint's front edge (y -90 at z 0, x -161..162) reaches it: the bound
    is exact. Every car using this runner gets the same plane."""
    import json
    fc = json.load(open(CHAIR_FACTS))
    y0, z0 = float(fc['envelope']['y'][0]), float(fc['envelope']['z'][0])
    assert abs(float(fc['footprint']['bounds_xy'][1]) - y0) < 1e-6 and abs(float(fc['footprint']['z']) - z0) < 1e-6, 'front edge not at (y_min, z_min)'
    n = (B.Rx(theta) @ B.FLIP)[:3, :3].T @ np.array([0, 1.0, 0])
    assert n[1] < 0 and n[2] <= 1e-12, 'bound is exact only for n_y < 0, n_z <= 0'
    c = float(n[1] * y0 + n[2] * z0) - margin
    return [(np.asarray(n, float), c)] * (2 if o <= 0 else 1)


def nose_lines(theta, o):
    """the nose cut planes (chair frame, n . p <= c) of every car that uses this runner (o 0: Jeep + Dune; o > 0: small car)"""
    if (theta, o) in _NL: return _NL[(theta, o)]
    if not os.path.exists(P.CHAIR_DIR + 'base.stl'):
        if os.environ.get('REQUIRE_CHAIR_STL', '') not in ('', '0'):   # gate runs: no silent fallback (review nit 10)
            raise FileNotFoundError(f'REQUIRE_CHAIR_STL is set and {P.CHAIR_DIR}base.stl is missing (nose planes would come from chair_facts.json)')
        out = nose_lines_facts(theta, o); NOSE_SOURCE[(theta, o)] = 'chair_facts.json'
        _NL[(theta, o)] = out; return out
    NOSE_SOURCE[(theta, o)] = 'chair STL'
    B.chair_parts(); out = []
    for key in (('M', 'L') if o <= 0 else ('S',)):
        f0, M0, info = fwd0_for(key, theta)
        front0 = max(float(tf(P.MESHES['chair_' + n], M0).vertices[:, 1].max()) for n in ('base', 'left_arm_rest', 'right_arm_rest'))
        n, c = nose_plane(theta, M0, front0); out.append((np.asarray(n, float), float(c)))
    _NL[(theta, o)] = out; return out


def runner_window12(theta, prof, o=0):
    """D-cm-050 #7 / id2 map: windows = profile minus the keep zones, R6 corners, >= 11 tall.
    Round-12 additions after the first proof run: the nose keep is 12 mm from the real (slanted) nose cut; a 12 mm post under the
    -33.4 lock station (Jeep band 1.17x -> split span); chin runners keep the seat-edge zone (ye - 25 .. ye + 15) solid."""
    if theta == 0: return None
    t = math.tan(math.radians(theta)); bot = lambda y: ztb(theta, y)
    YN, YT = K['run_nose'], K['run_tail']
    keep = [sbox(YN - 50, -20, YT + 5, 10),                                           # rail + nut band to z -20
            Polygon([(YN - 50, bot(YN - 50) + 10), (YT + 5, bot(YT + 5) + 10), (YT + 5, bot(YT + 5) - 60), (YN - 50, bot(YN - 50) - 60)]),   # bottom strip 10
            sbox(16 - 15, -400, 16 + 15, 10), sbox(96 - 15, -400, 96 + 15, 10),       # spool wells (teardrop)
            sbox(YN - 50, -400, YN + WIN_NOSE_KEEP, 10), sbox(81, -400, YT + 5, 10),             # nose >= 12, tail
            sbox(WIN_POST[0], -400, WIN_POST[1], 10)]                                 # post under the -33.4 lock station
    for n, c in nose_lines(theta, o):                                                 # 12 mm from the real nose cut
        ny, nz = n[1], n[2]; k = math.hypot(ny, nz)
        # kept side n.p <= c; keep zone = c - 12 k <= n.p   (a band polygon in (y, z))
        zs = (-400.0, 50.0)
        line = lambda cc, z: (cc - nz * z) / ny
        keep.append(Polygon([(line(c - WIN_NOSE_KEEP * k, zs[0]), zs[0]), (line(c - WIN_NOSE_KEEP * k, zs[1]), zs[1]), (-500, zs[1]), (-500, zs[0])]))
    if o > 0:
        ye = -90.0 + o; keep.append(sbox(ye - CHIN_KEEP[0], -400, ye + CHIN_KEEP[1], 10))
    w = prof.difference(unary_union(keep)).buffer(-WIN_R, join_style=1).buffer(WIN_R, join_style=1)      # R7 opening: every point covered by a 14 disc (12 finger + margin)
    gs = [g for g in ([w] if w.geom_type == 'Polygon' else list(getattr(w, 'geoms', []))) if g.area > WIN_MIN_AREA and (g.bounds[3] - g.bounds[1]) > WIN_MIN_HEIGHT]
    if not gs: return None
    return unary_union(gs)


CHIN_SPLIT_DY = 1.5     # reporting only: the chin = outer-loop points ahead of (seat edge - chin gap + this)
CHIN_LOOP_R_FS = 4.0    # lane B (#27 smokes 1-3): Onshape builds a chin runner's ONE-radius outer loop at R4 (kit8 R_PROF_CONVEX
                        # chin arcs); R6 / R5.5 failed, and a split set is refused (the loop is one tangent chain)


def fs_outer_round(theta, o):
    """the ONE outer-loop radius the FeatureScript builds (RUN_R_OUTER): d13's smallest applied round, down to 0.5, and on chin
    runners (o > 0) also <= CHIN_LOOP_R_FS. A DEVIATION from d13 on chin runners (fsequiv reports rest and chin vs this)."""
    r = math.floor(outer_round_min(theta, o) * 2) / 2
    return min(r, CHIN_LOOP_R_FS) if o > 0 else r


def outer_round_min(theta, o, part='all'):
    """lane B (#27 smoke, 8 Dec): the SMALLEST outboard-edge round runner_sdf applies along this runner's side profile:
    r = R_nose ahead of the seat edge + 7 (chin runners), else R_gen, clamped to max(1.5, 0.88 x the local thickness).
    part 'all' = the whole loop; on chin runners (o > 0) 'chin' = the points ahead of y = seat edge - 3 + CHIN_SPLIT_DY (the
    FS chin edge set) and 'rest' = the others. The FeatureScript rounds each set with ONE radius, never larger than this."""
    o = max(0, int(math.ceil(o)))
    _cd = KT.chin_depth
    KT.chin_depth = (lambda o_: _cd(o_ + 25) if o_ > 0 else _cd(o_))
    try:
        prof = KT.runner_profile(theta, o)
    finally:
        KT.chin_depth = _cd
    fP, fT = KT.sdf2(prof, 0.2, thick=True)
    ring = prof.exterior; ye = -90.0 + o
    s = np.arange(0, ring.length, 0.5)
    pts = np.array([[ring.interpolate(v).x, ring.interpolate(v).y] for v in s])
    r = np.where(pts[:, 0] < ye - 3 + 10, K['R_nose'], K['R_gen']) if o > 0 else np.full(len(pts), K['R_gen'])
    r = np.minimum(r, np.maximum(1.5, 0.88 * fT(pts[:, 0], pts[:, 1])))
    if o > 0 and part != 'all':
        chin = pts[:, 0] < ye - 3 + CHIN_SPLIT_DY
        r = r[chin] if part == 'chin' else r[~chin]
    return float(r.min())


NOSE_PLAN_R = 15.0      # plan-view nose bullet radius (outboard front corner, seen from above); lane B (#27): named for the FS


def runner_plan():
    """the runner's PLAN outline (x, y), side +1: outboard front = the R15 bullet, inboard front = a line tangent to it at 50 deg
    from the bed, tail R15 outboard, a 0.5 bed strip, softened R2. Moved out of runner_sdf unchanged (lane B #27: fsequiv compares
    the FeatureScript nose with it)."""
    xc = K['run_x']; hw = K['run_w'] / 2; xb = xc - hw
    yn, yt = K['run_nose'], K['run_tail']
    R = NOSE_PLAN_R
    if PRINT_FIX:   # lane A: plan nose = the R15 bullet + a line TANGENT to it at 50 deg from the bed (print up = +x). Round 13 had a
        #             45 deg chamfer that met the bullet with a 3.5 mm step at x = xc - 4 (a flat ceiling) and a 0.5 bed strip to yn - 0.5.
        sb_, cb_ = math.sin(math.radians(TD_BETA)), math.cos(math.radians(TD_BETA))
        Tn = (xc - R * sb_, yn + R - R * cb_); y_at = lambda xx: Tn[1] + (Tn[0] - xx) * sb_ / cb_
        nose = Point(xc, yn + R).buffer(R, 64).intersection(sbox(Tn[0] - 0.01, yn - 1, xc + hw + 1, yn + R))
        fill = Polygon([(xb - 7, yn + R), (xb - 7, y_at(xb - 7)), Tn, (Tn[0], yn + R)])
        y_strip0 = y_at(xb + 0.5)
    else:
        nose = Point(xc, yn + R).buffer(R, 64).intersection(sbox(xc - 4, yn - 1, xc + hw + 1, yn + R))
        fill = Polygon([(xb, yn + R), (xc - 4, yn + R - (xc - 4 - xb)), (xc + 4, yn + 1.5), (xc + 4, yn + R)])
        y_strip0 = yn - 0.5
    pl = unary_union([sbox(xb, yn + R, xc + hw, yt - 15), nose, fill,
                      Point(xc, yt - 15).buffer(15, 64).intersection(sbox(xb, yt - 15, xc + hw + 1, yt + 1)), sbox(xb, yt - 15, xc, yt)]).buffer(0)
    pl = pl.union(sbox(xb - 7, y_strip0, xb + 0.5, yt + 0.5))
    return KT.soften(pl, 2.0)


def runner_sdf(theta, o):
    """kit8.runner with the round-12 changes. Keys (pills) gone, nut pockets on the INNER face (nut layer 10.2 in y), tack
    recess under -58.4 for tilt runners, round-12 windows. Side +1 only (x > 0, inboard face x 30 = print bed)."""
    xc = K['run_x']; hw = K['run_w'] / 2; xb = xc - hw
    yn, yt = K['run_nose'], K['run_tail']
    _cd = KT.chin_depth
    KT.chin_depth = (lambda o_: _cd(o_ + 25) if o_ > 0 else _cd(o_))      # chin sized for the +25 position (as round 11)
    try:
        prof = KT.runner_profile(theta, o)
    finally:
        KT.chin_depth = _cd
    fP, fT = KT.sdf2(prof, 0.2, thick=True)
    pl = runner_plan()
    fQ = KT.sdf2(pl, 0.2)
    win = runner_window12(theta, prof, o)
    fW = KT.sdf2(win, 0.2) if win is not None else None
    ye = -90.0 + o
    zt_n, zb_n = L['zt_n'], L['zb_n']
    ytk = -58.4
    zbot_tk = ztb(theta, ytk)
    zfloor_tk = zbot_tk
    if theta > 0:
        for n_, c_ in nose_lines(theta, o):          # kept side n.p <= c; at y = ytk - 5 (front edge of the recess) the lowest kept z
            if n_[2] < 0: zfloor_tk = max(zfloor_tk, (c_ - n_[1] * (ytk - 5.0) - n_[0] * xc) / n_[2] + 1.0)
    TACK_INFO[(theta, o)] = dict(zbot=zbot_tk, zfloor=zfloor_tk)
    ye_ = -90.0 + o; zchin = -K['run_h0'] - K['boss_proud'] - L['chin_tack_below']

    def f(Pp):
        q = Pp.copy(); x, y, z = q[:, 0], q[:, 1], q[:, 2]
        dP = fP(y, z); dQ = fQ(x, y)
        r = np.where(y < ye - 3 + 10, K['R_nose'], K['R_gen']) if o > 0 else np.full(len(y), K['R_gen'])
        r = np.minimum(r, np.maximum(1.5, 0.88 * fT(y, z)))
        d = KT.rint(dP, dQ, r)
        cut = xb - x
        bcd = BED_CH_FIX if PRINT_FIX else K['bed_chamfer_deg']
        ch = (cut * math.sin(math.radians(bcd)) + (np.maximum(dP, -50) + K['bed_chamfer']) * math.cos(math.radians(bcd)))
        d = np.maximum(d, np.maximum(cut, ch))
        if fW is not None:
            d = _ss(d, np.maximum(fW(y, z), np.abs(x - xc) - 40), 2.0)
        # lock stations: nut + washer pocket from the INNER face (x < xc side, open at the bed face xb)
        for yy in L['lock_runner']:
            wl = np.maximum(np.abs(y - yy) - L['washer_slot_y'] / 2, np.maximum(z - zt_n, (zt_n - 1.6) - z))
            nl = np.maximum(np.abs(y - yy) - L['nut_slot_y'] / 2, np.maximum(z - (zt_n - 1.6), zb_n - z))
            if PRINT_FIX:   # lane A: outboard ends as 50 deg tents (print up = +x), not a round end / flat ceiling
                t50 = math.tan(math.radians(50))
                wl = np.maximum(wl, (x - (xc + L['washer_slot_y'] / 2) - (0.8 - np.abs(z - (zt_n - 0.8))) * t50) * math.cos(math.radians(50)))
            else:
                wl = np.where(x > xc, np.maximum(np.hypot(x - xc, y - yy) - L['washer_slot_y'] / 2, np.maximum(z - zt_n, (zt_n - 1.6) - z)), wl)
            if PRINT_FIX:
                zm = (zt_n - 1.6 + zb_n) / 2; hh = (zt_n - 1.6 - zb_n) / 2
                nl = np.maximum(nl, (x - (xc + NUT_HEX_END) -(hh - np.abs(z - zm)) * math.tan(math.radians(50))) * math.cos(math.radians(50)))
            else:
                nl = np.maximum(nl, x - (xc + NUT_HEX_END))                                # hex end (corner at xc + 5.77)
            pocket = np.maximum(np.minimum(wl, nl), xb - NUT_POCKET_OVERRUN - x)
            d = _ss(d, pocket, 0.5)
        # round 13: no tack recess / well at -58.4 any more (rear tack goes down the rear spool bore 96, chair off)
        # spool stations: spot face + teardrop well (kit8), bore, pill socket under it (round 13: restored; d12 had dropped it)
        for yy in K['spool_y']:
            well = max(K['spot_depth'], -ztb(theta, yy) - SPOOL_GRIP)
            TD = teardrop13 if PRINT_FIX else KT.teardrop_z
            d = _ss(d, TD(q, xc, yy, K['spot_d'] / 2, -well, 6, cap=WELL_CAP), 1.5)       # cap 12 keeps a 3 mm outer wall (lane A: flat cap 7.3 = a bridge)
            d = _ss(d, TD(q, xc, yy, K['m6_bore'] / 2, -400, 6), 0.5)
            # round 13: pill socket back (forward hard-stop share into the spool key). Aligned to the runner bottom face, which is
            # car-horizontal at every tilt (the spool key is car-vertical)
            zb_ = ztb(theta, yy); th_ = math.radians(theta)
            tv = np.array([0, math.cos(th_), math.sin(th_)]); nin = np.array([0, -math.sin(th_), math.cos(th_)])
            rel = q - np.array([xc, yy, zb_])
            qq = np.c_[x, yy + rel @ tv, zb_ + rel @ nin]
            if SPOOL_SOCKET:
                sock = KT.pill_key(qq, (xc, yy), zb_, grow=K['sock_c'], dimple=False)
                if PRINT_FIX:   # lane A: the +x (print-up) end of the socket gets a 40 deg wedge over its drafted end circle (clearance only:
                    #             the key bears on the long flanks, normal +-y); the round end read 8.6 mm2 of overhang per station
                    rz = (K['key_W'] + 2 * K['sock_c']) / 2 - (qq[:, 2] - (zb_ - SOCK_DATUM)) * math.tan(math.radians(K['key_draft']))
                    uu = qq[:, 0] - (xc + (K['key_L'] - K['key_W']) / 2); vv = np.abs(qq[:, 1] - yy)
                    sb_, cb_ = math.sin(math.radians(TD_BETA)), math.cos(math.radians(TD_BETA))
                    wedge = np.maximum(np.maximum(uu * sb_ + vv * cb_ - rz, vv * sb_ - uu * cb_),
                                       np.maximum((zb_ - SOCK_DATUM) - qq[:, 2],qq[:, 2] - (zb_ + K['key_H'] + K['sock_c'])))
                    sock = np.minimum(sock, wedge)
                d = _ss(d, sock, 0.6)
        # round 13: chin runners (o > 0): 2.5 mm relief under the runner across the seat front corner (ye - 4 .. ye + 5)
        if o > 0:
            d = _ss(d, np.maximum(np.maximum(np.abs(y - (ye + CHIN_RELIEF[0])) - CHIN_RELIEF[1], z - (ztb(theta, ye) + CHIN_RELIEF[2])), -400 - z), 1.0)
        # tail zip slot (kit8 extra)
        ytz = yt - ZIP_TAIL[0]
        zs = np.stack([x, y, z], -1)
        d = _ss(d, np.minimum(S.stadium_z(zs, (xc, ytz), ZIP_TAIL[1], ZIP_TAIL[2], -400, 10), (teardrop13 if PRINT_FIX else KT.teardrop_z)(q, xc + (ZIP_TAIL[1] - ZIP_TAIL[2]) / 2, ytz, ZIP_TAIL[2] / 2, -400, 10)), 1.2)
        return d
    zmin = min(prof.bounds[1], -K['run_h0']) - 2
    b = (xb - 2, yn - 2, zmin - 2, xc + hw + 2, yt + 2, 2.0)
    return f, b, dict(prof=prof, window=win, ye=ye)


def prof_rail(grow=0.0):
    pg = Polygon(L['rail_prof'])
    return pg.buffer(grow, join_style=2) if grow else pg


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
        # rear end: 45 deg chamfer-like taper too (no square end at the child-reachable rail end)
        b = a * [0.62, 0.6]
        Q0 = np.c_[a[:, 0] + xc, np.full(len(a), y1 - 3.0), a[:, 1]]; Q1 = np.c_[b[:, 0] + xc, np.full(len(b), y1 + 0.01), b[:, 1]]
        body = (body - to_mf(along_y(sbox(-20, -1, 20, 20), y1 - 3.0, y1 + 1, xc))) + to_mf(trimesh.convex.convex_hull(np.vstack([Q0, Q1])))
        m = body if m is None else m + body
    # click dimples (R1.5, 0.4 deep) in the vertical top flanks at the tooth centres of both positions
    for y in L['dimples']:
        for sx in (1, -1):
            nx, nz = sx / math.sqrt(2), -1 / math.sqrt(2)                 # flank outward normal (the flank overhangs: it faces out and down)
            c0 = np.array([xc + sx * 9.0, y, 3.0]) + (1.5 - L['dimple_d']) * np.array([nx, 0, nz])
            m = m - to_mf(trimesh.creation.icosphere(2, radius=1.5).apply_translation(c0))
    return m


# ---------------------------------------------------------------- text / marks (emboss = 0.6 deep grooves)
def text_polys(s, size=7.0, bold=True):
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp = TextPath((0, 0), s, size=size, prop=FontProperties(family='DejaVu Sans', weight='bold' if bold else 'normal'))
    polys = []
    for poly in tp.to_polygons():
        if len(poly) >= 3: polys.append(Polygon(poly).buffer(0))
    # even-odd: letters with holes
    out = None
    for pg in sorted(polys, key=lambda p: -p.area):
        out = pg if out is None else out.symmetric_difference(pg)
    return out if out is not None else Polygon()


def emboss_on_plane(poly2d, origin, u_dir, v_dir, n_out, depth=0.6):
    """2D polygon (u, v) -> a cutter prism into the face (from n_out * 0.5 outside to depth inside)"""
    if poly2d.is_empty: return None
    gs = [poly2d] if poly2d.geom_type == 'Polygon' else list(poly2d.geoms)
    cut = None
    for g in gs:
        if g.area < 0.05: continue
        m = trimesh.creation.extrude_polygon(g, depth + 0.5)
        A = np.eye(4); A[:3, 0] = u_dir; A[:3, 1] = v_dir; A[:3, 2] = -np.asarray(n_out, float); A[:3, 3] = np.asarray(origin, float) + 0.5 * np.asarray(n_out, float)
        m.apply_transform(A)
        if m.volume < 0: m.invert()
        mm = to_mf(m)
        cut = mm if cut is None else cut + mm
    return cut


def arrow_poly(L_=14.0, w=3.0, hw=6.0, hl=6.0):
    return Polygon([(0, -w / 2), (L_ - hl, -w / 2), (L_ - hl, -hw / 2), (L_, 0), (L_ - hl, hw / 2), (L_ - hl, w / 2), (0, w / 2)])


def runner_marks(theta, side=1):
    """outer face cutters: position lines 0 / 25 / DROP (the chair rear-bottom edge, chair y 110 at z 0, lines up with them),
    the angle + side label and a FRONT arrow (front = -y). Text reads from outside (frame text_x, text_y, n right-handed)."""
    xo = side * (K['run_x'] + K['run_w'] / 2)
    u = np.array([0, float(side), 0]); v = np.array([0, 0, 1.0]); n = np.array([float(side), 0, 0])
    cut = None
    def add(c):
        nonlocal cut
        if c is not None: cut = c if cut is None else cut + c
    zlo, zhi = (-12.0, -4.0)
    for txt, y in L['marks'].items():
        add(emboss_on_plane(sbox(-0.6, zlo, 0.6, zhi), (xo, y, 0), u, v, n, 2.2))
        tp = text_polys(txt, 3.6); tb = tp.bounds
        dx = -(tb[2] - tb[0]) - 1.4 if txt == '0' else 1.4                 # '0' sits ahead of its line (the tail is round)
        if side < 0: dx = 1.4 if txt == '0' else -(tb[2] - tb[0]) - 1.4
        tp = affinity.translate(tp, -tb[0] + dx, zlo - tb[1])
        add(emboss_on_plane(tp, (xo, y, 0), u, v, n, 2.2))
    zl = -8.0 if theta == 0 else -13.0
    lab = text_polys(f'{theta}° {"L" if side > 0 else "R"}', 5.0 if theta else 4.0); lb = lab.bounds    # +x = the child's LEFT (chair_mesh left arm rest)
    lab = affinity.translate(lab, -(lb[0] + lb[2]) / 2, -(lb[1] + lb[3]) / 2)
    add(emboss_on_plane(lab, (xo, 30.0, zl), u, v, n))
    ar = arrow_poly(12.0, 2.4, 5.0, 5.0) if theta else arrow_poly(10.0, 2.0, 4.0, 4.0); ab = ar.bounds
    ar = affinity.translate(ar, -(ab[0] + ab[2]) / 2, 0)
    if side > 0: ar = affinity.rotate(ar, 180, origin=(0, 0))               # FRONT = -y
    add(emboss_on_plane(ar, (xo, -20.0, zl), u, v, n))
    return cut


_RB = {}
_RB0 = {}
TACK_INFO = {}


def lean(m, keep=0.4):
    """decimate an SDF mesh (disk / speed); fall back to the full mesh if the result is not a valid manifold"""
    try:
        d = deci(m, keep, 20000); d.merge_vertices()
        if d.is_watertight and to_mf(d).status() == mf.Error.NoError and abs(d.volume - m.volume) < 0.01 * m.volume:
            if d.volume < 0: d.invert()
            return d
    except Exception as e:
        print('lean fallback', e)
    return m


LOCK_HOLES = 'cap15'     # review must-fix #1: lock-bore / flare shape at the stations under a rail head (y -33.4 / -8.4).
                         # 'cap15' (default): bore teardrop capped at x 3.85 from z BORE_CAP_Z up, flare capped at 6.6;
                         # 'r13' = f59d2e4 (bore uncapped, apex 5.13; flare cap 7.5); 'round' = plain circles;
                         # 'open' = flare teardrop uncapped (apex 10.1, through the 45 deg flank): red control of proofs13_l.railwall.
BORE_CAP, FLARE_CAP, BORE_CAP_Z = 3.85, 6.6, -1.5
FLARE_CAP_OPEN = 7.5     # flare cap at the station NOT under a rail head (-58.4) and in the 'r13' / 'open' variants (f59d2e4 shape)
# lane B (#25): named so constants13 -> constants.json CAD -> the FeatureScript reads them (values unchanged)
FOOT_MEMBRANE_U, FOOT_MEMBRANE_R = (2.1, 2.5), 3.5     # foot sacrificial membrane u range and disc radius (overlaps the Ø6.6 hole by 0.2)
TODAY_HOLE_X = 45.0                                     # today's chair M6 holes at x +-45 (filled; the new lock holes are at x +-XR)
TODAY_FILL = (11.5, 0.3, 21.0)                          # their fill: radius, z0, z1
BORE_FILL_BOX = (-17.77, 8.0, 6.9, 15.9)                # D-cm-054 x-axis bore fill box: y centre, y size, z0, z1 (band width: BORE_BAND_HW)
WIN_POST = (-33.4 - 6.0, -33.4 + 6.0)                   # 12 mm solid post under the -33.4 lock station (Jeep band)
CHIN_KEEP = (25.0, 15.0)                                # small-car chin runners keep ye - 25 .. ye + 15 solid
FOOT_NUT_AF, FOOT_NUT_U = 10.3, (2.5, 7.7)              # foot M6 nut pocket: across flats, u range (nut drops in from the top)
FOOT_BLIND_WALL, FOOT_ZIP_DEEPER = 1.0, 1.5             # wall behind the blind stack-screw hole; zip-slot centre offset behind mid-thickness
VENT25 = ((13.5, 2.0, 2.5), (-20.0, -8.0, 4.0))         # 25 layer side vents: (u centre, half straight, r), w centres
DIAMOND44 = (23.0, -8.0, 13.1, 11.0, 3.0)               # 44 layer diamond window: u centre, w centre, half height u, half width w, round
NUT_HEX_END, NUT_POCKET_OVERRUN, BORE_BELOW_NUT = 5.9, 6.0, 3.0   # runner nut pocket end past the bore axis, pocket overrun past the bed face, bore below the nut
SPOOL_GRIP, WELL_CAP = 9.8, 12.0                         # spool well: bolt grip kept below the well floor; well teardrop cap (3 mm outer wall)
WIN_NOSE_KEEP, WIN_R, WIN_MIN_AREA, WIN_MIN_HEIGHT = 12.0, 7.0, 150.0, 14.0   # windows: nose keep, R7 opening (a 14 disc fits everywhere), min area, min height
ZIP_TAIL = (6.0, 12.0, 4.5)                              # runner tail zip slot: from the tail, length (x), width (y)
STACK_HEAD = (11.2, 3.8)                                 # M6 ISO 7380 stack-screw head pocket: Ø, depth (front face)
FOOT_SCREW_D = (5.0, 10.0, 3.5)                          # foot pan-head points: clearance Ø, flush pocket Ø, pocket depth
FOOT_ZIP13 = (47.0, 1.75, 2.25)                          # foot zip slots: |v|, half straight, end radius
SOCK_DATUM = 3.0                                      # kit8.pill_key: the drafted stadium starts 3 below its stand plane (socket width datum)
SPOOL_KEY_KIT = (1.5, 1.6, 1.2)                         # kit8.pill_key literals (the spool key): edge round, click bump radius, bump centre inset from the DRAFTED flank (0.4 proud; D-cm-056, spool_key13)
SPOOL_NUT_C = 0.15                                      # spool13_sdf: hex nut pocket clearance per flat
CHIN_RELIEF = (0.5, 4.5, 2.5)                         # chin runners: relief under the runner across the seat corner: y offset from ye, half length, height
# Why these numbers (rail flank x = 6 + z for z 0..6, runner top z 0, click dimple R1.5 centre (9.64, 2.36) at y station -0.6):
# - bore cap 3.85: the reviewer's normal-to-flank wall (6 - c) / sqrt 2 = 1.52; the true wall is to the root corner (6, 0): 2.15.
#   Below z -1.5 the bore keeps its full teardrop (apex 5.13): sqrt(0.87^2 + 1.5^2) = 1.73 to that corner.
# - flare cap 6.6: flank (9 - 6.6) / sqrt 2 = 1.70 at the flare floor z 3; dimple: hypot(9.64 - 6.6, 0.64) - 1.5 = 1.60.
# - the bridges they leave in print (peak +x up): bore 2 x 1.05 = 2.1 wide, flare 2 x 2.9 = 5.8 wide (flat, short spans).
# The station not under a head (-58.4, no rail) keeps the r13 shapes: no flank there.


def lock_cutters(y, ztop, mode=None):
    """manifold cutters for the lock bore (Ø6.6) and flare (Ø13 x 3) at runner station y; ztop = 6 under a rail head, else 0"""
    mode = LOCK_HOLES if mode is None else mode
    zb, r, R, fz = L['zb_n'] - BORE_BELOW_NUT, 3.3, L['flare_d'] / 2, ztop - L['flare_h']
    if ztop == 0.0 or mode == 'r13':
        return [mteardrop(r, zb, 10, XR, y), mteardrop(R, fz, ztop + 5, XR, y, cap=FLARE_CAP_OPEN)]
    if mode == 'open':
        return [mteardrop(r, zb, 10, XR, y), mteardrop(R, fz, ztop + 5, XR, y)]
    if mode == 'round':
        return [mcyl(r, zb, 10, XR, y, 48), mcyl(R, fz, ztop + 5, XR, y, 64)]
    assert mode == 'cap15', mode
    return [mteardrop(r, zb, BORE_CAP_Z, XR, y), mteardrop(r, BORE_CAP_Z, 10, XR, y, cap=BORE_CAP),
            mteardrop(R, fz, ztop + 5, XR, y, cap=FLARE_CAP)]


def runner12_local(theta, o):
    """runner base (side +1) in the chair frame, uncut nose, no marks; kept in memory only."""
    o = max(0, int(math.ceil(o)))
    if (theta, o) in _RB: return _RB[(theta, o)]
    f, b, meta = runner_sdf(theta, o)
    base = KT.build(f, b, 0.65)
    assert base.volume > 0
    m = to_mf(base) + rail_heads(XR)
    _RB0[(theta, o)] = m                 # uncut (no lock holes): proofs13_l.railwall measures the wall from the cutters to the air around it
    for y in L['lock_runner']:
        ztop = 6.0 if any(h[0] <= y <= h[1] for h in L['heads']) else 0.0
        if PRINT_FIX:   # lane A: teardrops, peak up in print (+x); under a rail head the peaks are capped (review must-fix #1)
            for c in lock_cutters(y, ztop):
                m = m - c
        else:
            m = m - mcyl(3.3, L['zb_n'] - BORE_BELOW_NUT, 10, XR, y, 32)                        # Ø6.6 bore (through the rail, to below the nut)
            m = m - mcyl(L['flare_d'] / 2, ztop - L['flare_h'], ztop + 5, XR, y, 48) # Ø13 x 3 flare
    out = to_tm(m)
    assert out.volume > 0, 'runner volume must be positive'
    _RB[(theta, o)] = out; return out


def runner12_side(theta, o, side=1, marks=True):
    o = max(0, int(math.ceil(o)))
    p = os.path.join(C12, f'runner12_{theta}_{o}_{"R" if side > 0 else "L"}{"" if marks else "_nm"}.stl')
    if os.path.exists(p): return trimesh.load(p)
    r = runner12_local(theta, o)
    if side < 0:
        r = r.copy(); r.apply_transform(np.diag([-1.0, 1, 1, 1]))
        if r.volume < 0: r.invert()
    m = to_mf(r)
    if marks:
        c = runner_marks(theta, side)
        if c is not None: m = m - c
    out = to_tm(m); assert out.volume > 0
    out.export(p); return out


def runner12(theta, o, M0=None, front_y_car=None, side=1, cut=True, marks=True):
    m = to_mf(runner12_side(theta, o, side, marks)); info = {}
    if cut and M0 is not None:
        n, c = nose_plane(theta, M0, front_y_car)
        m = m.trim_by_plane((-n[0], -n[1], -n[2]), -c); info['nose_plane'] = (n.tolist(), c)
    out = to_tm(m)
    return out, info


# ================================================================ chair (car-ready base, round 12)
RIB = dict(x_in=17.0, w=10.0, depth=10.0, y0=-88.0, y1=-15.0, r=3.0)    # round 13 (decided by proofs13 pan/chin scan)


def rib_mf(xc):
    """downstand rib under the pan, outboard of the runner (2 mm lateral gap to the runner face), ends 45 deg, bottom edges R3"""
    s_ = 1.0 if xc > 0 else -1.0
    x0 = xc + s_ * RIB['x_in']; x1 = x0 + s_ * RIB['w']
    xa, xb = min(x0, x1), max(x0, x1); d = RIB['depth']; r = RIB['r']
    pg = Polygon([(RIB['y0'], 0.5), (RIB['y1'], 0.5), (RIB['y1'] - d, -d), (RIB['y0'] + d * 0.3, -d)])   # side view (y, z), 45 deg rear end
    pg = pg.buffer(-r, join_style=1).buffer(r, join_style=1).union(sbox(RIB['y0'], -0.5, RIB['y1'], 0.5))
    m = trimesh.creation.extrude_polygon(pg, xb - xa)
    A = np.eye(4); A[:3, :3] = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]; m.apply_transform(A); m.apply_translation((xa, 0, 0))
    if m.volume < 0: m.invert()
    return to_mf(m)


def tooth_lip_pg(prof=None, slot_hw=SLOT_HW, ch=None):
    """one lip (x >= 0) in (x, z): slot (half-width slot_hw, channel_h tall) minus the rail grown by the clearance"""
    ch = ch or L['channel_h']
    rail = Polygon(prof or L['rail_prof']).buffer(L['rail_c'], join_style=2)
    lip = sbox(0.0, 0.0, slot_hw, ch).difference(rail)
    gs = [lip] if lip.geom_type == 'Polygon' else list(lip.geoms)
    return max(gs, key=lambda g: g.area)


CLICK_BUMP = 'flank'     # review #23 #2 / #27 #1 (8 Dec): the chair click bump on the tooth's 45 deg face, 0.7 proud (L click_bump)
                         # -> 0.3 into the rail flank between positions, 0.3 free in the 0.6 dimple at a position (round-12 intent).
                         # 'none' = round 13 as proved before (no chair bump: no click); 'buried' = the old FS placement (centre on
                         # the vertical slot wall, x SLOT_HW + R - bump, z 2.36: wholly inside the tooth = a no-op), red control.
CLICK_BUMP_R = 1.5       # chair bump radius (constants.json CLICK.bump_r; = the rail dimple radius)


def flank_frame(sx):
    """the rail's outboard flank on side sx (x about the rail centre): its midpoint (rail_prof[2] .. [3]) and outward normal
    (toward the tooth: +x for sx 1, and down)"""
    A, Bp = np.array(L['rail_prof'][2], float), np.array(L['rail_prof'][3], float)
    mid = (A + Bp) / 2; d = (Bp - A) / np.linalg.norm(Bp - A)
    n = np.array([d[1], -d[0]])                      # (dz, -dx): outward and down for the +x flank
    return np.array([sx * mid[0], mid[1]]), np.array([sx * n[0], n[1]])


def click_bump_centres(xc, mode=None):
    """(x, z) centres of the chair click bumps on runner xc, both flanks. 'flank': the bump apex stands click_bump proud of the
    tooth face (= the flank offset rail_c along its normal) at the flank midpoint, so its centre is (rail_c - click_bump + R) along
    the normal from the flank midpoint."""
    mode = CLICK_BUMP if mode is None else mode
    out = []
    for sx in (1, -1):
        p, n = flank_frame(sx)
        if mode == 'flank':
            c = p + (L['rail_c'] - L['click_bump'] + CLICK_BUMP_R) * n
        elif mode == 'buried':
            c = np.array([sx * (SLOT_HW + CLICK_BUMP_R - L['click_bump']), p[1] - (CLICK_BUMP_R - L['dimple_d']) / math.sqrt(2)])
        else:
            continue
        out.append((xc + c[0], c[1]))
    return out


def click_bumps_mf(xc, dy=0.0, mode=None):
    """chair click bumps (spheres) at each tooth centre (chair y), both flanks of runner xc; None if mode 'none'"""
    m = None
    for y0, y1 in L['teeth']:
        for cx, cz in click_bump_centres(xc, mode):
            s = mf.Manifold.sphere(CLICK_BUMP_R, 48).translate((cx, (y0 + y1) / 2 + dy, cz))
            m = s if m is None else m + s
    return m


def teeth_mf(xc, dy=0.0):
    m = None
    pg = tooth_lip_pg(); pgm = Polygon([(-x, z) for x, z in pg.exterior.coords])
    pgm = pgm if pgm.exterior.is_ccw else Polygon(list(pgm.exterior.coords)[::-1])
    for y0, y1 in L['teeth']:
        for p in (pg, pgm):
            t = to_mf(along_y(p, y0 + dy, y1 + dy, xc))
            m = t if m is None else m + t
    b = click_bumps_mf(xc, dy)                      # the click bumps are chair material kept in the channel (like the teeth)
    return m if b is None else m + b


_CH = {}


def chair12():
    """dict: chair_base (unchanged areas), chair_base_hl8 (changed band, purple), plain"""
    if _CH: return _CH
    B.chair_parts()
    b0 = B.P.from_tm(P.MESHES['chair0_base'])
    hull = b0.hull()
    b = b0
    cut = rail_toolT()                                    # page-10 back T-slot (top lip cut); no M5 lock slot (back lock removed)
    env = rail_toolT(1.0)
    # D-cm-054 (owner, 6 Dec: "fill it its fine"): FILL the x-axis bore (Ø6.16, y -17.77, z 7.33..14.8 teardrop, x -86.3..86.4) in the
    # car-ready base. BORE_FILL 'bands' (lane A default, the brief): only inside the runner bands x +-(XR -+ BORE_BAND_HW), the bore stays
    # open outboard / at the centre; 'full' = the laptop round-13 fill across the width; 'none' = red control (the bore as exported).
    if BORE_FILL == 'full':
        xs = [(-88.0, 176.0)]
    elif BORE_FILL == 'bands':
        xs = [(s * XR - BORE_BAND_HW, 2 * BORE_BAND_HW) for s in (1, -1)]
    else:
        assert BORE_FILL == 'none', BORE_FILL
        xs = []
    by, bsy, bz0, bz1 = BORE_FILL_BOX
    for x0, w in xs:
        b = b + (mf.Manifold.cube((w, bsy, bz1 - bz0)).translate((x0, by - bsy / 2, bz0)) ^ hull)
        env = env + (mf.Manifold.cube((w, 12.0, 12.0)).translate((x0, by - 6.0, 5.5)) ^ hull)
    # round 13: outboard downstand RIB under the pan (pan-over-nose at +25 and the small-car chin root), x xr+17..xr+27, y -88..RIB_Y1
    # (a downstand rib was tried and REJECTED in round 13: in hogging it pushes the extreme fibre down; Z 5231 -> 3467, proofs13 log)
    for xc in (XR, -XR):
        slot = to_mf(along_y(sbox(-SLOT_HW, -1.0, SLOT_HW, L['channel_h']), L['channel_y'][0], L['channel_y'][1], xc)) - teeth_mf(xc)
        cut = cut + slot
        env = env + to_mf(along_y(sbox(-SLOT_HW - 2, -1, SLOT_HW + 2, 10.5), L['channel_y'][0] - 2, 112, xc))
        # today's holes at x +-45 (y -33.43 and 54.45: Ø6.3 + Ø20 cb + chamfer to Ø22.6) are filled; the new lock holes are at x +-41.5
        for yo in (-33.43, 54.45):
            fill = mcyl(TODAY_FILL[0], TODAY_FILL[1], TODAY_FILL[2], math.copysign(TODAY_HOLE_X, xc), yo, 48) ^ hull
            b = b + fill; env = env + (mcyl(13.0, -1, 22.0, math.copysign(TODAY_HOLE_X, xc), yo, 48) ^ hull)
        for y in L['lock_chair']:
            cut = cut + mcyl(L['detent'][2] / 2, -2, L['detent'][1], xc, y, 32)             # detent lip at the hole bottom (Ø5.8)
            cut = cut + mcyl(3.3, L['detent'][1], 40, xc, y, 32)                             # Ø6.6 hole
            cut = cut + mcyl(L['cb_d'] / 2, CB_FLOOR, 40, xc, y, 64)                         # snug Ø20.4 x 6.6
            env = env + mcyl(L['cb_d'] / 2 + 2, CB_FLOOR - 2, 40, xc, y, 48)
        for y in L['access']:
            cut = cut + mcyl(L['access_d'] / 2, -2, 60, xc, y, 48)
            env = env + mcyl(L['access_d'] / 2 + 2, -2, 60, xc, y, 48)
    _CH['cut_mf'] = cut                                   # lane A: the lock / channel / access cutters (proofs13_l.borefill measures to them)
    _CH['chair_base'] = to_tm(b - env - cut)
    _CH['chair_base_hl8'] = to_tm((b ^ env) - cut)
    _CH['plain'] = to_tm(b - cut)
    for k, v in _CH.items():
        if k != 'cut_mf': assert v.volume > 0, k
    return _CH


CHAIR_REST = ['left_arm_rest', 'right_arm_rest', 'mid_back', 'top_back', 'left_wing', 'right_wing']
LOW = ('mid_back', 'top_back', 'left_wing', 'right_wing', 'left_arm_rest', 'right_arm_rest')


def chair_items(M=np.eye(4), ghost=False, skip=(), plain=False, pos=0.0):
    c = chair12(); Mt = M @ B.T(0, -pos, 0)
    it = []
    for n in ['base', 'base_hl8'] + CHAIR_REST:
        if n in skip: continue
        if n == 'base': m = c['plain'] if plain else c['chair_base']
        elif n == 'base_hl8':
            if plain: continue
            m = c['chair_base_hl8']
        else: m = P.MESHES['chair_' + n]
        k = 'mod' if n == 'base_hl8' else P.KIND.get('chair_' + n, 'chair')
        if ghost: k = 'ghostm' if n == 'base_hl8' else 'ghost'
        it.append((tf(deci(m, 0.4, 60000), Mt), k))
    return it


# ================================================================ back: T key (rides in the chair) + tapered tongue; layers; foot
def tongue_poly(theta, grow=0.0):
    """tapered tongue in (v, depth): root width W at depth 0, 20 deg flanks, depth d (grow > 0 -> the groove)"""
    W, dpt = L['tongue'][theta]
    tn = math.tan(math.radians(L['taper']))
    g = grow
    return Polygon([(-W / 2 - g, -0.5), (W / 2 + g, -0.5), (W / 2 - dpt * tn + g, dpt + g), (-W / 2 + dpt * tn - g, dpt + g)])


def key12_car(theta, info, M, add=0.0):
    """the key in the CAR frame at the docked pose of `M` (chair -> car), stack info from place12. Manifold build."""
    rp_s0, rp_s1 = B.SPINE_S - K['spine_h'] / 2, B.SPINE_S + K['spine_h'] / 2
    # 1) T in the chair slot (chair frame local x, d, s -> chair via CM.SHEAR), 0.4 clearance
    hm, hh, dv, dp = 10.0 - 0.4, 15.0 - 0.4, 3.0 + 0.4, 7.0 - 0.4
    poly = [(-hm, -1.5), (hm, -1.5), (hm, dv), (hh, dv), (hh, dp), (-hh, dp), (-hh, dv), (-hm, dv)]
    T_ = mf.Manifold.extrude(mf.CrossSection([np.array(poly, float)]), rp_s1 - rp_s0).translate((0, 0, rp_s0)).transform(B.CM.SHEAR)
    T_ = T_.transform(np.asarray(M, float)[:3, :])
    # 2) body: hull of the rear-plane rectangle (in car) and its projection onto the car-vertical rear face y = y_kr
    yk = info['y_kr'] - 0.0
    pts = []
    for v in (-20.0, 20.0):
        for s in (rp_s0 - 30.0, rp_s1):                          # round 13: body extended down, then trimmed flat (print base)
            p = B.apply(M, (v, B.yrp(s) + L['key_front_gap'], s)); pts.append(p); pts.append((p[0], yk, p[2] - (40.0 if s < rp_s0 else 0.0)))
    body = mf.Manifold.hull_points(np.array(pts, float))
    zc = info['z_c']; zlo = min(p[2] for p in pts); zhi = max(p[2] for p in pts)
    # 3) tongue on the rear face (pointing -y, toward the seat back), vertical along z
    tp = tongue_poly(theta)
    tz0, tz1 = zc + L['tongue_w'][0], zc + L['tongue_w'][1]
    tm = trimesh.creation.extrude_polygon(tp, tz1 - tz0)            # local (v, depth, z)
    A = np.eye(4); A[:3, 0] = (1, 0, 0); A[:3, 1] = (0, -1, 0); A[:3, 2] = (0, 0, 1); A[:3, 3] = (0, yk, tz0)
    tm.apply_transform(A)
    if tm.volume < 0: tm.invert()
    key = T_ + body + to_mf(tm)
    # 4) relief channels for the stack's domino tongues (lanes A/B/C/F), open top and bottom
    for cv in K['domino'].values():
        key = key - to_mf(trimesh.creation.box(extents=(K['lane_head'] + 0.8, 2 * (K['lane_h'] + 0.4), 400)).apply_translation((cv, yk, zc)))
    # 5) labels on the left side face (x = -20): angle + "KEY"
    lab = text_polys(f'{theta}°', 7.0); lb = lab.bounds; lab = affinity.translate(lab, -(lb[0] + lb[2]) / 2, -(lb[1] + lb[3]) / 2)
    c = emboss_on_plane(lab, (-20.0, yk + 7.0, zc), np.array([0, -1.0, 0]), np.array([0, 0, 1.0]), np.array([-1.0, 0, 0]), 0.6)
    if c is not None: key = key - c
    # round 13: flat print base: trim the bottom square to the print axis (the T axis) 1 mm above the T's bottom end
    ax = np.asarray(M, float)[:3, :3] @ (B.CM.SHEAR[:3, :3] @ np.array([0, 0, 1.0])); ax = ax / np.linalg.norm(ax)
    SH4 = np.eye(4); SH4[:3, :] = np.asarray(B.CM.SHEAR, float)[:3, :]
    p0 = B.apply(np.asarray(M, float) @ SH4, (0, 0, rp_s0 + 1.0))
    key = key.trim_by_plane(tuple(ax), float(ax @ p0))
    out = to_tm(key); assert out.volume > 0
    return out


def groove_tent(q, face_u, which, deg=50.0):
    """lane A: a 50 deg tent over each rear domino groove roof (print: rear face on the bed, up = -u). The flat 5.4 roof read as
    35 deg facets on the marching-cube mesh (layer25: 23 mm2); the tent never touches the tongue (it is above the 2.5 lane)."""
    d = np.full(len(q), 1e9)
    if not which: return d
    u, v, w = q[:, 0], q[:, 1], q[:, 2]
    out = face_u - u; out0 = K['lane_h'] + K['sock_c'] - 0.05; hb = K['lane_head'] / 2 + K['sock_c']
    sn, cs = math.sin(math.radians(deg)), math.cos(math.radians(deg))
    for k in which:
        cv = K['domino'][k]
        t_ = np.maximum((np.abs(v - cv) - hb) * sn + (out - out0) * cs, out0 - out)
        d = np.minimum(d, np.maximum(t_, K['lane_w0'] - K['sock_c'] - w))
    return d


def rear_groove_cavity(q, t, rear):
    """SDF of the rear domino grooves of a layer (negative inside the cavity): + the 50 deg tents under PRINT_FIX"""
    return np.minimum(KT.domino(q, t, rear, False), groove_tent(q, t, rear)) if PRINT_FIX else KT.domino(q, t, rear, False)


REAR_CODES = {11: 'BCF', 25: 'CF', 44: 'F'}


def layer12_sdf(t, theta, nominal=None):
    """kit8 layer + the tilt-coded groove (front face, vertical) + a side window (25, 44) + M6 stack screw (head pocket front)"""
    fS = KT._o('spine', lambda: KT.sdf2(KT.spine_outline(), 0.2))
    nominal = int(nominal or t)
    code = {11: 'A', 25: 'B', 44: 'C'}[nominal]
    rear = {11: 'BCF', 25: 'CF', 44: 'F'}[nominal]
    gp = tongue_poly(theta, 0.4); fG = KT.sdf2(gp, 0.1)
    ws = L['stack_screw_w']

    def f(q):
        u, v, w = q[:, 0], q[:, 1], q[:, 2]
        fo = fS(v, w)
        d = KT.rint(fo, np.abs(u - (t + 4) / 2) - (t + 4) / 2, 1.5)               # round 13: front edges R1.5, rear (bed) face flat ...
        ch = (u - t) * math.sin(math.radians(40)) + (np.maximum(fo, -50) + 1.0) * math.cos(math.radians(40))
        d = np.maximum(d, np.maximum(u - t, ch))                                 # ... + 1 mm 40 deg bed chamfer (kit rule)
        d = S.smin(d, np.maximum(KT.domino(q, 0.0, code, True), fS(v, w) + 1.5), 0.6)
        if not NO_REAR_GROOVES:
            d = _ssub(d, rear_groove_cavity(q, t, rear), 0.5)
        # groove: tapered, in the front face (u from 0 into +u), z range groove_w (open at the bottom)
        gw = np.maximum(fG(v, u), np.maximum(L['groove_w'][0] - w, w - L['groove_w'][1]))
        d = _ss(d, gw, 0.4)
        p = np.stack([v, w, u], -1)
        d = _ss(d, S.cyl_z(p, (0, ws), 3.3, -5, t + 5), 0.5)                  # M6 stack screw clearance
        d = _ss(d, S.cyl_z(p, (0, ws), STACK_HEAD[0] / 2, -5, STACK_HEAD[1]), 0.5)                     # head pocket (ISO 7380 M6 head 10.5 x 3.3)
        if nominal >= 25:                                                       # side relief through v (prints rear face down, up = -u)
            if nominal < 30:     # 25: three 5-wide vents (opening < 5.5, roof span 5 = a short bridge), u 9..18
                (vu, vh, vr), vws = VENT25
                for wc in vws:
                    vent = np.hypot(np.maximum(np.abs(u - vu) - vh, 0), w - wc) - vr
                    if PRINT_FIX:   # lane A: true teardrop roof (hull of the r 2.5 end), 50 deg flanks: the vent stays 5.0 wide (< 5.5)
                        tri = teardrop13(np.stack([w, -u, u], -1), wc, -(vu - vh), vr, -1e3, 1e3, peak=(0.0, 1.0))
                    else:           # round 13: ((11.5-u)+|w|)/sqrt2 <= 2.5 is 7.1 wide at u 11.5 (not tangent)
                        tri = np.maximum(((11.5 - u) + np.abs(w - wc)) / math.sqrt(2) - 2.5, u - 11.5)
                    d = _ss(d, np.minimum(vent, tri), 0.8)
            else:          # 44: one 45 deg diamond window, 28 x 28 (sides at 45: no support; 90 deg corners: no 5.5-12 trap)
                if PRINT_FIX:   # lane A: 50 deg flanks (Hu 13.1 x Hw 11): 45 deg flanks read 43-47 deg (24 mm2); 4.9 / 5.2 walls to the grooves
                    du, dw, Hu, Hw, dr = DIAMOND44; nn = math.hypot(Hu, Hw)
                    d = _ss(d, (np.abs(u - du) * Hw + np.abs(w - dw) * Hu - Hu * Hw) / nn, dr)
                else:
                    d = _ss(d, (np.abs(u - 23.0) + np.abs(w + 8.0)) / math.sqrt(2) - 14.0 / math.sqrt(2) + 0.0, 3.0)
        lab = None
        return d
    b = (-2, -K['spine_w'] / 2 - 2, -K['spine_h'] / 2 - 2, t + K['key_H'] + 2, K['spine_w'] / 2 + 2, K['spine_h'] / 2 + 2)
    return f, b


def foot12_sdf(theta):
    """kit8 foot: front groove (tilt code), M6 nut pocket for the stack screw, 4 x 4.5 pan-head counterbores (flush)"""
    fF = KT._o('foot', lambda: KT.sdf2(KT.foot_outline(), 0.2))
    Tt = K['foot_t']
    gp = tongue_poly(theta, 0.4); fG = KT.sdf2(gp, 0.1)
    ws = L['stack_screw_w']

    def f(q):
        u, v, w = q[:, 0], q[:, 1], q[:, 2]
        p = np.stack([v, w, u], -1)
        fo = fF(v, w)
        d = KT.rint(fo, np.abs(u - (Tt + 4) / 2) - (Tt + 4) / 2, K['R_child'] * 0.75)
        bcd = BED_CH_FIX if PRINT_FIX else 40.0
        ch = (u - Tt) * math.sin(math.radians(bcd)) + (np.maximum(fo, -50) + 1.0) * math.cos(math.radians(bcd))
        d = np.maximum(d, np.maximum(u - Tt, ch))
        d = S.smin(d, np.maximum(KT.domino(q, 0.0, 'F', True), KT._o('spine', lambda: KT.sdf2(KT.spine_outline(), 0.2))(v, w) + 1.5), 0.6)
        gw = np.maximum(fG(v, u), np.maximum(L['groove_w'][0] - w, w - L['groove_w'][1]))
        d = _ss(d, gw, 0.4)
        if PRINT_FIX:   # lane A: 0.4 mm sacrificial membrane (u 2.1-2.5) over the nut pocket: its ceiling prints as one flat bridge
            d = _ss(d, S.cyl_z(p, (0, ws), 3.3, -5, FOOT_MEMBRANE_U[0]), 0.5)   # front mouth rounded (faces up in print)
            d = _ssub(d, S.cyl_z(p, (0, ws), 3.3, FOOT_MEMBRANE_U[1], Tt - FOOT_BLIND_WALL), 0.1)
        else:
            d = _ss(d, S.cyl_z(p, (0, ws), 3.3, -5, Tt - FOOT_BLIND_WALL), 0.5)  # blind M6 hole to u 13 (1 mm wall)
        rr = np.hypot(p[:, 0], p[:, 1] - ws); a = np.arctan2(p[:, 1] - ws, p[:, 0])
        hexr = (FOOT_NUT_AF / 2) / np.cos(((a + np.pi / 6) % (np.pi / 3)) - np.pi / 6)
        hexr = np.full_like(hexr, 5.8) if ROUND_NUT_POCKET else hexr        # red control of the anti-spin check only
        kk = 0.1          # lane A: crisp pocket/slot edges (_ss forces k >= 1.5: it rounded the membrane away)
        nu0, nu1 = FOOT_NUT_U
        cutp = np.maximum(rr - hexr, np.maximum(nu0 - p[:, 2], p[:, 2] - nu1))
        d = _ssub(d, cutp, kk) if PRINT_FIX else _ss(d, cutp, 0.3)    # M6 nut (AF10 x 5.2) pocket u 2.5..7.7
        cuts = np.maximum(np.maximum(np.abs(p[:, 0]) - FOOT_NUT_AF / 2, ws - p[:, 1]), np.maximum(nu0 - p[:, 2], p[:, 2] - nu1))
        d = _ssub(d, cuts, kk) if PRINT_FIX else _ss(d, cuts, 0.3)    # nut drops in from the top
        for x in (-K['foot_lobe_x'], K['foot_lobe_x']):
            for zz in K['foot_screw_z']:
                if PRINT_FIX:   # lane A: crisp at the bed (the forced 1.5 round flared the hole at the bed = 6 x 2.4-4.8 mm2 undercut)
                    d = _ssub(d, S.cyl_z(p, (x, zz), FOOT_SCREW_D[0] / 2, -5, Tt + 5), 0.1)
                else:
                    d = _ss(d, S.cyl_z(p, (x, zz), FOOT_SCREW_D[0] / 2, -5, Tt + 5), 0.4)            # Ø5 clearance (4.5 pan head)
                d = _ss(d, S.cyl_z(p, (x, zz), FOOT_SCREW_D[1] / 2, -5, FOOT_SCREW_D[2]), 0.6)                   # Ø10 x 3.5 flush pocket
        za, zr = FOOT_ZIP13[1], FOOT_ZIP13[2]
        for x in (-FOOT_ZIP13[0], FOOT_ZIP13[0]):
            uz = Tt / 2 + (FOOT_ZIP_DEEPER if PRINT_FIX else 0.0)   # lane A: slot centre 1.5 deeper (u 8.5) so the 50 deg ridge keeps a 2.9 top wall
            zslot = np.hypot(np.maximum(np.abs(v - x) - za, 0), u - uz) - zr
            if PRINT_FIX:   # lane A: roof flanks 50 deg from the bed, tangent to the R2.25 ends, ridge at u 2.9 (a flat cap read as
                #             20 deg facets on the mesh: 158 mm2); bottom wall to the bed 3.25
                sb_, cb_ = math.sin(math.radians(TD_BETA)), math.cos(math.radians(TD_BETA))
                roof = np.maximum((uz - u) * sb_ + (np.abs(v - x) - za) * cb_ - zr, u - uz)
            else:
                roof = np.maximum((Tt / 2 - u) * 0.7071 + (np.abs(v - x) - za) * 0.7071 - zr, u - Tt / 2)
            zslot = np.minimum(zslot, np.maximum(roof, np.abs(v - x) - (za + zr)))
            d = _ss(d, zslot, 1.2)
        return d
    hw = K['foot_lobe_x'] + 15 + 2
    return f, (-2, -hw, -K['foot_h'] / 2 - 2, Tt + 2, hw, K['foot_h'] / 2 + 2)


def layer_t(t, theta):
    """D-cm-050 #10 + round-12 fix: the '25' layer is 25 cos(theta) thick, so the +25 slide along the tilted rail stops exactly at +25"""
    return 25.0 * math.cos(math.radians(theta)) if int(t) == 25 else float(t)


def stack_part(name, theta):
    p = os.path.join(C12, f'{name}_{theta}.stl')
    if os.path.exists(p): return trimesh.load(p)
    if name.startswith('layer'):
        f, b = layer12_sdf(layer_t(float(name[5:]), theta), theta, int(name[5:]))
    else:
        f, b = foot12_sdf(theta)
    m = KT.build(f, b, 0.5)
    # side labels: thickness + angle on the +v side face (layers), angle on the foot front lobe
    mm = to_mf(m)
    if name.startswith('layer'):
        t = float(name[5:]); tt = layer_t(t, theta)
        lab = text_polys(f'{int(t)}/{theta}°', 4.2); lb = lab.bounds
        lab = affinity.translate(lab, -(lb[0] + lb[2]) / 2, -(lb[1] + lb[3]) / 2)
        uc = {11: 5.5, 25: (13.5 + tt) / 2 + 1.5, 44: 4.6}[int(t)]
        c = emboss_on_plane(lab, (uc, K['spine_w'] / 2, 0.0), np.array([0, 0, 1.0]), np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), 0.5)
        if c is not None: mm = mm - c
    else:
        lab = text_polys(f'{theta}°', 9.0); lb = lab.bounds; lab = affinity.translate(lab, -(lb[0] + lb[2]) / 2, -(lb[1] + lb[3]) / 2)
        c = emboss_on_plane(lab, (0.0, 60.0, 15.0), np.array([0, -1.0, 0]), np.array([0, 0, 1.0]), np.array([-1.0, 0, 0]), 0.6)
        if c is not None: mm = mm - c
        if PRINT_FIX:   # review #7: the 0.4 membrane (u 2.1-2.5) is thinner than the SDF step (h 0.5) and the mesh lost it
            #             (proofs13_l.membrane, 6 Dec): add it as an explicit manifold disc, Ø7.0 so it overlaps the Ø6.6 hole wall by 0.2
            u0, u1 = FOOT_MEMBRANE_U
            mm = mm + mf.Manifold.cylinder(u1 - u0, FOOT_MEMBRANE_R, circular_segments=64).rotate((0.0, 90.0, 0.0)).translate((u0, 0.0, L['stack_screw_w']))
    m = to_tm(mm); assert m.volume > 0
    m.export(p); return m


def stack_to_car(info):
    return B.stack_to_car(info)


# ================================================================ one scene (car frame)
def base_pose(key, theta):
    f0, M0, info0 = fwd0_for(key, theta)
    return f0, M0, info0


def scene12(key, theta, pos=0.0, drop_h=None, hardware=True, spools=True, back=True, fwd=None, stack=None, park=False, marks=True):
    """pos 0 / 25 (chair forward on the fixed runners). The stack is the one placed for position 0 (place12), plus the 25 layer at
    +25 (stack=... overrides). drop_h: chair at +50 lifted by drop_h."""
    B.chair_parts()
    f0, M0, info0 = base_pose(key, theta) if fwd is None else (fwd, *place12(key, theta, fwd))
    front0 = max(float(tf(P.MESHES['chair_' + n], M0).vertices[:, 1].max()) for n in ('base', 'left_arm_rest', 'right_arm_rest'))
    items = []
    rr, rinfo = runner12(theta, max(info0['o'], 0), M0, front0, 1, marks=marks)
    rl, _ = runner12(theta, max(info0['o'], 0), M0, front0, -1, marks=marks)
    items += [('runnerL', tf(rr, M0), 'part', 'runner'), ('runnerR', tf(rl, M0), 'part', 'runner')]      # +x = child's left
    if spools:
        tag = f'{key}_{theta}_{f0}'
        for i, (X, Y, Z) in enumerate(info0['spools']):
            if Y > info0['D_seat'] - 32 or Y < 8: continue          # station over air / at the curl: not used (round 8 rule)
            m, _ = spool13_mesh(key, X, Y, Z, M0[:3, :3] @ np.array([0, 0, 1.0]), f'{tag}_{i}')
            items.append((f'spool{i}', m, 'part', 'spool'))
    p = pos if drop_h is None else L['drop']
    Mc = M0 @ B.T(0, -p, 0)
    if drop_h: Mc = B.T(0, 0, drop_h) @ Mc
    seq = None
    if back:
        D0 = info0['stack']
        seq0 = SEQS[D0]
        seq = list(stack) if stack is not None else (sorted(seq0 + [25.0]) if pos == 25 and 25.0 not in seq0 else seq0)
        SM = stack_to_car(info0)
        u = 0.0
        for t in seq:
            m = tf(stack_part(f'layer{int(t)}', theta), SM @ B.T(u, 0, 0)); items.append((f'layer{int(t)}', m, 'part', 'spine')); u += layer_t(t, theta)
        items.append(('foot', tf(stack_part('foot', theta), SM @ B.T(u, 0, 0)), 'part', 'spine'))
        # the stack sits on the seat back: shift it so the foot rear face is on the seat back (u_total = D0 for the base stack)
        shift = u - sum(layer_t(t, theta) for t in seq0)
        if shift:
            for i, (n, m, k, g) in enumerate(items):
                if g == 'spine': m.apply_translation((0, shift, 0))        # stack grows toward the chair (+y car)
        key_m = key12_car(theta, info0, M0, info0['key_add'] or 0.0)
        km = tf(key_m, Mc @ np.linalg.inv(M0))
        items.append(('key', km, 'part', 'key'))
    if hardware:
        for s in (1, -1):
            for y in L['lock_chair']:
                if drop_h: continue
                lift = L['park_lift'] if park else 0.0
                m = bolt_stack(); m.apply_transform(Mc @ B.T(s * XR, y, UNDER_HEAD + lift)); items.append(('m6lock', m, 'screw', 'm6'))
                if park:
                    for i in range(2):
                        w = washer(); w.apply_transform(Mc @ B.T(s * XR, y, CB_FLOOR + 0.8 + 1.6 * i)); items.append(('washer', w, 'screw', 'm6'))
            for y in K['spool_y']:
                m = B.m_iso7380(6, 30); m.apply_transform(M0 @ B.T(s * XR, y, -B.K['spot_depth'] + 1.6)); items.append(('m6s', m, 'screw', 'm6'))
    info = dict(M0=M0, Mc=Mc, fwd0=f0, info0=info0, front0=front0, rinfo=rinfo, seq=seq)
    return info, items


def washer():
    w = trimesh.creation.annulus(r_min=3.2, r_max=L['washer_d'] / 2, height=1.6, sections=40); return w


def bolt_stack(L_=30.0, with_washers=False):
    """M6 x L ISO 7380, under-head plane z 0 (head above); optional 2 washers below the head"""
    m = B.m_iso7380(6, L_, washer=False)
    if with_washers:
        ws = [washer().apply_translation((0, 0, -0.8 - 1.6 * i)) for i in range(2)]
        m = trimesh.util.concatenate([m] + ws)
    return m


def nut_m6():
    n = trimesh.creation.cylinder(radius=10.0 / math.sqrt(3), height=5.2, sections=6)
    # trimesh 6-section cylinder: corners on +-x, flats facing +-y (they bear on the 10.2 slot walls)
    return n


def tack_screw(L_=30.0):
    """4.5 x L pan head, under-head plane z 0, shank down"""
    h = L['tack']
    return trimesh.util.concatenate([cyl(h['head_d'] / 2, h['head_h'], (0, 0, h['head_h'] / 2), sections=24), cyl(h['d'] / 2 * 0.95, L_, (0, 0, -L_ / 2), sections=16)])


# ================================================================ round 13: spool with its bore along the runner bore axis
KEY_BUMPS = 'drafted'    # lead decision (8 Dec, D-cm-056 note): the spool-key click bumps sit on the DRAFTED flank (0.4 proud).
                         # 'kit8' = kit8.pill_key's own bumps (seated on the undrafted W/2: 1.49 proud, red control of proofs13_l.socket)
KEY_BUMP_R, KEY_BUMP_IN, KEY_DATUM = SPOOL_KEY_KIT[1], SPOOL_KEY_KIT[2], SOCK_DATUM   # kit8.pill_key: bump radius, centre inside the flank, draft datum


def spool_key13(q, c, z0, mode=None):
    """the spool's pill key (kit8.pill_key without its bumps) + the click bumps seated on the drafted flank at half height:
    flank half-width there = W/2 - (KEY_DATUM + H/2) tan(draft) (kit8 used W/2 - (H/2) tan(draft): its bumps stood 1.49 proud)"""
    mode = KEY_BUMPS if mode is None else mode
    if mode == 'kit8': return KT.pill_key(q, c, z0)
    assert mode == 'drafted', mode
    H = K['key_H']
    d = KT.pill_key(q, c, z0, dimple=False)
    yh = K['key_W'] / 2 - (KEY_DATUM + H / 2) * math.tan(math.radians(K['key_draft']))
    for sgn in (1, -1):
        b = np.linalg.norm(q - np.array([c[0], c[1] + sgn * (yh - KEY_BUMP_IN), z0 + H / 2]), axis=1) - KEY_BUMP_R
        d = S.smin(d, b, 0.6)
    return d


def spool13_sdf(X, Y, z_skin_in, z_top, axis):
    """kit8.spool, but the M6 bore and the hidden nut pocket run along `axis` (car frame, the runner bore = chair-vertical), through
    (X, Y, z_top). The boss, cone, plate and pill key stay car-vertical."""
    a = np.asarray(axis, float); a = a / np.linalg.norm(a)
    pz1 = z_skin_in - 0.3; pz0 = pz1 - K['plate_t']; rb = K['boss_d'] / 2 - 0.25
    top = np.array([X, Y, z_top])
    t_bot = (pz0 - z_top) / a[2]; pbot = top + a * t_bot          # where the bore axis meets the plate underside

    def f(Pp):
        x, y, z = Pp[:, 0], Pp[:, 1], Pp[:, 2]
        q = np.stack([x - X, y - Y, z], -1)
        plan = np.hypot(np.maximum(np.abs(q[:, 0] - (pbot[0] - X) / 2) - 18, 0), np.maximum(np.abs(q[:, 1] - (pbot[1] - Y) / 2) - 18, 0)) - 12
        plate = KT.rint(plan, np.abs(z - (pz0 + pz1 - 3) / 2) - (K['plate_t'] + 3) / 2, 2.5)
        ch = (pz0 - z) * math.sin(math.radians(40)) + (np.maximum(plan, -50) + 1.0) * math.cos(math.radians(40))
        plate = np.maximum(plate, np.maximum(pz0 - z, ch))
        rr = np.hypot(q[:, 0], q[:, 1])
        cone = np.maximum(rr - (rb + K['cone_h']) + (z - pz1), np.maximum(pz1 - 1 - z, z - (pz1 + K['cone_h'])))
        boss = S.cyl_z(Pp, (X, Y), rb, pz1 - 1, z_top)
        d = S.smin(S.smin(plate, cone * 0.7071, 1.0), boss, 1.5)
        d = np.maximum(d, np.where((rr > rb - 2.0) & (z > z_top - 2.0), np.hypot(rr - (rb - 2.0), z - (z_top - 2.0)) - 2.0, -1e9))
        d = S.smin(d, spool_key13(Pp, (X, Y), z_top), 0.8)          # long axis x (kit8 default)
        # bore along a
        rel = Pp - top; t = rel @ a; rad = np.linalg.norm(rel - np.outer(t, a), axis=1)
        d = _ss(d, np.maximum(rad - K['m6_bore'] / 2, np.maximum(t_bot - 5 - t, t - 10)), 0.5)
        # hex nut pocket along a, its bottom on the plate underside (flush), 0.15 clearance
        relb = Pp - pbot; tb = relb @ a
        u_ = np.cross(a, [1.0, 0, 0]); u_ /= np.linalg.norm(u_); v_ = np.cross(a, u_)
        pu, pv = relb @ u_, relb @ v_
        ang = np.arctan2(pv, pu); hexr = (K['nut_af'] / 2 + SPOOL_NUT_C) /np.cos(((ang + np.pi / 6) % (np.pi / 3)) - np.pi / 6)
        d = _ssub(d, np.maximum(np.hypot(pu, pv) - hexr, np.maximum(-1 - tb, tb - K['nut_h'] / max(a[2], 0.5))), 0.3)
        return d
    b = (X - 34, Y - 34 + min(0, pbot[1] - Y), pz0 - 2, X + 34, Y + 34 + max(0, pbot[1] - Y), z_top + K['key_H'] + 1)
    return f, b, dict(pz0=pz0, pz1=pz1, nut_offset=float(np.hypot(pbot[0] - X, pbot[1] - Y)))


SPOOL_INFO = {}


def spool13_mesh(key, X, Y, Z, axis, tag):
    C = B.ctx(key); fs = C['f']
    dy = 34 - Y if Y < 34 else 0.0
    xs = np.linspace(X - 30, X + 30, 9)[:, None]; ys = np.linspace(Y + dy - 30, Y + dy + 30, 9)[None, :]
    zin = float((fs(xs, ys) - K['skin']).min())
    fn, b, meta = spool13_sdf(X, Y, zin, Z, axis)
    SPOOL_INFO[tag] = dict(boss_h=round(Z - meta['pz1'], 1), nut_offset=round(meta['nut_offset'], 1))
    p = os.path.join(C12, f'spool13_{tag}.stl')
    if os.path.exists(p): return trimesh.load(p), meta
    m = KT.build(fn, b, 0.5); m.export(p); return m, meta
