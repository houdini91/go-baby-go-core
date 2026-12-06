"""Shared helpers for the GoBabyGo concept-proof toolkit.

- STL loading (Onshape exports are ASCII STL in METRES; everything here works in mm).
- Part lookup by stem and side (Onshape names both sides X.stl / X (1).stl at random: the side is decided by the bbox centre x).
- Frames: 'world' and the r5c wing-tip frame 'r5c_S' (d' across the tip, + = parent side; t' into the wing; z up), as 4x4
  affine matrices, so meshes move with apply_transform and directions with the linear part.
- The rule table (scripts/rules.json) and a Report that turns measurements into PASS / FAIL / UNDETERMINED against it.
  A negative control that does not come back FAIL makes the whole report UNDETERMINED (the instrument is blind).
- A TimeBox (default 20 min) for searches.

Every check prints a human table and, as its LAST line, `RESULT {json}` for run_proofs.py. Exit codes: 0 PASS, 1 FAIL,
2 UNDETERMINED / could not look.
"""
import os, sys, json, glob, time, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RULES_PATH = os.path.join(HERE, '..', 'rules.json')


# ------------------------------------------------------------------ STL loading
def load_stl(path, units='m'):
    import trimesh
    if not os.path.exists(path):
        could_not_look(f'missing mesh {path}')
    m = trimesh.load(path, force='mesh')
    if units == 'm':
        m.apply_scale(1000.0)
    return m


def find(d, stem, side=None):
    """Path of the part `stem` in export dir d (recursive). side 'L' = bbox centre x > 0, 'R' = x < 0, None = the only/first."""
    cands = sorted(set(glob.glob(os.path.join(d, '**', glob.escape(stem) + '*.stl'), recursive=True)))
    # exact stem (with an optional ' (n)' copy suffix) wins over a longer name that only starts with it
    exact = [c for c in cands if re.fullmatch(re.escape(stem) + r'( \(\d+\))?\.stl', os.path.basename(c))]
    cands = exact or cands
    if not cands:
        could_not_look(f'no part "{stem}" in {d}')
    if side is None:
        return cands[0]
    for c in cands:
        m = load_stl(c)
        cx = m.bounds.mean(0)[0]
        if (side == 'L' and cx > 0) or (side == 'R' and cx < 0):
            return c
    could_not_look(f'no {side} side of "{stem}" in {d}')


def part(d, spec):
    """spec 'stem' or 'stem@L' / 'stem@R' or an absolute path -> (path, mesh in mm, world)."""
    if os.path.isabs(spec) and spec.endswith('.stl'):
        return spec, load_stl(spec)
    side = None
    if '@' in spec:
        spec, side = spec.rsplit('@', 1)
    p = find(d, spec, side)
    return p, load_stl(p)


# ------------------------------------------------------------------ frames
# r5c wing-tip frame, copied from cad/l9/sframe.py (a1253fe), which mirrors gbg_sidepad_r5c.fs (Q, toS, shearS).
_P0 = np.array([131.3, 80.7]); _AXH = np.array([0.79577626, 0.60559074]); _TH = np.array([-0.6083053, 0.79370313])
_D_SHIFT = 2.0; _Z0 = 227.8; _SHEAR = np.array([0.8 / 32.9, 2.7 / 32.9]); _ZREF = 244.25; _LD = 0.0565; _LT = 0.069; _ZC = 227.0


def _toS(p):
    p = np.atleast_2d(p); bx, by = _P0 + _D_SHIFT * _AXH + (_ZREF - _Z0) * _SHEAR
    rx, ry = p[:, 0] - bx, p[:, 1] - by; det = _AXH[0] * _TH[1] - _TH[0] * _AXH[1]
    d = (rx * _TH[1] - _TH[0] * ry) / det; t = (_AXH[0] * ry - rx * _AXH[1]) / det
    return np.c_[d - _LD * (p[:, 2] - _ZC), t - _LT * (p[:, 2] - _ZC), p[:, 2]]


def _affine_of(fn):
    O = fn(np.zeros(3))[0]; M = np.eye(4)
    for i in range(3):
        e = np.zeros(3); e[i] = 1.0; M[:3, i] = fn(e)[0] - O
    M[:3, 3] = O
    return M


FRAMES = {'world': np.eye(4), 'r5c_S': _affine_of(_toS)}
FRAME_AXES = {'world': ('x', 'y', 'z'), 'r5c_S': ('d', 't', 'z')}


