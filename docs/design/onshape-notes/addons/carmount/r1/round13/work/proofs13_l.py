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


if __name__ == '__main__':
    for n in (sys.argv[1:] or ['socket', 'print']):
        {'socket': socket, 'print': printc}[n]()
