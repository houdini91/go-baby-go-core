#!/usr/bin/env python3
"""carmount r1 page 8 (round 5, D-cm-018): the INTEGRATED basic design. APPROXIMATE CONCEPT meshes for static renders.
Reuses page7/work/build7.py (and through it page4/work/build.py) as a library and changes only what round 5 changes:
  - the chair's BASE becomes the "car-ready base" (round5/work/chairmod.py): a T-slot back rail (z 0..146, open at the
    bottom) + 4 keyed sockets round the M6 holes. The changed chair surfaces are a separate 1 mm lining, kind 'mod' (purple).
  - NO back plate, no back M5s: the per-angle back wedge carries a T key that slides up into the rail.
  - spools and tilt strips get a key into the sockets; seat-out links become 4 small clips (keys into the sockets).
Writes work/assets/{meshes.b64.txt, scenes.json}, work/grams8.json. Cars: S and M only (memory)."""
import base64, importlib.util, json, math, os, sys
import numpy as np
import manifold3d as mf

HERE = os.path.dirname(os.path.abspath(__file__))
R1 = os.path.abspath(os.path.join(HERE, '../..'))
spec = importlib.util.spec_from_file_location('b7', os.path.join(R1, 'page7/work/build7.py'))
B7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(B7)
sys.path.insert(0, os.path.join(R1, 'round5/work'))
import chairmod as CM
P = B7.P
box, cyl, xform, T, apply, add, inst, part = P.box, P.cyl, P.xform, P.T, P.apply, P.add, P.inst, B7.part
MESHES, GRAMS = P.MESHES, B7.GRAMS
OUT = os.path.join(HERE, 'assets')
L_MOD = 'CHAIR CHANGE (purple): car-ready base = back rail + 4 keyed sockets underneath'
B7.PLATE_T = 0.0                      # no plate: the "plate line" is now the chair's own rear face
KEY_LEN = 60.0
STATE = dict(th=0)


# ------------------------------------------------------------------ chair
def load_chair8():
    P.load_chair()
    base0 = MESHES['chair_base']
    add('chair0_base', base0, 'chair')                       # the unchanged base, for the "before" views
    mods = CM.modify(P.from_tm(base0))
    add('chair_base', mods['base_cr'], 'chair')
    add('chair_base_hl', mods['base_hl'], 'mod')
    P.CHAIR_PARTS.append('base_hl')


def chair_insts(M, lab, explode=(0, 0, 230)):
    out = []
    for n in P.CHAIR_PARTS:
        label = lab(B7.L_CHAIR) if n == 'base' else (lab(L_MOD) if n == 'base_hl' else None)
        out.append(inst('chair_' + n, M, label=label, explode=explode, group='chair'))
    return out


# ------------------------------------------------------------------ back: wedge + T key, no plate
RAIL_TOP = CM.RAIL['z1'] - 8.0        # highest key top (below the 45 deg roof)


def back_extra8(M, rim, wall):
    sr = B7.rim_s(M, rim)
    return 3.0 if sr + B7.LIP > RAIL_TOP else 0.0         # tongue above the rail needs 3 mm behind the chair