def frame(name):
    if name in FRAMES:
        return FRAMES[name]
    if os.path.exists(name):     # a JSON file {"matrix": 4x4 world -> frame} or {"origin": [..], "axes": [[..],[..],[..]]}
        J = json.load(open(name))
        if 'matrix' in J:
            return np.array(J['matrix'], float)
        A = np.array(J['axes'], float); o = np.array(J['origin'], float); M = np.eye(4)
        M[:3, :3] = A; M[:3, 3] = -A @ o
        return M
    raise SystemExit(f'unknown frame {name}')


def in_frame(m, F):
    u = m.copy(); u.apply_transform(F); return u


def mirror_x(m):
    u = m.copy(); u.apply_transform(np.diag([-1.0, 1, 1, 1])); u.invert(); return u


def man(t):
    import manifold3d as m3
    return m3.Manifold(m3.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))


def from_man(M):
    import trimesh
    mm = M.to_mesh(); return trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts, process=False)


def box_man(lo, hi):
    import manifold3d as m3
    lo = np.asarray(lo, float); hi = np.asarray(hi, float)
    return m3.Manifold.cube((hi - lo).tolist()).translate(lo.tolist())


def vec3(s):
    return np.array([float(x) for x in str(s).split(',')], float)


# ------------------------------------------------------------------ rules, report, timebox
def rules():
    return {r['id']: r for r in json.load(open(RULES_PATH))['rules']}


def judge(rule_id, value):
    r = rules()[rule_id]; op, lim = r['op'], r['limit']
    if value is None:
        return 'UNDETERMINED'
    ok = {'<=': value <= lim, '>=': value >= lim, '<': value < lim, '>': value > lim, '==': value == lim}[op]
    return 'PASS' if ok else 'FAIL'


def could_not_look(msg):
    print(f'COULD NOT LOOK: {msg}')
    print('RESULT ' + json.dumps({'verdict': 'UNDETERMINED', 'reason': msg}))
    sys.exit(2)


class Report:
    """rows: (rule id, measured, verdict, note). Controls: a run that MUST come back FAIL; if not, the report is UNDETERMINED."""

    def __init__(self, check, concept=''):
        self.check, self.concept, self.rows, self.controls, self.info = check, concept, [], [], {}
        self.t0 = time.time()

    def add(self, rule_id, value, note='', verdict=None):
        R = rules()[rule_id]
        v = verdict or judge(rule_id, value)
        value = round(value, 3) if isinstance(value, float) else value
        self.rows.append(dict(rule=rule_id, value=value, limit=f"{R['op']} {R['limit']} {R.get('unit', '')}".strip(), verdict=v, note=note))
        return v

    def control(self, name, verdict, note='', expect='FAIL'):
        self.controls.append(dict(name=name, verdict=verdict, expect=expect, ok=(verdict == expect), note=note))

    def verdict(self):
        if any(not c['ok'] for c in self.controls):
            return 'UNDETERMINED'
        vs = [r['verdict'] for r in self.rows]
        if not vs or 'UNDETERMINED' in vs:
            return 'UNDETERMINED'
        return 'FAIL' if 'FAIL' in vs else 'PASS'

    def finish(self):
        v = self.verdict()
        print(f'\n== {self.check}' + (f' [{self.concept}]' if self.concept else '') + f'  ({time.time() - self.t0:.0f} s)')
        print('| rule | measured | limit | verdict | note |\n|---|---|---|---|---|')
        for r in self.rows:
            val = r['value'] if not isinstance(r['value'], float) else round(r['value'], 3)
            print(f"| {r['rule']} | {val} | {r['limit']} | {r['verdict']} | {r['note']} |")
        for c in self.controls:
            print(f"| control: {c['name']} | {c['verdict']} | must be {c['expect']} | {'OK, the instrument sees' if c['ok'] else 'BLIND -> UNDETERMINED'} | {c['note']} |")
        print(f'VERDICT {v}')
        print('RESULT ' + json.dumps(dict(check=self.check, concept=self.concept, verdict=v, rows=self.rows, controls=self.controls, info=self.info), default=float))
        sys.exit({'PASS': 0, 'FAIL': 1}.get(v, 2))


class TimeBox:
    """Searches stop at `minutes` (default 20, the owner/retro rule). expired() is cheap to call in a loop."""

    def __init__(self, minutes=None):
        self.minutes = float(minutes if minutes is not None else os.environ.get('GBG_TIMEBOX_MIN', 20))
        self.t0 = time.monotonic()      # monotonic: a laptop suspend must not trip the box (it did once, 331 min 'wall' for 10 min CPU)

    def expired(self):
        return (time.monotonic() - self.t0) > 60 * self.minutes

    def used(self):
        return (time.monotonic() - self.t0) / 60
