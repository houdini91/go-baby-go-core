#!/usr/bin/env python3
"""carmount r1 page 9 (round 5b, D-cm-019): page 8 with the T-slot back key REPLACED by
  - 2 + 2 vertical slots in the chair back (car-ready base z 50-142 and mid_back z 172-262, x +-30, 5.3 wide), purple;
  - a per-angle wedge PAD that hangs on the car seat-back top by a 3 mm lip (so its thickness always matches the gap,
    at any chair height), with its own 2 slots;
  - 2 self-tapping screws from the CHILD side through chair slot + pad slot into the seat back, printed washers under the heads.
APPROXIMATE CONCEPT meshes for static renders. Reuses page8/work/build8.py (and through it build7 / page4) as a library,
read-only; writes page9/work/assets + grams9.json. Cars S and M only (memory)."""
import importlib.util, json, math, os, sys
import numpy as np
import manifold3d as mf

HERE = os.path.dirname(os.path.abspath(__file__))
R1 = os.path.abspath(os.path.join(HERE, '../..'))
spec = importlib.util.spec_from_file_location('b8', os.path.join(R1, 'page8/work/build8.py'))
B8 = importlib.util.module_from_spec(spec); spec.loader.exec_module(B8)
B7, P = B8.B7, B8.P
sys.path.insert(0, os.path.join(R1, 'round5b/work'))
import chairmod9 as C9
box, cyl, xform, T, apply, add, inst, part = P.box, P.cyl, P.xform, P.T, P.apply, P.add, P.inst, B7.part
MESHES, GRAMS = P.MESHES, B7.GRAMS
B8.OUT = os.path.join(HERE, 'assets'); B8.HERE = HERE
L_MOD = 'CHAIR CHANGE (purple): 2 + 2 vertical slots in the chair back (base and mid_back) + 4 keyed sockets underneath'
T0, DELTA = 3.0, 2.0
TMAX = {0: 25.0, 10: 25.0, 20: 35.0, 30: 35.0}
LMAX = 90.0; PAD_W = 38.0; WALL_IN = 20.0
SITES = {}                                         # tag -> [(head point, axis)] for the install pilot drills


def pad_dims(th):
    a = math.radians(th + 5); return a, min(LMAX, (TMAX[th] - T0) / math.tan(a))


# ------------------------------------------------------------------ chair: slots + sockets, no rail
def load_chair9():
    P.load_chair()
    base0, mid0 = MESHES['chair_base'], MESHES['chair_mid_back']
    add('chair0_base', base0, 'chair'); add('chair0_mid_back', mid0, 'chair')
    mods = C9.modify(P.from_tm(base0), P.from_tm(mid0))
    add('chair_base', mods['base_cr'], 'chair'); add('chair_base_hl', mods['base_hl'], 'mod')
    add('chair_mid_back', mods['mid_cr'], 'chair'); add('chair_mid_back_hl', mods['mid_hl'], 'mod')
    P.CHAIR_PARTS.extend(['base_hl', 'mid_back_hl'])


def chair_insts9(M, lab, explode=(0, 0, 230)):
    out = []
    for n in P.CHAIR_PARTS:
        label = lab(B7.L_CHAIR) if n == 'base' else (lab(L_MOD) if n == 'base_hl' else None)
        out.append(inst('chair_' + n, M, label=label, explode=explode, group='chair'))
    return out


B8.load_chair8 = load_chair9
B8.chair_insts = chair_insts9


# ------------------------------------------------------------------ back: hanging wedge pad + 2 screws from the front
def loc(x, d, s):                     # chair-frame point from (x, depth into the chair from the rear plane, height)
    return np.array([x, 110 + 0.0875 * s - d, s])


def hull_loc(pts, M=None):
    g = mf.Manifold.hull_points(np.array([loc(*p) for p in pts], float))
    return g if M is None else xform(g, M)


def in_slot(s, m=4.0):
    return any(z0 + m <= s <= z1 - m for z0, z1 in (C9.SLOT['base'], C9.SLOT['mid']))


def back_extra9(M, rim, wall):
    return DELTA


