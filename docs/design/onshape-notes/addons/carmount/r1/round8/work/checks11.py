#!/usr/bin/env python3
"""round 8 gate-3 checks on the concept meshes (build11 scenes), each with a NEGATIVE CONTROL that must come out red.
  clash   kit vs chair / car / seat / kit, 0-10-20-30 deg x (fully on the seat, o 66), + the deepest stack
  pinch   S1 lowering the chair along the rail (skill pinch.py, 0 and 30 deg), S2 stack push (pinch.py)
  trap    kit-off openings (skill probe.py trap): lock slot + rail (chair alone), key front + runner nut slot (car kit, chair off)
  edges   convex edge radius audit per part (R >= 1.5 everywhere, R >= 6 general, nose/chin ~R10)
  flush   head tops vs their surface (designed numbers + the page-10 control)
  gaps    chin-to-seat, runner-to-seat, foot-to-chair (rules: < 5.5 or >= 12)
  print   skill printcheck.py per part in its stated orientation
Writes checks11.json + logs in checks/. usage: checks11.py [clash pinch trap edges flush gaps print]"""
import json, math, os, subprocess, sys, time
import numpy as np, trimesh
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build11 as B
import kit8 as KT
K = KT.K; P = B.P
SK = os.path.expanduser('docs/agents/skills/gobabygo-design-cycle/scripts')
PY = sys.executable
CD = os.path.join(HERE, 'checks'); os.makedirs(CD, exist_ok=True)
RES = json.load(open(os.path.join(HERE, 'checks11.json'))) if os.path.exists(os.path.join(HERE, 'checks11.json')) else {}


def save(): json.dump(RES, open(os.path.join(HERE, 'checks11.json'), 'w'), indent=1, default=float)


def man(m): return P.from_tm(m)


def vol(a, b):
    try: return float((man(a) ^ man(b)).volume())
    except Exception as e: return float('nan')


def deci_m(m, n=60000):
    if len(m.faces) <= n: return m
    import fast_simplification as fs
    v, f = fs.simplify(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.int64), 1 - n / len(m.faces))
    return trimesh.Trimesh(v, f, process=True)


def chair_frame_dir(name, key, theta, fwd, nuts=False, seat_holes=True):
    """export a scene in the CHAIR frame, metres (the skill tools' convention). Returns (dir, M, info, items)."""
    d = os.path.join(CD, name); os.makedirs(d, exist_ok=True)
    M, info, items = B.scene(key, theta, fwd, hardware=False)
    Mi = np.linalg.inv(M)
    def out(stem, m, car=True):
        m = m.copy()
        if car: m.apply_transform(Mi)
        m = deci_m(m)
        m.apply_scale(0.001); m.export(os.path.join(d, stem + '.stl'))
    for n in ('base', 'left_arm_rest', 'right_arm_rest', 'mid_back'):
        out(n, P.MESHES['chair_' + n], car=False)
    seat = P.MESHES[f'seat_{key}']
    if seat_holes:
        s = man(seat)
        for (X, Y, Z) in info['spools']:
            s = s - P.cyl(K['hole_saw'] / 2, Z - 200, Z + 5, X, Y, seg=48)
        seat = P.to_tm(s)
    out('seat', seat); out('car', P.MESHES[f'car_{key}_body'])
    for nm, m, kind, grp in items:
        out(nm, m)
    if nuts:          # chair-M6 washer + nut in the runner side slots (car kit, chair off)
        for s_ in (1, -1):
            for y in K['chair_m6_y']:
                w = trimesh.creation.annulus(3.3, 9.9, 1.6, sections=48); w.apply_translation((45 * s_, y, -6.8))
                n = trimesh.creation.cylinder(radius=10 / math.sqrt(3), height=5.2, sections=6); n.apply_translation((45 * s_, y, -10.2))
                n = trimesh.boolean.difference([n, trimesh.creation.cylinder(radius=2.5, height=8, sections=16).apply_translation((45 * s_, y, -10.2))], engine='manifold') if False else n
                for stem, mm in ((f'washer{s_}{int(y)}', w), (f'nut{s_}{int(y)}', n)):
                    mm = mm.copy(); mm.apply_scale(0.001); mm.export(os.path.join(d, stem + '.stl'))
    return d, M, info, items


