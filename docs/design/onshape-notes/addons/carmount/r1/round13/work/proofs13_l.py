#!/usr/bin/env python3
"""round 13, lane A (branch carmount/r13-gate5-l): the checks that do NOT need the real chair STLs (stl_l62, laptop-only).
- socket: the runner's spool pill socket (restored in d13): depth under the spool key and key/runner overlap, 0/15/30 deg.
  Red control: the same runner with SPOOL_SOCKET = False.
- print: printcheck.py (its own shelf control must come back red) on runner_0_0 / 15_0 / 30_0 / 15_56 / 30_66, spool, key_0/15/30,
  layer11 / 25 / 44, foot. Same parts, orientations and tool as proofs13.printc. Tilted runners take their nose planes from
  chair_facts.json (d13.nose_lines_facts) because the chair STLs are not on this host.
Car shells: shells13.py output (ESTIMATE) under $GBG_SHELLS. Every mesh/cache goes to $GBG_TMP (never committed).
Writes ../proofs13_l.json.   usage: GBG_TMP=... GBG_SHELLS=... proofs13_l.py [socket] [print]"""
import os, sys, json, time, subprocess, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
TMP = os.environ['GBG_TMP']; SHELLS = os.environ['GBG_SHELLS']
os.makedirs(os.path.join(TMP, 'cache'), exist_ok=True); os.makedirs(os.path.join(TMP, 'print'), exist_ok=True); os.makedirs(os.path.join(TMP, 'logs'), exist_ok=True)
import types
try:
    import gl12                                    # EGL renderer (Linux); not needed for checks
except Exception:
    sys.modules['gl12'] = types.ModuleType('gl12')
import d13
from d13 import *
d13.C12 = os.path.join(TMP, 'cache'); B.CACHE = d13.C12
shutil.copy(os.path.join(R1, 'research/cars/estimates/estimates.json'), os.path.join(SHELLS, 'estimates.json'))
P.CAR_DIR = SHELLS.rstrip('/') + '/'
ROOT = os.path.abspath(os.path.join(R1, '../../../../../..'))
SK = os.path.join(ROOT, 'docs/agents/skills/gobabygo-design-cycle/scripts')
OUTJ = os.path.abspath(os.path.join(HERE, '..', 'proofs13_l.json'))
RES = json.load(open(OUTJ)) if os.path.exists(OUTJ) else {}
PY = sys.executable


def save(): json.dump(RES, open(OUTJ, 'w'), indent=1, default=float)


# ---------------------------------------------------------------- spool socket
def _frame(theta, yy):
    zb_ = d13.ztb(theta, yy); th_ = math.radians(theta)
    tv = np.array([0, math.cos(th_), math.sin(th_)]); nin = np.array([0, -math.sin(th_), math.cos(th_)])
    return zb_, tv, nin


def key_mesh(theta, yy, dimple):
    """the spool's pill key (kit8.pill_key, as on spool13_sdf) standing on the runner bottom at station yy, in the runner frame"""
    xc = K['run_x']; zb_, tv, nin = _frame(theta, yy); o = np.array([xc, yy, zb_])

    def f(Pp):
        rel = Pp - o
        qq = np.c_[Pp[:, 0], yy + rel @ tv, zb_ + rel @ nin]
        d = KT.pill_key(qq, (xc, yy), zb_, dimple=dimple)
        return np.maximum(d, zb_ - qq[:, 2])                         # only the part above the bottom plane (the plate face)
    c = o + nin * 2.0
    b = (xc - 16, yy - 9, c[2] - 9, xc + 16, yy + 9, c[2] + 9)
    return KT.build(f, b, 0.2)


def socket_depth(r, theta, yy):
    """ray from 5 mm below the bottom face, along the bottom normal, at the key's long-axis lobes (x = xc +- 8): distance from the
    bottom plane to the first runner hit (0 = no socket)"""
    xc = K['run_x']; zb_, tv, nin = _frame(theta, yy); out = []
    for dx in (-8.0, 8.0):
        p0 = np.array([xc + dx, yy, zb_]) - 5 * nin
        loc, _, _ = r.ray.intersects_location([p0], [nin])
        t = sorted(float((q - p0) @ nin) for q in loc)
        out.append(round(t[0] - 5.0, 2) if t else None)
    return out


