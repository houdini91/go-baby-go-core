#!/usr/bin/env python3
"""page11 (hinge update, D-cm-041 + stations + extras + access): scene assets per config in page11/work/sc/<cfg>/assets.
Reuses round8/work build11 (place, cars, chair, GLB) + render11 (Cfg, add_car) read-only; meshes cached in page11/work/mesh9.
usage: render9.py cfg [cfg ...]"""
import json, math, os, shutil, sys
import numpy as np, trimesh
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit9 as K9                      # patches kit8.K (runner 20, spools -40/96, U-rail)
R8W = K9.R8W; sys.path.insert(0, R8W)
import kit8 as KT
import build11 as B
import render11 as R
import manifold3d as mf
K = KT.K; H9 = K9.H9; P = B.P; T = B.T
MC = os.path.join(HERE, 'mesh9'); os.makedirs(MC, exist_ok=True)
B.CACHE = MC
for n in ('foot',):
    if not os.path.exists(os.path.join(MC, n + '.stl')): shutil.copy(os.path.join(R8W, 'mesh_cache', n + '.stl'), MC)
KT.layer = K9.layer9                   # layers with the zip slot (cached under the same names in mesh9)
R.OUTD = os.path.join(HERE, 'sc')
STEP = H9['step']


def cachedm(name, fn, h=0.55):
    p = os.path.join(MC, name + '.stl')
    if os.path.exists(p): return trimesh.load(p)
    f, b = fn()
    m = KT.build(f, b, h); m.export(p); return m


def mirror(m):
    m = m.copy(); m.apply_transform(np.diag([-1.0, 1, 1, 1])); m.invert(); return m


def runner_mesh(theta, o0, side):
    o0 = int(round(o0))
    m = cachedm(f'r9_{theta}_{o0}', lambda: K9.runner9(theta, o0, 1)[:2], 0.5)
    return m if side > 0 else mirror(m)


def chair_side(side):
    m = cachedm('cheeks9', lambda: K9.cheeks(1), 0.45)
    return m if side > 0 else mirror(m)


def pawl_meshes(side, open_):
    fb, ff, b = K9.pawl(1, open_)
    t = 'o' if open_ else 'c'
    mb = cachedm(f'pawl_{t}', lambda: (fb, b), 0.35); mf_ = cachedm(f'flag_{t}', lambda: (ff, b), 0.3)
    return (mb, mf_) if side > 0 else (mirror(mb), mirror(mf_))


def chair_parts9():
    if 'chair_base_hl9' in P.MESHES: return
    P.load_chair()
    b = P.from_tm(P.MESHES['chair_base'])
    def cb(g=0.0):
        t = None
        for x in (-45.0, 45.0):
            c = mf.Manifold.cylinder(6.5 + g, 10.5 + g, 10.5 + g, 48).translate((x, 54.5, 15.0 - g))
            h = mf.Manifold.cylinder(30, 3.3 + g, 3.3 + g, 24).translate((x, 54.5, -2))
            w = mf.Manifold.hull(mf.Manifold.cylinder(40, 2.5 + g, 2.5 + g, 24).translate((x * 19.5 / 45, 54.5 - 3.5, -2)) +
                                 mf.Manifold.cylinder(40, 2.5 + g, 2.5 + g, 24).translate((x * 19.5 / 45, 54.5 + 3.5, -2)))
            p = c + h + w
            t = p if t is None else t + p
        return t
    tb = B.rail_tool8() + B.slot_tool8() + cb(); gb = B.rail_tool8(1.0) + B.slot_tool8(1.0) + cb(1.0)
    P.add('chair_base', b - tb, 'chair')
    P.add('chair_base_hl9', (b ^ gb) - tb, 'mod')


CHAIR_SET = ['base', 'base_hl9', 'left_arm_rest', 'right_arm_rest', 'mid_back', 'top_back', 'left_wing', 'right_wing']


def Rswing(a):
    """rear up by a about the hinge axis (chair frame y -76, z -8)"""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    Rm = np.eye(4); Rm[1, 1], Rm[1, 2], Rm[2, 1], Rm[2, 2] = c, -s, s, c
    return T(0, -76, -8) @ Rm @ T(0, 76, 8)