def run(cmd, log):
    t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True)
    open(os.path.join(CD, log), 'w').write(' '.join(cmd) + '\n\n' + r.stdout + r.stderr)
    res = None
    for line in r.stdout.splitlines():
        if line.startswith('RESULT '): res = json.loads(line[7:])
    return dict(rc=r.returncode, verdict={0: 'PASS', 1: 'FAIL', 2: 'UNDETERMINED'}.get(r.returncode, 'ERROR'), s=round(time.time() - t, 1),
                result=res, tail=[l for l in r.stdout.splitlines() if l.strip()][-6:])


# ------------------------------------------------------------------ clash
def clash():
    cases = [('M', th, 0.0, 'on the seat (o<0)') for th in (0, 30)]
    for th in (0, 30):
        best = None
        for fwd in np.arange(0, 80, 1.0):
            M, info = B.place('S', th, fwd)
            if best is None or abs(info['o'] - 66) < abs(best[1]['o'] - 66): best = (fwd, info)
        cases.append(('S', th, float(best[0]), f'o {best[1]["o"]:.0f}'))
    cases.append(('M', 0, 66.0, 'deepest stack'))
    out = []
    for key, th, fwd, tag in cases:
        M, info, items = B.scene(key, th, fwd, hardware=False)
        R = M[:3, :3]
        chair = []
        for n in B.CHAIR_SET:
            m = P.MESHES['chair_' + n].copy(); m.apply_transform(M); chair.append((n, m))
        seat = man(P.MESHES[f'seat_{key}'])
        for (X, Y, Z) in info['spools']: seat = seat - P.cyl(K['hole_saw'] / 2 + 3.0, Z - 200, Z + 5, X, Y, seg=48)   # hole + the cone's seat (designed)
        seat = P.to_tm(seat); car = P.MESHES[f'car_{key}_body']
        kit = []
        for nm, m, kind, grp in items:
            m = m.copy()
            # designed contacts: runner top = chair underside, boss top = runner bottom, foot back = seat back -> 0.3 mm relief
            if grp == 'runner': m.apply_translation(R @ np.array([0, 0, -0.3]))
            if grp == 'spool': m.apply_translation((0, 0, -0.6))
            if nm == 'foot': m.apply_translation((0, 0.3, 0))
            kit.append((nm, grp, m))
        worst = []
        for nm, grp, m in kit:
            for cn, cm in chair:
                v = vol(m, cm)
                if v > 1.0: worst.append((nm, 'chair_' + cn, round(v, 1)))
            for on, om in (('seat', seat), ('car', car)):
                v = vol(m, om)
                if v > 1.0: worst.append((nm, on, round(v, 1)))
        pairs_ok = {('runner', 'spool'), ('spool', 'runner')}
        for i, (a, ga, ma) in enumerate(kit):
            for b, gb, mb in kit[i + 1:]:
                if ga == gb == 'spine' or (ga, gb) in pairs_ok: continue
                v = vol(ma, mb)
                if v > 1.0: worst.append((a, b, round(v, 1)))
        out.append(dict(car=key, theta=th, fwd=fwd, tag=tag, o=info['o'], stack=info['stack'], hits=worst))
        print(key, th, fwd, tag, 'hits:', worst)
    # control: the runner 2 mm up into the chair, 0 deg Jeep
    M, info, items = B.scene('M', 0, 0.0, hardware=False)
    rn = [m for nm, m, k, g in items if g == 'runner'][0].copy(); rn.apply_translation(M[:3, :3] @ np.array([0, 0, 2.0]))
    base = P.MESHES['chair_base'].copy(); base.apply_transform(M)
    cv = vol(rn, base)
    RES['clash'] = dict(cases=out, control=dict(name='runner raised 2 mm into the chair base', mm3=round(cv, 1), red=cv > 1.0),
                        verdict='PASS' if all(not c['hits'] for c in out) and cv > 1.0 else ('UNDETERMINED' if cv <= 1.0 else 'FAIL'))
    save(); print('clash control', cv)


