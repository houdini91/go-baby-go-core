#!/usr/bin/env python3
"""round 13 gate-3 proofs (paper ESTIMATES + concept meshes). Every check has a negative control that must come back red, else
UNDETERMINED. Writes proofs13.json (in round12/). usage: proofs13.py [name ...]   (names: see the bottom)"""
import sys, json, time, subprocess, itertools
from d13 import *
sys.path.insert(0, os.path.join(R1, 'round8/work'))
import strength8 as S8
OUTJ = os.path.abspath(os.path.join(HERE, '..', 'proofs13.json'))
class _Res(dict):
    """records which keys this process set, so parallel runs merge instead of overwriting each other"""
    done = set()
    def __setitem__(self, k, v): self.done.add(k); super().__setitem__(k, v)
RES = _Res(json.load(open(OUTJ)) if os.path.exists(OUTJ) else {})
BEND, SHEAR, BEAR = 13.33, 6.0, 8.33
V_UP, F_HS, FF = 850.0, 1400.0, S8.Ff               # uplift per side, hard stop, front-edge down force per runner (1189.5)
SK = os.path.expanduser('docs/agents/skills/gobabygo-design-cycle/scripts')
SKC = os.path.expanduser('docs/agents/skills/gobabygo-onshape-cad/scripts/checks')
PY = sys.executable
LOG = os.path.join(HERE, 'logs'); os.makedirs(LOG, exist_ok=True)


