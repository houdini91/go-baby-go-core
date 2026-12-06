#!/usr/bin/env python3
"""Car mount acceptance checks on a CANONICAL folder (cm_mesh.py canon): the round-11 proofs, re-pointed from concept meshes to
whatever the folder holds (an Onshape export or the round-11 concept export). Every check measures its inputs FROM THE MESHES
(teeth, rail heads, spot faces, fronts, holes, layer thicknesses), runs its negative control on the same instrument, and judges:
PASS / FAIL / UNDETERMINED (control not red, or could not look). Exit 0 / 1 / 2. Last line: RESULT {json}.

Reused, not copied: round11/work/proofs11.py (layout_check, vol, verdict) and round8/work/build11.py (place, Rx, FLIP: the car
frame + ESTIMATE car shells for the back gap). Only the measuring glue below is new.

checks:
  teeth      teeth (chair channel lips) held under a rail head at every position, clear of the rail at the drop; rail breaks clear
             of the spool spot faces. Per tilt. Control: the chair base shifted 12.5 mm (between positions) must fail.
  clash      runner (lowered 0.3 = designed contact) and key vs the car-ready base, tilts x positions. Control: runner raised 2 mm.
  ahead      nothing of the runners ahead of the chair front (base + arm rests), along the car's forward axis, tilts x positions.
             Control: the chair 25 mm BEHIND position 0 must put the runner nose ahead.
  drop       chair (base + key + arm rests + mid back) lowered at the drop position and slid back to 0, vs both runners.
             Control: dropping at +25 (teeth onto the rail heads) must hit.
  ligaments  base: horizontal sections in the runner band (z above the channel) + vertical columns through it; runners:
             horizontal sections. Min wall between two voids, through material. Gate >= 4. Control: a Ø6.6 hole drilled 2 mm
             from the rear access hole (section level) must read < 4.
  backgap    layer thicknesses measured from the export; ESTIMATE car shells (build11.place) give the room at 0 and +25 per car x
             tilt; gap left at +25 after the best stack <= 2. Control: the round-11 layer set 11/22/44 must fail.
usage: <venv>/python cm_checks.py <canon dir> <check> [--tilt T]"""
import os, sys, json, math, time
import numpy as np, trimesh
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cm_mesh
R11 = os.path.abspath(os.path.join(HERE, '../../../round11/work'))
sys.path.insert(0, R11); sys.path.insert(0, os.path.abspath(os.path.join(R11, '../../round8/work')))
os.environ.setdefault('PYTHONDONTWRITEBYTECODE', '1'); sys.dont_write_bytecode = True

CANON, CHECK = sys.argv[1], sys.argv[2]
ONLY_TILT = int(sys.argv[sys.argv.index('--tilt') + 1]) if '--tilt' in sys.argv else None
D = cm_mesh.design(CANON)
MAN = cm_mesh.manifest(CANON)
TILTS = [t for t in MAN['tilts'] if ONLY_TILT is None or t == ONLY_TILT]
T0 = time.time()


class Rep:
    def __init__(s, name): s.name, s.rows, s.ctl, s.info = name, [], [], {}
    def add(s, case, value, gate, ok, note=''): s.rows.append(dict(case=case, value=value, gate=gate, verdict='PASS' if ok else 'FAIL', note=note))
    def control(s, name, red, note=''): s.ctl.append(dict(name=name, red=bool(red), note=note))
    def finish(s, could_not_look=None):
        if could_not_look:
            v = 'UNDETERMINED'; s.info['could_not_look'] = could_not_look
        elif any(r['verdict'] == 'FAIL' for r in s.rows): v = 'FAIL'            # a FAIL needs no control: the instrument saw something
        elif not s.ctl or not all(c['red'] for c in s.ctl): v = 'UNDETERMINED'    # a clean control = blind instrument
        else: v = 'PASS'
        print(f'\n== {s.name} ({time.time() - T0:.0f} s)  canon {CANON}')
        print('| case | measured | gate | verdict | note |\n|---|---|---|---|---|')
        for r in s.rows: print(f"| {r['case']} | {r['value']} | {r['gate']} | {r['verdict']} | {r['note']} |")
        for c in s.ctl: print(f"| control: {c['name']} | {'RED' if c['red'] else 'not red'} | must be red | {'OK, the instrument sees' if c['red'] else 'BLIND'} | {c['note']} |")
        print('VERDICT', v)
        print('RESULT ' + json.dumps(dict(check=s.name, verdict=v, rows=s.rows, controls=s.ctl, info=s.info, s=round(time.time() - T0, 1)), default=float))
        sys.exit({'PASS': 0, 'FAIL': 1}.get(v, 2))


