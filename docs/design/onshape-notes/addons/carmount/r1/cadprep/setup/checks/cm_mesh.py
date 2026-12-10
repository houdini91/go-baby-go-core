#!/usr/bin/env python3
"""Car mount checks: the MESH-LOADING LAYER (the only part that knows file names, units and sides).

An STL folder (an Onshape translation unpacked by export_cache.py, or a concept folder) -> a canonical folder:
  <out>/parts/<role>.stl          one file per canonical part, binary STL in METRES (what the design-cycle and CAD-skill tools load)
                                  chair_base, runner_T<θ>_L / _R, key_T<θ>, layer_<t>, foot, spool_<i>
  <out>/chair/<name>.stl          the UNCHANGED chair parts (arm rests, mid/top back, wings) from chair_mesh/ (mm -> m), unless the
                                  export has them
  <out>/scenes/T<θ>_p<pos>/       per tilt x chair position: chair_base, key and the unchanged chair parts (all moved with the
                                  chair: T(0, -pos, 0)), runner_L / _R (symlinks where nothing moves; kit_sharp --scene uses these),
                                  stack parts (fixed, T0 reference pose), spools (T0 only)
  <out>/pinch/T<θ>_p<pos>/        pinch.py inputs: moving_L / moving_R (chair base + key CROPPED to that runner's band, z < 60),
                                  runner_L / runner_R, and for T0 p0 moving_dock + the stack; all decimated to <= 40k faces
  <out>/manifest.json             role -> source file, units, side, bbox, sha; unmapped files; missing roles; design constants used
Units: an STL whose largest extent is < 5 is METRES (Onshape exports, ASCII), else mm (chair_mesh/, concept caches).
Frame contract (ONSHAPE_PLAN.md): chair frame, installed, chair at position 0. Nothing else is assumed.

usage: <venv>/python cm_mesh.py canon <stl dir> <out dir> [--roles roles.json] [--constants constants.json]
       python cm_mesh.py show <out dir>
       python cm_mesh.py design [--roles roles.json] [--constants constants.json]   the design numbers a canon run would use
Library: load(out) -> dict role -> trimesh (mm); design(out) -> the constants dict."""
import os, sys, re, json, glob, hashlib, shutil
import numpy as np, trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
CHAIR_MESH = os.path.expanduser('<laptop-notes>/chair_mesh')
CHAIR_REST = ['left_arm_rest', 'right_arm_rest', 'mid_back', 'top_back', 'left_wing', 'right_wing']
R12 = os.path.abspath(os.path.join(HERE, '../../../round12/HANDOFF/constants.json'))
COPY = re.compile(r' \(\d+\)$')


def load_any(p):
    m = trimesh.load(p, force='mesh')
    units = 'm' if m.extents.max() < 5 else 'mm'
    if units == 'm': m.apply_scale(1000.0)
    return m, units


def moved(m, M):
    q = m.copy(); q.apply_transform(M); return q


def save_m(m, p):
    """write mm mesh as binary STL in metres"""
    os.makedirs(os.path.dirname(p), exist_ok=True)
    q = m.copy(); q.apply_scale(0.001); q.export(p)