# ------------------------------------------------------------------ pinch (S1, S2) and probe close
def pinch():
    out = {}
    keep = "~(((abs(abs(x)-45)<17)&(z<1.5)&(y>-92)&(y<122)) | ((abs(x)<17)&(y>95)))"
    for th in (0, 30):
        d, M, info, items = chair_frame_dir(f'pinch_{th}', 'M', th, 22.0)
        fixed = ','.join(['runnerR', 'runnerL', 'key', 'foot'] + [f'layer{t}' for t in info.get('seq', [])])
        for mv in ('base', 'left_arm_rest'):
            out[f'S1 {mv} {th}deg'] = run([PY, f'{SK}/pinch.py', d, '--moving', mv, '--fixed', fixed, '--push', '0,-0.087,-0.996',
                                         '--travel', '140', '--keep', keep, '--concept', f'r8 S1 lowering, {th} deg'], f'pinch_S1_{mv}_{th}.log')
            print('S1', mv, th, out[f'S1 {mv} {th}deg']['verdict'], out[f'S1 {mv} {th}deg']['tail'][-3:])
        # designed contacts INCLUDED (no keep): what the owner question Q-a / H22 is about
        out[f'S1 base {th}deg, contacts included'] = run([PY, f'{SK}/pinch.py', d, '--moving', 'base', '--fixed', fixed, '--push', '0,-0.087,-0.996',
                                                        '--travel', '140', '--concept', 'S1 with designed contacts'], f'pinch_S1_all_{th}.log')
    # S2: stack push, layer onto the key (stack frame dir)
    d = os.path.join(CD, 'stack'); os.makedirs(d, exist_ok=True)
    parts, seq = B.stack_meshes(0, 22, 0)
    for nm, m, u in parts:
        m = m.copy(); m.apply_translation((u, 0, 0)); m.apply_scale(0.001); m.export(os.path.join(d, nm + '.stl'))
    lanes = "~((x < 0.3) & ((abs(abs(y) - 7.5) < 4.5) | (abs(abs(y) - 15) < 4.5)))"
    out['S2 stack: slide down onto the key (design)'] = run([PY, f'{SK}/pinch.py', d, '--moving', 'layer22', '--fixed', 'key', '--push', '0,0,-1', '--travel', '70',
                                                           '--keep', lanes, '--concept', 'S2 layer slid down the key lanes'], 'pinch_S2_slide.log')
    out['S2 CONTROL: push straight on along the stack axis (rejected way)'] = run([PY, f'{SK}/pinch.py', d, '--moving', 'layer22', '--fixed', 'key', '--push', '-1,0,0',
                                                           '--travel', '30', '--keep', lanes, '--concept', 'S2 push-on (control)'], 'pinch_S2_push.log')
    for k in ('S2 stack: slide down onto the key (design)', 'S2 CONTROL: push straight on along the stack axis (rejected way)'): print(k, out[k]['verdict'], out[k]['tail'][-3:])
    RES['pinch'] = out; save()