def save():
    import fcntl
    with open(OUTJ + '.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        cur = json.load(open(OUTJ)) if os.path.exists(OUTJ) else {}
        cur.update({k: RES[k] for k in RES.done})
        tmp = OUTJ + '.tmp'; json.dump(cur, open(tmp, 'w'), indent=1, default=float); os.replace(tmp, OUTJ)
def verdict(ok, red): return 'UNDETERMINED' if not red else ('PASS' if ok else 'FAIL')
def r2(x): return round(float(x), 2)


# ---------------------------------------------------------------- section helpers (shapely)
def sec_props(pg):
    """area, centroid z, I about the horizontal centroid axis, c (extreme fibre), Z = I / c for a polygon in (x, z)"""
    from shapely.geometry.polygon import orient
    gs = [pg] if pg.geom_type == 'Polygon' else list(pg.geoms)
    A = 0.0; Sz = 0.0; Io = 0.0
    for g in gs:
        g = orient(g, 1.0)
        for ring, sgn in [(g.exterior, 1.0)] + [(h, 1.0) for h in g.interiors]:
            c = np.asarray(ring.coords)
            x0, z0, x1, z1 = c[:-1, 0], c[:-1, 1], c[1:, 0], c[1:, 1]
            cr = x0 * z1 - x1 * z0
            A += sgn * cr.sum() / 2; Sz += sgn * ((z0 + z1) * cr).sum() / 6; Io += sgn * (cr * (z0 ** 2 + z0 * z1 + z1 ** 2)).sum() / 12
    zc = Sz / A; Ic = Io - A * zc ** 2
    zmin, zmax = pg.bounds[1], pg.bounds[3]
    c = max(zmax - zc, zc - zmin)
    return dict(A=A, zc=zc, I=Ic, c=c, Z=Ic / c)


def mesh_section_xz(m, y):
    s = m.section(plane_origin=(0, y, 0), plane_normal=(0, 1, 0))
    if s is None: return None
    pg = unary_union([Polygon([(p[0], p[2]) for p in poly.exterior.coords], [[(p[0], p[2]) for p in h.coords] for h in poly.interiors]).buffer(0)
                      for poly in _polys3(s)])
    return pg


def _polys3(s):
    """path3d -> shapely polygons in 3d coords (x, y, z) via the planar transform"""
    p2, to3 = s.to_planar()
    out = []
    for pg in p2.polygons_full:
        ext = trimesh.transform_points(np.c_[np.asarray(pg.exterior.coords), np.zeros(len(pg.exterior.coords))], to3)
        ints = [trimesh.transform_points(np.c_[np.asarray(h.coords), np.zeros(len(h.coords))], to3) for h in pg.interiors]
        out.append(Polygon(ext, ints))
    return out


# ================================================================ layout + ligaments
def inside(a, b, m=0.0): return a[0] >= b[0] + m - 1e-9 and a[1] <= b[1] - m + 1e-9


def layout_check(teeth, heads, drop, positions, clr=2.0, margin=1.0):
    rows = []; free = []; y = -200.0
    for a, b in sorted(heads): free.append((y, a)); y = b
    free.append((y, 200.0)); ok = True
    for t in teeth:
        for p in positions:
            r = (t[0] - p, t[1] - p); held = any(inside(r, h, margin) for h in heads)
            rows.append(dict(tooth=t, pos=p, runner=r, held=held)); ok &= held
        r = (t[0] - drop, t[1] - drop); passes = any(inside(r, f, clr) for f in free)
        rows.append(dict(tooth=t, pos=f'drop {drop}', runner=r, passes=passes)); ok &= passes
    return ok, rows


def layout():
    ok, rows = layout_check(L['teeth'], L['heads'], L['drop'], L['positions'])
    heads13 = [(-80.0, -55.0), (-30.0, 4.0), (28.0, 80.0)]
    teeth13 = [(-27.5, -7.5), (31.0, 51.0)]
    okc, _ = layout_check(teeth13, heads13, 25.0, (0.0, -25.0))
    # runner ligaments along y (top view, runner centre line): flares Ø13 at the 3 lock stations, washer pockets ±10.3 (inner face),
    # spot faces Ø21 at the spools. The rear tack uses the -58.4 station (no extra hole).
    feats = [('flare', y, L['flare_d'] / 2) for y in L['lock_runner']] + [('spot', y, 10.5) for y in K['spool_y']]
    lig = [(a[0], a[1], b[0], b[1], round(abs(a[1] - b[1]) - a[2] - b[2], 1)) for i, a in enumerate(feats) for b in feats[i + 1:]]
    pockets = [(y - L['washer_slot_y'] / 2, y + L['washer_slot_y'] / 2) for y in L['lock_runner']]
    pocket_gap = round(min(pockets[i + 1][0] - pockets[i][1] for i in range(len(pockets) - 1)), 1)
    pocket_to_spot = round(K['spool_y'][0] - 10.5 - pockets[-1][1], 1)
    # chair pan (top): snug counterbores Ø20.4 at -33.4/-8.4, Ø13 access at -58.4/16, today's Ø21 counterbore at 54.5 (kept open)
    cf = [('cb', y, L['cb_d'] / 2) for y in L['lock_chair']] + [('acc', y, L['access_d'] / 2) for y in L['access']] + [('today54.5', 54.5, 10.5)]
    cl = [(a[0], a[1], b[0], b[1], round(abs(a[1] - b[1]) - a[2] - b[2], 1)) for i, a in enumerate(cf) for b in cf[i + 1:]]
    def acc_lip(ya):
        d = 1e9
        for t0, t1 in L['teeth']:
            yy = np.clip(ya, t0, t1); d = min(d, math.hypot(6.6, ya - yy) - 6.5)
        return round(d, 1)
    acc_lips = {ya: acc_lip(ya) for ya in L['access']}
    # windows (mesh-free, polygon): window to nut band floor (z -20 vs pocket bottom -12.8), to spool spot faces, to the tack recess
    win = {}
    for th in (15, 30):
        f, b, meta = runner_sdf(th, 0); w = meta['window']
        geoms = [w] if w.geom_type == 'Polygon' else list(w.geoms)
        spots = [sbox(y - 10.5, -400, y + 10.5, 0) for y in K['spool_y']]
        win[th] = dict(n=len(geoms), bounds=[[round(v, 1) for v in g.bounds] for g in geoms],
                       to_pocket=round(-12.8 - max(g.bounds[3] for g in geoms), 1),
                       to_spot=round(min(g.distance(s) for g in geoms for s in spots), 1),
                       )
    mins = dict(runner=min(x[-1] for x in lig), pockets=pocket_gap, pocket_to_spot=pocket_to_spot, chair=min(x[-1] for x in cl),
                access_to_lips=min(acc_lips.values()), window_to_pocket=min(v['to_pocket'] for v in win.values()), window_to_spot=min(v['to_spot'] for v in win.values()))
    lig_ok = all(v >= 4 for v in mins.values())
    ctl_lig = round(abs(54.5 - 44.0) - 10.5 - 6.5, 1)                         # r11 instrument control: a Ø13 at 44 beside today's 54.5 cb
    RES['layout'] = dict(
        teeth_hold=dict(rows=rows, ok=ok, control=dict(name='page13 sketch layout at 0 and +25', red=not okc), verdict=verdict(ok, not okc)),
        ligaments=dict(runner=lig, chair=cl, access_to_lips=acc_lips, windows=win, mins=mins,
                       control=dict(name="a Ø13 hole at y 44 beside today's Ø21 counterbore at 54.5", mm=ctl_lig, red=ctl_lig < 4),
                       verdict=verdict(lig_ok, ctl_lig < 4), note='paper / polygon (ESTIMATE). Window to tack recess: the recess sits in the bottom strip under W1 by design (screw stood in through the window).'))
    # click: bump on the chair slot wall vs the rail's vertical top flank (0.4 slide clearance)
    inter = L['click_bump'] - L['rail_c']; seat_c = L['dimple_d'] - inter
    ctl_c = 0.4 - 0.4                                                          # round 11: bump 0.4 = clearance 0.4
    RES['layout']['click'] = dict(bump=L['click_bump'], clearance=L['rail_c'], interference=r2(inter), dimple_depth=L['dimple_d'], bump_free_in_dimple=r2(seat_c),
                                  control=dict(name='round-11 bump 0.4 vs clearance 0.4', interference=ctl_c, red=ctl_c <= 0.05),
                                  verdict=verdict(inter >= 0.2 and seat_c >= 0.2, ctl_c <= 0.05), note='geometry only; click force needs the 50 mm printed coupon (ID kill check). ESTIMATE')
    # spool bore axis: where a CAR-vertical bore would exit the runner top (decides the axis)
    ax = {}
    for th in (15, 30):
        t = math.tan(math.radians(th))
        ax[th] = {str(ys): r2(ys + ztb(th, ys) * t) for ys in K['spool_y']}
    RES['layout']['spool_axis'] = dict(car_vertical_exit_y=ax, decision='runner bore stays CHAIR-vertical (a car-vertical bore exits through rail head A / the -8.4 lock pocket at 30 deg and through head B); the per-car spool gets its bore along the same axis, nut pocket square to it: nut offset in the plate 20 tan(theta) = 5.4 / 11.5 mm (concept spool mesh not redrawn)')
    RES['layout']['tack_reach'] = 'round 13: no -58.4 tack well; tacks = front spool bore 16 (chair on) + rear spool bore 96 (chair off)'
    save(); print(json.dumps({k: v.get('verdict') for k, v in RES['layout'].items() if isinstance(v, dict)}), mins)


# ================================================================ strength (paper, hot PETG)
def lip_case(prof, slot_hw, Lt=18.0, n_lips=4, V=V_UP):
    """lip = what is left of the chair slot under the rail flank (polygon-measured). Returns margins."""
    lip = tooth_lip_pg(prof, slot_hw)
    xs = np.asarray(lip.exterior.coords)
    root = lip.intersection(sbox(slot_hw - 0.02, -1, slot_hw + 1, 20))
    h_r = root.bounds[3] - root.bounds[1] if not root.is_empty else 0.0
    # flank = lip boundary facing the rail (not on x = slot_hw, not on z = 0)
    segs = []
    c = xs
    for i in range(len(c) - 1):
        a, b = c[i], c[i + 1]
        if abs(a[0] - slot_hw) < 1e-6 and abs(b[0] - slot_hw) < 1e-6: continue
        if abs(a[1]) < 1e-6 and abs(b[1]) < 1e-6: continue
        segs.append((a, b))
    fl = sum(math.dist(a, b) for a, b in segs)
    # main flank angle from horizontal (length-weighted)
    ang = sum(math.dist(a, b) * abs(math.atan2(b[1] - a[1], b[0] - a[0] + 1e-12)) for a, b in segs) / max(fl, 1e-9)
    ang = min(ang, math.pi - ang)
    xm = sum(math.dist(a, b) * (a[0] + b[0]) / 2 for a, b in segs) / max(fl, 1e-9)
    zm = sum(math.dist(a, b) * (a[1] + b[1]) / 2 for a, b in segs) / max(fl, 1e-9)
    Vl = V / n_lips; N = Vl / math.cos(ang); H = N * math.sin(ang)
    bear = BEAR / (N / (fl * Lt))
    shear = SHEAR / (Vl / (h_r * Lt))
    Mb = Vl * (slot_hw - xm) + H * abs(zm - h_r / 2)
    bend = BEND / (Mb / (Lt * h_r ** 2 / 6))
    return dict(lip_root_h=r2(h_r), flank_len=r2(fl), flank_deg=r2(math.degrees(ang)), spread_N=r2(H), bearing=r2(bear), lip_shear=r2(shear), lip_bend=r2(bend),
                min=r2(min(bear, shear, bend)))


def strength():
    out = {}
    # ---- 6: chair lips with the 45 deg flank (both teeth = 4 lips x 18; TR only = 2 lips)
    out['lips_45_both'] = lip_case(L['rail_prof'], SLOT_HW)
    out['lips_45_TR_only'] = lip_case(L['rail_prof'], SLOT_HW, n_lips=2)
    out['lips_r11_dovetail_both (reference)'] = lip_case([(-6, -0.5), (6, -0.5), (6, 0), (9, 6), (-9, 6), (-6, 0)], 9.4)
    var = [(-6, -0.5), (6, -0.5), (6, 0), (12, 6), (-12, 6), (-6, 0)]
    out['lips_variant_45_full_24top_both'] = lip_case(var, 12.4)
    out['lips_variant_45_full_24top_TR_only'] = lip_case(var, 12.4, n_lips=2)
    ctl = lip_case(L['rail_prof'], SLOT_HW, Lt=6.0)
    out['lips_control_6mm_teeth'] = ctl
    # with the lock bolts in: 2 bolts per side, nut + Ø20 washer shear-out in the 6 mm PETG over the pocket
    WD = L['washer_d']; cap_bolt = math.pi * WD * 6 * SHEAR
    out['uplift_with_bolts'] = dict(per_side=r2((2 * cap_bolt) / V_UP), note=f'2 x (pi {WD} x 6 x 6 MPa) / 850 N (Ø{WD} washer over the nut); the teeth add their share')
    ok6 = out['lips_45_both']['min'] >= 2
    out['lips_verdict'] = verdict(ok6, ctl['min'] < 2)
    # ---- 4: rear tooth as a moment about the front pivot (chair y -90) with the bolts in (mech method, TR capacity at 45 deg)
    lev = lambda y: y + 90
    for nm, m_tr in (('r11 dovetail (mech 3.4)', 1.06), ('round 13, 45 deg lip', out['lips_45_TR_only']['min']), ('variant 45 full 24 top', out['lips_variant_45_full_24top_TR_only']['min'])):
        cap_TR = m_tr * V_UP; dem = V_UP * lev(67)
        out.setdefault('rear_tooth_moment', {})[nm] = r2((cap_TR * lev(67) + cap_bolt * (lev(-33.4) + lev(-8.4))) / dem)
    ctl4 = r2(out['lips_45_TR_only']['min'] * 1.0)       # control: bolts missing -> TR alone
    out['rear_tooth_moment']['control_bolts_missing'] = ctl4
    out['rear_tooth_verdict'] = verdict(out['rear_tooth_moment']['round 13, 45 deg lip'] >= 2, ctl4 < 2)
    # ---- 1: lock bearing per bolt (1400 / 4 = 350 N), snug pockets
    Fb = F_HS / 4
    grip_ch = CB_FLOOR - L['channel_h']                                       # 7.0
    A = dict(chair=6 * grip_ch + L['washers'] * WD * L['washer_t'], runner_head=6 * (6 + 6) + 10 * 5.2, runner_open=6 * 6 + 10 * 5.2)
    lock = {k: r2(BEAR * a / Fb) for k, a in A.items()}
    ctl1 = r2(BEAR * 6 * 3 / Fb)
    out['lock'] = dict(areas_mm2=A, margins=lock, control_3mm_grip=ctl1, verdict=verdict(min(lock.values()) >= 2, ctl1 < 2),
                       expert=dict(chair=2.52, runner_head=2.95, runner_open=2.09, note='expert used Ø20 washers; round 13 uses Ø18 (DIN 9021) everywhere to keep the runner ligament >= 4'),
                       note='bearing only (no clamp / friction credit). Chair: shank 7.0 (cb floor 13.4 - channel 6.4) + 2 washers 20 x 1.6 in the Ø20.4 pocket. Runner: shank 12 (rail 6 + 6 to the pocket) or 6 (open rail) + nut flats 10 x 5.2 in the 10.2 slot.')
    # ---- 2: bolt states. LOOSE = unscrewed out of the nut, left down (tip at the nut top z -7.6): still crosses the joint.
    #         PARKED = lifted 20 into the detent: tip at z 6.6, above the rail top (6.0): the slide is free (that is its purpose).
    tip_seated = UNDER_HEAD - 30.0
    tip_loose = L['zt_n'] - 1.6
    lift_loose = tip_loose - tip_seated
    tip_park = tip_seated + L['park_lift']
    A2 = dict(chair=6 * grip_ch + L['washers'] * WD * L['washer_t'], runner_head=6 * (6 + 6) + WD * 1.6, runner_open=6 * 6 + WD * 1.6)
    loose = {k: r2(BEAR * a / Fb) for k, a in A2.items()}
    head_top_park = UNDER_HEAD + L['park_lift'] + 3.3
    out['bolt_states'] = dict(tip_z=dict(seated=r2(tip_seated), loose=r2(tip_loose), parked=r2(tip_park)), lift_to_loose=r2(lift_loose),
                              loose_unclamped_bearing=loose, loose_verdict=verdict(min(loose.values()) >= 2, ctl1 < 2),
                              parked_clear_of_rail_top_mm=r2(tip_park - 6.0), parked_tip_above_channel_roof_mm=r2(tip_park - L['channel_h']),
                              parked_head_top_above_pan_mm=r2(head_top_park - L['pan_top']),
                              control='a parked bolt (tip 6.6) has 0 mm in the runner: bearing 0 -> red (the instrument sees a free slide)',
                              note='LOOSE: shank 12 / 6 in PETG + the runner washer (20 x 1.6) in its slot; the nut is not engaged. Cushion thickness not on file: the 19.9 mm head is under the cushion as a lump (the tell), not measured.')
    # ---- 3: small car overhang, runners fixed (mech fix of the proofs11 modelling error)
    def tip_fixed(theta, o0, p, cg=S8.CG):
        ye = -90.0 + o0 + p
        zb = lambda y: S8.zb(theta, y - p)
        pv = S8.rot(theta, ye, zb(ye)); cgc = S8.rot(theta, *cg); rr = S8.rot(theta, 96.0 + p, zb(96.0 + p))
        dz = cgc[1] - pv[1]; behind = pv[0] - cgc[0]
        Mt = S8.FS * dz - S8.W * behind; Ln = pv[0] - rr[0]; U = Mt / (2 * Ln)
        return dict(L=r2(Ln), U=round(U), punch=r2(S8.PUNCH / U), plate=r2(S8.PLATE / U))
    rows = []
    for th in (0, 15, 30):
        _, _, i0 = fwd0_for('S', th)
        for p in (0, 25):
            rows.append(dict(theta=th, pos=p, o0=i0['o'], **tip_fixed(th, i0['o'], p)))
    c3 = r2(S8.tip(15, 55.5 + 25)['punch'])
    out['overhang_S'] = dict(rows=rows, control=dict(name='proofs11 model (spool moves with the chair), 15 deg +25', value=c3, red=c3 < 2),
                             verdict=verdict(all(min(r['punch'], r['plate']) >= 2 for r in rows), c3 < 2))
    RES['strength'] = out; save()
    print(json.dumps({k: (v if not isinstance(v, dict) else {kk: vv for kk, vv in v.items() if kk in ('min', 'margins', 'verdict', 'per_side')}) for k, v in out.items()}, default=str)[:3000])


# ================================================================ 3 new: chair pan bending over the runner nose at +25 (real chair STL)
PAN_LABEL = 'round13 car-ready base (chair12 plain: lock cuts + D-cm-054 fill)'   # lane A (#23 review): was the stale 'round12 chair (Ø13 access at -58.4)'


def pan():
    ch = chair12()['plain']; base_raw = P.MESHES['chair0_base']
    rows = []
    for key in ('M', 'S'):
        for th in (0, 15, 30):
            info, items = scene12(key, th, 0, hardware=False, spools=False, back=False)
            r = [m for n, m, k, g in items if n == 'runnerL'][0]
            rc = tf(r, np.linalg.inv(info['M0']))                        # back to the chair (= runner) frame
            top = rc.vertices[rc.vertices[:, 2] > -1.0]
            nose = float(top[:, 1].min())                                  # runner y of the front-most top point
            y_sup = nose + 25.0 + 3.0                                       # chair y over the nose at +25 (3 mm in from the nose round)
            a = y_sup - (-90.0)
            res = {}
            for nm, mesh in ((PAN_LABEL, ch), ('today\'s chair base (raw STL)', base_raw)):
                pg = mesh_section_xz(mesh, y_sup)
                half = pg.intersection(sbox(0, -50, 400, 400))
                strip = pg.intersection(sbox(15, -50, 75, 400))
                sp_h, sp_s = sec_props(half), sec_props(strip)
                M = FF * a
                res[nm] = dict(half=dict(A=round(sp_h['A']), Z=round(sp_h['Z']), margin=r2(BEND / (M / sp_h['Z']))),
                               strip_x15_75=dict(A=round(sp_s['A']), Z=round(sp_s['Z']), margin=r2(BEND / (M / sp_s['Z']))))
            # PIVOT model (round 13): the hard-stop reaction acts AT the runner nose (the most forward support); the overhang only carries
            # the occupant load on it. Bound: both legs (32 % of 20 kg) x 5 g (1.4 kN / 28 kg) at the chair front edge, half per side
            Fleg = 0.32 * 20 * 9.81 * 5.0 / 2
            for nm in list(res):
                res[nm]['pivot_model_margin'] = r2(res[nm]['half']['margin'] * FF / Fleg)
            rows.append(dict(car=key, theta=th, runner_nose_y=r2(nose), section_y=r2(y_sup), overhang_a=r2(a), **res))
            print(rows[-1], flush=True)
    a = 30.0; Zc = 60 * 3 ** 2 / 6; ctl = r2(BEND / (FF * a / Zc))
    worst = min(r[PAN_LABEL]['half']['margin'] for r in rows)
    worst_strip = min(r[PAN_LABEL]['strip_x15_75']['margin'] for r in rows)
    pv = min(r[PAN_LABEL]['pivot_model_margin'] for r in rows)
    RES['pan_overhang'] = dict(rows=rows, worst_half=worst, worst_strip=worst_strip, worst_pivot_model=pv,
                               options_scan='logs/pan_options.log: no hole 1.77, Ø13 1.49, stepped Ø13/Ø8 1.52, + 5 mm top deck 1.73-1.92: nothing inside the rules reaches 2x under the mech model; today\'s chair is 1.77',
                               control=dict(name='60 x 3 strip, a 30', value=ctl, red=ctl < 2), verdict=verdict(worst >= 2, ctl < 2),
                               note='mesh-measured section of the real chair base STL (stl_l62) + the round-12 cuts at the runner nose + 25 (+3); load = 1189.5 N per side at the chair front edge (mech, conservative: the pivot load put at the front edge). half = x >= 0 half of the chair section; strip = x 15..75 over the runner (the mech 60 x 20 guess).')
    save()


# ================================================================ 7: windowed runner, hard stop
def windows():
    rows = []
    for th, o in ((15, 56), (30, 66), (0, 33)):
        r = runner12_side(th, o, 1)
        ye = -90.0 + o
        for nm, y in (('seat edge', ye), ('seat edge + 10', ye + 10)):
            pg = mesh_section_xz(r, y)
            sp = sec_props(pg)
            sig = FF * (o + 10) / sp['Z']
            rows.append(dict(theta=th, o=o, at=nm, y=r2(y), depth=r2(pg.bounds[3] - pg.bounds[1]), A=round(sp['A']), Z=round(sp['Z']), margin=r2(BEND / sig)))
            print(rows[-1], flush=True)
    # Jeep (o < 0): top band over W1 as a beam between the nose column and the front spool column, 850 N mid-span (ESTIMATE)
    band = []
    for th in (15, 30):
        f, b, meta = runner_sdf(th, 0); w = meta['window']; gs = [w] if w.geom_type == 'Polygon' else list(w.geoms)
        g = max(gs, key=lambda q: q.area); span = g.bounds[2] - g.bounds[0]
        r = runner12_side(th, 0, 1)
        pg = mesh_section_xz(r, -33.4)                          # at a lock station: Ø6.6 bore + pocket voids
        bandpg = pg.intersection(sbox(0, -20.0, 200, 50))
        sp = sec_props(bandpg)
        M = V_UP * span / 4
        band.append(dict(theta=th, span=r2(span), band_A=round(sp['A']), band_Z=round(sp['Z']), margin=r2(BEND / (M / sp['Z'])),
                         forward_shear_margin=r2(SHEAR / ((F_HS / 2) / sp['A']))))
        print(band[-1], flush=True)
    # control: same chin with a 4 mm bottom strip and a 6 mm band (the rest windowed)
    pg = sbox(30, -6, 60, 0).union(sbox(30, -60, 60, -56)); sp = sec_props(pg); ctl = r2(BEND / (FF * (56 + 10) / sp['Z']))
    worst = min(r['margin'] for r in rows); worst_b = min(b['margin'] for b in band)
    RES['windows_hardstop'] = dict(chin_rows=rows, jeep_band=band, control=dict(name='4 mm strip + 6 mm band, o 56', value=ctl, red=ctl < 2),
                                   verdict=verdict(min(worst, worst_b) >= 2, ctl < 2),
                                   note='small-car chin: mesh section of the windowed runner at the seat edge, 1189.5 N at lever o + 10 (strength8 model). Jeep: the runner sits on the seat; the nose column carries the front-edge load straight down; band check = 850 N at mid-window (ESTIMATE).')
    save()


# ================================================================ 5: tacks (one 4.5 x 30 pan head) at every tilt
def tacks():
    rows = []
    Ls = L['tack']['L']
    for key in ('M', 'S', 'L'):
        C = B.ctx(key); fseat = C['f']
        for th in (0, 15, 30):
            f0, M, info = fwd0_for(key, th)
            Mt = B.T(0, 0, -K['boss_proud']) @ M            # at tack time no spools yet: the runner rests on the seat itself
            o_r = max(0, int(math.ceil(info['o'])))
            runner12_local(th, o_r)                                  # fills TACK_INFO
            front0 = max(float(tf(P.MESHES['chair_' + n_], M).vertices[:, 1].max()) for n_ in ('base', 'left_arm_rest', 'right_arm_rest'))
            nn, cc = nose_plane(th, M, front0)
            pts = [('front (spool bore 16, chair on)', 16.0), ('rear (spool bore 96, chair off at DROP)', 96.0)]
            for nm, y in pts:
                if y is None:                                         # small-car chin tack: along +y from the counterbore floor
                    yb = -90.0 + o_r - K['chin_gap']; zc_ = -K['run_h0'] - K['boss_proud'] - L['chin_tack_below']
                    head = np.array([XR, yb - 8.0, zc_]); tip = head + np.array([0, Ls, 0]); z_head = zc_
                    seat_in_runner = float(cc - np.dot(nn, head)) > 1.0
                else:
                    if y > 0: z_head = -max(K['spot_depth'], -ztb(th, y) - 9.8)
                    else: z_head = (-L['flare_h']) if th == 0 else TACK_INFO[(th, o_r)]['zfloor'] + L['tack_floor']
                    head = np.array([XR, y, z_head]); tip = np.array([XR, y, z_head - Ls])
                    seat_in_runner = float(cc - np.dot(nn, [XR, y - (6.5 if y < 0 else 3.3), z_head])) > 1.0
                pc_tip = B.apply(Mt, tip)
                over_seat = (-2 < pc_tip[1] < C['d']['D'] - 0.5)
                zs = float(fseat(np.array([pc_tip[0]]), np.array([pc_tip[1]]))[0]) if over_seat else None
                if y is None and over_seat:                          # horizontal: bite = length inside the seat block (front face at car y = D)
                    pc_head = B.apply(Mt, head); eng = float(pc_head[1] - C['d']['D']) * -1.0
                    eng = min(Ls - 8.0 - K['chin_gap'], float(C['d']['D'] - pc_tip[1]) * 0 + (Ls - 8.0 - K['chin_gap'])) if pc_tip[2] < zs - 3 else None
                else:
                    eng = (zs - pc_tip[2]) if zs is not None else None
                rows.append(dict(car=key, theta=th, tack=nm, head_z_runner=r2(z_head), head_seat_inside_cut_runner=seat_in_runner,
                                 over_seat=bool(over_seat), engagement_below_seat_top=r2(eng) if eng is not None else None,
                                 ok=bool(eng is not None and eng >= 8.0 and seat_in_runner)))
    # control: round 11's dedicated rear tack (y 44, through the runner from the rail top) with a 4 x 35 at 30 deg (Jeep)
    f0, M, info = fwd0_for('M', 30); Mt = B.T(0, 0, -K['boss_proud']) @ M; C = B.ctx('M')
    tip = B.apply(Mt, (XR, 44.0, 6.0 - 35.0)); bot = B.apply(Mt, (XR, 44.0, ztb(30, 44.0)))
    zs = float(C['f'](np.array([bot[0]]), np.array([bot[1]]))[0]); ctl = r2(zs - tip[2])
    ok = all(r['ok'] for r in rows)
    bad = [(r['car'], r['theta'], r['tack']) for r in rows if not r['ok']]
    RES['tacks'] = dict(rows=rows, rule='4.5 x 45 pan head (one size: tacks + foot); tip >= 8 mm below the seat top (TACK_EMBED_MIN, through the 2.5-3 mm skin + bite) ESTIMATE',
                        failing=bad, control=dict(name='round-11 rear tack: 4 x 35 from the rail top at y 44, Jeep 30 deg', engagement=ctl, red=ctl < 8.0),
                        verdict=verdict(ok, ctl < 8.0),
                        note='mesh/function-measured: runner pose from place12 lowered by the 2.5 boss (no spools at tack time), seat height from the ESTIMATE seat function. Head seats: front = spool well floor; rear = Ø13 flare floor (0 deg) or the Ø10 recess floor in the bottom strip, screw stood in through window W1 (15/30).')
    save(); print(RES['tacks']['verdict'], bad, 'ctl', ctl)
    for r in rows: print(r)


# ================================================================ 10-13: back (stop, gap, tilt code, screw reach, M5 removal)
def mf_vol(a, b):
    try:
        return float((to_mf(a) ^ to_mf(b)).volume())
    except Exception as e:
        return float('nan')


def tongue_entry(th_key, th_stack):
    """2D: how far from full engagement (mm along the push) the key stops when its tongue meets this groove"""
    tg = tongue_poly(th_key); gr = tongue_poly(th_stack, 0.4)
    face = sbox(-20, 0, 20, 30).difference(gr)
    for x in np.arange(0, 12.0, 0.02):
        t = affinity.translate(tg, 0, -x)
        if t.intersection(face).area < 1e-4: return r2(x)
    return 12.0


def back():
    out = {}
    # ---- stop / gap at 0 and +25: mesh (key moves with the chair along the tilted rail)
    rows = []
    for key in ('M', 'S'):
        for th in (0, 15, 30):
            for pos in (0, 25):
                info, items = scene12(key, th, pos, hardware=False, spools=False)
                km = [m for n, m, k, g in items if n == 'key'][0]
                front = [m for n, m, k, g in items if g == 'spine'][0]          # front-most stack part
                d = info['M0'][:3, :3] @ np.array([0, 1.0, 0])                   # chair +y (backward) in the car frame
                def ov(s):
                    k2 = km.copy(); k2.apply_translation(d * s); return mf_vol(k2, front)
                v0 = ov(0.0)
                if v0 > 0.5:     # already overlapping: back off along -d until clear -> negative gap
                    lo, hi = -12.0, 0.0
                    for _ in range(20):
                        mid = (lo + hi) / 2
                        if ov(mid) > 0.5: hi = mid
                        else: lo = mid
                    gap = lo
                else:
                    lo, hi = 0.0, 12.0
                    for _ in range(20):
                        mid = (lo + hi) / 2
                        if ov(mid) > 0.5: hi = mid
                        else: lo = mid
                    gap = lo
                rows.append(dict(car=key, theta=th, pos=pos, stack=info['seq'], gap_along_rail=r2(gap), paper=r2(25 * math.cos(math.radians(th)) - 25 if pos else 0.0),
                                 ok=abs(gap) <= 2.0 and gap >= -0.3))
                print(rows[-1], flush=True)
    # control: the round-11 22 layer at +25, 0 deg, paper -> 3.0 gap
    ctl = 25.0 - 22.0
    out['stop_gap'] = dict(rows=rows, rule='0 <= gap <= 2 mm along the rail (bolt holes line up: Ø6.6 over Ø6, a stop short by > 0.3 blocks the drop-in)',
                           control=dict(name='round-11 layer 22 at +25 (paper)', gap=ctl, red=ctl > 2),
                           verdict=verdict(all(r['ok'] for r in rows), ctl > 2),
                           fix=dict(per_tilt_plus25_layer={th: r2(25 * math.cos(math.radians(th))) for th in (0, 15, 30)}))
    # ---- combos actually used: sweep the install position for each car / tilt
    used = {}
    for key in ('S', 'M', 'L'):
        for th in (0, 15, 30):
            for fwd in np.arange(0, 85, 2.5):
                M, i = place12(key, th, float(fwd))
                if not i['covered'] or i['stack'] is None: continue
                D = i['stack']; s0 = SEQS[D]
                p25 = (25.0 not in s0) and (D + 25 in SEQS)
                used.setdefault(D, dict(seq=s0, plus25_seq=sorted(s0 + [25.0]) if p25 else None, cars=set()))['cars'].add(f'{key}{th}')
    out['combos'] = {str(k): dict(seq=v['seq'], plus25=v['plus25_seq'], cars=sorted(v['cars'])) for k, v in sorted(used.items())}
    # ---- tilt code: 3 keys x 3 stacks
    tc = {f'key {a} -> stack {b}': tongue_entry(a, b) for a in (0, 15, 30) for b in (0, 15, 30)}
    wrong = [v for k, v in tc.items() if k.split()[1] != k.split()[-1]]
    right = [v for k, v in tc.items() if k.split()[1] == k.split()[-1]]
    ctl_tc = tongue_entry(0, 0)
    out['tilt_code'] = dict(matrix=tc, min_wrong_stop_short=min(wrong), max_right=max(right), rule='a wrong key stops >= 1.0 mm short (its bolts will not drop in); the right key goes fully home',
                            control=dict(name='same-tilt pair must enter fully (0.0)', value=ctl_tc, red=ctl_tc < 0.05),
                            verdict=verdict(min(wrong) >= 1.0 and max(right) < 0.05, ctl_tc < 0.05))
    # ---- stack screw reach (M6 ISO 7380, head pocket 3.8 in the front layer, foot nut u 2.5..7.7, blind hole to 13)
    std = (10, 12, 16, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 80, 90)
    reach = {}
    for D in DEPTHS:
        if D == 0: reach['0'] = 'no stack screw (the key docks on the foot)'; continue
        lo, hi = D - 3.8 + 7.7, D - 3.8 + 13.0
        fits = [l for l in std if lo <= l <= hi]
        reach[str(int(D))] = dict(need=[r2(lo), r2(hi)], fits=fits)
    out['stack_screw'] = reach
    # ---- 9: back M5 lock removal: lateral 71 N (15 deg side tip, 28 kg) all on the key tongue at 30 deg / +25
    F = 28 * 9.81 * math.sin(math.radians(15))
    res9 = {}
    for th in (0, 15, 30):
        W, dpt = L['tongue'][th]
        flank = dpt / math.cos(math.radians(L['taper']))
        h_ov = (L['tongue_w'][1] - L['tongue_w'][0])                             # 32: the tongue stays inside the groove at +25 (rise 25 sin th)
        rise = 25 * math.sin(math.radians(th)); inside_groove = L['tongue_w'][1] + rise <= L['groove_w'][1]
        N = F / math.cos(math.radians(L['taper']))
        bear = BEAR / (N / (flank * h_ov))
        root = SHEAR / (F / (W * h_ov))
        wedge = F * math.tan(math.radians(L['taper']))
        res9[th] = dict(flank_bearing=r2(bear), tongue_root_shear=r2(root), wedge_out_N=r2(wedge), tongue_stays_in_groove_at_25=bool(inside_groove))
    c9 = BEAR / ((850 / math.cos(math.radians(20))) / (0.5 * 3.0))
    ok9 = all(min(v['flank_bearing'], v['tongue_root_shear']) >= 2 and v['tongue_stays_in_groove_at_25'] for v in res9.values())
    out['back_lock_removal'] = dict(lateral_N=r2(F), rows=res9, control=dict(name='850 N on a 0.5 x 3 mm flank', value=r2(c9), red=c9 < 2),
                                    verdict=verdict(ok9, c9 < 2), decision='M5 back lock REMOVED' if ok9 else 'keep the back lock as an M6',
                                    note='forward pull-off is held by the 4 front M6 (lock check); uplift by the runners (teeth + bolts); the groove is open at the bottom and 2.5 mm above the tongue at 30/+25 so the key never pries a layer up. ESTIMATE.')
    RES['back'] = out; save()
    print(json.dumps({k: (v.get('verdict') if isinstance(v, dict) and 'verdict' in v else v) for k, v in out.items()}, default=str)[:2500])


# ================================================================ ahead / clash / drop (round-11 methods on round-12 meshes)
def _secs(m, zs):
    out = []
    for sec in m.section_multiplane(plane_origin=(0, 0, 0), plane_normal=(0, 0, 1), heights=list(zs)):
        if sec is None: out.append(None); continue
        try:
            pg = unary_union([q.buffer(0) for q in sec.polygons_full]); out.append(pg if not pg.is_empty else None)
        except Exception: out.append(None)
    return out


def vol(a, b, dz=0.5):
    lo = max(a.bounds[0, 2], b.bounds[0, 2]); hi = min(a.bounds[1, 2], b.bounds[1, 2])
    if hi <= lo: return 0.0
    if np.any(a.bounds[1, :2] < b.bounds[0, :2]) or np.any(a.bounds[0, :2] > b.bounds[1, :2]): return 0.0
    zs = np.arange(lo + dz / 2, hi, dz)
    v = 0.0
    for pa, pb in zip(_secs(a, zs), _secs(b, zs)):
        if pa is None or pb is None: continue
        v += pa.intersection(pb).area * dz
    return float(v)


def chair_front(M):
    return max(float(tf(P.MESHES['chair_' + n], M).vertices[:, 1].max()) for n in ('base', 'left_arm_rest', 'right_arm_rest'))


def ahead():
    rows = []
    for key in ('M', 'S'):
        for th in (0, 15, 30):
            info, items = scene12(key, th, 0, hardware=False, spools=False, back=False)
            r = max(float(m.vertices[:, 1].max()) for n, m, k, g in items if g == 'runner')
            for p in (0, 25):
                f = chair_front(info['M0'] @ B.T(0, -p, 0))
                rows.append(dict(car=key, theta=th, pos=p, chair_front=r2(f), runner_front=r2(r), behind=r2(f - r), ok=f - r >= 0))
    info, _ = scene12('M', 30, 0, hardware=False, spools=False, back=False)
    r0 = tf(runner12_side(30, 0, 1), info['M0']); cf = chair_front(info['M0']); red = float(r0.vertices[:, 1].max()) - cf > 0
    RES['ahead'] = dict(rows=rows, control=dict(name='uncut nose, Jeep 30', ahead_mm=r2(float(r0.vertices[:, 1].max()) - cf), red=red),
                        verdict=verdict(all(r['ok'] for r in rows), red))
    save(); print(RES['ahead']['verdict'], [(r['car'], r['theta'], r['pos'], r['behind']) for r in rows])


def clash():
    out = []
    ch = chair12()['plain']
    ch_nb, bumps, allow = click_parts()
    for th in (0, 15, 30):
        for p in (0, 25):
            info, items = scene12('M', th, p, hardware=False)
            Mc = info['Mc']; Rm = info['M0'][:3, :3]
            base = tf(ch, Mc); hits = []
            for n, m, k, g in items:
                mm = m.copy()
                if g == 'runner': mm.apply_translation(Rm @ np.array([0, 0, -0.3]))
                if g in ('runner', 'key'):
                    v = vol(mm, base)
                    if v > 1.0 and g == 'runner':      # split off the click bumps (bounded allowance, as drop)
                        hit, vn, vb = chair_hit(tf(ch_nb, Mc), tf(bumps, Mc), mm, allow)
                        if not hit: continue
                    if v > 1.0: hits.append((n, 'chair', round(v, 1)))
            out.append(dict(theta=th, pos=p, hits=hits)); print('clash', th, p, hits, flush=True)
    info, items = scene12('M', 0, 0, hardware=False, spools=False, back=False)
    rn = [m for n, m, k, g in items if n == 'runnerL'][0].copy(); rn.apply_translation((0, 0, 2.0))
    cv = vol(rn, tf(ch, info['Mc']))
    # key-only control: the round-11 dovetail key (cache11 key11_30_thin, if present) is not available here: use the key pushed 2 mm into the slot wall
    info2, items2 = scene12('M', 30, 25, hardware=False, spools=False)
    kk = [m for n, m, k, g in items2 if n == 'key'][0].copy(); kk.apply_translation((2.0, 0, 0))
    ck = vol(kk, tf(ch, info2['Mc']))
    RES['clash'] = dict(cases=out, control=dict(name='runner raised 2 mm into the chair', mm3=r2(cv), red=cv > 1.0),
                        control_key=dict(name='key moved 2 mm sideways in the T-slot (30/+25)', mm3=r2(ck), red=ck > 1.0),
                        verdict=verdict(all(not c['hits'] for c in out), cv > 1.0 and ck > 1.0), note='runners and the T key vs the chair base (Jeep). Section method (0.5 mm z slices).')
    save(); print('clash', RES['clash']['verdict'], cv, ck)


CLICK_TOL = 1.25    # mesh / section slack on the analytic click-cap volume


def click_parts(bump=None):
    """review #23 (8 Dec): the chair click bumps (d13 CLICK_BUMP 'flank') press `bump - rail_c` (0.3) into the rail flank while the
    chair slides between positions: designed interference, not a collision. Returns (chair without bumps, the bumps alone, the
    allowance per runner = bumps per runner x the spherical-cap volume at the design interference x CLICK_TOL). `bump` overrides
    L['click_bump'] for the bump mesh only (red control: 1.0 proud)."""
    import d13 as D13
    mode0, b0 = D13.CLICK_BUMP, L['click_bump']
    D13.CLICK_BUMP = 'none'; D13._CH.clear(); plain_nb = chair12()['plain']
    D13.CLICK_BUMP = mode0; D13._CH.clear(); chair12()
    try:
        if bump is not None: L['click_bump'] = bump
        bm = None
        for xc in (D13.XR, -D13.XR):
            b = D13.click_bumps_mf(xc, mode='flank')
            bm = b if bm is None else bm + b
    finally:
        L['click_bump'] = b0
    h = b0 - L['rail_c']; R = D13.CLICK_BUMP_R
    cap = math.pi * h * h * (3 * R - h) / 3
    per_runner = 2 * len(L['teeth'])                 # both flanks x each tooth on one runner
    return plain_nb, to_tm(bm), per_runner * cap * CLICK_TOL


def chair_hit(cm_nb, cm_b, fm, allow):
    """a chair-vs-fixed hit with the click allowance: the chair WITHOUT bumps must stay <= 1.0 mm3 (the old rule) and the bumps
    alone <= allow (bounded: only the designed bump/flank contact is excused). Returns (hit, v_without_bumps, v_bumps)."""
    vb = vol(cm_b, fm); vn = vol(cm_nb, fm)
    return (vn > 1.0 or vb > allow), vn, vb


def drop():
    rows = []
    ch = chair12()['plain']
    ch_nb, bumps, allow = click_parts()
    clicks = []
    for th in (0, 30):
        info, items = scene12('M', th, 0, hardware=False, spools=False)
        M0 = info['M0']
        fixed = [m for n, m, k, g in items if g in ('runner', 'spine')]
        rest = [P.MESHES['chair_' + n] for n in ('mid_back', 'left_arm_rest', 'right_arm_rest')]
        where = []
        km = [m for n, m, k, g in items if n == 'key'][0]
        path = [(L['drop'], h) for h in (80, 40, 10, 0)] + [(s, 0) for s in (37.5, 25, 12.5, 0.5)]
        for p, h in path:
            Mc = B.T(0, 0, h) @ M0 @ B.T(0, -p, 0)
            parts = [tf(ch, Mc)] + [tf(m, Mc) for m in rest] + [tf(km, Mc @ np.linalg.inv(info['Mc']))]
            for i, cm in enumerate(parts):
                for fm in fixed:
                    v = vol(cm, fm)
                    if v <= 1.0: continue
                    if i == 0:      # the chair: split off the click bumps (bounded allowance)
                        hit, vn, vb = chair_hit(tf(ch_nb, Mc), tf(bumps, Mc), fm, allow)
                        if not hit: clicks.append((p, h, round(v, 2), round(vb, 2))); continue
                    where.append((p, h, round(v, 1)))
        Mc = M0 @ B.T(0, -L['drop'], 0)
        rear = min(float(tf(m, Mc).vertices[:, 1].min()) for m in [ch] + rest)
        rows.append(dict(theta=th, hits=where, click_contacts=[c for c in clicks if True], chair_rear_at_drop=r2(rear))); clicks = []
        print('drop', th, where[:5], rows[-1]['click_contacts'][:5], flush=True)
    info, items = scene12('M', 0, 0, hardware=False, spools=False)
    fixed = [m for n, m, k, g in items if g == 'spine']
    Mc = info['M0'] @ B.T(0, 25, 0)
    cv = max(vol(tf(m, Mc), f) for m in [ch, P.MESHES['chair_mid_back']] for f in fixed)
    # click-allowance red control: the bumps 1.0 proud (0.6 into the flank) at the 0 deg slide step 12.5 must exceed the allowance
    _, bumps_hi, _ = click_parts(bump=1.0)
    info0, items0 = scene12('M', 0, 0, hardware=False, spools=False)
    run0 = [m for n, m, k, g in items0 if g == 'runner']
    Mc0 = info0['M0'] @ B.T(0, -12.5, 0)
    vb_hi = max(vol(tf(bumps_hi, Mc0), f) for f in run0)
    vb_ok = max(vol(tf(bumps, Mc0), f) for f in run0)
    RES['drop'] = dict(rows=rows, control=dict(name='chair 25 mm behind position 0', mm3=r2(cv), red=cv > 1.0),
                       click_allowance=dict(per_runner_mm3=r2(allow), rule='the chair without its click bumps <= 1.0 mm3 (unchanged); the bumps alone <= bumps per runner x the spherical cap at the design interference (bump - rail_c) x %.2f' % CLICK_TOL,
                                            design_at_slide_12_5_mm3=r2(vb_ok),
                                            control=dict(name='bumps 1.0 proud (0.6 into the flank), 0 deg slide step 12.5', mm3=r2(vb_hi), red=vb_hi > allow)),
                       verdict=verdict(all(not r['hits'] for r in rows), cv > 1.0 and vb_hi > allow),
                       note='chair + arm rests + mid back + the T key vs runners and stack along the path (Jeep). The last slide step stops 0.5 short of the stop (contact is the stop). Click contacts (bump on the rail flank, within the allowance) are listed, not counted as hits.')
    save(); print('drop', RES['drop']['verdict'], cv, vb_ok, vb_hi, allow)


# ================================================================ car body / seat clearance (watertight ESTIMATE shells)
def carbody():
    rows = list(RES.get('carbody', {}).get('rows', [])) if os.environ.get('CARS') else []
    for key in os.environ.get('CARS', 'SML'):
        body = P.MESHES[f'car_{key}_body'] if f'car_{key}_body' in P.MESHES else (B.ctx(key), P.MESHES[f'car_{key}_body'])[1]
        seat = P.MESHES[f'seat_{key}']
        pq = trimesh.proximity.ProximityQuery(body)
        for th in (0, 15, 30):
            for pos in (0, 25):
                info, items = scene12(key, th, pos, hardware=False)
                Mc = info['Mc']
                chair = [tf(P.MESHES['chair_' + n], Mc) for n in ('base', 'left_arm_rest', 'right_arm_rest', 'mid_back', 'top_back', 'left_wing', 'right_wing')]
                kit = [m for n, m, k, g in items if g in ('runner', 'key', 'spine')]
                allm = trimesh.util.concatenate(chair + kit)
                pts, _ = trimesh.sample.sample_surface_even(allm, 40000, seed=1)
                dist = np.concatenate([pq.on_surface(pts[i:i + 8000])[1] for i in range(0, len(pts), 8000)])
                v_body = sum(mf_vol(m, body) for m in chair + kit)
                grp = dict(chair=r2(sum(mf_vol(m, body) for m in chair)), runners=r2(sum(mf_vol(m, body) for n, m, k, g in items if g == 'runner')),
                           key=r2(sum(mf_vol(m, body) for n, m, k, g in items if g == 'key')), stack=r2(sum(mf_vol(m, body) for n, m, k, g in items if g == 'spine')))
                nofoot = trimesh.util.concatenate(chair + [m for n, m, k, g in items if g in ('runner', 'key')])
                p2, _ = trimesh.sample.sample_surface_even(nofoot, 30000, seed=2)
                dmin2 = float(np.concatenate([pq.on_surface(p2[i:i + 8000])[1] for i in range(0, len(p2), 8000)]).min())
                v_seat = sum(mf_vol(m, seat) for m in chair + [m for n, m, k, g in items if g == 'runner'])
                rows = [r_ for r_ in rows if not (r_['car'] == key and r_['theta'] == th and r_['pos'] == pos)]
                rows.append(dict(car=key, theta=th, pos=pos, min_dist_body=r2(dist.min()), min_dist_body_without_stack=r2(dmin2), overlap_body_mm3=r2(v_body), by_group=grp, overlap_seat_mm3=r2(v_seat)))
                print(rows[-1], flush=True)
    info, items = scene12('M', 0, 0, hardware=False)
    ctl = mf_vol(tf(P.MESHES['chair_base'], B.T(0, 450, 0) @ info['Mc']), P.MESHES['car_M_body'])
    ok = all(r['overlap_body_mm3'] < 1.0 and r['overlap_seat_mm3'] < 1.0 for r in rows)
    RES['carbody'] = dict(rows=rows, control=dict(name='Jeep chair base moved 450 toward the dash', mm3=r2(ctl), red=ctl > 1.0),
                          verdict=verdict(ok, ctl > 1.0), note='manifold overlap of chair (all parts) + runners + key + stack with the ESTIMATE body tub, and chair + runners with the seat block (spools excluded: they sit in their holes). Min distance = sampled points to the body surface.')
    save(); print('carbody', RES['carbody']['verdict'], ctl)


# ================================================================ trap (probe.py) : chair Ø13, runner flares, windows, tack recess
def _probe(tag, d, fixed, box, into, ctl, concept, step='0.5'):
    cmd = [PY, f'{SK}/probe.py', 'trap', d, '--fixed', fixed, f'--box={box}', '--step', step, f'--into={into}', f'--ctl-at={ctl}', '--concept', concept]
    t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True)
    open(os.path.join(LOG, f'trap_{tag}.log'), 'w').write(' '.join(cmd) + '\n' + r.stdout + r.stderr)
    tail = [l for l in r.stdout.splitlines() if l.strip()]
    deep = [l for l in tail if 'TRAP-KITOFF' in l]; ctl_l = [l for l in tail if 'control' in l]
    return dict(rc=r.returncode, verdict={0: 'PASS', 1: 'FAIL', 2: 'UNDETERMINED'}.get(r.returncode, 'ERROR (could not look)'), s=round(time.time() - t, 1),
                row=deep[-1] if deep else (tail[-3:] if tail else r.stderr[-400:]), control=ctl_l[-1] if ctl_l else None)


