#!/usr/bin/env python3
"""page11 render assets: one folder per config under page11/work/sc/<cfg>/assets (meshes.b64.txt + scenes.json), so each
headless-Chrome shot loads only its own meshes (memory). Uses build11.scene() for every pose. usage: render11.py [cfg ...]"""
import base64, json, math, os, sys
import numpy as np, trimesh
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build11 as B
import kit8 as KT
K = KT.K
P = B.P
T = B.T
OUTD = os.path.abspath(os.path.join(HERE, '../../page11/work/sc'))


def deci(m, keep=0.45):
    if len(m.faces) < 20000: return m
    try:
        import fast_simplification as fs
        v, f = fs.simplify(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.int64), 1 - keep)
        return trimesh.Trimesh(v, f, process=False)
    except Exception as e:
        print('decimate failed', e); return m


class Cfg:
    def __init__(self, name):
        self.name = name; self.meshes = {}; self.insts = []

    def mesh(self, nm, m, kind):
        if nm not in self.meshes: self.meshes[nm] = (m, kind)
        return nm

    def add(self, nm, m, kind, M=None, label=None, group=None, explode=(0, 0, 0)):
        self.mesh(nm, m, kind)
        self.insts.append(P.inst(nm, M, label=label, explode=explode, group=group))

    def write(self, shots):
        d = os.path.join(OUTD, self.name, 'assets'); os.makedirs(d, exist_ok=True)
        B.write_glb(os.path.join(d, 'meshes.glb'), self.meshes)
        open(os.path.join(d, 'meshes.b64.txt'), 'w').write(base64.b64encode(open(os.path.join(d, 'meshes.glb'), 'rb').read()).decode())
        os.remove(os.path.join(d, 'meshes.glb'))
        json.dump(dict(configs={self.name: dict(title=self.name, insts=self.insts)}, shots=shots), open(os.path.join(d, 'scenes.json'), 'w'))
        print('wrote', self.name, len(self.meshes), 'meshes', sum(len(m.faces) for m, _ in self.meshes.values()), 'faces')


L = dict(runner='runner (one per side)', spool='spool', spine='back spine', key='key in the chair rail', chair='chair (existing)',
         mod='chair change: pill sockets, dovetail rail, 5.0 lock slot', seat='car seat (ESTIMATE)', car=None)


def add_chair(c, M, ghost=False, lift=(0, 0, 0), labels=True):
    for n in B.CHAIR_SET:
        nm = 'chair_' + n
        m = P.MESHES[nm]; kind = P.KIND[nm]
        if ghost: kind = 'ghost'; nm = nm + '_g'
        lab = None
        if labels and not ghost:
            lab = L['chair'] if n == 'mid_back' else (L['mod'] if n == 'base_hl8' else None)
        c.add(nm, m, kind, T(*lift) @ M, label=lab, group='chair_g' if ghost else 'chair')


def add_car(c, key, seat=True, out=False):
    C = B.ctx(key)
    if out:
        c.add(f'car_{key}_out', P.MESHES[f'car_{key}_out'], 'car', group='car')
    else:
        c.add(f'car_{key}_body', P.MESHES[f'car_{key}_body'], 'car', group='car')
    if seat:
        c.add(f'seat_{key}', P.MESHES[f'seat_{key}'], 'seat', group='seat', label=None)


def add_kit(c, items, labels=None, skip=(), explode=None, lift=None):
    labels = labels or {}
    seen = set()
    for nm, m, kind, grp in items:
        if grp in skip or nm in skip: continue
        mm = deci(m) if kind == 'part' else m
        lab = None
        if grp in labels and grp not in seen: lab = labels[grp]; seen.add(grp)
        M = None
        if lift and grp in lift: M = T(*lift[grp])
        c.add(f'{c.name}_{nm}_{len(c.insts)}', mm, kind, M, label=lab, group=grp, explode=(explode or {}).get(grp, (0, 0, 0)))