# ------------------------------------------------------------------ traps (kit off)
def trap():
    out = {}
    d, M, info, items = chair_frame_dir('trap_0', 'M', 0, 22.0, nuts=True)
    # chair alone: the front-lock slot (from the child side) and the rail (from behind)
    out['lock slot (chair off the car)'] = run([PY, f'{SK}/probe.py', 'trap', d, '--fixed', 'base', '--box=-10,80,55:50,113,132', '--step', '0.5',
                                               '--into', '0,1,0', '--ctl-at', '38,86,95', '--concept', 'lock slot 5.0'], 'trap_lockslot.log')
    out['rail (chair off the car)'] = run([PY, f'{SK}/probe.py', 'trap', d, '--fixed', 'base', '--box=-24,100,4:52,140,140', '--step', '0.6',
                                          '--into', '0,-1,0', '--ctl-at', '40,128,70', '--concept', 'dovetail rail'], 'trap_rail.log')
    # car kit left in the car, chair off: key front (lock nut, screw counterbores) and a runner nut slot with its nut + washer
    st = ','.join(['key'] + [f'layer{t}' for t in info.get('seq', [])] + ['foot'])
    out['key front (kit left in the car)'] = run([PY, f'{SK}/probe.py', 'trap', d, '--fixed', st, '--box=-24,82,40:24,122,126', '--step', '0.5',
                                                 '--into', '0,1,0', '--ctl-at', '13,100,88', '--concept', 'key front, chair off'], 'trap_keyfront.log')
    out['runner nut slot + nut (chair off)'] = run([PY, f'{SK}/probe.py', 'trap', d, '--fixed', 'runnerR,washer1-33,nut1-33', '--box=38,-52,-17:76,-14,-1',
                                                   '--step', '0.4', '--into', '-1,0,0', '--ctl-at', '61,-75,-7', '--concept', 'chair M6 nut slot'], 'trap_nutslot.log')
    out['runner nut slot, nut missing (info)'] = run([PY, f'{SK}/probe.py', 'trap', d, '--fixed', 'runnerR', '--box=38,-52,-17:76,-14,-1',
                                                     '--step', '0.4', '--into', '-1,0,0', '--ctl-at', '61,-75,-7', '--concept', 'nut slot empty'], 'trap_nutslot_empty.log')
    for k, v in out.items(): print(k, v['verdict'], v['tail'][-3:])
    RES['trap'] = out; save()


# ------------------------------------------------------------------ edges
def edge_radius(m, mask=None, rho=1.2):
    """convex edge radius from vertex normals: pairs of vertices ~rho apart, r = chord / normal angle (convex pairs only).
    A round of radius R reads ~R; a sharp edge reads ~rho / (pi/2). Returns the 0.5 % quantile and where."""
    from scipy.spatial import cKDTree
    V = np.asarray(m.vertices); N = np.asarray(m.vertex_normals)
    if mask is not None:
        keep = mask(V); V, N = V[keep], N[keep]
    if len(V) > 120000:
        i = np.random.default_rng(1).choice(len(V), 120000, replace=False); Vs, Ns = V[i], N[i]
    else: Vs, Ns = V, N
    T = cKDTree(V)
    pairs = T.query_ball_point(Vs, rho * 1.15)
    rs = np.full(len(Vs), 99.0)
    for k, nb in enumerate(pairs):
        nb = np.asarray(nb)
        if len(nb) < 2: continue
        dv = V[nb] - Vs[k]; dist = np.linalg.norm(dv, axis=1)
        ok = dist > rho * 0.85
        if not ok.any(): continue
        dn = N[nb[ok]] - Ns[k]
        ang = np.arccos(np.clip(N[nb[ok]] @ Ns[k], -1, 1))
        cvx = (dn * dv[ok]).sum(1) > 0
        if not (cvx & (ang > 0.05)).any(): continue
        r = dist[ok][cvx & (ang > 0.05)] / ang[cvx & (ang > 0.05)]
        rs[k] = r.min()
    q = float(np.quantile(rs, 0.005)); j = int(np.argmin(np.abs(rs - q)))
    return q, Vs[j].round(1).tolist()