def need(parts, *names):
    miss = [n for n in names if n not in parts]
    return miss


def T(x, y, z): return trimesh.transformations.translation_matrix((x, y, z))
def moved(m, M): q = m.copy(); q.apply_transform(M); return q


def intervals(ys, flags, step):
    out, cur = [], None
    for y, f in zip(ys, flags):
        if f and cur is None: cur = [y, y]
        elif f: cur[1] = y
        elif cur is not None: out.append(cur); cur = None
    if cur is not None: out.append(cur)
    return [(round(float(a) - step / 2, 2), round(float(b) + step / 2, 2)) for a, b in out]


# ---------------------------------------------------------------- measuring glue (mesh -> layout numbers)
YS = np.arange(-110.0, 140.0, 0.25)


def teeth_of(base, side=1, z=0.8):
    """chair teeth: inside the channel at height z, cast outward; a lip is hit before the slot wall (SLOT_HW)"""
    xc = side * D['XR']; o = np.c_[np.full(len(YS), xc), YS, np.full(len(YS), z)]
    d = np.full(len(YS), np.inf)
    loc, ri, _ = base.ray.intersects_location(o, np.tile([side, 0, 0.0], (len(YS), 1)), multiple_hits=False)
    if len(loc): d[ri] = np.abs(loc[:, 0] - xc)
    tooth = d < D['SLOT_HW'] - 0.8
    return intervals(YS, tooth, 0.25), d


def first_down(m, x):
    o = np.c_[np.full(len(YS), x), YS, np.full(len(YS), 60.0)]
    z = np.full(len(YS), -np.inf)
    loc, ri, _ = m.ray.intersects_location(o, np.tile([0, 0, -1.0], (len(YS), 1)), multiple_hits=False)
    if len(loc): z[ri] = loc[:, 2]
    return z


def heads_of(runner, side=1):
    """rail heads: the first hit from above is higher than RAIL_H/2 at x = XR +- 4.5 (on the rail, outside the Ø6.6 lock holes and
    the tack hole on the centre line). Spot faces: a recess, i.e. the hit at XR +- 7 is below -1 while the runner top at XR +- 13
    (outside a Ø21 spot, either side: the outboard edge is rounded) is still there (> -0.5): this skips the nose / tail slopes."""
    xc = side * D['XR']
    zr = np.maximum(first_down(runner, xc - 4.5), first_down(runner, xc + 4.5))
    z7 = np.minimum(first_down(runner, xc - 7.0), first_down(runner, xc + 7.0))
    z13 = np.maximum(first_down(runner, xc - 12.0), first_down(runner, xc + 12.0))
    rail = zr > D['RAIL_H'] / 2
    spot = (z7 < -1.0) & (z7 > -300) & (z13 > -0.5)
    return intervals(YS, rail, 0.25), intervals(YS, spot, 0.25), zr


def load_parts(*names):
    P = cm_mesh.load(CANON, list(names))
    return P