def pin_mesh(L=80.0):
    sh = trimesh.creation.cylinder(radius=2.85, height=L - 3, sections=20); sh.apply_translation((0, 0, (L - 3) / 2))
    hd = trimesh.creation.cylinder(radius=5.25, height=3.3, sections=28); hd.apply_translation((0, 0, -1.65))
    nt = trimesh.creation.cylinder(radius=10 / math.sqrt(3), height=7.5, sections=6); nt.apply_translation((0, 0, L - 3 - 1 - 3.75))
    return trimesh.util.concatenate([sh, hd, nt])


def along_x(m, origin):
    A = np.eye(4); A[:3, 0] = (0, 1, 0); A[:3, 1] = (0, 0, 1); A[:3, 2] = (1, 0, 0); A[:3, 3] = origin
    m = m.copy(); m.apply_transform(A); return m


def tool(L, r, handle=None, hr=14.0, kind='steel'):
    """straight tool along +z from 0: shaft L, optional handle above"""
    s = trimesh.creation.cylinder(radius=r, height=L, sections=18); s.apply_translation((0, 0, L / 2))
    out = [s]
    if handle:
        h = trimesh.creation.cylinder(radius=hr, height=handle, sections=28); h.apply_translation((0, 0, L + handle / 2)); out.append(h)
    return trimesh.util.concatenate(out)


def lkey(short=22.0, long_=75.0, r=2.0):
    a = trimesh.creation.cylinder(radius=r, height=short, sections=12); a.apply_translation((0, 0, short / 2))
    b = trimesh.creation.cylinder(radius=r, height=long_, sections=12); b.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, (1, 0, 0)))
    b.apply_translation((0, -long_ / 2, short))
    return trimesh.util.concatenate([a, b])


def scene9(key, theta, fwd, station=0, swing=0.0, latch_open=False, hold=False, spools=True, spine=True, lift=0.0):
    """chair at `fwd` (build11.place) on station `station`; runners placed for that. Returns dict of handles."""
    chair_parts9()
    M, info = B.place(key, theta, fwd)
    Mr = M @ T(0, STEP * station, 0)                  # runner frame (= chair frame at S0)
    o0 = info['o'] - STEP * station
    Mc = Mr @ T(0, -STEP * station, 0) @ Rswing(swing) @ T(0, 0, lift)
    items = []
    for s in (1, -1):
        m = runner_mesh(theta, max(o0, -40), s).copy(); m.apply_transform(Mr); items.append((f'runner{s}', m, 'part', 'runner'))
        for py in H9['pin_y']:
            pm = along_x(pin_mesh(), (H9['ear_in'][0] + 3.3, py, H9['pin_z']))
            if s < 0: pm = mirror(pm)
            pm.apply_transform(Mr); items.append(('pin', pm, 'screw', 'pin'))
        if hold:
            hm = along_x(pin_mesh(26.0), (H9['ear_out'][1] + 4.0, -76.0 - H9['hold_r'] - STEP * 0, H9['pin_z']))
            hm.apply_transform(np.diag([-1.0, 1, 1, 1]) if s > 0 else np.eye(4)); hm.apply_translation((0, 0, 0))
            hm = along_x(pin_mesh(26.0), (0, 0, 0)); hm.apply_transform(np.diag([-1.0, 1, 1, 1])); hm.invert()
            hm.apply_translation((H9['ear_out'][1] + 4.0, -76.0 - STEP * station - H9['hold_r'], H9['pin_z']))
            if s < 0: hm = mirror(hm)
            hm.apply_transform(Mr); items.append(('hold', hm, 'mark', 'hold'))
        cm = chair_side(s).copy(); cm.apply_transform(Mc); items.append(('cheeks', cm, 'mod', 'chairmod'))
        pb, pf = pawl_meshes(s, latch_open)
        pb = pb.copy(); pb.apply_transform(Mc); pf = pf.copy(); pf.apply_transform(Mc)
        items.append(('pawl', pb, 'part', 'pawl')); items.append(('flag', pf, 'mark', 'flag'))
    if spools:
        tt = math.tan(math.radians(theta)); zb = lambda y: -K['run_h0'] - (K['run_tail'] - y) * tt
        for i, x in enumerate((-K['run_x'], K['run_x'])):
            for j, ys in enumerate(K['spool_y']):
                X, Y, Z = B.apply(Mr, (x, ys, zb(ys)))
                if Y > info['D_seat'] - 32 or Y < 8: continue
                sm, _ = B.spool_mesh(key, X, Y, Z, f'{key}_{theta}_{fwd}_{station}_{i}{j}')
                items.append((f'spool{i}{j}', sm, 'part', 'spool'))
                bm = B.m_iso7380(6, 30); bm.apply_transform(Mr @ T(x, ys, -K['spot_depth'] + 1.6)); items.append(('m6s', bm, 'screw', 'm6s'))
    if spine and info['stack'] is not None and info['covered']:
        SM = B.stack_to_car(info)
        parts, seq = B.stack_meshes(theta, info['stack'], info['key_add'])
        for nm, m0, u in parts:
            m = m0.copy(); m.apply_transform(SM @ T(u, 0, 0)); items.append((nm, m, 'part', 'spine'))
        info['seq'] = seq
        items += R.spine_hw(info, theta)
    for x in (-45.0, 45.0):
        m = B.m_iso7380(6, 30); m.apply_transform(Mc @ T(x, 54.5, 15.0 + 1.6)); items.append(('lock', m, 'screw', 'lock'))
    return dict(M=M, Mr=Mr, Mc=Mc, info=info, items=items, o0=o0)