def cam(dirv, tgt, dist): return [list(map(float, dirv)), list(map(float, tgt)), float(dist)]


def find_fwd(key, theta, o_target):
    best = None
    for fwd in np.arange(0, 140, 0.5):
        M, info = B.place(key, theta, fwd)
        if info['covered'] and (best is None or abs(info['o'] - o_target) < abs(best[1]['o'] - o_target)): best = (fwd, info)
    return best[0]


LAB = dict(runner='runner', spool='spool (under the seat skin)', spine='back spine: key + layers + foot', m6='M6 (flush)')


def tape_items(M, info):
    """VHB tack pads (25 x 25 x 1.1) under the runner bellies and on the foot back (install frames)"""
    out = []
    for x in (-K['run_x'], K['run_x']):
        for y in (40.0, -60.0):
            p = B.apply(M, (x, y, -K['run_h0'] - (K['run_tail'] - y) * math.tan(math.radians(info['theta']))))
            b = trimesh.creation.box(extents=(24, 24, 1.2)); b.apply_translation((p[0], p[1], p[2] - 0.6)); out.append(('tape', b, 'tape', 'tape'))
    if info.get('seq') is not None:
        for x in (-60, 60):
            b = trimesh.creation.box(extents=(24, 1.2, 40)); b.apply_translation((x, info['wall'] + 0.6, info['z_c'])); out.append(('tape', b, 'tape', 'tape'))
    return out


def spine_hw(info, theta):
    """stack screw, tack screw, front-lock screw + slider, 6 foot screws (car frame)"""
    out = []
    if info.get('seq') is None: return out
    SM = B.stack_to_car(info)
    D = info['stack']; foot_u = D
    # stack M5 (ISO 7380) along +u from the head seat at u -6, w 0; tack 4.5 self-tapper at w -16 to the seat back + 2.5
    for w, L, nm in ((0.0, KT.SCREW_LEN[int(D)], 'stack screw M5'), (K['tack_w'], 6 + D + K['foot_t'] + 2.5 + 2, 'tack screw 4.5')):
        m = B.m_iso7380(5, L, washer=False)
        A = np.eye(4); A[:3, 0] = (0, 1, 0); A[:3, 1] = (0, 0, 1); A[:3, 2] = (-1, 0, 0); A[:3, 3] = (-6.0, 0, w)    # local z -> -u
        m.apply_transform(SM @ A); out.append((nm, m, 'screw', 'bscrew'))
    for x in (-K['foot_lobe_x'], K['foot_lobe_x']):
        for z in K['foot_screw_z']:
            m = B.m_iso7380(5, 22, washer=False); m.apply_scale((0.9, 0.9, 1))
            A = np.eye(4); A[:3, 0] = (0, 1, 0); A[:3, 1] = (0, 0, 1); A[:3, 2] = (-1, 0, 0); A[:3, 3] = (foot_u + 0.5 - 0.0, x, z)
            m.apply_transform(SM @ A); out.append(('foot screw', m, 'screw', 'fscrew'))
    return out