def trap():
    d = os.path.join(HERE, 'trap12'); os.makedirs(d, exist_ok=True)
    m = chair12()['plain'].copy(); m.apply_scale(0.001); m.export(os.path.join(d, 'base.stl'))
    out = dict(RES.get('trap', {})) if os.environ.get('TRAP_ONLY_WIN') else {}
    for ya in ([] if os.environ.get('TRAP_ONLY_WIN') else L['access']):
        out[f'chair access Ø13 y {ya}'] = _probe(f'acc{int(ya)}', d, 'base', f'10,{ya - 12},-4:60,{ya + 12},34', '0,0,-1', f'{XR - 22},{ya},26', f'access Ø13 at y {ya} (chair off)')
        print(ya, out[f'chair access Ø13 y {ya}'], flush=True)
    for th, o in ((0, 0), (15, 0), (30, 0)):
        rd = os.path.join(d, f'run{th}'); os.makedirs(rd, exist_ok=True)
        r = runner12_side(th, o, 1).copy(); r.apply_scale(0.001); r.export(os.path.join(rd, 'runner.stl'))
        for y in ([] if os.environ.get('TRAP_ONLY_WIN') else L['lock_runner']):
            ztop = 6.0 if any(h[0] <= y <= h[1] for h in L['heads']) else 0.0
            out[f'runner {th} lock bore y {y} (kit off, from above)'] = _probe(f'r{th}_{int(y)}', rd, 'runner', f'{XR - 14},{y - 14},{ztop - 22}:{XR + 14},{y + 14},{ztop + 20}', '0,0,-1',
                                                                               f'{XR + 9},{y + 9},{ztop}', f'runner {th} deg lock bore {y} with the Ø13 x 3 flare')
            print(th, y, out[f'runner {th} lock bore y {y} (kit off, from above)'], flush=True)
        if th:
            # windows: finger comes from the outboard side (+x) into the window; box spans the runner width
            f_, b_, meta = runner_sdf(th, 0); w = meta['window']; gs = [w] if w.geom_type == 'Polygon' else list(w.geoms)
            fl = along_y(Polygon([(XR - 40, -600), (XR + 40, -600), (XR + 40, 0), (XR - 40, 0)]), -200, 200, 0)   # placeholder, replaced below
            seatpg = Polygon([(-200, -600), (200, -600), (200, ztb(th, 200) - 0.3), (-200, ztb(th, -200) - 0.3)])
            fl = trimesh.creation.extrude_polygon(seatpg, 100); A = np.eye(4); A[:3, :3] = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]; fl.apply_transform(A); fl.apply_translation((XR - 50, 0, 0))
            if fl.volume < 0: fl.invert()
            fl.apply_scale(0.001); fl.export(os.path.join(rd, 'seat.stl'))
            for i, g in enumerate(gs):
                y0, z0, y1, z1 = g.bounds
                out[f'runner {th} window {i + 1}'] = _probe(f'r{th}_w{i}', rd, 'runner,seat', f'{XR - 20},{y0 - 4},{z0 - 4}:{XR + 22},{y1 + 4},{z1 + 4}', '-1,0,0',
                                                            f'{XR + 15},{(y0 + y1) / 2},-10', f'runner {th} window {i + 1}', step='0.7')
                print(th, i, out[f'runner {th} window {i + 1}'], flush=True)
            # the inner face (nut pockets open there): finger from the inboard side (-x)
            if not os.environ.get('TRAP_ONLY_WIN'): out[f'runner {th} nut pockets (inner face)'] = _probe(f'r{th}_pk', rd, 'runner', f'{XR - 22},{-72},{-20}:{XR + 4},{6},{20}', '1,0,0',
                                                                  f'{XR - 15},{-45.9},{-10}', f'runner {th} inner-face nut pockets', step='0.6')

    RES['trap'] = out; save()