def back_kit9(M, th, rim, wall, tag, labels=True):
    out = []
    R3 = M[:3, :3]; n = R3 @ np.array([0, 1.0, -0.0875]); n /= np.linalg.norm(n)       # chair rear normal, car frame
    def gap(s):
        p = apply(M, loc(30.0, 0, s)); return (p[1] - wall) / (-n[1]), p[2]
    sr = B7.rim_s(M, rim)
    s_top = None
    for s in np.arange(20.0, sr + 0.01, 1.0):
        g, z = gap(s)
        if z > rim: break
        if g < T0: break
        s_top = float(s)
    s_top = s_top if s_top is not None else sr
    a, L = pad_dims(th); s0 = s_top - L
    t = lambda s: T0 + (s_top - s) * math.tan(a)
    # pad body (wedge) + 2 slots + lip over the seat-back top (lip in car frame)
    pad = hull_loc([(x, -0.2, s) for x in (-PAD_W, PAD_W) for s in (s0, s_top)] + [(x, -t(s), s) for x in (-PAD_W, PAD_W) for s in (s0, s_top)], M)
    for sx in (-30.0, 30.0):
        sl = hull_loc([(sx + dx, d, s) for dx in (-3, 3) for d in (1, -t(s0) - 2) for s in (s0 + 8, s_top - 8)], M)
        pad = pad - sl
    pt = apply(M, loc(0, -0.2, s_top)); yb = wall
    lip = box(-PAD_W, PAD_W, yb - 10.0, pt[1], rim, rim + 3.0)
    pad = pad + lip
    pn = part(f'bpad_{tag}', pad, f'back pad {th}°')
    gw = GRAMS[f'back pad {th}°'][-1]
    out.append(inst(pn, label=(f'PETG printed: back pad for {"no tilt" if th == 0 else f"{th}°"} ({gw:.0f} g, one per angle): hangs on the seat-back top by its lip; wedge {th + 5}°, its own 2 slots' if labels else None),
                    explode=(0, -70, 0), group='bwedge'))
    # screw sites: highest s in a chair slot AND in the pad's slots, landing >= 10 below the rim
    site = None
    for s in np.arange(s_top - 8, s0 + 8 - 0.01, -1.0):
        if in_slot(s) and gap(s)[1] <= rim - 10:
            site = float(s); break
    meta = dict(rim_s=round(sr), s_top=round(s_top), pad_len=round(L), pad_g=gw)
    if site is None:
        meta['site'] = None; return out, meta
    tt = t(site); Ls = int(5 * math.ceil((2 + WALL_IN + tt + 2.5 + 3) / 5))
    for i, sx in enumerate((-30.0, 30.0)):
        head = apply(M, loc(sx, WALL_IN + 2.0, site)); SITES.setdefault(tag, []).append((head, n))
        sg = P.screw(Ls, d=4.5, head_d=8.5, head_h=3.0)
        out.append(inst(add(f'st_{tag}_{i}', P.place_axis(sg, tuple(head), tuple(n)), 'screw'),
                        label=(f'STEEL (stock): 2 self-tapping / wood screws 4.5×{Ls}, driven from the child side through chair slot + pad into the seat back' if (i == 0 and labels) else None),
                        explode=(0, 120, 0), group='bscrew'))
        w = hull_loc([(sx + dx, d, site + dz) for dx in (-8, 8) for d in (WALL_IN, WALL_IN + 2.0) for dz in (-12, 12)], M) - \
            xform(mf.Manifold.hull_points(np.array([loc(sx + dx, d, site) for dx in (-2.4, 2.4) for d in (WALL_IN - 1, WALL_IN + 3) for _ in (0,)] +
                                                    [loc(sx, d, site + dz) for d in (WALL_IN - 1, WALL_IN + 3) for dz in (-2.4, 2.4)], float)), M)
        wn = part(f'bw_{tag}_{i}', w, 'slot washer')
        out.append(inst(wn, label=('PETG printed: 2 slot washers (16 × 24 × 2, rounded) under the heads, child side, under the back cushion' if (i == 1 and labels) else None),
                        explode=(0, 90, 0), group='bwasher'))
    meta.update(site=round(site), pad_t=round(tt, 1), screw=Ls)
    return out, meta


B7.back_kit = back_kit9
B7.back_extra = back_extra9