# ---------------------------------------------------------------- checks
def c_teeth():
    from proofs11 import layout_check
    rep = Rep('teeth')
    P = load_parts('chair_base', *[f'runner_T{t}_L' for t in TILTS])
    if 'chair_base' not in P: rep.finish('no chair_base')
    tL, _ = teeth_of(P['chair_base'], 1); tR, _ = teeth_of(P['chair_base'], -1)
    rep.info['teeth_L'] = tL; rep.info['teeth_R'] = tR
    if not tL: rep.finish('no teeth found in the channel (instrument or geometry): check XR / SLOT_HW in roles.json')
    sym = len(tL) == len(tR) and all(abs(a[0] - b[0]) < 0.6 and abs(a[1] - b[1]) < 0.6 for a, b in zip(tL, tR))
    rep.add('teeth L == R (mirror)', f'L {tL} / R {tR}', '|Δ| < 0.6', sym)
    tS, _ = teeth_of(moved(P['chair_base'], T(0, 12.5, 0)), 1)
    for t in TILTS:
        k = f'runner_T{t}_L'
        if k not in P: rep.finish(f'no {k}')
        heads, spots, _ = heads_of(P[k], 1)
        rep.info[f'heads_T{t}'] = heads; rep.info[f'spots_T{t}'] = spots
        ok, rows = layout_check([tuple(x) for x in tL], [tuple(h) for h in heads], None, D['DROP'], tuple(D['POSITIONS']), clr=D['DROP_CLEAR'], margin=D['TEETH_MARGIN'])
        bad = [r for r in rows if not r.get('held', r.get('passes', True))]
        rep.add(f'T{t}: teeth held at {D["POSITIONS"]} (margin {D["TEETH_MARGIN"]}), clear at drop +{D["DROP"]:g} (clr {D["DROP_CLEAR"]})',
                f'heads {heads}', 'all held / all clear', ok, '; '.join(f"tooth {r['tooth']} @ {r['pos']} -> runner {r['runner']}" for r in bad))
        clear = all(h[1] <= s[0] - 1.5 or h[0] >= s[1] + 1.5 for h in heads for s in spots)
        rep.add(f'T{t}: rail heads clear of spool spot faces (+1.5)', f'spots {spots}', 'no overlap', clear and bool(spots), '' if spots else 'NO spot faces found (could not look)')
        okc, _ = layout_check([tuple(x) for x in tS], [tuple(h) for h in heads], None, D['DROP'], tuple(D['POSITIONS']), clr=D['DROP_CLEAR'], margin=D['TEETH_MARGIN'])
        rep.control(f'T{t}: chair base shifted +12.5 mm (teeth between positions)', not okc, f'teeth {tS}')
        if heads and spots:
            cont = [(min(h[0] for h in heads), max(h[1] for h in heads))]
            rep.control(f'T{t}: one continuous rail {cont[0]}', not all(h[1] <= s[0] - 1.5 or h[0] >= s[1] + 1.5 for h in cont for s in spots))
    rep.finish()


def c_clash():
    from proofs11 import vol
    rep = Rep('clash')
    P = load_parts('chair_base', *[f'runner_T{t}_{s}' for t in TILTS for s in 'LR'], *[f'key_T{t}' for t in TILTS])
    base = P.get('chair_base')
    if base is None: rep.finish('no chair_base')
    for t in TILTS:
        for p in D['POSITIONS']:
            b = moved(base, T(0, -p, 0)); hits = []
            for s in 'LR':
                k = f'runner_T{t}_{s}'
                if k not in P: rep.finish(f'no {k}')
                v = vol(moved(P[k], T(0, 0, -0.3)), b)
                if v > D['CLASH_MM3']: hits.append((k, round(v, 1)))
            rep.add(f'T{t} pos +{p:g}: runners vs base', hits or 0, f'<= {D["CLASH_MM3"]} mm3 each', not hits)
        k = f'key_T{t}'
        if k in P:
            v = vol(P[k], base); rep.add(f'T{t}: key vs base (rides with the chair)', round(v, 1), f'<= {D["CLASH_MM3"]} mm3', v <= D['CLASH_MM3'])
        else:
            rep.add(f'T{t}: key vs base', 'no key part', 'part present', False, 'could not look')
    t = TILTS[0]; cv = vol(moved(P[f'runner_T{t}_L'], T(0, 0, 2.0)), base)
    rep.control(f'T{t}: runner L raised 2 mm into the chair', cv > D['CLASH_MM3'], f'{cv:.1f} mm3')
    rep.finish()


def fwd_dir(theta):
    import build11 as B
    R = (B.Rx(theta) @ B.FLIP)[:3, :3]
    return R.T @ np.array([0, 1.0, 0])                  # car +y (toward the dash) in the chair frame


def c_ahead():
    rep = Rep('ahead')
    P = load_parts('chair_base', 'chair_left_arm_rest', 'chair_right_arm_rest', *[f'runner_T{t}_{s}' for t in TILTS for s in 'LR'])
    front_parts = [P[k] for k in ('chair_base', 'chair_left_arm_rest', 'chair_right_arm_rest') if k in P]
    if 'chair_base' not in P: rep.finish('no chair_base')
    for t in TILTS:
        n = fwd_dir(t)
        rf = max(float((P[f'runner_T{t}_{s}'].vertices @ n).max()) for s in 'LR')
        for p in D['POSITIONS']:
            cf = max(float(((m.vertices + [0, -p, 0]) @ n).max()) for m in front_parts)
            rep.add(f'T{t} pos +{p:g}: chair front - runner front (car forward)', round(cf - rf, 1), '>= 0 (nothing ahead)', cf - rf >= 0)
        cfb = max(float(((m.vertices + [0, 25.0, 0]) @ n).max()) for m in front_parts)
        rep.control(f'T{t}: chair 25 mm BEHIND position 0', cfb - rf < 0, f'{cfb - rf:.1f} mm')
    rep.finish()


