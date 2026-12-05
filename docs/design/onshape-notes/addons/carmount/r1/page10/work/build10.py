#!/usr/bin/env python3
"""carmount r1 page 10 (round 5c, D-cm-021): page 8 with the back key's top LIP CUT and a FRONT LOCK added.
APPROXIMATE CONCEPT meshes for static renders. Reuses ./build8.py (the page-8 copy) and changes only the back:
  - chair base: page-8 rail + sockets + the front-lock slot and slider channel (round5c/work/chairmod5c.py);
  - back key: no lip. 62 mm T key in the rail, wedge behind it (per angle), M5 nut captive in its front face,
    3 countersunk self-tappers; it sits where it first touches the seat back when pushed up the rail (key top 72..132);
  - front lock: M5 x 20 countersunk (DIN 7991) from the child side, in a printed slider washer, through the slot, into the nut;
  - install steps: 4 frames for the 7 owner steps (D-cm-019).
Only the configs page 10 shows are built (memory): seat in 0 / 10, seat out 0 / 30 with the back, key close-up, steps.
Writes ./assets/{meshes.b64.txt, scenes.json} and ./back10.json (key positions per config)."""
import base64, importlib.util, json, os, sys
import numpy as np
import manifold3d as mf

HERE = os.path.dirname(os.path.abspath(__file__))
R1 = os.path.abspath(os.path.join(HERE, '../..'))
spec = importlib.util.spec_from_file_location('b8', os.path.join(HERE, 'build8.py'))
B8 = importlib.util.module_from_spec(spec); spec.loader.exec_module(B8)
sys.path.insert(0, os.path.join(R1, 'round5c/work'))
import chairmod5c as C5
B7, P = B8.B7, B8.P
xform, inst, add, part, T, apply = B8.xform, B8.inst, B8.add, B8.part, B8.T, B8.apply
MESHES, GRAMS = P.MESHES, B8.GRAMS
OUT = os.path.join(HERE, 'assets')
FAM = {int(k): v for k, v in json.load(open(os.path.join(R1, 'round5c/work/fam2.json'))).items()}   # thin / thick wedge tops
DELTA = 2.0                                   # chair 2 mm forward of the page-8 pose (key stem 0.5 + wedge >= 1.5)
L_MOD = 'CHAIR CHANGE (purple): car-ready base = back rail + front-lock slot + 4 keyed sockets'
BACK = {}
LIFT = {}


def load_chair10():
    P.load_chair()
    base0 = MESHES['chair_base']
    add('chair0_base', base0, 'chair')
    mods = C5.modify(P.from_tm(base0))
    add('chair_base', mods['base_cr'], 'chair')
    add('chair_base_hl', mods['base_hl'], 'mod')
    P.CHAIR_PARTS.append('base_hl')


B8.L_MOD = L_MOD


def back_extra10(M, rim, wall):
    return DELTA