def constants_override(D, path):
    """map a round-8/12 HANDOFF constants.json onto the design dict (only keys we know; everything else is left alone)"""
    if not path or not os.path.exists(path): return D, None
    c = json.load(open(path)).get('constants', {})
    val = lambda k: c[k]['value'] if isinstance(c.get(k), dict) and 'value' in c[k] else c.get(k)
    m = {'TILTS': 'TILTS', 'POSITIONS': 'POSITIONS', 'SPOOL_Y': 'SPOOL_Y', 'LOCK_CHAIR_Y': 'LOCK_CHAIR_Y', 'LOCK_RUNNER_Y': 'LOCK_RUNNER_Y',
         'ACCESS_Y': 'ACCESS_Y', 'LAYERS': 'LAYERS'}
    used = {}
    for src, dst in m.items():
        v = val(src)
        if isinstance(v, list) and v and all(isinstance(x, (int, float)) for x in v): D[dst] = [float(x) for x in v]; used[dst] = src
    rd = val('RAIL_DOVETAIL')
    if isinstance(rd, dict) and 'top' in rd:
        D['SLOT_HW'] = rd['top'] / 2 + rd.get('clearance', 0.4); D['RAIL_H'] = rd.get('h', D['RAIL_H']); used['SLOT_HW'] = 'RAIL_DOVETAIL'
    # round 13 (lane B, #25): the CAD block (FS names, the numbers the FeatureScript is generated from) wins when present, so the
    # export checks read the same numbers as the CAD. Pass it explicitly: --constants r1/round8/HANDOFF/constants.json
    cad = val('CAD')
    if isinstance(cad, dict):
        for dst, src in (('XR', 'RUN_X'), ('CHANNEL_H', 'CHANNEL_H'), ('RAIL_H', 'RAIL_H'), ('TILTS', 'TILTS'), ('LOCK_RUNNER_Y', 'LOCK_RUNNER_Y'),
                         ('LOCK_CHAIR_Y', 'LOCK_CHAIR_Y'), ('ACCESS_Y', 'ACCESS_Y'), ('ACCESS_D', 'ACCESS_D'), ('SPOOL_Y', 'SPOOL_Y'),
                         ('SPOT_D', 'SPOT_D'), ('LAYERS', 'LAYERS')):
            if src in cad:
                v = cad[src]
                D[dst] = [float(x) for x in v] if isinstance(v, list) else float(v); used[dst] = 'CAD.' + src
        if 'RAIL_TOP' in cad and 'RAIL_C' in cad:
            D['SLOT_HW'] = cad['RAIL_TOP'] / 2 + cad['RAIL_C']; used['SLOT_HW'] = 'CAD.RAIL_TOP/2 + CAD.RAIL_C'
    return D, used


def classify(name, roles):
    stem = COPY.sub('', os.path.splitext(name)[0])
    for r in roles:
        mt = re.search(r['re'], stem, re.I)
        if mt:
            gd = {k: v for k, v in mt.groupdict().items() if v is not None}
            return r, gd
    return None, {}