def c_drop():
    from proofs11 import vol
    rep = Rep('drop')
    P = load_parts('chair_base', 'chair_left_arm_rest', 'chair_right_arm_rest', 'chair_mid_back', *[f'runner_T{t}_{s}' for t in TILTS for s in 'LR'], *[f'key_T{t}' for t in TILTS])
    if 'chair_base' not in P: rep.finish('no chair_base')
    rest = [P[k] for k in ('chair_left_arm_rest', 'chair_right_arm_rest', 'chair_mid_back') if k in P]
    # round 11 lowered 80/40/10/0 only: a tooth landing ON a rail head only overlaps while 0 < h < RAIL_H, so 6/4/2/1 are added
    path = [(D['DROP'], h) for h in (80, 40, 10, 6, 4, 2, 1, 0)] + [(D['DROP'] * f, 0) for f in (0.75, 0.5, 0.25, 0)]
    for t in TILTS:
        fixed = [P[f'runner_T{t}_{s}'] for s in 'LR']
        moving = [P['chair_base']] + ([P[f'key_T{t}']] if f'key_T{t}' in P else []) + rest
        hits = []
        for p, h in path:
            M = T(0, -p, h)
            for cm in moving:
                for fm in fixed:
                    v = vol(moved(cm, M), fm)
                    if v > D['CLASH_MM3']: hits.append((p, h, round(v, 1)))
        rep.add(f'T{t}: drop at +{D["DROP"]:g} from 80 mm, slide back to 0', hits[:6] or 0, f'<= {D["CLASH_MM3"]} mm3 at every step', not hits)
        if t == TILTS[0]:
            cv = max(vol(moved(P['chair_base'], T(0, -25.0, h)), fm) for h in (6, 4, 2, 1) for fm in fixed)
            rep.control(f'T{t}: drop at +25 instead (teeth onto the rail heads)', cv > D['CLASH_MM3'], f'{cv:.1f} mm3')
    rep.finish()


def _sections(m, zs):
    from shapely.ops import unary_union
    out = []
    for z, sec in zip(zs, m.section_multiplane(plane_origin=(0, 0, 0), plane_normal=(0, 0, 1), heights=list(zs))):
        if sec is None: out.append((z, None)); continue
        try:
            pg = unary_union([q.buffer(0) for q in sec.polygons_full]); off = sec.transform if hasattr(sec, 'transform') else None
            out.append((z, pg if not pg.is_empty else None))
        except Exception:
            out.append((z, None))
    return out


def min_ligament(pg, clip=None, lim=6.0, interiors_only=False):
    """min wall between two distinct boundary pieces of pg (optionally clipped to a box), measured through material.
    interiors_only: only hole rings (runners: a section grazing a sloped bottom face makes false thin rims at the exterior)"""
    from shapely.geometry import box as sbox, Point, LineString
    from shapely.ops import linemerge, nearest_points
    if interiors_only:
        geoms = [LineString(r.coords) for g in getattr(pg, 'geoms', [pg]) for r in g.interiors]
        bnd = None
    elif clip is not None:
        pg = pg.intersection(clip)
        if pg.is_empty: return None
        bnd = pg.boundary.difference(clip.exterior.buffer(0.05))
    else:
        bnd = pg.boundary
    if bnd is not None: geoms = list(getattr(bnd, 'geoms', [bnd]))
    try:
        mm = linemerge(geoms); geoms = list(getattr(mm, 'geoms', [mm]))
    except Exception:
        pass
    geoms = [g for g in geoms if g.length > 0.3]
    best = None
    for i in range(len(geoms)):
        for j in range(i + 1, len(geoms)):
            d = geoms[i].distance(geoms[j])
            if d > lim or d < 1e-6: continue
            a, b = nearest_points(geoms[i], geoms[j])
            mid = Point((a.x + b.x) / 2, (a.y + b.y) / 2)
            if pg.buffer(1e-3).contains(mid) and (best is None or d < best[0]):
                best = (d, (round(mid.x, 1), round(mid.y, 1)))
    return best


def persist(per):
    """a wall counts where it is thin on two neighbouring section levels (a real wall between two holes has height; a single
    grazing section at a sloped face does not): per = [(z, (d, xy) | None)] -> (d, xy, z) of the worst such pair, or None"""
    w = None
    for (z0, a), (z1, b) in zip(per, per[1:]):
        if a and b:
            d = max(a[0], b[0])
            if w is None or d < w[0]: w = (round(d, 2), a[1], round(z0, 1))
    return w