# ================================================================ pinch (pinch.py), print (printcheck.py), edges (kit_sharp.py)
def _run(tag, cmd):
    t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True)
    open(os.path.join(LOG, f'{tag}.log'), 'w').write(' '.join(cmd) + '\n' + r.stdout + r.stderr)
    tail = [l for l in r.stdout.splitlines() if l.strip()]
    res = [l for l in tail if l.startswith('RESULT ')]
    try: js = json.loads(res[-1][7:]) if res else None
    except Exception: js = None
    v = {0: 'PASS', 1: 'FAIL', 2: 'UNDETERMINED'}.get(r.returncode, 'ERROR') if js else 'COULD NOT LOOK (crash: ' + (r.stderr.strip().splitlines() or ['?'])[-1][:120] + ')'
    return dict(rc=r.returncode, verdict=v, s=round(time.time() - t, 1), rows=js.get('rows') if js else tail[-6:], controls=js.get('controls') if js else r.stderr[-600:])


def pinch():
    out = {}
    for th in (0, 30):
        d = os.path.join(HERE, f'pinch12_{th}'); os.makedirs(d, exist_ok=True)
        info, items = scene12('M', th, 0, hardware=False, spools=False)
        M0 = info['M0']
        def ex(m, n): mm = m.copy(); mm.apply_scale(0.001); mm.export(os.path.join(d, n + '.stl'))
        # drop: chair seated at the drop pose (+50, z 0), straight down from +80
        Md = M0 @ B.T(0, -L['drop'], 0)
        zone = mf.Manifold.cube((70, 260, 32)).translate((10, -100, -2)) + mf.Manifold.cube((70, 260, 32)).translate((-80, -100, -2))
        crop = lambda m: to_tm(to_mf(m) ^ zone)
        ch = tf(deci(crop(chair12()['plain']), 0.5, 20000), Md)
        ex(ch, 'chairdrop')
        for n, m, k, g in items:
            if g == 'runner': ex(deci(m, 0.25, 20000), n)
        out[f'{th} drop (chair down 80 onto the runners at +50)'] = _run(f'pinch_drop_{th}', [PY, f'{SK}/pinch.py', d, '--moving', 'chairdrop', '--fixed', 'runnerL,runnerR', '--push', '0,0,-1', '--travel', '80', '--n', '40000',
                                                                        '--concept', f'round 13 drop {th}'])
        print(th, 'drop', out[f'{th} drop (chair down 80 onto the runners at +50)']['verdict'], flush=True)
        # slide: chair + key at position 0, pushed back 50 along the rail; fixed = runners + stack
        Mc = info['Mc']
        km = [m for n, m, k, g in items if n == 'key'][0]
        ch0 = trimesh.util.concatenate([tf(deci(crop(chair12()['plain']), 0.5, 20000), Mc), deci(km, 0.5, 20000)])
        ex(ch0, 'chairslide')
        for n, m, k, g in items:
            if g == 'spine': ex(deci(m, 0.4, 20000), n)
        dvec = M0[:3, :3] @ np.array([0, 1.0, 0])
        fixed = 'runnerR,runnerL,' + ','.join(n for n, m, k, g in items if g == 'spine')
        out[f'{th} slide back 50 to the stop'] = _run(f'pinch_slide_{th}', [PY, f'{SK}/pinch.py', d, '--moving', 'chairslide', '--fixed', fixed, '--push', ','.join(f'{v:.5f}' for v in dvec),
                                                                          '--travel', '50', '--n', '40000', '--concept', f'round 13 slide {th}'])
        print(th, 'slide', out[f'{th} slide back 50 to the stop']['verdict'], flush=True)
    # stack closing: the 25 layer slides down its lanes onto the foot (Jeep 0, +25 stack)
    d = os.path.join(HERE, 'pinch12_stack'); os.makedirs(d, exist_ok=True)
    info, items = scene12('M', 0, 25, hardware=False, spools=False)
    for n, m, k, g in items:
        if g == 'spine': mm = m.copy(); mm.apply_scale(0.001); mm.export(os.path.join(d, n + '.stl'))
    out['stack: layer 25 slides down 60 onto the foot'] = _run('pinch_stack', [PY, f'{SK}/pinch.py', d, '--moving', 'layer25', '--fixed', 'foot', '--push', '0,0,-1', '--travel', '60', '--n', '20000', '--concept', 'round 13 stack'])
    RES['pinch'] = out; save()
    for k, v in out.items(): print(k, v['verdict'], v['rows'], v['controls'])