def back_kit8(M, th, rim, wall, tag, labels=True):
    out = []; sr = B7.rim_s(M, rim)
    k1 = min(sr + B7.LIP, RAIL_TOP); k0 = max(k1 - KEY_LEN, 2.0)
    key = xform(CM.key_rail(k0, k1), M)
    def yf(z):
        ss = np.linspace(-20, 391, 823); Pp = np.array([B7.plate_line(M, s) for s in ss]); return float(np.interp(z, Pp[:, 2], Pp[:, 1]))
    def zc(s): return float(apply(M, (0, B7.yr(s), s))[2])
    Mx = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])
    def ext(poly, w):
        a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))
        if a < 0: poly = poly[::-1]
        cs = mf.CrossSection([np.array(poly, float)], mf.FillRule.Positive)
        return xform(mf.Manifold.extrude(cs, w).translate((0, 0, -w / 2)), Mx)
    LIP = B7.LIP
    # lip over the seat-back top, reaching forward to the chair's rear face
    g = ext([(wall - 10, rim), (yf(rim + LIP) - 0.3, rim), (yf(rim + LIP) - 0.3, rim + LIP), (wall - 10, rim + LIP)], 30.0)
    # wedge body between the seat back and the chair's rear face (tilt), or the 3 mm tongue down to the rail top
    zb = min(rim - 50, zc(k1 - 15)) if sr + LIP > RAIL_TOP else rim - 50
    if yf(zb) - wall > 1.0 or yf(rim) - wall > 1.0:
        g = g + ext([(wall, rim), (wall, zb), (max(yf(zb), wall + 0.5), zb), (max(yf(rim), wall + 0.5), rim)], 30.0)
    g = g + key
    wn = part(f'bwedge_{tag}', g, f'back wedge {th}°')
    gw = GRAMS[f'back wedge {th}°'][-1]
    txt = (f'PETG printed: back wedge for {th}° ({gw:.0f} g, one per angle): lip on the seat-back top, T key slides up into the chair\'s rail'
           if th else f'PETG printed: back key for no tilt ({gw:.0f} g): lip on the seat-back top + T key in the chair\'s rail')
    out.append(inst(wn, label=txt if labels else None, explode=(0, 60, 0), group='bwedge'))
    # 3 self-tapping screws, driven from the front (chair off) through the key / wedge into the seat back
    for i, dz in enumerate((12, 30, 48)):
        z = rim - dz
        if z < zc(k0) + 4: continue
        y0 = yf(z) + 5.5; L = y0 - (wall - 5.5)
        sg = P.screw(L, d=4.5, head_d=8.5, head_h=1.2)
        out.append(inst(add(f'st_{tag}_{i}', P.place_axis(sg, (0.0, y0, z), (0, -1, 0)), 'screw'),
                        label=('STEEL (stock): self-tapping screws 4.5 mm through the key into the seat back; tips ≤ 3 mm behind it' if (i == 0 and labels) else None),
                        explode=(0, 50, 0), group='bscrew'))
    return out, dict(rim_s=round(sr), key=[round(k0), round(k1)], tongue=bool(sr + LIP > RAIL_TOP))


B7.back_kit = back_kit8
B7.back_extra = back_extra8


# ------------------------------------------------------------------ keys on spools / strips / clips
_strip = B7.strip


def strip8(M, z_seat, side):
    g = _strip(M, z_seat, side)
    for hx, hy in CM.HOLES:
        if np.sign(hx) == side:
            k = CM.key_sock(hx, hy) - cyl(3.3, -1, 5, hx, hy, seg=16)
            g = g + xform(k, M)
    return g


B7.strip = strip8
_seat_in = B7.seat_in


def seat_in8(C, th, back=False, labels=True):
    A, M, meta = _seat_in(C, th, back, labels)
    A = [i for i in A if i['group'] != 'chair']
    lab = (lambda t: t) if labels else (lambda t: None)
    A = chair_insts(M, lab) + A
    if th == 0:    # spool keys: on top of each spool boss, up into the chair's sockets
        tag = f'{C["key"]}_{th}_{"k" if back else "n"}'
        for i, (hx, hy) in enumerate(CM.HOLES):
            k = xform(CM.key_sock(hx, hy) - cyl(3.3, -1, 5, hx, hy, seg=16), M)
            n = part(f'skey_{tag}_{i}', k, 'spool key')
            A.append(inst(n, explode=(0, 0, -150), group='spool',
                          label=(lab('PETG printed: key on each spool top (part of the spool) into the chair\'s socket') if i == 0 else None)))
    return A, M, meta


B7.seat_in = seat_in8


def link8(yf, yr, zt, zc):
    """2 clips per side (local x 0 = bolt column): FRONT clip on the front beam reaching back to the front M6 (A1),
    REAR clip capping the bridge and reaching forward to the rear M6 (A3). Keys up into the chair's sockets (no tilt)."""
    yA1, yA3 = yf - 46.6, yf - 134.5                          # car y of chair y -33.4 / +54.5 (FLIP: car y = -chair y + t)
    f = box(-20, 20, yA1 - 14, yf + 15, zt, zc) + box(-20, 20, yf + 15.3, yf + 18.3, zt - 10, zt + 0.5)
    r = box(-20, 20, yr - 15, yA3 + 14, zt, zc) - box(-21, 21, yr - 16, yr + 15.3, zt - 1, zt + 30.3)
    g = f + r
    if STATE['th'] == 0:
        for y in (yA1, yA3):
            g = g + (box(-12.8, 12.8, y - 4.8, y + 4.8, zc - 0.5, zc + 3.3) - cyl(3.3, zc - 1, zc + 5, 0, y, seg=16))
    return g - cyl(3.3, zt - 1, zc + 5, 0, yA1, seg=16) - cyl(3.3, zt - 1, zc + 5, 0, yA3, seg=16)