def build_cfgs(which):
    shots = {}
    def S(name, cfg, title, o): shots[name] = dict(cfg=cfg, title=title, o=o)
    # ---------------- hero: small seat, 0 deg, chair front 60 mm over the seat edge
    if 'hero' in which or 'lock' in which:
        fwd = find_fwd('S', 0, 60.0)
        M, info, items = B.scene('S', 0, fwd)
        items += spine_hw(info, 0)
        c = Cfg('hero'); add_car(c, 'S'); add_chair(c, M)
        add_kit(c, items, dict(runner='runner with chin (front over air)', spool='spools (under the seat skin)', spine='back spine', m6='M6 heads flush'))
        p = B.apply(M, (0, 20, 60))
        S('hero', 'hero', f'Seat in, 0°, chair front {info["o"]:.0f} mm past the seat edge (small seat)',
          dict(view='iso', camera=cam((-1.0, 1.25, 0.55), p, 1250), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 75])))
        S('lock', 'hero', 'How it locks: cut through a chair bolt (x 45)',
          dict(camera=cam((-1, 0.55, 0.18), B.apply(M, (45, -33.4, 0)), 330),
               cut=dict(groups='*', keep=['m6'], plane=[1, 0, 0, 45.0]), hide=['spine', 'bscrew', 'fscrew'], labelFilter=None))
        c.write(shots); shots = {}
        json.dump(info, open(os.path.join(OUTD, 'hero', 'info.json'), 'w'), default=float, indent=1)
    # ---------------- back spine at the 3 layer depths (Jeep, 0 deg)
    for D in (11, 22, 44):
        nm = f'spine{D}'
        if nm not in which: continue
        M, info, items = B.scene('M', 0, float(D))
        items += spine_hw(info, 0)
        c = Cfg(nm); add_car(c, 'M'); add_chair(c, M, labels=False)
        add_kit(c, items, {f'layer{D}': f'{D} mm layer', 'key': 'key (in the rail)', 'foot': 'foot (4 screws)'})
        pc = (0, info['y_kr'] - 30, info['z_c'])
        S(nm, nm, f'Back spine with the {D} mm layer (gap {info["G_top"]:.0f} mm at the key top)',
          dict(camera=cam((-0.9, 0.55, 0.45), pc, 520), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 0.0]), hide=['spool']))
        c.write(shots); shots = {}
    # ---------------- tilts (Jeep, flush back)
    for th in (10, 30):
        nm = f'tilt{th}'
        if nm not in which: continue
        M, info, items = B.scene('M', th, 0.0)
        items += spine_hw(info, th)
        c = Cfg(nm); add_car(c, 'M'); add_chair(c, M, labels=False)
        add_kit(c, items, dict(runner=f'{th}° runner (wedge + window)', spine=f'{th}° key + foot'))
        p = B.apply(M, (0, 10, 40))
        S(nm, nm, f'Tilt {th}°, chair against the seat back (Jeep)', dict(camera=cam((-1, 0.18, 0.28), p, 1150), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 40])))
        c.write(shots); shots = {}
    # ---------------- extras: rubber + zip/screw points
    if 'extras' in which:
        M, info, items = B.scene('M', 0, 44.0, rubber=True)
        items += spine_hw(info, 0)
        c = Cfg('extras'); add_car(c, 'M'); add_chair(c, M, labels=False)
        add_kit(c, items, dict(rubber='optional 3 mm rubber (60 Shore A)', foot='foot: 2 spare screw points + zip slots', runner='runner tail: zip slot'))
        S('extras_rubber', 'extras', 'Optional 3 mm rubber sheet under the runners (spool bosses stop the squeeze at 0.5 mm)',
          dict(camera=cam((-1, 0.35, -0.08), B.apply(M, (45, 40, -12)), 520), hide=['chair', 'spine', 'bscrew', 'fscrew'],
               cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 80]), explode=0))
        S('extras_foot', 'extras', 'Foot: 6 screw points (2 spare for deep stacks) + zip slots',
          dict(camera=cam((-0.25, 1, 0.25), (0, info['y_kr'] - 40, info['z_c']), 430), hide=['chair', 'runner', 'spool', 'rubber']))
        c.write(shots); shots = {}
    # ---------------- cut-down seat base in the seat-out car
    if 'cutseat' in which:
        M, info, items = B.scene('M', 0, 11.0)
        items += spine_hw(info, 0)
        c = Cfg('cutseat'); add_car(c, 'M', seat=True, out=True); add_chair(c, M, labels=False)
        add_kit(c, items, dict(runner='same runners + spools', spine='11 mm layer to the car wall'))
        S('cutseat', 'cutseat', 'Cut-down seat base (back cut off), small gap: the 11 mm layer',
          dict(camera=cam((-1.0, 1.0, 0.6), B.apply(M, (0, 30, 40)), 1250), cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 70])))
        c.write(shots); shots = {}
    # ---------------- before / after (same camera as page 10 seat-in 0)
    if 'after' in which:
        M, info, items = B.scene('M', 0, 0.0)
        items += spine_hw(info, 0)
        c = Cfg('after'); add_car(c, 'M'); add_chair(c, M, labels=False)
        add_kit(c, items, dict(runner='runners', spine='spine'))
        S('after', 'after', 'Page 11: the same seat, 0°', dict(view='iso', camera=cam((-1.05, 1.2, 0.72), B.apply(M, (0, 10, 80)), 1300),
                                                               cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 70])))
        c.write(shots); shots = {}
    # ---------------- install frames (Jeep, 0 deg, 22 mm layer)
    if 'install' in which:
        M, info, items = B.scene('M', 0, 22.0)
        hw = spine_hw(info, 0); tp = tape_items(M, info)
        up = B.apply(M, (0, 0, 1)) - B.apply(M, (0, 0, 0)); rail = -np.array(B.apply(M, (0, -0.087, -0.996))) + np.array(B.apply(M, (0, 0, 0)))
        c = Cfg('install'); add_car(c, 'M'); add_chair(c, M, labels=False)
        add_chair(c, M, ghost=True, lift=tuple(rail / np.linalg.norm(rail) * 160))
        add_kit(c, items + hw + tp, dict(runner='runner', spine='key + layer + foot', tape='VHB tack pads', spool='spool'))
        # driver bit through the front-lock slot to the tack head (x 0)
        SM = B.stack_to_car(info)
        bit = trimesh.creation.cylinder(radius=2.2, height=150, sections=20); bit.apply_translation((0, 0, 75))
        hnd = trimesh.creation.cylinder(radius=14, height=90, sections=32); hnd.apply_translation((0, 0, 150 + 45))
        A = np.eye(4); A[:3, 0] = (0, 1, 0); A[:3, 1] = (0, 0, 1); A[:3, 2] = (-1, 0, 0); A[:3, 3] = (-6.0, 0, K['tack_w'])
        for nm_, m_ in (('bit', bit), ('handle', hnd)):
            m_.apply_transform(SM @ A); c.add('drv_' + nm_, m_, 'screw' if nm_ == 'bit' else 'steel', group='driver', label='T20 bit, Ø4.5 shaft' if nm_ == 'bit' else None)
        drills = []
        for (X, Y, Z) in info['spools']:
            if Y > info['D_seat'] - 32 or Y < 8: continue
            dr = trimesh.creation.cylinder(radius=3.0, height=120, sections=20); dr.apply_translation((X, Y, Z + 20))
            c.add(f'drill_{len(drills)}', dr, 'screw', group='drill', label='pilot drill Ø6 through the runner' if not drills else None); drills.append(dr)
        base = dict(cut=dict(groups=['car', 'seat'], plane=[1, 0, 0, 70]))
        pc = B.apply(M, (0, 20, 60)); camI = cam((-1.0, 1.2, 0.62), pc, 1300)
        sec = dict(groups='*', keep=['bscrew', 'driver', 'm6'], plane=[1, 0, 0, 0.0])
        camS = cam((-1, 0.12, 0.1), (0, info['y_kr'] + 20, info['z_c']), 520)
        allh = ['driver', 'drill']
        S('i1', 'install', '1 · Bench: runners, key, layer and foot all ride on the chair; VHB pads on',
          dict(camera=camI, hide=['car', 'seat', 'spool', 'm6', 'fscrew', 'bscrew', 'chair_g'] + allh, **base))
        S('i2', 'install', '2 · Place the chair where you want it; push back until the foot touches; press',
          dict(camera=camI, hide=['spool', 'fscrew', 'm6', 'bscrew', 'chair_g'] + allh, **base))
        S('i3', 'install', '3 · Tack: a long T20 bit through the front-lock slot drives the tack screw into the seat back',
          dict(camera=camS, cut=sec, hide=['spool', 'fscrew', 'm6', 'drill', 'chair_g']))
        S('i4', 'install', '4 · Lift the chair straight up: the rail is open at the bottom, everything else stays',
          dict(camera=camI, hide=['spool', 'fscrew', 'm6', 'chair'] + allh, **base))
        S('i5', 'install', '5 · Runner stations = drill guides: pilot Ø6, then hole-saw Ø41 under each',
          dict(camera=camI, hide=['spool', 'fscrew', 'm6', 'driver', 'chair', 'chair_g', 'tape'], **base))
        S('i6', 'install', '6 · Spools in from below, 4 × M6 into them; foot screws from the front',
          dict(camera=camI, hide=['m6', 'driver', 'drill', 'chair', 'chair_g', 'tape'], **base))
        S('i7', 'install', '7 · Lower the chair over the key and onto the runner keys; 4 × M6 from the seat; front lock',
          dict(camera=camI, hide=allh + ['chair_g', 'tape'], **base))
        # chair visibility per frame is done with hide lists on groups: the real chair group is 'chair', the ghost is 'chair'
        c.write(shots); shots = {}
    # ---------------- lineup (no car, no chair)
    if 'lineup' in which:
        c = Cfg('lineup')
        x = 0.0
        def put(nm, m, dx, lab, rotz=0.0, dz=0.0, rx=0.0):
            nonlocal x
            m = deci(m.copy()); b = m.bounds
            R = trimesh.transformations.rotation_matrix(math.radians(rx), (1, 0, 0)) @ trimesh.transformations.rotation_matrix(math.radians(rotz), (0, 0, 1))
            m.apply_transform(R); b = m.bounds
            m.apply_translation((x - b[0, 0], -(b[0, 1] + b[1, 1]) / 2, -b[0, 2] + dz)); x += (b[1, 0] - b[0, 0]) + dx
            c.add('lu_' + nm, m, 'part', label=lab, group=nm)
        def put2(nm, m, at, lab, rotz=0.0):
            m = deci(m.copy())
            m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(rotz), (0, 0, 1)))
            b = m.bounds; m.apply_translation((at[0] - (b[0, 0] + b[1, 0]) / 2, at[1] - (b[0, 1] + b[1, 1]) / 2, -b[0, 2]))
            c.add('lu_' + nm, m, 'part', label=lab, group=nm)
        for i, (nm, th, o, lab) in enumerate((('r0', 0, 0, 'runner 0° (arched belly)'), ('r0c', 0, 60, '0° + chin (60 over air)'),
                                               ('r10', 10, 0, '10°'), ('r20', 20, 0, '20°'), ('r30', 30, 0, '30°'))):
            put2(nm, B.runner_mesh(th, o, 1), (110.0, i * 80.0), lab, rotz=90)
        sp, _ = B.spool_mesh('M', 0, 150, 160, 'lineup'); put2('spool', sp, (300, 20), 'spool')
        parts, _ = B.stack_meshes(10, 66, 0)
        lay = {'key': ((300, 140), 'key (10°)'), 'layer22': ((390, 140), '22'), 'layer44': ((440, 140), '44'), 'foot': ((400, 280), 'foot')}
        for nm, m, u in parts:
            put2(nm, m, lay[nm][0], lay[nm][1], rotz=90)
        l11 = B.cached('layer_11', lambda: KT.layer(11), 0.45); put2('layer11', l11, (345, 140), 'layers 11', rotz=90)
        x = 600.0
        S('lineup', 'lineup', 'The family: one plan shape, one key (pill 26×10, 20° draft, click dimple), heads flush',
          dict(camera=cam((-0.12, -1.0, 0.8), (270, 150, 20), 1000), noEdges=False))
        c.write(shots); shots = {}


if __name__ == '__main__':
    which = sys.argv[1:] or ['hero', 'lock', 'spine11', 'spine22', 'spine44', 'tilt10', 'tilt30', 'extras', 'cutseat', 'after', 'install', 'lineup']
    B.chair_parts()
    build_cfgs(which)