def add_chair(c, Mc, ghost=False, labels=False):
    for n in CHAIR_SET:
        nm = 'chair_' + n; m = P.MESHES[nm]; kind = P.KIND[nm]
        if ghost: kind = 'ghost'; nm = nm + '_g'
        lab = None
        if labels and not ghost and n == 'base_hl9': lab = 'chair change: hooks, skirts, latch, U-rail'
        c.add(nm, m, kind, Mc, label=lab, group='chair_g' if ghost else 'chair')


def add_items(c, items, labels=None, rename=None, M=None):
    labels = labels or {}; seen = set()
    for nm, m, kind, grp in items:
        g = (rename or {}).get(grp, grp)
        mm = R.deci(m) if kind in ('part', 'mod') else m
        lab = None
        if g in labels and g not in seen: lab = labels[g]; seen.add(g)
        c.add(f'{c.name}_{nm}_{len(c.insts)}', mm, kind, M, label=lab, group=g)


cam = R.cam
CUTSEAT = dict(groups=['car', 'seat'], plane=[1, 0, 0, 92])


def build(which):
    J = {}
    def S(shots, name, cfg, title, o): shots[name] = dict(cfg=cfg, title=title, o=o)
    if 'hero' in which:                       # small seat, 0 deg, station S2: chair front ~60 past the seat edge
        fwd = R.find_fwd('S', 0, 60.0)
        sc = scene9('S', 0, fwd, station=2)
        c = R.Cfg('hero'); R.add_car(c, 'S'); add_chair(c, sc['Mc'], labels=True)
        add_items(c, sc['items'], dict(runner='runner (station rack at the front)', pin='3 hinge pins per runner', spine='back spine in the U-rail', lock='M6 lock (one per side)'))
        sh = {}
        p = B.apply(sc['Mc'], (0, 20, 60))
        S(sh, 'hero', 'hero', f'Seat in, 0°, station S2: chair front {sc["info"]["o"]:.0f} mm past the seat edge (small seat)',
          dict(view='iso', camera=cam((-1.0, 1.25, 0.55), p, 1250), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 100])))
        pp = B.apply(sc['Mr'], (67.8, -126, -8))
        S(sh, 'hinge', 'hero', 'The hinge: the chair\'s hook cheek sits on the runner pin (cut through the outer cheek)',
          dict(camera=cam((1, -0.25, 0.12), pp, 260), cut=dict(groups='*', keep=[], plane=[-1, 0, 0, 67.8]), hide=['spine', 'bscrew', 'fscrew', 'spool', 'm6s']))
        S(sh, 'rail', 'hero', 'Back: the key stands in a plain U-rail 20×7 (no lips): it slides out as the chair swings',
          dict(camera=cam((0.05, -0.55, -1.0), (0, sc['info']['y_kr'] - 6, sc['info']['z_c'] - 30), 330),
               cut=dict(groups='*', keep=[], plane=[0, 0, -1, sc['info']['z_c'] + 8]), hide=['runner', 'spool', 'm6s', 'pin', 'fscrew', 'car', 'seat']))
        c.write(sh); J['hero'] = sc['info']
    if 'latch' in which:                      # latch closed vs open (both pawls in one config, hidden in turn)
        fwd = R.find_fwd('S', 0, 60.0)
        sc = scene9('S', 0, fwd, station=2)
        so = scene9('S', 0, fwd, station=2, latch_open=True)
        c = R.Cfg('latch'); R.add_car(c, 'S'); add_chair(c, sc['Mc'])
        add_items(c, [it for it in sc['items']], dict(pawl='latch pawl (spring)', lock='M6 lock'))
        add_items(c, [it for it in so['items'] if it[3] in ('pawl', 'flag')], dict(flag='RED = not latched'), rename=dict(pawl='pawl_o', flag='flag_o'))
        sh = {}
        pw = B.apply(sc['Mc'], (-22, 54.5, -6))
        top = B.apply(sc['Mc'], (-30, 54.5, 30))
        cutL = dict(groups='*', keep=['lock'], plane=[0, 1, 0, -float(pw[1])])
        tw = B.apply(sc['Mc'], (-19.5, 54.5, 15)); hid = ['spine', 'bscrew', 'fscrew']
        S(sh, 'latch_c', 'latch', 'Latched: the window in the seat pan shows orange (pawl home)',
          dict(camera=cam((0.15, 0.3, 1.0), tw, 130), hide=['pawl_o', 'flag_o'] + hid, cut=CUTSEAT))
        S(sh, 'latch_o', 'latch', 'Not latched: RED in the window',
          dict(camera=cam((0.15, 0.3, 1.0), tw, 130), hide=['pawl', 'flag'] + hid, cut=CUTSEAT))
        S(sh, 'latch_top', 'latch', 'Section at the lock station: pawl in the runner notch, M6 lock into its nut',
          dict(camera=cam((0.25, -1, 0.35), pw, 230), cut=cutL, hide=['pawl_o', 'flag_o', 'spool', 'm6s'] + hid))
        c.write(sh)
    if 'swing' in which:                      # Jeep, 0 deg, S0, swung to 30 deg on the hold-open pin; T20 L-key at the rear station
        sc = scene9('M', 0, 22.0, station=0, swing=30.0, hold=True, spools=False)
        c = R.Cfg('swing'); R.add_car(c, 'M'); add_chair(c, sc['Mc'])
        add_items(c, sc['items'], dict(hold='hold-open pin M5 (30°)', runner='runner (taped, stays put)', spine='spine stays (tacked)'))
        Mr = sc['Mr']
        lk = lkey(24, 80); lk.apply_transform(T(45, 96, 0.5)); lk.apply_transform(Mr); c.add('lkey', lk, 'steel', group='tool', label='T20 L-key: rear tack through the station')
        dv = tool(150, 2.0, 90, 14); dv.apply_transform(T(45, 96, 0.5)); dv.apply_transform(Mr); c.add('drv150', dv, 'steel', group='drv', label='150 mm driver + hand: ~250 upright')
        env = trimesh.creation.cylinder(radius=40, height=90, sections=40); env.apply_translation((45, 96, 150 + 45)); env.apply_transform(Mr); c.add('env150', env, 'tape', group='drv', label='hand envelope')
        sh = {}
        p = B.apply(Mr, (0, 10, 90))
        S(sh, 'acc_swing', 'swing', 'Access, worst case: straight 150 mm driver + hand at the rear station, chair at 30° (Jeep, 0° tilt)',
          dict(camera=cam((-1, 0.6, 0.35), B.apply(Mr, (45, 60, 120)), 760), cut=CUTSEAT, hide=['tool']))
        S(sh, 'swing', 'swing', 'Swing-up: rear lifts on the front hinge to 30°; the M5 pin holds it open',
          dict(camera=cam((-1, 0.2, 0.32), p, 1100), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 80]), hide=['drv', 'tool']))
        S(sh, 'a4', 'swing', '4 · Swing the rear up to 30° and push in the M5 hold-open pin',
          dict(camera=cam((-0.55, 1, 0.3), B.apply(Mr, (80, -84, -8)), 420), cut=CUTSEAT, hide=['tool', 'drv']))
        S(sh, 'a5', 'swing', '5 · Rear tacks: a 4.5 self-tapper through each rear station (T20 L-key), runner pinned to the seat',
          dict(camera=cam((-1, 0.6, 0.55), B.apply(Mr, (45, 96, 0)), 520), cut=CUTSEAT, hide=['drv', 'chair']))
        c.write(sh)
    for th in (10, 30):
        nm = f'tilt{th}'
        if nm not in which: continue
        sc = scene9('M', th, 0.0, station=0)
        c = R.Cfg(nm); R.add_car(c, 'M'); add_chair(c, sc['Mc'])
        add_items(c, sc['items'], dict(runner=f'{th}° runner (wedge)', spine=f'{th}° key + foot'))
        sh = {}
        p = B.apply(sc['Mc'], (0, 10, 40))
        S(sh, nm, nm, f'Tilt {th}°, station S0 (Jeep)', dict(camera=cam((-1, 0.18, 0.28), p, 1150), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 40])))
        if th == 30:
            S(sh, 'a10', nm, '10 · Tilt change: chair off, swap the runner pair (4 spool M6), hook on, click, lock',
              dict(camera=cam((-1, 0.5, 0.45), p, 1000), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 40]), hide=['chair', 'chairmod', 'pawl', 'flag', 'lock']))
        c.write(sh)
    if 'inst' in which:                       # Jeep 0 deg S0: placed chair + lifted ghost + tools
        sc = scene9('M', 0, 22.0, station=0)
        info = sc['info']; Mc = sc['Mc']; Mr = sc['Mr']
        c = R.Cfg('inst'); R.add_car(c, 'M'); add_chair(c, Mc)
        add_chair(c, T(0, 0, 260) @ Mc, ghost=True)
        add_items(c, sc['items'], dict(runner='runners hang on the chair', spine='key + layer + foot', spool='spool'))
        tp = R.tape_items(Mc, info); add_items(c, tp, dict(tape='carpet tape on the rubber'))
        SM = B.stack_to_car(info)
        A = np.eye(4); A[:3, 0] = (0, 1, 0); A[:3, 1] = (0, 0, 1); A[:3, 2] = (-1, 0, 0); A[:3, 3] = (-6.0, 0, K['tack_w'])
        dv = tool(150, 2.2, 90); dv.apply_transform(SM @ A); c.add('drv', dv, 'steel', group='driver', label='T20 bit 150 mm through the lock slot')
        for x in (-45.0, 45.0):
            hx = tool(100, 2.0, 90, 14); hx.apply_transform(Mc @ T(x, 54.5, 15.0)); c.add(f'hex{x}', hx, 'steel', group='hexdrv', label='4 mm hex driver' if x > 0 else None)
            env = trimesh.creation.cylinder(radius=40, height=90, sections=40); env.apply_translation((0, 0, 100 + 45)); env.apply_transform(Mc @ T(x, 54.5, 15.0))
            c.add(f'env{x}', env, 'tape', group='env', label='hand envelope Ø80' if x > 0 else None)
        for x in (-K['run_x'], K['run_x']):
            ys = K['spool_y'][0]; X, Y, Z = B.apply(Mr, (x, ys, 0))
            dr = trimesh.creation.cylinder(radius=20.5, height=60, sections=40); dr.apply_translation((X, Y, Z + 60))
            c.add(f'saw{x}', dr, 'steel', group='saw', label='hole saw Ø41 (front station)' if x > 0 else None)
        sh = {}
        base = dict(cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 92]))
        pc = B.apply(Mc, (0, 20, 60)); camI = cam((-1.0, 1.2, 0.62), pc, 1300)
        tools = ['driver', 'hexdrv', 'env', 'saw']
        S(sh, 'a1', 'inst', '1 · Bench: pins + nylocs in the runners, nuts in the slots, latch in; runners hang on the chair hooks',
          dict(camera=camI, hide=['car', 'seat', 'spool', 'm6s', 'spine', 'bscrew', 'fscrew', 'chair_g', 'lock', 'tape'] + tools))
        S(sh, 'a2', 'inst', '2 · Place the chair (runners on their tape, spine in the U-rail), push back, press',
          dict(camera=camI, hide=['spool', 'm6s', 'fscrew', 'bscrew', 'chair_g', 'lock'] + tools, **base))
        S(sh, 'a3', 'inst', '3 · Tack the spine: long T20 bit through the lock slot',
          dict(camera=cam((-1, 0.12, 0.1), (0, info['y_kr'] + 20, info['z_c']), 560), cut=dict(groups='*', keep=['bscrew', 'driver'], plane=[1, 0, 0, 0.0]),
               hide=['spool', 'm6s', 'fscrew', 'chair_g', 'lock', 'hexdrv', 'env', 'saw', 'tape']))
        S(sh, 'a6', 'inst', '6 · Lift the chair off the hooks; seat out: hole-saw on the tacks, spools in, 4 × M6; foot screws',
          dict(camera=camI, hide=['chair', 'chairmod', 'pawl', 'flag', 'lock', 'driver', 'hexdrv', 'env', 'tape'], **base))
        S(sh, 'a8', 'inst', '8 · Lock: one M6 per side from the seat, 4 mm hex',
          dict(camera=cam((-0.6, 0.9, 1.0), B.apply(Mc, (0, 54.5, 60)), 700), hide=['chair_g', 'driver', 'saw', 'env', 'tape'], **base))
        S(sh, 'acc_lock', 'inst', 'Access: straight 4 mm hex driver at the lock bolt; hand envelope Ø80 against the arm rest',
          dict(camera=cam((-0.15, 1.0, 0.35), B.apply(Mc, (45, 54.5, 90)), 520), hide=['chair_g', 'driver', 'saw', 'tape'],
               cut=dict(groups=['car', 'seat', 'chair'], plane=[0, -1, 0, float(B.apply(Mc, (0, 54.5, 0))[1]) + 0.0])))
        c.write(sh); J['inst'] = info
    if 'hook' in which:                       # chair hooked on, rear 12 deg up, latch not yet clicked (red)
        sc = scene9('M', 0, 22.0, station=0, swing=12.0, latch_open=True, spools=True)
        c = R.Cfg('hook'); R.add_car(c, 'M'); add_chair(c, sc['Mc'])
        add_items(c, sc['items'], dict(flag='red: not latched yet', pin='hook on the pin'))
        sh = {}
        p = B.apply(sc['Mr'], (0, 10, 90))
        S(sh, 'a7', 'hook', '7 · Hook the front on the pins, swing the rear down: CLICK (red flag goes)',
          dict(camera=cam((-1, 0.35, 0.4), p, 1050), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 92])))
        S(sh, 'a9', 'hook', '9 · Daily: off = 2 × M6 out, push the latch (4 mm key in the window), swing, lift. On = step 7 + 8',
          dict(camera=cam((-1, 0.9, 0.7), p, 1000), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 92])))
        c.write(sh)
    if 'extras' in which:                     # stations + extras: chair at S1, ghosts at S0 and S2
        sc = scene9('M', 0, 22.0 + STEP, station=1)
        c = R.Cfg('extras'); R.add_car(c, 'M')
        add_items(c, [it for it in sc['items'] if it[3] not in ('chairmod', 'pawl', 'flag', 'lock')],
                  dict(runner='runner: 3 stations, tail flange (zip + Ø4.5 screw)', pin='pins S0/S1/S2', spine='layers: zip slot; foot: 2 spare screws + 2 zips'))
        cm = chair_side(1).copy(); cm.apply_transform(sc['Mc']); c.add('ex_cheekR', R.deci(cm), 'mod', label='skirt: 2 strap slots', group='chairmod')
        cm = chair_side(-1).copy(); cm.apply_transform(sc['Mc']); c.add('ex_cheekL', R.deci(cm), 'mod', group='chairmod')
        for s_, lab in ((0, 'S0'), (2, 'S2')):
            Mg = sc['Mr'] @ T(0, -STEP * s_, 0)
            add_chair(c, Mg, ghost=True)
        sh = {}
        p = B.apply(sc['Mr'], (45, -40, -10))
        S(sh, 'extras', 'extras', 'Extras: zip slots (pill 8×3) and spare Ø4.5 countersunk screws, chair at S1 (ghosts: S0, S2)',
          dict(camera=cam((-0.55, 1.0, 0.55), p, 640), hide=['chair_g', 'bscrew', 'fscrew'], cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 100])))
        S(sh, 'stations', 'extras', 'Three forward positions: hook on S0, S1 or S2 (0 / 25 / 50 mm), same spools',
          dict(camera=cam((-1, 0.1, 0.25), B.apply(sc['Mr'], (0, -20, 60)), 1000), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 92]), hide=['chairmod']))
        c.write(sh)
    if 'lineup' in which:
        c = R.Cfg('lineup')
        def put2(nm, m, at, lab, rotz=0.0):
            m = R.deci(m.copy()); m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(rotz), (0, 0, 1)))
            b = m.bounds; m.apply_translation((at[0] - (b[0, 0] + b[1, 0]) / 2, at[1] - (b[0, 1] + b[1, 1]) / 2, -b[0, 2]))
            c.add('lu_' + nm, m, 'part' if nm not in ('cheeks', 'flag', 'pins') else ('mod' if nm == 'cheeks' else ('mark' if nm == 'flag' else 'screw')), label=lab, group=nm)
        for i, (nm, th, o, lab) in enumerate((('r0', 0, 10, 'runner 0° (chin, station rack)'), ('r10', 10, 10, '10°'), ('r20', 20, 10, '20°'), ('r30', 30, 10, '30°'))):
            put2(nm, runner_mesh(th, o, 1), (140.0, i * 110.0), lab, rotz=90)
        sp, _ = B.spool_mesh('M', 0, 150, 160, 'lineup'); put2('spool', sp, (370, 0), 'spool')
        parts, _ = B.stack_meshes(10, 66, 0)
        lay = {'key': ((370, 110), 'key (U tongue)'), 'layer22': ((470, 110), '22'), 'layer44': ((520, 110), '44'), 'foot': ((470, 250), 'foot')}
        for nm, m, u in parts: put2(nm, m, lay[nm][0], lay[nm][1], rotz=90)
        l11 = B.cached('layer_11', lambda: KT.layer(11), 0.45); put2('layer11', l11, (425, 110), 'layers 11', rotz=90)
        put2('cheeks', chair_side(1), (370, 360), 'chair change: hook cheeks, skirt, fin, latch housing', rotz=90)
        pb, pf = pawl_meshes(1, False); put2('pawl', pb, (520, 360), 'pawl'); put2('flag', pf, (560, 360), 'red flag')
        pm = pin_mesh(); pm.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, (0, 1, 0))); put2('pins', pm, (560, 250), 'M6×80 pin + nyloc')
        sh = {}
        S(sh, 'lineup', 'lineup', 'The family: runners 0/10/20/30°, spool, spine, the chair change, pawl + flag, pin',
          dict(camera=cam((-0.12, -1.0, 0.9), (350, 180, 20), 1150), noEdges=False))
        c.write(sh)
    if J: json.dump(J, open(os.path.join(HERE, 'scene_info9.json'), 'w'), default=float, indent=1)


if __name__ == '__main__':
    build(sys.argv[1:])