# ------------------------------------------------------------------ install (lead's order, with the hanging pad)
def install9(C, A, MA):
    out = {}
    grp = lambda gs: [i for i in A if i['group'] in gs]
    base = grp(('car', 'seat'))
    f = C['f']; loop = None
    fp = [apply(MA, (x, y, 0)) for x, y in [(-165, -90), (165, -90), (152, 60), (80, 110), (-80, 110), (-152, 60)]]
    for a_, b_ in zip(fp, fp[1:] + fp[:1]):
        for t_ in np.linspace(0, 1, 30)[:-1]:
            p = a_ + (b_ - a_) * t_; q = a_ + (b_ - a_) * (t_ + 1 / 29)
            zp, zq = float(f(p[0], p[1])) + 0.4, float(f(q[0], q[1])) + 0.4
            c = mf.Manifold.hull_points(np.array([(p[0], p[1], zp), (p[0], p[1], zp + 1.2), (q[0], q[1], zq), (q[0], q[1], zq + 1.2), (p[0] + 1.5, p[1] + 1.5, zp), (q[0] + 1.5, q[1] + 1.5, zq)], float))
            loop = c if loop is None else loop + c
    add('mark9', loop, 'mark'); mark = [inst('mark9', label='pen line round the chair (marker)')]
    add('drill9', P.screw(90, d=6.5, head_d=10, head_h=40), 'mark')
    drills = [inst('drill9', MA @ T(hx, hy, P.CB_FLOOR + 40), label=('drill Ø6.5 down through the chair\'s own 4 holes (chair = jig)' if i == 1 else None)) for i, (hx, hy) in enumerate(B7.HOLES)]
    # pilot drill through each chair slot at the screw site (from the child side)
    pil = []
    tag = [k for k in SITES if k.startswith(C['key'] + '_0_k')]
    if tag:
        for k, (head, n) in enumerate(SITES[tag[0]]):
            g = P.place_axis(P.screw(160, d=3.2, head_d=12, head_h=60), tuple(head - n * 125.0), tuple(n))
            nm = add(f'pilot9_{k}', g, 'mark')
            pil.append(inst(nm, label=('drill Ø3.2 pilot from the front, through the slot and the pad\'s slot into the seat back' if k == 0 else None)))
    steps = [
        ('1 Hang the back pad for your angle on the seat-back top (centred). Put the whole chair in on its corner pads and push it back against the pad. Any height: the pad sits where the seat back is',
         base + grp(('chair', 'pad', 'bwedge'))),
        ('2 Draw round the chair and drill down through its own 4 holes (the chair is the drill guide). Lift the chair out, hole-saw Ø40 at the marks, fit the 4 spools, refit the car seat',
         base + grp(('chair', 'pad', 'bwedge')) + mark + drills),
        ('3 Chair back in, against the pad: the spool keys drop into the sockets; 4 × M6 down into the spools. Back cushion off: from the front, drill a 3.2 pilot through each slot where it meets the pad',
         base + grp(('chair', 'pad', 'bwedge', 'spool', 'nut', 'm6')) + pil),
        ('4 Drive the 2 screws with their printed washers, from the child side. Back cushion on: it covers the heads. To take the chair out: cushion off, 2 screws out, 4 M6 out',
         base + grp(('chair', 'pad', 'bwedge', 'bscrew', 'bwasher', 'spool', 'nut', 'm6'))),
    ]
    for i, (txt, L) in enumerate(steps):
        out[f'e_M_{i + 1}'] = dict(scene='e', car='M', step=i + 1, insts=[dict(x, explode=[0, 0, 0]) for x in L], title=txt)
    return out


B7.install = install9


# ------------------------------------------------------------------ chair-only views (rear: slots; below: sockets, no rail)
def chair_views9():
    lab = lambda t: t
    after = chair_insts9(np.eye(4), lab, explode=(0, 0, 0))
    before = [inst(('chair0_base' if n == 'base' else ('chair0_mid_back' if n == 'mid_back' else 'chair_' + n)), np.eye(4), group='chair',
                   label=('CHAIR (light): today\'s base and mid_back, unchanged' if n == 'base' else None)) for n in P.CHAIR_PARTS if not n.endswith('_hl')]
    sk = None
    for hx, hy in C9.HOLES:
        g = C9.key_sock(hx, hy) - cyl(3.3, -1, 5, hx, hy, seg=16)
        sk = g if sk is None else sk + g
    add('demo_skeys', sk, 'part')
    return {'r_before': dict(scene='r', insts=before, title='Before: today\'s chair from behind'),
            'r_after': dict(scene='r', insts=after, title='After: 2 + 2 vertical slots in the chair back (purple), base and mid_back, nothing sticks out'),
            'u_before': dict(scene='u', insts=before, title='Before: today\'s chair from below (4 plain M6 holes)'),
            'u_after': dict(scene='u', insts=after, title='After: the car-ready base from below: 4 keyed sockets round the same M6 holes (purple)'),
            'u_keys': dict(scene='u', insts=after + [inst('demo_skeys', np.eye(4) @ T(0, 0, -30), label='PETG printed: the 4 keys (on the spools, strips or clips), shown alone', group='spool')],
                           title='The keys that drop into the sockets (shown 30 mm below the chair)')}