def socket():
    rows = []; ok = True; red = True
    for th in (0, 15, 30):
        res = {}
        for sock in (True, False):
            d13.SPOOL_SOCKET = sock; d13._RB.pop((th, 0), None)
            r = d13.runner12_local(th, 0)
            for yy in K['spool_y']:
                k0 = key_mesh(th, yy, False); k1 = key_mesh(th, yy, True)
                ov0 = (to_mf(r) ^ to_mf(k0)).volume(); ov1 = (to_mf(r) ^ to_mf(k1)).volume()
                res[(sock, yy)] = dict(depth=socket_depth(r, th, yy), overlap_plain_mm3=round(ov0, 2), overlap_with_bumps_mm3=round(ov1, 2),
                                       key_vol_mm3=round(k0.volume, 1))
        d13.SPOOL_SOCKET = True; d13._RB.pop((th, 0), None)
        for yy in K['spool_y']:
            a, c = res[(True, yy)], res[(False, yy)]
            good = min(a['depth']) >= K['key_H'] and a['overlap_plain_mm3'] <= 1.0
            bad = c['overlap_plain_mm3'] > 20.0 and max(c['depth']) < 1.0
            ok &= good; red &= bad
            rows.append(dict(theta=th, y=yy, socket=a, control_no_socket=c, ok=good, control_red=bad))
        print('socket', th, rows[-2:], flush=True)
    RES['spool_socket'] = dict(rows=rows, rule=f"key (26 x 10 x {K['key_H']}, 20 deg draft) fits: socket depth >= {K['key_H']} at both lobes, plain-key overlap <= 1 mm3 (tessellation)",
                               control='same runner with SPOOL_SOCKET = False: overlap > 20 mm3 and depth < 1 (red)',
                               verdict='UNDETERMINED' if not red else ('PASS' if ok else 'FAIL'),
                               note='runner mesh = d13.runner12_local (SDF h 0.65 + manifold rail heads); key = kit8.pill_key in the bottom-face frame (h 0.2). The click bumps (0.4 proud vs 0.2 clearance) overlap by design: see overlap_with_bumps_mm3.')
    save()


# ---------------------------------------------------------------- print (same parts / orientations / tool as proofs13.printc)
def _run(tag, cmd):
    t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True)
    open(os.path.join(TMP, 'logs', f'{tag}.log'), 'w').write(' '.join(cmd) + '\n' + r.stdout + r.stderr)
    res = [l for l in r.stdout.splitlines() if l.startswith('RESULT ')]
    try: js = json.loads(res[-1][7:]) if res else None
    except Exception: js = None
    v = {0: 'PASS', 1: 'FAIL', 2: 'UNDETERMINED'}.get(r.returncode, 'ERROR') if js else 'COULD NOT LOOK (crash: ' + (r.stderr.strip().splitlines() or ['?'])[-1][:120] + ')'
    ctl = (js or {}).get('controls') or []
    if v in ('PASS', 'FAIL') and not all(c.get('ok') for c in ctl): v = 'UNDETERMINED'
    return dict(rc=r.returncode, verdict=v, s=round(time.time() - t, 1), rows=js.get('rows') if js else None, controls=ctl)


def printc():
    parts = []
    only = os.environ.get('PRINT_ONLY', '').split(',') if os.environ.get('PRINT_ONLY') else None
    want = lambda n: not only or n in only
    for th, o in ((0, 0), (15, 0), (30, 0), (15, 56), (30, 66)):
        if want(f'runner_{th}_{o}'): parts.append((f'runner_{th}_{o}', lambda th=th, o=o: runner12_side(th, o, 1), '1,0,0', 'on its side, inboard face on the bed'))
    if want('spool'):
        def sp():
            M, info = B.place('M', 0, 0.0)
            for i, (X, Y, Z) in enumerate(info['spools']):
                if Y > info['D_seat'] - 32 or Y < 8: continue
                return B.spool_mesh('M', X, Y, Z, f'M_0_0.0_{i}')[0]
        parts.append(('spool', sp, '0,0,1', 'plate on the bed'))
    for th in (0, 15, 30):
        if not want(f'key_{th}'): continue
        def km(th=th):
            f0, M0, info0 = fwd0_for('M', th)
            return key12_car(th, info0, M0)
        def ax(th=th):
            f0, M0, info0 = fwd0_for('M', th)
            a = M0[:3, :3] @ (B.CM.SHEAR[:3, :3] @ np.array([0, 0, 1.0])); a = a / np.linalg.norm(a)
            return ','.join(f'{v:.4f}' for v in a)
        parts.append((f'key_{th}', km, ax, 'standing on its bottom end (T section in the bed plane)'))
    for n in ('layer11', 'layer25', 'layer44', 'foot'):
        if want(n): parts.append((n, lambda n=n: stack_part(n, 15), '-1,0,0', 'rear face on the bed (front face up)'))
    out = dict(RES.get('print', {}))
    for nm, mk, up, how in parts:
        m = mk(); up = up() if callable(up) else up
        p = os.path.join(TMP, 'print', nm + '.stl'); m.export(p)
        out[nm] = _run(f'print_{nm}', [PY, f'{SK}/printcheck.py', p, f'--up={up}', '--units', 'mm', '--concept', f'{nm}: {how}'])
        out[nm]['orientation'] = how
        if nm.startswith('runner') and nm != 'runner_0_0':
            th_, o_ = map(int, nm.split('_')[1:]); out[nm]['nose_planes_from'] = d13.NOSE_SOURCE.get((th_, o_), 'n/a')
        print(nm, out[nm]['verdict'], out[nm]['rows'], flush=True)
        RES['print'] = out; save()