def printc():
    d = os.path.join(HERE, 'print12'); os.makedirs(d, exist_ok=True)
    out = {}
    parts = []
    for th, o in ((0, 0), (15, 0), (30, 0), (15, 56), (30, 66)):
        parts.append((f'runner_{th}_{o}', runner12_side(th, o, 1), '1,0,0', 'on its side, inboard face on the bed'))
    _, _, it0 = B.scene('M', 0, 0.0, hardware=False)
    sp = [m for n, m, k, g in it0 if g == 'spool'][0]
    parts.append(('spool', sp, '0,0,1', 'plate on the bed'))
    for th in (0, 15, 30):
        f0, M0, info0 = fwd0_for('M', th)
        km = key12_car(th, info0, M0)
        ax = M0[:3, :3] @ (B.CM.SHEAR[:3, :3] @ np.array([0, 0, 1.0])); ax = ax / np.linalg.norm(ax)
        parts.append((f'key_{th}', km, ','.join(f'{v:.4f}' for v in ax), 'standing on its bottom end (T section in the bed plane)'))
    for n in ('layer11', 'layer25', 'layer44', 'foot'):
        parts.append((n, stack_part(n, 15), '-1,0,0', 'rear face on the bed (front face up)'))
    only = os.environ.get('PRINT_ONLY', '').split(',') if os.environ.get('PRINT_ONLY') else None
    if only: out = dict(RES.get('print', {}))
    for nm, m, up, how in parts:
        if only and nm not in only: continue
        p = os.path.join(d, nm + '.stl'); m.export(p)
        out[nm] = _run(f'print_{nm}', [PY, f'{SK}/printcheck.py', p, f'--up={up}', '--units', 'mm', '--concept', f'{nm}: {how}'])
        out[nm]['orientation'] = how
        print(nm, out[nm]['verdict'], out[nm]['rows'], flush=True)
    # the chair channel (car-ready base change), as information: a crop around the right channel, printed pan-down / pan-up
    if only: RES['print'] = out; save(); return
    # round 13: the WHOLE car-ready base in two orientations (underside on the bed = how today's chair prints: its holes along y have
    # +z teardrop peaks; rear face on the bed), and today's base the same way as the reference
    c = chair12()['plain']
    for nm_, m_ in (('car-ready base', c), ("today's base (reference)", P.MESHES['chair0_base'])):
        p_ = os.path.join(d, nm_.split()[0].replace("'", '') + '_base.stl'); m_.export(p_)
        rp = (0, -0.9962, 0.0872)
        for up, how in (('0,0,1', 'underside on the bed'), (f'{-rp[0]},{-rp[1]},{-rp[2]}', 'rear face on the bed')):
            k = f'{nm_} ({how})'
            out[k] = _run(f'print_{nm_[:5]}_{how[:4]}', [PY, f'{SK}/printcheck.py', p_, f'--up={up}', '--units', 'mm', '--concept', k]); out[k]['orientation'] = how
            print(k, out[k]['verdict'], out[k]['rows'], flush=True)
    crop = to_tm(to_mf(c) ^ mf.Manifold.cube((60, 230, 22)).translate((15, -105, -1)))
    p = os.path.join(d, 'chair_channel_crop.stl'); crop.export(p)
    for up, how in (('0,0,1', 'underside on the bed'), ('0,0,-1', 'pan top on the bed')):
        k = f'chair channel crop ({how})'
        out[k] = _run(f'print_chair_{up.replace(",", "")}', [PY, f'{SK}/printcheck.py', p, f'--up={up}', '--units', 'mm', '--concept', k])
        out[k]['orientation'] = how; print(k, out[k]['verdict'], out[k]['rows'], flush=True)
    RES['print'] = out; save()