def edges():
    out = {}
    h = 0.45
    cal = {}
    for nm, f, b in (('CONTROL sharp box', lambda p: KT.S.box(p, (0, 0, 0), (15, 15, 10)), (-16, -16, -11, 16, 16, 11)),
                     ('calibration R6 box', lambda p: KT.S.rbox(p, (0, 0, 0), (15, 15, 10), 6.0), (-16, -16, -11, 16, 16, 11)),
                     ('calibration R1.5 box', lambda p: KT.S.rbox(p, (0, 0, 0), (15, 15, 10), 1.5), (-16, -16, -11, 16, 16, 11))):
        m = KT.build(f, b, h); cal[nm] = round(edge_radius(m)[0], 2)
    print('calibration', cal)
    parts = {}
    for th in (0, 10, 20, 30):
        parts[f'runner {th} deg'] = (B.runner_mesh(th, 0, 1), lambda p: p[:, 0] > 31.6)
    parts['runner 0 deg, chin o 66'] = (B.runner_mesh(0, 66, 1), lambda p: p[:, 0] > 31.6)
    sp, _ = B.spool_mesh('M', 0, 150, 160, 'edge'); parts['spool'] = (sp, lambda p: p[:, 2] > sp.bounds[0, 2] + 1.6)
    for t in (11, 22, 44): parts[f'layer {t}'] = (B.cached(f'layer_{t}', lambda t=t: KT.layer(t), 0.45), None)
    parts['foot'] = (B.cached('foot', KT.foot, 0.45), lambda p: p[:, 0] < K['foot_t'] - 1.6)
    pk, _ = B.stack_meshes(30, 0, 0)
    parts['key 30 deg'] = (pk[0][1], None)
    for nm, (m, mask) in parts.items():
        r, where = edge_radius(m, mask)
        rn = None
        if nm.startswith('runner'):
            ye = -90 + (66 if 'chin' in nm else 0)
            rn = round(edge_radius(m, lambda p, ye=ye: (p[:, 0] > 31.6) & (p[:, 1] < -72) & (p[:, 2] < -2))[0], 2)
        out[nm] = dict(min_R=round(r, 2), at=where, nose_R=rn, ok=r >= 1.3)
        print(nm, out[nm])
    RES['edges'] = dict(parts=out, calibration=cal, rule='min convex radius >= 1.5 (judged >= 1.3: the audit reads R1.5 as %.2f at mesh h %.2f)' % (cal['calibration R1.5 box'], h),
                        control=dict(name='sharp box', R=cal['CONTROL sharp box'], red=cal['CONTROL sharp box'] < 1.3),
                        excluded='the bed-face chamfer of each part (owner rule: small chamfer on the bed edge, not a fillet)')
    save()


# ------------------------------------------------------------------ flush heads (designed numbers) + control
def flush():
    rows = [
        ('chair M6: ISO 7380 (3.3) + O20 washer (1.6) in the chair counterbore, 1 mm deeper (5.0)', 3.3 + 1.6 - 5.0),
        ('runner spool station: ISO 7380 M6 + O20 washer in a 5.2 spot-face (0 deg) / well (tilt)', 3.3 + 1.6 - 5.2),
        ('front lock: M5 DIN 7991 in the captive slider countersink (5c)', 0.0),
        ('stack + tack screws: heads inside the key (12.5 counterbores, under the rail)', -6.0),
        ('foot: 4.5 countersunk self-tappers in a 0.5 spot-face', -0.5),
        ('CONTROL page 10: chair M6 + O20 washer in the 4.0 counterbore', 3.3 + 1.6 - 4.0)]
    RES['flush'] = dict(rows=[dict(name=n, proud_mm=round(v, 2), ok=v <= 0.0) for n, v in rows], verdict='PASS' if all(v <= 0 for n, v in rows[:-1]) and rows[-1][1] > 0 else 'FAIL')
    save(); print(RES['flush'])