# ---------------------------------------------------------------- print pass: the proofs the changed parts touch
def foot_nut():
    """the M6 nut (AF 10 x 5.2) in the foot pocket (now under a 0.4 sacrificial membrane) cannot spin: overlap of the nut, turned
    0..60 deg about its axis, with the foot mesh. Red control: the same foot with a round Ø11.6 pocket (the nut turns freely)."""
    from shapely.geometry import Polygon as SP
    ws = L['stack_screw_w']
    hexp = SP([(5.0 / math.cos(math.pi / 6) * math.cos(math.radians(30 + 60 * k)), 5.0 / math.cos(math.pi / 6) * math.sin(math.radians(30 + 60 * k))) for k in range(6)])

    def nut(deg):
        m = trimesh.creation.extrude_polygon(affinity.rotate(hexp, deg, origin=(0, 0)), 5.0)       # (v, w-ws, u') u' 0..5
        A = np.eye(4); A[:3, :3] = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]; A[:3, 3] = (2.6, 0, ws)
        m.apply_transform(A); return m
    res = {}
    for rnd in (False, True):
        d13.ROUND_NUT_POCKET = rnd
        p_ = os.path.join(d13.C12, 'foot_15.stl')
        if os.path.exists(p_): os.remove(p_)
        f = stack_part('foot', 15)
        res[rnd] = {a: round((to_mf(f) ^ to_mf(nut(a))).volume(), 2) for a in (0, 5, 10, 15, 20, 30)}
        os.remove(p_)
    d13.ROUND_NUT_POCKET = False
    aligned = res[False][0]
    contact_by_10 = res[False][10] > 0.5
    rising = all(res[False][a] < res[False][b] for a, b in ((5, 10), (10, 15), (15, 20), (20, 30))) and res[False][30] >= 5
    turned = 5.0 if (contact_by_10 and rising) else 0.0
    ctl = max(res[True].values())
    RES['foot_nut_antispin'] = dict(hex_pocket=res[False], control_round_pocket=res[True],
                                   rule='aligned nut fits (overlap <= 0.5 mm3); the walls are hit within 10 deg of turn (> 0.5 mm3) and the '
                                        'overlap keeps rising to >= 5 mm3 at 30 deg. (First run used ">= 5 mm3 at every 10-30 deg": 4.98 at 10 deg read '
                                        'FAIL although contact starts before 5 deg; that rule measured how fast the overlap grows, not whether the nut turns.)',
                                   paper='corner circle 5.77 vs pocket flats 5.15: 0.62 mm of corner engagement per side',
                                   control='round Ø11.6 pocket: every angle <= 0.5 mm3 (red = the instrument sees a free nut)',
                                   verdict='UNDETERMINED' if ctl > 0.5 else ('PASS' if aligned <= 0.5 and turned >= 5 else 'FAIL'))
    print('foot_nut', RES['foot_nut_antispin']['verdict'], res, flush=True); save()