B7.link7 = link8
_seat_out = B7.seat_out


def seat_out8(C, th, back=False, labels=True):
    STATE['th'] = th
    B, M, meta = _seat_out(C, th, back, labels)
    lab = (lambda t: t) if labels else (lambda t: None)
    B = [i for i in B if i['group'] != 'chair']
    B = chair_insts(M, lab) + B
    for i in B:
        if i.get('label') and '2 links' in i['label']:
            g = GRAMS['link'][-1]
            i['label'] = f'PETG printed: 4 small clips (front beam + rear bridge, {g:.0f} g a side), keyed into the chair; the chair\'s M6 go down through them'
        if i.get('label') and 'tilt strips' in i['label'] and 'on the links' in i['label']:
            i['label'] = i['label'].replace('on the links', 'on the clips, keyed into the chair')
        if i.get('label') and 'link' in i['label']:
            i['label'] = i['label'].replace('links', 'clips').replace('link', 'clip')
    return B, M, meta


B7.seat_out = seat_out8


# ------------------------------------------------------------------ install steps (no plate)
def install8(C, A, MA):
    key, f = C['key'], C['f']
    out = {}
    grp = lambda gs: [i for i in A if i['group'] in gs]
    loop = None
    fp = [apply(MA, (x, y, 0)) for x, y in [(-165, -90), (165, -90), (152, 60), (80, 110), (-80, 110), (-152, 60)]]
    for a, b in zip(fp, fp[1:] + fp[:1]):
        for t_ in np.linspace(0, 1, 30)[:-1]:
            p = a + (b - a) * t_; q = a + (b - a) * (t_ + 1 / 29)
            zp, zq = float(f(p[0], p[1])) + 0.4, float(f(q[0], q[1])) + 0.4
            c = mf.Manifold.hull_points(np.array([(p[0], p[1], zp), (p[0], p[1], zp + 1.2), (q[0], q[1], zq), (q[0], q[1], zq + 1.2), (p[0] + 1.5, p[1] + 1.5, zp), (q[0] + 1.5, q[1] + 1.5, zq)], float))
            loop = c if loop is None else loop + c
    add('mark6', loop, 'mark'); mark = [inst('mark6', label='pen line round the chair (marker)')]
    add('drill', P.screw(90, d=6.5, head_d=10, head_h=40), 'mark')
    drills = [inst('drill', MA @ T(hx, hy, P.CB_FLOOR + 40), label=('drill Ø6.5 straight down through the chair\'s own 4 holes (chair = jig)' if i == 1 else None)) for i, (hx, hy) in enumerate(B7.HOLES)]
    base = grp(('car', 'seat'))
    steps = [
        ('1 Bench: slide the back key up into the chair\'s rail. Put the whole chair in on its corner pads and push it back: the key\'s lip sits on the seat-back top (foam tape tacks it)',
         base + grp(('chair', 'pad', 'bwedge'))),
        ('2 Draw round the chair, then drill down through its own 4 holes (the chair is the drill guide)', base + grp(('chair', 'pad', 'bwedge')) + mark + drills),
        ('3 Lift the chair straight up and out: the rail slides off the key, which stays taped on. Drive the 3 screws through the key into the seat back. Take the car seat out, hole-saw Ø40 at the 4 marks, fit the spools, seat back in',
         base + grp(('pad', 'bwedge', 'bscrew', 'spool', 'nut')) + mark),
        ('4 Lower the chair straight down the seat back: the rail slides over the key and the spool keys drop into the sockets. 4 × M6 down into the spools. Done',
         base + grp(('chair', 'pad', 'bwedge', 'bscrew', 'spool', 'nut', 'm6'))),
    ]
    for i, (txt, L) in enumerate(steps):
        out[f'e_M_{i + 1}'] = dict(scene='e', car='M', step=i + 1, insts=[dict(x, explode=[0, 0, 0]) for x in L], title=txt)
    return out