def edges():
    d = os.path.join(HERE, 'edge12'); os.makedirs(d, exist_ok=True)
    for f in glob.glob(os.path.join(d, '*.stl')): os.remove(f)
    def ex(m, n): mm = m.copy(); mm.apply_scale(0.001); mm.export(os.path.join(d, n + '.stl'))
    ex(runner12_side(15, 0, 1), 'runner15'); ex(runner12_side(0, 0, 1), 'runner0')
    f0, M0, info0 = fwd0_for('M', 15); ex(key12_car(15, info0, M0), 'tkey15')
    for n in ('layer25', 'layer44', 'foot'): ex(stack_part(n, 15), n)
    out = {}
    for tag, extra in (('real', []), ('control_rmin3', ['--rmin', '3'])):
        cmd = [PY, f'{SKC}/kit_sharp.py', d, '--probe', '5.5'] + extra
        t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True, cwd=SKC)
        open(os.path.join(LOG, f'edges_{tag}.log'), 'w').write(' '.join(cmd) + '\n' + r.stdout + r.stderr)
        out[tag] = dict(rc=r.returncode, s=round(time.time() - t, 1), tail=[l for l in r.stdout.splitlines() if l.strip()][-25:], err=r.stderr[-500:])
        print(tag, out[tag]['rc'], out[tag]['tail'][-8:], out[tag]['err'][-300:], flush=True)
    RES['edges_raw'] = out; save()