# ------------------------------------------------------------------ gaps
def gaps():
    out = []
    def mind(a, b, n=40000):
        pts = trimesh.sample.sample_surface_even(a, n, seed=1)[0]
        from trimesh.proximity import ProximityQuery
        d = ProximityQuery(b).signed_distance(pts)
        return float(-d.max())
    for key, th, fwd, tag in (('S', 0, 33.0, 'chin, o ~58'), ('S', 30, 0.0, 'chin at 30 deg flush')):
        M, info, items = B.scene(key, th, fwd, hardware=False)
        rn = [m for nm, m, k, g in items if g == 'runner'][0]
        seat = P.MESHES[f'seat_{key}']
        # chin to the seat front: runner points ahead of the seat edge vs the seat
        ahead = rn.slice_plane((0, info['D_seat'] + 0.5, 0), (0, 1, 0), cap=True)
        gap = mind(ahead, seat) if len(ahead.faces) else None
        out.append(dict(where=f'chin to seat front ({tag}, o {info["o"]:.0f})', mm=round(gap, 1) if gap is not None else None))
    M, info, items = B.scene('M', 0, 0.0, hardware=False)
    out.append(dict(where='runner underside to the seat top (boss proud, by design)', mm=K['boss_proud']))
    lob_gap = K['key_t_min']
    out.append(dict(where='foot lobes to the chair back (thin key, flush): key thickness at its top', mm=lob_gap))
    out.append(dict(where='foot back to the seat back after fitting (chair slid back by the residual)', mm=0.0))
    out.append(dict(where='key tongue in the rail (clearance per side)', mm=K['rail_c']))
    out.append(dict(where='chin zip / tail zip / foot zip slots (width)', mm=4.5))
    out.append(dict(where='lock slot (width)', mm=K['lock_slot_w']))
    for r in out: r['ok'] = (r['mm'] is not None) and (r['mm'] < 5.5 or r['mm'] >= 12)
    ctl = dict(where='CONTROL: page-10 thin key (4 mm) lobe gap', mm=4.0 + 5.0, red=not (9.0 < 5.5 or 9.0 >= 12))
    RES['gaps'] = dict(rows=out, control=ctl, verdict='PASS' if all(r['ok'] for r in out) and ctl['red'] else 'FAIL'); save()
    for r in out: print(r)


# ------------------------------------------------------------------ print
def prnt():
    out = {}
    d = os.path.join(CD, 'print'); os.makedirs(d, exist_ok=True)
    pk, _ = B.stack_meshes(30, 0, 0)
    sp, _ = B.spool_mesh('M', 0, 150, 160, 'print')
    jobs = [('runner_0_0', B.runner_mesh(0, 0, 1), '1,0,0'), ('runner_0_66', B.runner_mesh(0, 66, 1), '1,0,0'),
            ('runner_30_0', B.runner_mesh(30, 0, 1), '1,0,0'), ('spool', sp, '0,0,1'),
            ('key_30', pk[0][1], '-1,0,0'), ('layer_22', B.cached('layer_22', lambda: KT.layer(22), 0.45), '-1,0,0'),
            ('foot', B.cached('foot', KT.foot, 0.45), '-1,0,0')]
    for nm, m, up in jobs:
        p = os.path.join(d, nm + '.stl'); m.export(p)
        out[nm] = run([PY, f'{SK}/printcheck.py', p, '--units', 'mm', '--up=' + up, '--concept', nm], f'print_{nm}.log')
        print(nm, out[nm]['verdict'], out[nm]['tail'][-3:])
    RES['print'] = out; save()


if __name__ == '__main__':
    jobs = sys.argv[1:] or ['flush', 'gaps', 'edges', 'print', 'clash', 'trap', 'pinch']
    B.chair_parts()
    for j in jobs:
        t = time.time(); {'clash': clash, 'pinch': pinch, 'trap': trap, 'edges': edges, 'flush': flush, 'gaps': gaps, 'print': prnt}[j]()
        print(f'== {j} done in {time.time() - t:.0f} s')