def c_ligaments():
    from shapely.geometry import box as sbox, Point
    rep = Rep('ligaments')
    P = load_parts('chair_base', *[f'runner_T{t}_L' for t in TILTS])
    if 'chair_base' not in P: rep.finish('no chair_base')
    base = P['chair_base']; XR = D['XR']; LIM = D['LIGAMENT_MIN']
    clip = sbox(XR - 20, -95, XR + 20, 112)
    zs = list(np.arange(D['CHANNEL_H'] + 0.3, 19.8, 0.5))
    secs = _sections(base, zs)
    ya = D['ACCESS_Y'][-1] + D['ACCESS_D'] / 2 + 3.3 + 2.0
    per = [(z, min_ligament(pg, clip) if pg is not None else None) for z, pg in secs]
    perc = [(z, min_ligament(pg.difference(Point(XR, ya).buffer(3.3, 32)), clip) if pg is not None else None) for z, pg in secs]
    worst, ctl = persist(per), persist(perc)
    rep.add('base, horizontal (runner band x %g..%g, z %.1f..19.8)' % (XR - 20, XR + 20, zs[0]), round(worst[0], 2) if worst else 'none < 6',
            f'>= {LIM}', worst is None or worst[0] >= LIM, f'at (x, y) {worst[1]} z {worst[2]}' if worst else '')
    # vertical columns: internal material segments (both ends on voids) thinner than the gate
    rmi = base.ray; vbad = []
    for x in XR + np.array([-15, -12, -9, -6, -3, 0, 3, 6, 9, 12, 15.0]):
        o = np.c_[np.full(len(YS), x), YS, np.full(len(YS), -30.0)]
        loc, ri, _ = rmi.intersects_location(o, np.tile([0, 0, 1.0], (len(YS), 1)), multiple_hits=True)
        for i in np.unique(ri):
            zz = np.unique(np.round(np.sort(loc[ri == i, 2]), 3))
            zz = zz[zz < 60]
            segs = [(zz[k], zz[k + 1]) for k in range(0, len(zz) - 1, 2)]
            for k, (a, b2) in enumerate(segs):
                if 0 < k < len(segs) - 1 or (k == 0 and a > 0.05 and len(segs) > 1):
                    if b2 - a < LIM: vbad.append((round(float(b2 - a), 2), round(float(x), 1), round(float(YS[i]), 2), round(float(a), 2), round(float(b2), 2)))
    vbad.sort()
    rep.add('base, vertical columns (internal skins between two voids)', vbad[0][0] if vbad else 'none', f'>= {LIM}', not vbad,
            ('thinnest (t, x, y, z0, z1): ' + str(vbad[:3]) + f'; {len(vbad)} columns < {LIM}') if vbad else '')
    rep.info['vertical_thin'] = vbad[:40]
    rep.control(f'Ø6.6 hole drilled 2 mm from the rear access hole (x {XR}, y {ya:.1f})', ctl is not None and ctl[0] < LIM, f'{ctl}')
    for t in TILTS:
        r = P.get(f'runner_T{t}_L')
        if r is None: continue
        zr = list(np.arange(r.bounds[0, 2] + 1.0, min(r.bounds[1, 2], D['RAIL_H']) - 0.5, 0.5))
        w = persist([(z, min_ligament(pg, interiors_only=True) if pg is not None else None) for z, pg in _sections(r, zr)])
        rep.add(f'runner T{t}, horizontal sections (hole to hole)', round(w[0], 2) if w else 'none < 6', f'>= {LIM}', w is None or w[0] >= LIM, f'at (x, y) {w[1]} z {w[2]}' if w else '')
    rep.finish()