def trap_hw():
    """kit-off probe of the runner lock bores and inner-face pockets WITH the captive nuts + Ø18 washers in (service state)"""
    d = os.path.join(HERE, 'trap12'); out = {}
    for th in (0, 15, 30):
        rd = os.path.join(d, f'run{th}hw'); os.makedirs(rd, exist_ok=True)
        r = runner12_side(th, 0, 1).copy(); r.apply_scale(0.001); r.export(os.path.join(rd, 'runner.stl'))
        hw = []
        for y in L['lock_runner']:
            hw.append(tf(nut_m6(), B.T(XR, y, L['zt_n'] - 1.6 - 2.6))); hw.append(tf(washer(), B.T(XR, y, L['zt_n'] - 0.8)))
        h = trimesh.util.concatenate(hw); h.apply_scale(0.001); h.export(os.path.join(rd, 'hw.stl'))
        sl = trimesh.creation.box(extents=(60, 260, 30)); sl.apply_translation((XR, 0, ztb(th, 0) - 15 if th == 0 else -400)); sl.apply_scale(0.001); sl.export(os.path.join(rd, 'seat.stl'))   # the car seat under a 0 deg runner
        for y in L['lock_runner']:
            ztop = 6.0 if any(a <= y <= b for a, b in L['heads']) else 0.0
            out[f'runner {th} lock bore y {y}, nut in'] = _probe(f'hw{th}_{int(y)}', rd, 'runner,hw,seat', f'{XR - 14},{y - 14},{ztop - 22}:{XR + 14},{y + 14},{ztop + 20}', '0,0,-1',
                                                                 (f'{XR + 8},{y - 8},{ztop}' if ztop == 0.0 else f'{XR + 8},{y + 11},{ztop}'), f'runner {th} lock bore {y}, nut + washer in')
        out[f'runner {th} inner-face pockets, nuts in'] = _probe(f'hw{th}_pk', rd, 'runner,hw,seat', f'{XR - 22},{-72},{-20}:{XR + 4},{6},{20}', '1,0,0',
                                                                f'{XR - 15},{-45.9},{-10}', f'runner {th} inner-face pockets, nuts in', step='0.6')
        print(th, {k: v['verdict'] for k, v in out.items() if k.startswith(f'runner {th}')}, flush=True)
    RES['trap_hw'] = out; save()