B8.chair_views = chair_views9


def main():
    load_chair9()
    P.CARS.pop('L', None)
    configs = {}; facts = {}
    P.add('nut_m6', P.nut(), 'screw')
    configs.update(chair_views9())
    for key, (cid, title) in P.CARS.items():
        B7.CUR[0] = key
        C = B7.ctx_for(key, cid, title)
        facts[key] = dict(title=title, cid=cid, sh=round(C['sh'], 1), z0=round(C['z0'], 1), D=round(C['d']['D']), W=round(C['d']['W']),
                          ol=round(C['d']['ol']), rim=round(C['rim']), wall_in=round(C['wall_in'], 1), wall_out=round(C['wall_out'], 1))
        A, MA, m = B7.seat_in(C, 0); configs[f'a_{key}'] = dict(scene='a', car=key, insts=A, title=f'No tilt, seat in — {title}'); facts[key]['a'] = m
        for th in (10, 30):
            A, _, m = B7.seat_in(C, th)
            configs[f'c_{key}_{th}'] = dict(scene='c', car=key, angle=th, insts=A, fits=m['fits'], overhang=m['overhang'],
                                            title=f'Tilt {th}° on 2 keyed strips, seat in — {title}' + ('' if m['fits'] else f': DOES NOT FIT (chair {m["overhang"]:.0f} mm over the seat front)'))
            facts[key][f'c{th}'] = m
        if key != 'M': continue
        B, _, m = B7.seat_out(C, 0); configs[f'b_{key}'] = dict(scene='b', car=key, insts=B, title=f'No tilt, seat out — {title}'); facts[key]['b'] = m
        for th in (10, 30):
            B, _, m = B7.seat_out(C, th)
            configs[f'b_{key}_{th}'] = dict(scene='b', car=key, angle=th, insts=B, fits=m['fits'],
                                            title=f'Tilt {th}° on keyed strips, seat out — {title}' + ('' if m['fits'] else ': DOES NOT FIT (past the front shoe)'))
            facts[key][f'b{th}'] = m
        for th in (0, 10, 30):
            A, MK, m = B7.seat_in(C, th, back=True)
            configs[f'kA_{key}_{th}'] = dict(scene='k', car=key, angle=th, insts=A, title=f'Back pad + 2 screws, seat in, {"no tilt" if th == 0 else f"{th}° tilt"} — {title}')
            facts[key][f'kA{th}'] = m
            if th == 0: configs.update(install9(C, A, MK))
        for th in (0, 30):
            B, _, m = B7.seat_out(C, th, back=True)
            configs[f'kB_{key}_{th}'] = dict(scene='k', car=key, angle=th, insts=B, title=f'Back pad + 2 screws, seat out, {"no tilt" if th == 0 else f"{th}° tilt"} — {title}')
            facts[key][f'kB{th}'] = m
    print('EMPTY', [n for n, t in MESHES.items() if len(t.faces) == 0])
    import base64
    os.makedirs(B8.OUT, exist_ok=True)
    P.write_glb(os.path.join(B8.OUT, 'meshes.glb'), MESHES)
    raw = open(os.path.join(B8.OUT, 'meshes.glb'), 'rb').read()
    open(os.path.join(B8.OUT, 'meshes.b64.txt'), 'w').write(base64.b64encode(raw).decode())
    os.remove(os.path.join(B8.OUT, 'meshes.glb'))
    json.dump(dict(configs=configs, facts=facts, kinds=P.KIND), open(os.path.join(B8.OUT, 'scenes.json'), 'w'), separators=(',', ':'))
    GK = {k: {l: v for l, v in g.items()} for k, g in B7.GK.items()}
    json.dump(dict(grams_by_car=GK, facts=facts), open(os.path.join(HERE, 'grams9.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in facts['M'].items() if k.startswith('k')}, indent=0))
    print({k: v for k, v in GK['M'].items() if 'pad' in k or 'washer' in k})
    print('meshes', len(MESHES), 'tris', sum(len(t.faces) for t in MESHES.values()))


if __name__ == '__main__':
    main()