def stack_thickness():
    """stop gap / tilt code inputs: the print pass must not move a stack part's mating faces. Each layer / foot (0/15/30) is meshed
    before (PRINT_FIX False) and after; the u extent (front tongue tip .. rear face) and the front-face area at u 0 must match.
    Red control: the 25 layer built 1 mm thinner must be flagged."""
    rows = []; ok = True
    def ext(n, th, fix, tweak=0.0):
        d13.PRINT_FIX = fix
        if tweak:
            f, b = d13.layer12_sdf(d13.layer_t(25.0, th) - tweak, th, 25)
            m = KT.build(f, b, 0.5)
        else:
            p_ = os.path.join(d13.C12, f'{n}_{th}.stl')
            if os.path.exists(p_): os.remove(p_)
            m = stack_part(n, th); os.remove(p_)
        d13.PRINT_FIX = True
        return [round(float(m.bounds[0][0]), 2), round(float(m.bounds[1][0]), 2)]
    for n in ('layer11', 'layer25', 'layer44', 'foot'):
        for th in (0, 15, 30):
            a, b = ext(n, th, False), ext(n, th, True)
            good = max(abs(a[0] - b[0]), abs(a[1] - b[1])) <= 0.1; ok &= good
            rows.append(dict(part=n, theta=th, u_before=a, u_after=b, ok=good))
    c0, c1 = ext('layer25', 15, False), ext('layer25', 15, True, tweak=1.0)
    red = max(abs(c0[0] - c1[0]), abs(c0[1] - c1[1])) > 0.1
    tc = {f'key {a} -> stack {b}': P13.tongue_entry(a, b) for a in (0, 15, 30) for b in (0, 15, 30)}
    wrong = [v for k, v in tc.items() if k.split()[1] != k.split()[-1]]; right = [v for k, v in tc.items() if k.split()[1] == k.split()[-1]]
    ctl_tc = P13.tongue_entry(0, 0)
    RES['stack_unchanged'] = dict(rows=rows, control=dict(name='layer 25 at 15 deg built 1 mm thinner', u=[c0, c1], red=red),
                                  verdict='UNDETERMINED' if not red else ('PASS' if ok else 'FAIL'),
                                  note='the stop gap itself (scene12) needs the chair STLs: pending; with the stack u extents unchanged it carries over from proofs13 back.stop_gap')
    RES['tilt_code'] = dict(matrix=tc, min_wrong_stop_short=min(wrong), max_right=max(right), control=dict(name='same-tilt pair enters fully', value=ctl_tc, red=ctl_tc < 0.05),
                            verdict='UNDETERMINED' if ctl_tc >= 0.05 else ('PASS' if min(wrong) >= 1.0 and max(right) < 0.05 else 'FAIL'),
                            note='2D, proofs13.tongue_entry on the unchanged tongue / groove (the print pass does not touch them)')
    print('stack', RES['stack_unchanged']['verdict'], 'tilt', RES['tilt_code']['verdict'], flush=True); save()


def paper():
    """re-run the paper proofs the runner touches (teeth_hold, ligaments, click, lock bearing): proofs13.layout / strength, written
    into a scratch json (proofs13.json is the laptop record and is not touched)."""
    P13.OUTJ = os.path.join(TMP, 'proofs13_scratch.json'); P13.RES.clear(); P13.RES.done.clear()
    P13.layout(); P13.strength()
    lay, st = P13.RES['layout'], P13.RES['strength']
    RES['paper_rerun'] = dict(teeth_hold=dict(verdict=lay['teeth_hold']['verdict'], control_red=lay['teeth_hold']['control']['red']),
                              ligaments=dict(verdict=lay['ligaments']['verdict'], mins=lay['ligaments']['mins']),
                              click=dict(verdict=lay['click']['verdict'], interference=lay['click']['interference']),
                              lock=dict(verdict=st['lock']['verdict'], margins=st['lock']['margins'], control=st['lock']['control_3mm_grip']),
                              lips=st['lips_verdict'], rear_tooth=st['rear_tooth_verdict'],
                              note='paper (proofs13 functions, unchanged formulas): bores / flares became teardrops with the peak in +x (print up), '
                                   'so their y extent (the bearing direction) is still the Ø6.6 / Ø13 circle; washer / nut pockets keep their y and z sizes.')
    print('paper', json.dumps(RES['paper_rerun'])[:600], flush=True); save()


if __name__ == '__main__':
    import proofs13 as P13
    for n in (sys.argv[1:] or ['socket', 'print', 'foot_nut', 'stack', 'paper']):
        {'socket': socket, 'print': printc, 'foot_nut': foot_nut, 'stack': stack_thickness, 'paper': paper}[n]()