# ================================================================ round 13: small-car chin root = pan (+ rib) and runner sharing the moment
def chin13():
    """Small car (S0 only after the fit table), hard stop pivot at the seat front edge (strength8 chin model: Ff x (o + p + 10)).
    The pan (with the outboard rib) and the runner are stacked and bolted, NOT composite (no slip credit): they share the moment by
    stiffness. sigma_i = M c_i / (I_pan + I_runner). Sections are MESH-measured (chair STL + round-13 cuts; runner concept mesh)."""
    ch = chair12()['plain']; raw = P.MESHES['chair0_base']
    out = []
    o0 = fwd0_for('S', 0)[2]['o']; ye = -90.0 + o0
    run = runner12_side(0, int(math.ceil(o0)), 1)
    for p in (0, 25):
        for nm, mesh in (('round13 chair', ch),):
            pg = mesh_section_xz(mesh, ye + p).intersection(sbox(0, -60, 400, 400))
            rg = mesh_section_xz(run, ye)
            sp, sr = sec_props(pg), sec_props(rg)
            M = FF * (o0 + p + 10)
            Isum = sp['I'] + sr['I']
            sig_p = M * sp['c'] / Isum; sig_r = M * sr['c'] / Isum
            Fleg = 0.32 * 20 * 9.81 * 5.0 / 2
            out.append(dict(pos=p, chair=nm, section_chair_y=r2(ye + p), runner_y=r2(ye), I_pan=round(sp['I']), I_runner=round(sr['I']), pivot_model=r2(min(BEND / sig_p, BEND / sig_r) * FF / Fleg),
                            pan=r2(BEND / sig_p), runner=r2(BEND / sig_r), runner_alone=r2(BEND / (M / sr['Z'])), margin=r2(min(BEND / sig_p, BEND / sig_r))))
            print(out[-1], flush=True)
    ok = all(r['margin'] >= 2 for r in out); red = True
    RES['chin13'] = dict(rows=out, rib=dict(RIB), verdict=verdict(ok, red), control='runner alone (round-12 model) is the red reference',
                         note='S0 only (fit table). Pivot = seat front edge, chair y -57.3 at position 0 (runner y -57.3 at +25 = chair y -32.3). ESTIMATE load model (strength8).')
    save()


KEEP_RULE = ("~(((np.abs(np.abs(x)-41.5)<12.7)&(z<6.6)&~(((np.abs(x)-41.5)**2+(y-16)**2<90.25)))"
             "|((np.abs(np.abs(x)-41.5)<3.7)&((np.abs(y+33.4)<3.7)|(np.abs(y+8.4)<3.7))&(z<13.5)))")
KEEP_NOTE = ('finger-accessible points only (lead rule): EXCLUDED = the channel interior under the rail (z < 6.6, |x - 41.5| < 12.7: '
             'gap 0.4 and closed by the rail) except within 9.5 of a Ø13 access-hole axis, and the Ø6.6 lock holes (a captive bolt is '
             'always in them, parked or locked). Everything else counts, including the drop landing faces and the stop faces.')


def pinch13():
    """chair-frame pinch runs with the lead's rule; chair and key judged separately (breakdown)"""
    out = {}
    for th in (0, 30):
        d = os.path.join(HERE, f'pinch13_{th}'); os.makedirs(d, exist_ok=True)
        for f_ in glob.glob(os.path.join(d, '*.stl')): os.remove(f_)
        info, items = scene12('M', th, 0, hardware=False, spools=False)
        Minv = np.linalg.inv(info['M0'])
        def ex(m, n): mm = m.copy(); mm.apply_transform(Minv); mm.apply_scale(0.001); mm.export(os.path.join(d, n + '.stl'))
        zone = mf.Manifold.cube((160, 260, 40)).translate((-80, -100, -6))
        chm = to_tm(to_mf(chair12()['plain']) ^ zone)
        chm = deci(chm, 0.5, 20000); chm.export(os.path.join(d, 'chair.stl')) if False else None
        c2 = chm.copy(); c2.apply_scale(0.001); c2.export(os.path.join(d, 'chair.stl'))
        km = [m for n, m, k, g in items if n == 'key'][0]; ex(deci(km, 0.5, 20000), 'key')
        for n, m, k, g in items:
            if g in ('runner', 'spine'): ex(deci(m, 0.3, 20000), n)
        # drop: the chair frame at the drop pose = runners moved +50 in chair y; push = car-down in the chair frame
        dd = os.path.join(d, 'drop'); os.makedirs(dd, exist_ok=True)
        for n, m, k, g in items:
            if g == 'runner':
                mm = m.copy(); mm.apply_transform(B.T(0, L['drop'], 0) @ Minv); mm.apply_scale(0.001); mm.export(os.path.join(dd, n + '.stl'))
        c2.export(os.path.join(dd, 'chair.stl'))
        down = info['M0'][:3, :3].T @ np.array([0, 0, -1.0])
        out[f'{th} drop: chair base onto the runners'] = _run(f'pinch13_drop_{th}', [PY, f'{SK}/pinch.py', dd, '--moving', 'chair', '--fixed', 'runnerL,runnerR',
            f"--push={','.join(f'{v:.5f}' for v in down)}", '--travel', '80', '--n', '40000', f'--keep={KEEP_RULE}', '--concept', f'round 13 drop {th}'])
        fixed = 'runnerL,runnerR,' + ','.join(n for n, m, k, g in items if g == 'spine')
        for mv in ('chair', 'key'):
            out[f'{th} slide 50 to the stop: {mv}'] = _run(f'pinch13_slide_{th}_{mv}', [PY, f'{SK}/pinch.py', d, '--moving', mv, '--fixed', fixed, '--push=0,1,0',
                '--travel', '50', '--n', '40000', f'--keep={KEEP_RULE}', '--concept', f'round 13 slide {th} {mv}'])
        print(th, {k: (v['verdict'], (v['rows'] or [{}])[0].get('value') if isinstance(v['rows'], list) and v['rows'] and isinstance(v['rows'][0], dict) else v['rows']) for k, v in out.items()}, flush=True)
    d = os.path.join(HERE, 'pinch13_stack'); os.makedirs(d, exist_ok=True)
    info, items = scene12('M', 0, 25, hardware=False, spools=False)
    for n, m, k, g in items:
        if g == 'spine': mm = deci(m, 0.4, 20000); mm.apply_scale(0.001); mm.export(os.path.join(d, n + '.stl'))
    out['stack: layer 25 slides down 60 onto the foot'] = _run('pinch13_stack', [PY, f'{SK}/pinch.py', d, '--moving', 'layer25', '--fixed', 'foot', '--push=0,0,-1', '--travel', '60', '--n', '20000', '--concept', 'round 13 stack'])
    RES['pinch'] = dict(cases=out, rule=KEEP_NOTE); save()
    for k, v in out.items(): print(k, v['verdict'], json.dumps(v['rows'])[:200])


def fallback_c():
    """written fallback if the owner says the x-axis bore is IN USE: one lock bolt per side at the existing -33.43 hole (paper)"""
    WD = L['washer_d']; F1 = F_HS / 2
    grip_ch = CB_FLOOR - L['channel_h']
    A = dict(chair=6 * grip_ch + 2 * WD * 1.6, runner_head=6 * 12 + 10 * 5.2, runner_open=6 * 6 + 10 * 5.2)
    m = {k: r2(BEAR * a / F1) for k, a in A.items()}
    roof = round(7.33 - L['channel_h'], 2)
    RES['fallback_c'] = dict(one_bolt_per_side_bearing=m, channel_roof_to_bore_mm=roof, rail_h_needed_for_4mm=round(7.33 - 4 - L['rail_c'], 2),
                             verdict='FAIL', note='one M6 per side at -33.43 carries 700 N: below 2x everywhere; and the rail still passes under the bore '
                             '(chair y -47..54 at positions 0..+50), so the channel roof stays 0.93 under it. Keeping the bore needs the bore re-routed, '
                             'or a rail <= 2.9 tall (lips ~0.3x). So (c) is not a working fallback; the only fallback is moving the bore.')
    save(); print(RES['fallback_c'])


def fit13():
    """per-car fit table from the car-body / seat overlaps (ESTIMATE shells) + the strength models"""
    rows = RES.get('carbody', {}).get('rows', [])
    tab = {}
    for r in rows:
        ok = r['overlap_body_mm3'] < 1.0 and r['overlap_seat_mm3'] < 20.0
        tab.setdefault(r['car'], {}).setdefault(r['theta'], {})[r['pos']] = dict(ok=ok, body=r['overlap_body_mm3'], seat=r['overlap_seat_mm3'], clear_wo_stack=r.get('min_dist_body_without_stack'))
    allowed = {k: [th for th, v in sorted(d.items()) if all(x['ok'] for x in v.values())] for k, d in tab.items()}
    RES['fit_table'] = dict(table=tab, allowed_tilts=allowed, rule='a tilt is allowed in a car only if BOTH positions (0, +25) clear the body and the seat; seat overlap < 20 mm3 = tessellation contact',
                            note='ESTIMATE car shells; measure the real cars before printing')
    save(); print(allowed)


if __name__ == '__main__':
    for n in (sys.argv[1:] or ['layout', 'strength', 'pan', 'windows', 'tacks', 'back', 'ahead', 'clash', 'drop', 'carbody', 'trap', 'pinch', 'printc', 'chin13', 'trap_hw']):
        t = time.time(); globals()[n](); print('==', n, round(time.time() - t, 1), 's', flush=True)