def canon(src, out, roles_path=None, const_path=None):
    cfg = json.load(open(roles_path or os.path.join(HERE, 'roles.json')))
    D = dict(cfg['design']); D.pop('note', None)
    D, used = constants_override(D, const_path or (R12 if os.path.exists(R12) else None))
    files = sorted(glob.glob(os.path.join(src, '**', '*.stl'), recursive=True))
    if not files:
        print(f'COULD NOT LOOK: no STL in {src}'); sys.exit(2)
    if os.path.exists(out): shutil.rmtree(out)
    os.makedirs(os.path.join(out, 'parts'))
    man = dict(src=os.path.abspath(src), parts={}, unmapped=[], ignored=[], missing=[], design=D, constants_used=used, warnings=[])
    got = {}
    for f in files:
        r, gd = classify(os.path.basename(f), cfg['roles'])
        if r is None: man['unmapped'].append(os.path.relpath(f, src)); continue
        if r.get('ignore'): man['ignored'].append(os.path.relpath(f, src)); continue
        m, units = load_any(f)
        cx = float(m.bounds.mean(0)[0])
        role = r['role']
        if r.get('per_tilt'): role += f"_T{int(next(iter(gd.values())))}" if gd else '_T?'
        if r.get('per_size'): role += f"_{int(next(iter(gd.values())))}" if gd else '_?'
        if r.get('sides'): role += '_L' if cx > 0 else '_R'
        if r.get('many'): role += f'_{sum(1 for k in got if k.startswith(role + "_"))}'
        if role in got:
            man['warnings'].append(f'{role}: second file {os.path.relpath(f, src)} ignored (first {got[role][1]})'); continue
        got[role] = (m, os.path.relpath(f, src))
        sha = hashlib.sha256(open(f, 'rb').read()).hexdigest()[:16]
        man['parts'][role] = dict(src=os.path.relpath(f, src), units=units, side=('L' if cx > 0 else 'R'), bbox=np.round(m.bounds, 2).tolist(),
                                  faces=len(m.faces), watertight=bool(m.is_watertight), sha256_16=sha)
    # a runner exported on one side only: mirror it (the CAD makes L/R as mirrors); say so
    for k in list(got):
        if k.startswith('runner_T') and k[-2:] in ('_L', '_R'):
            o = k[:-1] + ('R' if k.endswith('L') else 'L')
            if o not in got:
                m = got[k][0].copy(); m.apply_transform(np.diag([-1.0, 1, 1, 1]))
                got[o] = (m, 'MIRROR of ' + got[k][1]); man['warnings'].append(f'{o}: not in the export, mirrored from {k}')
                man['parts'][o] = dict(src='MIRROR of ' + got[k][1], units='-', side=o[-1], bbox=np.round(m.bounds, 2).tolist())
    for r in cfg['roles']:
        if r.get('required') and not any(k == r['role'] or k.startswith(r['role'] + '_') for k in got):
            man['missing'].append(r['role'])
    for k, (m, _) in got.items():
        save_m(m, os.path.join(out, 'parts', k + '.stl'))
    # unchanged chair parts (from the export if present by that exact name, else chair_mesh/)
    os.makedirs(os.path.join(out, 'chair'))
    chair = {}
    for n in CHAIR_REST:
        ex = [f for f in files if COPY.sub('', os.path.splitext(os.path.basename(f))[0]) in (n, 'chair_' + n)]
        p = ex[0] if ex else os.path.join(CHAIR_MESH, f'chair_{n}.stl')
        m, u = load_any(p); chair[n] = m; save_m(m, os.path.join(out, 'chair', n + '.stl'))
        man['parts']['chair_' + n] = dict(src=p, units=u, note='unchanged chair part')
    # scenes
    tilts = sorted({int(k.split('_T')[1].split('_')[0]) for k in got if k.startswith('runner_T')})
    stack = {k: m for k, (m, _) in got.items() if k.startswith('layer_') or k == 'foot'}
    # Disk: only the poses the external tools need (position 0 and the drop position). Unmoved parts are SYMLINKS to parts/ or
    # chair/; moved chair parts are written once per position and linked into each tilt's scene.
    def link(src, dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True); os.symlink(os.path.relpath(src, os.path.dirname(dst)), dst)
    for pos in sorted(set([D['POSITIONS'][0], D['DROP']])):
        T = trimesh.transformations.translation_matrix((0, -pos, 0))
        cd = os.path.join(out, 'scenes', f'_chair_p{int(pos)}')
        for n, m in chair.items():
            if pos: save_m(moved(m, T), os.path.join(cd, n + '.stl'))
        if pos and 'chair_base' in got: save_m(moved(got['chair_base'][0], T), os.path.join(cd, 'chair_base.stl'))
        for th in tilts:
            sd = os.path.join(out, 'scenes', f'T{th}_p{int(pos)}')
            for n in chair:
                link(os.path.join(cd if pos else os.path.join(out, 'chair'), n + '.stl'), os.path.join(sd, n + '.stl'))
            if 'chair_base' in got:
                link(os.path.join(cd, 'chair_base.stl') if pos else os.path.join(out, 'parts', 'chair_base.stl'), os.path.join(sd, 'chair_base.stl'))
            if f'key_T{th}' in got:
                if pos: save_m(moved(got[f'key_T{th}'][0], T), os.path.join(sd, 'key.stl'))
                else: link(os.path.join(out, 'parts', f'key_T{th}.stl'), os.path.join(sd, 'key.stl'))
            for s in ('L', 'R'):
                k = f'runner_T{th}_{s}'
                if k in got: link(os.path.join(out, 'parts', k + '.stl'), os.path.join(sd, f'runner_{s}.stl'))
            for k in stack: link(os.path.join(out, 'parts', k + '.stl'), os.path.join(sd, k + '.stl'))
            if th == 0:
                for k in got:
                    if k.startswith('spool_'): link(os.path.join(out, 'parts', k + '.stl'), os.path.join(sd, k + '.stl'))
    # pinch inputs (design-cycle pinch.py): its closest-point queries blow up on dense meshes far from each other (MemoryError
    # at 40-97 M candidate faces on the concept meshes). So: the moving chair is CROPPED to where it can meet the fixed parts and
    # every input is DECIMATED to <= DEC faces. Only the pinch folders use these; everything else uses the full meshes.
    DEC = 40000
    def dec(m, n=None):
        n = n or DEC
        if len(m.faces) <= n: return m
        import fast_simplification as fs
        v, f = fs.simplify(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.int64), 1 - n / len(m.faces))
        return trimesh.Trimesh(v, f, process=False)
    def crop(m, lo, hi):
        for ax in range(3):
            n = np.zeros(3); n[ax] = 1
            if np.isfinite(lo[ax]) and m.bounds[0, ax] < lo[ax]: m = m.slice_plane(n * lo[ax], n, cap=False)
            if np.isfinite(hi[ax]) and m.bounds[1, ax] > hi[ax]: m = m.slice_plane(n * hi[ax], -n, cap=False)
        return m
    XR = D['XR']; inf = np.inf
    man['pinch_inputs'] = {}
    for th in tilts:
        for pos in sorted(set([D['POSITIONS'][0], D['DROP']])):
            pd = os.path.join(out, 'pinch', f'T{th}_p{int(pos)}')
            T = trimesh.transformations.translation_matrix((0, -pos, 0))
            mv = trimesh.util.concatenate([got[k][0] for k in ('chair_base', f'key_T{th}') if k in got])
            for s, sg in (('L', 1), ('R', -1)):
                k = f'runner_T{th}_{s}'
                if k not in got: continue
                c = crop(mv, (min(sg * (XR - 35), sg * (XR + 35)), -inf, -inf), (max(sg * (XR - 35), sg * (XR + 35)), inf, 60.0))
                save_m(dec(moved(c, T)), os.path.join(pd, f'moving_{s}.stl')); save_m(dec(got[k][0]), os.path.join(pd, f'runner_{s}.stl'))
            if stack and pos == D['POSITIONS'][0] and th == 0:
                sy = min(m.bounds[0, 1] for m in stack.values())
                c = crop(mv, (-inf, sy - 40, -inf), (inf, inf, inf))
                # the dock sweep queries 4 stack parts from 50 mm away: at 40k faces each that hit trimesh's 64 M candidate limit
                save_m(dec(c, 8000), os.path.join(pd, 'moving_dock.stl'))
                for k, m in stack.items(): save_m(dec(m, 8000), os.path.join(pd, 'dock_' + k + '.stl'))
            man['pinch_inputs'][f'T{th}_p{int(pos)}'] = sorted(os.listdir(pd)) if os.path.isdir(pd) else []
    man['tilts'] = tilts
    json.dump(man, open(os.path.join(out, 'manifest.json'), 'w'), indent=1)
    print(f"canon {src} -> {out}: {len(got)} parts {sorted(got)}")
    print(f"  tilts {tilts}; unmapped {man['unmapped']}; ignored {len(man['ignored'])}; missing {man['missing']}; constants from {used or 'roles.json'}")
    for w in man['warnings']: print('  WARNING', w)
    if man['missing']:
        print('COULD NOT LOOK: required roles missing', man['missing']); sys.exit(2)
    return man