def c_backgap():
    import build11 as B
    rep = Rep('backgap')
    P = load_parts('foot', *[k for k in MAN['parts'] if k.startswith('layer_')])
    # pose contract: the layers sit docked in size order behind the key (T0 reference stack, stack axis = chair +y), the foot last.
    # The effective pitch of a layer = the offset of the NEXT part's front-most point (tongues nest in grooves, so every part's
    # front-most point is its tongue tip). A layer's own extent includes its tongue, so it can't be used alone.
    seq = sorted([(float(m.bounds[0, 1]), k, m) for k, m in P.items()])
    if not any(k.startswith('layer_') for _, k, _ in seq): rep.finish('no layer parts in the export')
    if seq[-1][1] != 'foot': rep.finish('pose contract not met: the foot is not the rearmost stack part (see ONSHAPE_PLAN.md)')
    lay = {}
    for (y0, k, m), (y1, _, _) in zip(seq, seq[1:]):
        pitch = y1 - y0
        if not (0 < pitch <= m.extents[1] + 0.5): rep.finish(f'pose contract not met: {k} pitch {pitch:.1f} vs its extent {m.extents[1]:.1f}')
        lay[k] = pitch
    rep.info['layers_measured'] = {k: round(v, 2) for k, v in lay.items()}
    def subsets(ts):
        out = {0.0}
        for t in ts: out |= {s + t for s in out}
        return sorted(out)
    def gaps(ts):
        rows = []
        for car in D['CARS']:
            for t in (TILTS or [0]):
                fwd0 = {0: 0.0, 15: 1.0, 30: 4.5}.get(t, 0.0)
                r0 = B.place(car, t, fwd0)[1]['room']; r25 = B.place(car, t, fwd0 + D['POSITIONS'][-1])[1]['room']
                S = subsets(ts); s0 = max([s for s in S if s <= r0 + 1e-6], default=None)
                if s0 is None: rows.append((car, t, None, None)); continue
                room25 = s0 + (r25 - r0)                       # installed against the stack at 0; slide forward by the step
                s25 = max([s for s in S if s <= room25 + 1e-6], default=0.0)
                rows.append((car, t, round(room25 - s25, 2), round(r25 - r0, 2)))
        return rows
    meas = sorted(lay.values())
    rows = gaps(meas)
    for car, t, g, dlt in rows:
        rep.add(f'car {car} T{t}: gap at +{D["POSITIONS"][-1]:g} (step room {dlt})', g, f'0..{D["BACK_GAP_MAX"]}', g is not None and 0 <= g <= D['BACK_GAP_MAX'],
                'ESTIMATE car shells (build11.place)')
    cr = gaps(D['LAYERS_CONTROL'])
    red = any(g is not None and g > D['BACK_GAP_MAX'] for _, _, g, _ in cr)
    rep.control(f'round-11 layer set {D["LAYERS_CONTROL"]}', red, 'gaps ' + str([g for *_, g, _ in cr]))
    rep.finish()


def c_baseref():
    """U2: the exported (derived) base equals the local chair_mesh capture everywhere the car mount does NOT change it.
    Excluded zones = where the design cuts / fills: runner bands (|x -+ XR| < 25, z < 26), the back centre (|x| < 30, y > 85:
    T-slot, lip cut, lock slot), the centre front strip used by nothing (kept). Gate: max |distance| < 1.0 mm (two tessellations of one B-rep differ by up to 0.85).
    Control: the export base moved 2 mm in x must read > 1.0."""
    rep = Rep('baseref')
    P = load_parts('chair_base')
    if 'chair_base' not in P: rep.finish('no chair_base')
    ref = trimesh.load(os.path.join(cm_mesh.CHAIR_MESH, 'chair_base.stl'), force='mesh')
    if ref.extents.max() < 5: ref.apply_scale(1000.0)
    pts, _ = trimesh.sample.sample_surface(ref, 30000, seed=1)
    x, y, z = pts.T; XR = D['XR']
    keep = ~(((np.abs(np.abs(x) - XR) < 25) & (z < 26)) | ((np.abs(x) < 30) & (y > 85)))
    q = pts[keep]
    d = np.abs(trimesh.proximity.ProximityQuery(P['chair_base']).signed_distance(q))
    i = int(np.argmax(d))
    rep.add('export base vs chair_mesh capture, outside the mod zones', round(float(d.max()), 3), '< 1.0 mm (tessellation: l62 vs chair_mesh differ by 0.85)', d.max() < 1.0,
            f'{keep.sum()} points; worst at {np.round(q[i], 1).tolist()}; p99 {np.percentile(d, 99):.3f}')
    dc = np.abs(trimesh.proximity.ProximityQuery(moved(P['chair_base'], T(2.0, 0, 0))).signed_distance(q[::5]))
    rep.control('export base moved 2 mm in x', dc.max() > 1.0, f'max {dc.max():.2f}')
    rep.finish()


{'baseref': c_baseref, 'teeth': c_teeth, 'clash': c_clash, 'ahead': c_ahead, 'drop': c_drop, 'ligaments': c_ligaments, 'backgap': c_backgap}[CHECK]()