B7.install = install8


# ------------------------------------------------------------------ before / after chair-only views
def chair_views():
    lab = lambda t: t
    after = chair_insts(np.eye(4), lab, explode=(0, 0, 0))
    before = [inst(('chair0_base' if n == 'base' else 'chair_' + n), np.eye(4), group='chair',
                   label=('CHAIR (light): today\'s base, unchanged' if n == 'base' else None)) for n in P.CHAIR_PARTS if n != 'base_hl']
    k = xform(CM.key_rail(60, 120), np.eye(4))
    add('demo_key', k, 'part')
    keyed = after + [inst('demo_key', label='PETG printed: the back key (T shape) in the rail, shown alone', group='bwedge')]
    sk = None
    for hx, hy in CM.HOLES:
        g = CM.key_sock(hx, hy) - cyl(3.3, -1, 5, hx, hy, seg=16)
        sk = g if sk is None else sk + g
    add('demo_skeys', sk, 'part')
    return {'r_before': dict(scene='r', insts=before, title='Before: today\'s chair from behind (base, back and arm rests unchanged)'),
            'r_after': dict(scene='r', insts=after, title='After: the car-ready base from behind: one T-slot rail, open at the bottom (purple)'),
            'r_key': dict(scene='r', insts=keyed, title='The back key slid into the rail (chair from behind)'),
            'u_before': dict(scene='u', insts=before, title='Before: today\'s chair from below (4 plain M6 holes)'),
            'u_after': dict(scene='u', insts=after, title='After: the car-ready base from below: 4 keyed sockets round the same M6 holes, rail exit at the back (purple)'),
            'u_keys': dict(scene='u', insts=after + [inst('demo_skeys', np.eye(4) @ T(0, 0, -30), label='PETG printed: the 4 keys (on the spools, strips or clips), shown alone', group='spool')],
                           title='The keys that drop into the sockets (shown 30 mm below the chair)')}


def main():
    load_chair8()
    P.CARS.pop('L', None)
    configs = {}; facts = {}
    P.add('nut_m6', P.nut(), 'screw')
    configs.update(chair_views())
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
            configs[f'kA_{key}_{th}'] = dict(scene='k', car=key, angle=th, insts=A, title=f'Back key, seat in, {"no tilt" if th == 0 else f"{th}° tilt"} — {title}')
            facts[key][f'kA{th}'] = m
            if th == 0: configs.update(B7.install(C, A, MK))
        for th in (0, 30):
            B, _, m = B7.seat_out(C, th, back=True)
            configs[f'kB_{key}_{th}'] = dict(scene='k', car=key, angle=th, insts=B, title=f'Back wedge, seat out, {"no tilt" if th == 0 else f"{th}° tilt"} — {title}')
            facts[key][f'kB{th}'] = m
    print('EMPTY', [n for n, t in MESHES.items() if len(t.faces) == 0])
    os.makedirs(OUT, exist_ok=True)
    P.write_glb(os.path.join(OUT, 'meshes.glb'), MESHES)
    raw = open(os.path.join(OUT, 'meshes.glb'), 'rb').read()
    open(os.path.join(OUT, 'meshes.b64.txt'), 'w').write(base64.b64encode(raw).decode())
    os.remove(os.path.join(OUT, 'meshes.glb'))
    json.dump(dict(configs=configs, facts=facts, kinds=P.KIND), open(os.path.join(OUT, 'scenes.json'), 'w'), separators=(',', ':'))
    GK = {k: {l: v for l, v in g.items()} for k, g in B7.GK.items()}
    json.dump(dict(grams_by_car=GK, facts=facts), open(os.path.join(HERE, 'grams8.json'), 'w'), indent=1)
    print(json.dumps(facts['M'], indent=0)[:4000])
    print('meshes', len(MESHES), 'tris', sum(len(t.faces) for t in MESHES.values()))


if __name__ == '__main__':
    main()