def back_kit10(M, th, rim, wall, tag, labels=True, T0=None):
    K = C5.KEY
    out = []
    sr = B7.rim_s(M, rim)
    T0 = FAM[th]['thin'] if T0 is None else T0
    R3 = M[:3, :3]; ax = R3 @ C5.AX_REAR
    car = lambda d, s, x=0.0: apply(M, tuple(C5.loc((x, d, s))))
    gap = lambda s: float(car(0.0, s)[1] - wall) - 0.5                      # behind the key stem (0.5 proud of the rear face)
    k1 = K['k1_max']
    for s in np.arange(K['k1_min'], K['k1_max'] + 0.1, 1.0):                  # pushed up the rail until the wedge top touches
        if gap(s) <= T0 or s >= sr - 4: k1 = float(s); break
    k0 = k1 - K['L']
    key = C5.CM.key_rail(k0, k1)
    # wedge body: car (y, z) section between the seat-back face (y = wall) and the chair's rear face, over the key height
    Mx = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])
    pa, pb = car(-0.5, k0), car(-0.5, k1)
    poly = [(wall, pa[2]), (pa[1], pa[2]), (pb[1], pb[2]), (wall, pb[2])]
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))
    if a < 0: poly = poly[::-1]
    w = xform(mf.Manifold.extrude(mf.CrossSection([np.array(poly, float)], mf.FillRule.Positive), 30.0).translate((0, 0, -15)), Mx)
    g = (xform(key, M) + w) - xform(C5.key_tools(k0), M)
    wn = B8.part(f'bkey_{tag}', g, f'back key {th}°')
    gw = GRAMS[f'back key {th}°'][-1]
    t_top, t_bot = gap(k1), gap(k0)
    txt = (f'PETG printed: back key / wedge for {th}° ({gw:.0f} g), NO top lip: T key in the chair\'s rail + wedge {t_top:.0f}→{t_bot:.0f} mm'
           if th else f'PETG printed: back key for no tilt ({gw:.0f} g), NO top lip: T key in the chair\'s rail + {t_top:.0f}–{t_bot:.0f} mm pad')
    out.append(inst(wn, label=txt if labels else None, explode=(0, 60, 0), group='bwedge'))
    # 3 countersunk self-tappers 4.5 from the key's front face (head flush, inside the rail) into the seat back, tip 3 mm behind the skin
    for i, dz in enumerate(K['screws']):
        s = k0 + dz; o = car(4.1, s)
        L = (o[1] - (wall - 5.5)) / abs(ax[1])
        sg = P.screw(L, d=4.5, head_d=9.2, head_h=2.6)
        out.append(inst(add(f'st_{tag}_{i}', P.place_axis(sg, o, ax), 'screw'),
                        label=('STEEL (stock): 3 self-tapping screws 4.5 mm, countersunk in the key, into the seat back' if (i == 1 and labels) else None),
                        explode=(0, 50, 0), group='bscrew'))
    # front lock: slider washer + M5x20 countersunk from the child side + nut captive in the key
    sn = k0 + K['nut']
    sl = C5.slider().translate((0, 0.0875 * sn, sn))
    out.append(inst(add(f'slider_{tag}', xform(sl, M), 'part'), group='block', explode=(0, -60, 0),
                    label=('PETG printed: slider washer in the shallow channel (head flush, under the back cushion)' if labels else None)))
    o = car(17.2, sn)
    out.append(inst(add(f'lock_{tag}', P.place_axis(P.screw(17.2, d=5, head_d=10, head_h=2.8), o, ax), 'screw'), group='block', explode=(0, -90, 0),
                    label=('STEEL (stock): FRONT LOCK, M5×20 countersunk, from the child side through the rail floor into the key' if labels else None)))
    on = car(4.6, sn)
    out.append(inst(add(f'locknut_{tag}', P.place_axis(P.nut(af=8, h=4, d=5), on, ax), 'screw'), group='block', explode=(0, 40, 0),
                    label=('STEEL (stock): M5 nut, captive in the key\'s front face' if labels else None)))
    meta = dict(lock_at=[round(float(v), 1) for v in car(10.0, sn)], key_at=[round(float(v), 1) for v in car(0.0, (k0 + k1) / 2)],
                rim_s=round(sr), key=[round(k0), round(k1)], lift=round(k1 + 2), t_top=round(t_top, 1), t_bot=round(t_bot, 1), T0=T0, grams=gw)
    BACK[tag] = meta
    return out, meta


B7.back_kit = back_kit10
B7.back_extra = back_extra10


def lifted(insts, M, h):
    """move the chair group up its own back plane by h (chair z)"""
    up = M[:3, :3] @ np.array([0, 0.0875, 1.0]); up = up / np.linalg.norm(up) * h
    Tm = T(*up); out = []
    for i in insts:
        if i['group'] in ('chair', 'block'):
            m = np.array(i['m']).reshape(4, 4).T
            i = dict(i, m=(Tm @ m).T.ravel().round(4).tolist())
        out.append(i)
    return out


def install10(C, A, MA, meta):
    grp = lambda L, gs: [i for i in L if i['group'] in gs]
    base = grp(A, ('car', 'seat', 'pad', 'spool', 'nut', 'm6'))
    nob = grp(A, ('car', 'seat', 'pad', 'spool', 'nut'))           # bottom M6 out while the chair is off
    tape = [i for i in A if i['group'] == 'bwedge']
    lock = grp(A, ('block',)); screws = grp(A, ('bscrew',))
    chair = grp(A, ('chair',))
    lift = meta['lift'] + 10
    steps = [
        ('Steps 1–3: key slid into the rail, front screw loosely in its nut; chair placed at the height you want and bolted (or held). '
         'Push the screw head up the slot until the key touches the seat back; the tape pad on its back tacks it',
         base + chair + tape + lock),
        (f'Step 4: undo the front screw, lift the chair STRAIGHT UP {meta["lift"]} mm (the key\'s top height; the rail is open at the bottom). The key stays taped',
         lifted(nob + chair + tape + lock, MA, lift)),
        ('Step 5: chair out of the way: drive the 3 self-tapping screws through the key into the seat back, from the front',
         nob + tape + screws),
        ('Steps 6–7: lower the chair, the rail slides down over the key; drive the front lock screw into the key\'s nut. Head flush, back cushion on',
         base + chair + tape + screws + lock),
    ]
    return {f'e_M_{i + 1}': dict(scene='e', car='M', step=i + 1, insts=[dict(x, explode=[0, 0, 0]) for x in L], title=t) for i, (t, L) in enumerate(steps)}