def manifest(out): return json.load(open(os.path.join(out, 'manifest.json')))
def design(out): return manifest(out)['design']


def load(out, which=None):
    """canonical parts (mm). which = list of role names, or None for all parts + chair rest parts (prefix chair_)."""
    res = {}
    for p in sorted(glob.glob(os.path.join(out, 'parts', '*.stl'))):
        k = os.path.splitext(os.path.basename(p))[0]
        if which is None or k in which:
            m = trimesh.load(p, force='mesh'); m.apply_scale(1000.0); res[k] = m
    for p in sorted(glob.glob(os.path.join(out, 'chair', '*.stl'))):
        k = 'chair_' + os.path.splitext(os.path.basename(p))[0]
        if which is None or k in which:
            m = trimesh.load(p, force='mesh'); m.apply_scale(1000.0); res[k] = m
    return res


if __name__ == '__main__':
    a = sys.argv[1:]
    arg = lambda k: a[a.index(k) + 1] if k in a else None
    if a and a[0] == 'canon': canon(a[1], a[2], arg('--roles'), arg('--constants'))
    elif a and a[0] == 'show': print(json.dumps(manifest(a[1]), indent=1)[:6000])
    elif a and a[0] == 'design':     # the design numbers a canon run would use (no meshes): roles.json + the constants override
        cfg = json.load(open(arg('--roles') or os.path.join(HERE, 'roles.json')))
        D = dict(cfg['design']); D.pop('note', None)
        D, used = constants_override(D, arg('--constants') or (R12 if os.path.exists(R12) else None))
        print(json.dumps(dict(design=D, constants_used=used or 'roles.json'), indent=1))
    else: print(__doc__); sys.exit(2)