def key_closeup(A0):
    """page-10 key next to the page-8 key (with its lip), chair-frame, from behind-above"""
    lab = lambda t: t
    k1 = 132.0; k0 = k1 - 62
    new = C5.CM.key_rail(k0, k1) - C5.key_tools(k0)
    pad = mf.Manifold.hull_points(np.array([C5.loc((x, d, s)) for x in (-15, 15) for d in (-0.5, -3.5) for s in (k0, k1)], float))
    add('demo_key10', new + (pad - C5.key_tools(k0)), 'part')
    old = C5.CM.key_rail(k0, k1)
    lip = mf.Manifold.hull_points(np.array([C5.loc((x, d, s)) for x in (-15, 15) for d in (-0.5, -13.5) for s in (k1 + 10, k1 + 13)], float))
    tongue = mf.Manifold.hull_points(np.array([C5.loc((x, d, s)) for x in (-15, 15) for d in (-0.5, -3.5) for s in (k0, k1 + 13)], float))
    add('demo_key8', (old + lip + tongue).translate((-70, 0, 0)), 'mark')
    return {'q_key': dict(scene='q', insts=[inst('demo_key10', label=lab('PAGE 10 key (orange): no top lip; nut pocket + 3 countersunk screw holes on its front'), group='bwedge'),
                                            inst('demo_key8', label=lab('PAGE 8 key (red, for comparison): the 90° lip that hooked over the seat-back top, now CUT'), group='old')],
                         title='The back key from behind: page 10 (left, lip cut) vs page 8 (right, with the lip)')}


def main():
    load_chair10()
    P.CARS.pop('L', None); P.CARS.pop('S', None)
    configs = {}; facts = {}
    P.add('nut_m6', P.nut(), 'screw')
    key = 'M'; cid, title = P.CARS[key]
    B7.CUR[0] = key
    C = B7.ctx_for(key, cid, title)
    facts[key] = dict(title=title, cid=cid, sh=round(C['sh'], 1), z0=round(C['z0'], 1), D=round(C['d']['D']), W=round(C['d']['W']),
                      ol=round(C['d']['ol']), rim=round(C['rim']), wall_in=round(C['wall_in'], 1), wall_out=round(C['wall_out'], 1))
    for th in (0, 10):
        A, MK, m = B7.seat_in(C, th, back=True)
        configs[f'kA_{key}_{th}'] = dict(scene='k', car=key, angle=th, insts=A, title=f'Back key (no lip) + front lock, seat in, {"no tilt" if th == 0 else f"{th}° tilt"} — {title}')
        facts[key][f'kA{th}'] = m
        if th == 0: configs.update(install10(C, A, MK, m)); A0 = A
    for th in (0, 30):
        B, _, m = B7.seat_out(C, th, back=True)
        configs[f'kB_{key}_{th}'] = dict(scene='k', car=key, angle=th, insts=B, title=f'Back key (no lip) + front lock, seat out, {"no tilt" if th == 0 else f"{th}° tilt"} — {title}')
        facts[key][f'kB{th}'] = m
    configs.update(key_closeup(A0))
    print('EMPTY', [n for n, t in MESHES.items() if len(t.faces) == 0])
    os.makedirs(OUT, exist_ok=True)
    P.write_glb(os.path.join(OUT, 'meshes.glb'), MESHES)
    raw = open(os.path.join(OUT, 'meshes.glb'), 'rb').read()
    open(os.path.join(OUT, 'meshes.b64.txt'), 'w').write(base64.b64encode(raw).decode())
    os.remove(os.path.join(OUT, 'meshes.glb'))
    json.dump(dict(configs=configs, facts=facts, kinds=P.KIND), open(os.path.join(OUT, 'scenes.json'), 'w'), separators=(',', ':'))
    json.dump(dict(back=BACK, facts=facts), open(os.path.join(HERE, 'back10.json'), 'w'), indent=1)
    print(json.dumps(BACK, indent=0))
    print('meshes', len(MESHES), 'tris', sum(len(t.faces) for t in MESHES.values()))


if __name__ == '__main__':
    main()
