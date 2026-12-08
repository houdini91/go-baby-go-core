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
import tempfile
for _a in sys.argv[1:]:                     # KEY=VALUE arguments set the env switches (LOCK_HOLES, PRINT_ONLY, GBG_TMP, REQUIRE_CHAIR_STL)
    if '=' in _a: os.environ[_a.split('=', 1)[0]] = _a.split('=', 1)[1]
ARGS = [a for a in sys.argv[1:] if '=' not in a]
TMP = os.environ.get('GBG_TMP') or os.path.join(tempfile.gettempdir(), 'gbg_r13l')                # default: the session's TMPDIR
SHELLS = os.environ.get('GBG_SHELLS') or os.path.join(TMP, 'shells'); os.makedirs(SHELLS, exist_ok=True)
os.makedirs(os.path.join(TMP, 'cache'), exist_ok=True); os.makedirs(os.path.join(TMP, 'print'), exist_ok=True); os.makedirs(os.path.join(TMP, 'logs'), exist_ok=True)
import types
try:
    import gl12                                    # EGL renderer (Linux); not needed for checks
except Exception:
    sys.modules['gl12'] = types.ModuleType('gl12')
import d13
from d13 import *
d13.LOCK_HOLES = os.environ.get('LOCK_HOLES', d13.LOCK_HOLES)      # must-fix #1 variants (d13.lock_cutters); default cap15
CACHE_TAG = 'm3'                           # bump when d13 geometry changes (m2: explicit foot membrane): STLs are cached by name
d13.C12 = os.path.join(TMP, 'cache', d13.LOCK_HOLES + '-' + CACHE_TAG);os.makedirs(d13.C12, exist_ok=True); B.CACHE = d13.C12   # per variant: runner STLs are cached by name
CARS = os.environ.get('CARS', 'repo')      # repo: the committed laptop estimate STLs (d560ed5); shells: shells13.py output under SHELLS
if CARS == 'shells':
    shutil.copy(os.path.join(R1, 'research/cars/estimates/estimates.json'), os.path.join(SHELLS, 'estimates.json'))
    P.CAR_DIR = SHELLS.rstrip('/') + '/'
ROOT = os.path.abspath(os.path.join(R1, '../../../../../..'))
SK = os.path.join(ROOT, 'docs/agents/skills/gobabygo-design-cycle/scripts')
OUTJ = os.path.abspath(os.path.join(HERE, '..', 'proofs13_l.json'))
RES = json.load(open(OUTJ)) if os.path.exists(OUTJ) else {}
PY = sys.executable


from scrub13 import scrub as _scrub, last_line          # privacy (PR #23, public repo): no host paths in committed results


def save():
    global RES
    RES = _scrub(RES)
    json.dump(RES, open(OUTJ, 'w'), indent=1, default=float)


def _stamp():
    """provenance for every print entry (re-review a): the code commit the run used, whether work/ had uncommitted edits, the date"""
    g = lambda *a: subprocess.run(['git', *a], cwd=HERE, capture_output=True, text=True).stdout.strip()
    return dict(commit=g('rev-parse', '--short', 'HEAD') or '?', work_dirty=bool(g('status', '--porcelain', '--untracked-files=no', '--', HERE)),
                date=time.strftime('%Y-%m-%d %H:%M'), lock_holes=d13.LOCK_HOLES, cache=CACHE_TAG, cars=CARS,
                chair_stl=os.path.exists(P.CHAIR_DIR + 'base.stl'), require_chair_stl=os.environ.get('REQUIRE_CHAIR_STL', ''))


RUN_STAMP = _stamp()


# ---------------------------------------------------------------- baseref: the synced chair STLs are the meshes the gate-1 facts came from
def baseref():
    """lead 6 Dec, step 1 (stop if it fails): the stl_l62 meshes merged from handover/leos-carmount-meshes (d560ed5) vs the committed
    research/chair/measured.json (gate 1, analyze.py on the laptop's stl_l62): per part bounds (0.1 mm) and volume (0.5 %); the
    chair_facts envelope / footprint; and the nose planes from the STLs vs the chair_facts fallback (nose_lines_facts) for every
    runner (0/15/30, o 0 / 56 / 66). Red control: base.stl moved 1 mm in y must fail the bounds check."""
    rc = os.path.join(R1, 'research', 'chair')
    ms = json.load(open(os.path.join(rc, 'measured.json')))['parts']; fc = json.load(open(os.path.join(rc, 'chair_facts.json')))
    rows = {}; ok = True; allm = []
    def cmp(n, m):
        ref = ms[n]; b = np.round(m.bounds, 1); db = float(np.abs(b - np.asarray(ref['bounds'])).max())
        dv = abs(m.volume / 1000.0 - ref['volume_cm3']) / ref['volume_cm3']
        return dict(bounds=b.tolist(), d_bounds_mm=round(db, 2), volume_cm3=round(m.volume / 1000.0, 1), d_volume=round(dv, 4),
                    watertight=bool(m.is_watertight), ok=db <= 0.1 and dv <= 0.005)
    for n in ms:
        p = P.CHAIR_DIR + n + '.stl'
        if not os.path.exists(p): rows[n] = dict(ok=False, note='missing'); ok = False; continue
        m = trimesh.load(p, force='mesh'); m.apply_scale(1000.0); allm.append(m)
        rows[n] = cmp(n, m); ok &= rows[n]['ok']
    env = trimesh.util.concatenate(allm).bounds
    env_ok = bool(np.abs(np.round(env[:, 0], 1) - fc['envelope']['x']).max() <= 0.1 and np.abs(np.round(env[:, 1], 1) - fc['envelope']['y']).max() <= 0.1
                  and np.abs(np.round(env[:, 2], 1) - fc['envelope']['z']).max() <= 0.1)
    mb = trimesh.load(P.CHAIR_DIR + 'base.stl', force='mesh'); mb.apply_scale(1000.0); mb.apply_translation((0, 1.0, 0))
    ctl = cmp('base', mb); red = not ctl['ok']
    noses = {}; nose_ok = True
    for th, o in RUNNERS:
        d13._NL.pop((th, o), None); a = d13.nose_lines(th, o); src = d13.NOSE_SOURCE.get((th, o)); b = d13.nose_lines_facts(th, o)
        dn = max(float(np.abs(x[0] - y[0]).max()) for x, y in zip(a, b)) if len(a) == len(b) else 9e9
        dc = max(abs(x[1] - y[1]) for x, y in zip(a, b)) if len(a) == len(b) else 9e9
        good = src == 'chair STL' and dn < 1e-6 and dc <= 0.05; nose_ok &= good
        noses[f'{th}_{o}'] = dict(source=src, n_planes=len(a), d_normal=dn, d_c_mm=round(dc, 4), c_stl=[round(x[1], 3) for x in a], ok=good)
    RES['baseref'] = dict(parts=rows, envelope=np.round(env, 1).tolist(), envelope_ok=env_ok, nose=noses,
                          rule='per part bounds within 0.1 mm and volume within 0.5 % of measured.json; envelope = chair_facts; STL nose planes = chair_facts fallback (c within 0.05 mm)',
                          control=dict(name='base.stl moved +1 mm in y', d_bounds_mm=ctl['d_bounds_mm'], red=red),
                          source='r1/meshes/stl_l62 (merge of handover/leos-carmount-meshes d560ed5)',
                          verdict='UNDETERMINED' if not red else ('PASS' if ok and env_ok and nose_ok else 'FAIL'))
    print('baseref', RES['baseref']['verdict'], json.dumps({k: (v.get('d_bounds_mm'), v.get('d_volume')) for k, v in rows.items()}), json.dumps(noses)[:500], flush=True)
    save()


def borefill():
    """D-cm-054 (lead step 4): the x-axis bore (Ø6.16 teardrop to z 14.8, y -17.77, x -86.3..86.4) filled in the car-ready base inside the
    runner bands (d13.BORE_FILL 'bands', x = +-(41.5 -+ 16)). Unblocked checks, on the meshes (plain base = base + fill - lock cuts):
    (a) channel-roof skin: rays +z from inside each channel (x 41.5 +- 12, y -21.5..-14 every 0.5, both sides): material from the channel
        roof to the next air (was 0.93 mm to the bore). Rule >= 4 (the ligament rule).
    (b) what is left of the bore (outside the bands) to every lock feature (Ø6.6 holes, Ø18.4 pockets incl. -8.4, channels, Ø13 access),
        manifold min_gap. Rule >= 4.
    Red control: BORE_FILL 'none' (the bore as exported) must fail both. 'full' (laptop) is recorded too."""
    from shapely.geometry import Point as SPt, Polygon as SPg
    from shapely.ops import unary_union as su
    BY, BZ, BR = -17.77, 10.41, 3.08
    sec = su([SPt(BY, BZ).buffer(BR, 64), SPg([(BY - BR * 0.7071, BZ + BR * 0.7071), (BY, 14.8), (BY + BR * 0.7071, BZ + BR * 0.7071), (BY, BZ)])])
    from shapely.geometry.polygon import orient as _orient
    sec = _orient(sec, 1.0)                                                                  # CCW, else the extrusion is empty
    bore = mf.Manifold.extrude(mf.CrossSection([np.asarray(sec.exterior.coords)[:-1]]), 86.4 + 86.3).translate((0, 0, -86.3))
    assert bore.volume() > 0, 'bore cutter empty'
    bore = bore.transform(np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float))      # (y, z, x) -> (x, y, z)
    def measure(mode):
        old = d13.BORE_FILL; d13.BORE_FILL = mode; d13._CH.clear()
        try:
            c = d13.chair12(); plain = c['plain']; cut = c['cut_mf']
        finally:
            d13.BORE_FILL = old
        xs = []
        if mode == 'bands': xs = [(s * XR - d13.BORE_BAND_HW, 2 * d13.BORE_BAND_HW) for s in (1, -1)]
        elif mode == 'full': xs = [(-88.0, 176.0)]
        left = bore
        for x0, w in xs: left = left - mf.Manifold.cube((w, 20.0, 20.0)).translate((x0, BY - 10, 0))
        gap = round(left.min_gap(cut, 10.0), 3) if left.volume() > 0 else 10.0
        skins = []
        for s in (1, -1):
            for x in np.arange(-12.0, 12.01, 1.0):
                for y in np.arange(-21.5, -13.99, 0.5):
                    o = np.array([s * XR + x, y, 0.5])
                    if plain.contains([o])[0]: continue          # start must be channel air (at x 41.5 -+ 12 the wall / lip is there)
                    loc, _, _ = plain.ray.intersects_location([o], [[0, 0, 1.0]])
                    h = sorted(float(p[2]) for p in loc if p[2] > 0.5)
                    if len(h) >= 2: skins.append((round(h[1] - h[0], 2), round(float(s * XR + x), 1), round(float(y), 1), round(h[0], 2), [round(v, 2) for v in h[:6]]))
        mn = min(skins, key=lambda t: t[0]) if skins else (None,)
        # skins whose air above is the bore level (z 7.0..15): the bore-related minimum (the overall minimum may be another feature)
        bz = [t for t in skins if 7.0 <= t[3] + t[0] <= 15.0]
        mb = min(bz, key=lambda t: t[0]) if bz else None
        return dict(channel_roof_skin_min=mn[0], at_x_y_roofz=list(mn[1:4]) if skins else None, hits_at_min=mn[4] if skins else None,
                    skin_min_to_bore_level=mb[0] if mb else None, bore_level_at=list(mb[1:5]) if mb else None,
                    n_rays=len(skins), bore_left_to_lock_features=gap, plain_watertight=bool(plain.is_watertight),
                    odd_parity_rays=sum(1 for t in skins if len(t[4]) % 2 == 1))
    res = {m: measure(m) for m in ('bands', 'full', 'none')}
    d13._CH.clear()
    ok = res['bands']['skin_min_to_bore_level'] >= 4.0 and res['bands']['bore_left_to_lock_features'] >= 4.0
    red = res['none']['skin_min_to_bore_level'] < 4.0 and res['none']['bore_left_to_lock_features'] < 4.0
    RES['borefill'] = dict(rows=res, rule='channel-roof skin to the bore level (air at z 7..15 above the roof) >= 4, and the remaining bore to every lock feature >= 4 (ligament rule)',
                           observation='channel_roof_skin_min over ALL air (0.97 at x 41.5 - 12, y -18 = the TF tooth start, z 5.43-6.4, then air to z 20) is '
                                       'the same in every bore mode, so it is not the bore or the fill. Its rays read an odd number of hits (see odd_parity_rays / '
                                       'plain_watertight): treated as a mesh seam at the tooth start, UNRESOLVED, flagged for review / CAD (#26). The bore verdict '
                                       'uses skin_min_to_bore_level.',
                           control="BORE_FILL 'none' (bore as exported): both < 4 (red)", band_hw=d13.BORE_BAND_HW,
                           lockscan='lockscan12 (paper, round-12 rules: Ø24 spot, Ø18.4 pocket) is superseded: it rejects the round-13 pair on '
                                    'runner-to-spool with round-12 sizes regardless of the bore; the round-13 layout ligaments are proofs13.layout (PASS, '
                                    'proofs13_l paper_rerun) and the bore clearance is this check',
                           verdict='UNDETERMINED' if not red else ('PASS' if ok else 'FAIL'))
    print('borefill', RES['borefill']['verdict'], json.dumps(res), flush=True); save()


def p13():
    """lead step 5: the laptop's chair-dependent proofs (proofs13.py functions, unchanged formulas and controls), re-run here on the lane-A
    geometry (PRINT_FIX, LOCK_HOLES cap15, explicit membrane, D-cm-054 bore fill 'bands') with the repo chair STLs and car shells.
    P13=back,pan,... picks the functions. Results go to proofs13_l.json['p13'][key] with the run stamp; proofs13.json (the laptop record)
    is not touched. P13's own scratch (logs/, trap12/, print12/ ...) lands in work/ and is never committed."""
    import proofs13 as P13
    P13.OUTJ = os.path.join(TMP, 'proofs13_scratch_p13.json')
    if os.path.exists(P13.OUTJ): os.remove(P13.OUTJ)
    P13.RES.clear(); P13.RES.done.clear()
    B.chair_parts()                              # tacks / back read P.MESHES['chair_*'] directly (on the laptop an earlier proof had loaded them)
    out = dict(RES.get('p13', {}))
    for n in [x for x in os.environ.get('P13', '').split(',') if x]:
        t = time.time(); P13.RES.done.clear()
        getattr(P13, n)()
        for k in sorted(P13.RES.done):
            out[k] = dict(P13.RES[k]); out[k]['run'] = dict(RUN_STAMP, fn=n, s=round(time.time() - t, 1), bore_fill=d13.BORE_FILL)
            print('p13', n, k, out[k].get('verdict'), flush=True)
        RES['p13'] = out; save()


def pinch_l():
    """lead 15:16: proofs13.pinch13 (KEEP_RULE = the D-cm-053-pre rule: designed contact is ignored only where enclosed - the channel
    interior under the rail, the bolt-filled lock holes - everything else counts), split ONE CASE PER RUN because the whole pinch13 in
    one process was killed by the OS (exit 137). PINCH=<th>:<case> with case drop | slide_chair | slide_key | stack. Same scenes, same
    pinch.py arguments as pinch13; pinch.py's own control (overtravel to 4 mm must FAIL) is the red control of every row.
    Note: pinch.py judges 'closes through 5' (gap >= 5 then < 5); the lead's rule says < 5.5 openings are ignored, so points that only
    ever opened to 5.0-5.5 are counted here (conservative)."""
    import proofs13 as P13
    B.chair_parts()
    th_s, case = os.environ['PINCH'].split(':'); th = int(th_s)
    PY_, SK_ = P13.PY, P13.SK
    out = dict(RES.get('pinch_l', {}))
    d = os.path.join(TMP, f'pinch_{th}'); os.makedirs(d, exist_ok=True)
    def ex(m, n, Minv, dd=d):
        mm = m.copy(); mm.apply_transform(Minv); mm.apply_scale(0.001); mm.export(os.path.join(dd, n + '.stl'))
    if case == 'stack':
        d = os.path.join(TMP, 'pinch_stack'); os.makedirs(d, exist_ok=True)
        info, items = scene12('M', 0, 25, hardware=False, spools=False)
        for n, m, k, g in items:
            if g == 'spine': mm = deci(m, 0.4, 20000); mm.apply_scale(0.001); mm.export(os.path.join(d, n + '.stl'))
        key = 'stack: layer 25 slides down 60 onto the foot'
        out[key] = P13._run('pinchl_stack', [PY_, f'{SK_}/pinch.py', d, '--moving', 'layer25', '--fixed', 'foot', '--push=0,0,-1', '--travel', '60', '--n', '20000', '--concept', 'round 13 stack'])
    else:
        info, items = scene12('M', th, 0, hardware=False, spools=False)
        Minv = np.linalg.inv(info['M0'])
        zone = mf.Manifold.cube((160, 260, 40)).translate((-80, -100, -6))
        chm = to_tm(to_mf(chair12()['plain']) ^ zone); c2 = chm.copy(); c2.apply_scale(0.001)
        for n, m, k, g in items:
            if g in ('runner', 'spine'): ex(deci(m, 0.3, 20000), n, Minv)
        if case == 'drop':
            dd = os.path.join(d, 'drop'); os.makedirs(dd, exist_ok=True)
            for n, m, k, g in items:
                if g == 'runner':
                    src = deci(m, 0.3, 20000) if os.environ.get('PINCH_DECI') else m      # 30 deg drop: full-res runners exceed the proximity memory
                    mm = src.copy(); mm.apply_transform(B.T(0, L['drop'], 0) @ Minv); mm.apply_scale(0.001); mm.export(os.path.join(dd, n + '.stl'))
            c2.export(os.path.join(dd, 'chair.stl'))
            down = info['M0'][:3, :3].T @ np.array([0, 0, -1.0])
            key = f'{th} drop: chair base onto the runners'
            nn = os.environ.get('PINCH_N', '40000')      # 30 deg drop at 40000 hit trimesh's proximity memory limit (48.9 M candidate faces)
            out[key] = P13._run(f'pinchl_drop_{th}', [PY_, f'{SK_}/pinch.py', dd, '--moving', 'chair', '--fixed', 'runnerL,runnerR',
                                f"--push={','.join(f'{v:.5f}' for v in down)}", '--travel', '80', '--n', nn, f'--keep={P13.KEEP_RULE}', '--concept', f'round 13 drop {th}'])
            out[key]['n'] = int(nn); out[key]['runners_decimated'] = bool(os.environ.get('PINCH_DECI'))
        else:
            mv = case.split('_')[1]
            c2.export(os.path.join(d, 'chair.stl'))
            km = [m for n, m, k, g in items if n == 'key'][0]; ex(deci(km, 0.5, 20000), 'key', Minv)
            fixed = 'runnerL,runnerR,' + ','.join(n for n, m, k, g in items if g == 'spine')
            key = f'{th} slide 50 to the stop: {mv}'
            out[key] = P13._run(f'pinchl_slide_{th}_{mv}', [PY_, f'{SK_}/pinch.py', d, '--moving', mv, '--fixed', fixed, '--push=0,1,0',
                                '--travel', '50', '--n', '40000', f'--keep={P13.KEEP_RULE}', '--concept', f'round 13 slide {th} {mv}'])
    out[key]['run'] = dict(RUN_STAMP, bore_fill=d13.BORE_FILL)
    if isinstance(out[key].get('controls'), str): out[key]['controls'] = last_line(out[key]['controls'])   # P13._run puts raw stderr here on a crash
    if isinstance(out[key].get('rows'), list): out[key]['rows'] = [_scrub(r) for r in out[key]['rows']]
    RES['pinch_l'] = out; save()
    r = out[key]; print('pinch', key, r['verdict'], json.dumps(r.get('rows'))[:300], json.dumps(r.get('controls'))[:200], flush=True)


def scrub():
    """privacy fix (PR #23, public repo): crash entries keep one error line; every string is scrubbed of host paths. No re-run."""
    for k, v in RES.get('pinch_l', {}).items():
        if isinstance(v.get('controls'), str) and v.get('verdict', '').startswith('COULD NOT LOOK'):
            v['controls'] = last_line(v['controls'])
            v['note'] = 'crash entry: only the last error line is kept (the full traceback held host paths)'
    save(); print('scrubbed', OUTJ.split('/docs/', 1)[-1], flush=True)


def fillside():
    """D-cm-054 side effects: which OTHER air of today's base (besides the x-axis bore) the bore-fill boxes close. Volume of
    (fill box ∩ hull − base) minus the bore teardrop, per band; > 1 mm3 = the fill also blocks another feature (e.g. a pommel
    rod bore along y). Control: the 'full' fill (x +-88) must close more than the bore alone."""
    from shapely.geometry import Point as SPt, Polygon as SPg
    from shapely.ops import unary_union as su
    from shapely.geometry.polygon import orient as _orient
    B.chair_parts(); b0 = B.P.from_tm(P.MESHES['chair0_base']); hull = b0.hull()
    BY, BZ, BR = -17.77, 10.41, 3.08
    sec_ = _orient(su([SPt(BY, BZ).buffer(BR + 0.05, 64), SPg([(BY - BR * 0.7071, BZ + BR * 0.7071), (BY, 14.85), (BY + BR * 0.7071, BZ + BR * 0.7071), (BY, BZ)])]), 1.0)
    bore = mf.Manifold.extrude(mf.CrossSection([np.asarray(sec_.exterior.coords)[:-1]]), 200.0).translate((0, 0, -100.0))
    bore = bore.transform(np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float))
    air = hull - b0
    def closed(x0, w):
        box = mf.Manifold.cube((w, 8.0, 9.0)).translate((x0, -17.77 - 4.0, 6.9)) ^ hull
        other = (box ^ air) - bore
        v = other.volume()
        bb = other.bounding_box() if v > 0 else None
        return round(v, 2), ([round(float(c), 2) for c in bb] if bb else None)
    rows = {}
    for s in (1, -1):
        rows[f'band {"+x" if s > 0 else "-x"}'] = closed(s * XR - d13.BORE_BAND_HW, 2 * d13.BORE_BAND_HW)
    full = closed(-88.0, 176.0)
    worst = max(v[0] for v in rows.values())
    RES['fillside'] = dict(rows=rows, full_fill=full, rule='the fill closes no air of today\'s base except the x-axis bore (other air closed <= 1 mm3)',
                           control=dict(name="laptop 'full' fill x +-88", other_mm3=full[0], red=full[0] > worst),
                           verdict=('UNDETERMINED' if not full[0] > worst else ('PASS' if worst <= 1.0 else 'FAIL')),
                           note='bbox = where the extra closed air sits (x, y, z min .. max)')
    print('fillside', RES['fillside']['verdict'], json.dumps(RES['fillside']), flush=True); save()


def carsdiff():
    """lead step 2: shells13.py output (SHELLS/stl, regenerated from estimates.json) vs the laptop's committed estimates/stl (d560ed5).
    Per file: symmetric max vertex-to-surface distance and volume difference. Red control: one committed shell moved 1 mm must read >= 1."""
    ref_d = os.path.join(R1, 'research', 'cars', 'estimates', 'stl'); new_d = os.path.join(SHELLS, 'stl')
    rows = {}; worst = 0.0
    def dist(a, b):
        return max(float(np.abs(trimesh.proximity.signed_distance(b, a.vertices)).max()), float(np.abs(trimesh.proximity.signed_distance(a, b.vertices)).max()))
    for f in sorted(os.listdir(ref_d)):
        if not f.endswith('.stl'): continue
        a = trimesh.load(os.path.join(ref_d, f), force='mesh')
        if not os.path.exists(os.path.join(new_d, f)): rows[f] = dict(missing=True); worst = 9e9; continue
        b = trimesh.load(os.path.join(new_d, f), force='mesh')
        d = dist(a, b); rows[f] = dict(max_dist_mm=round(d, 4), d_volume_mm3=round(abs(a.volume - b.volume), 2)); worst = max(worst, d)
    extra = sorted(set(os.listdir(new_d)) - set(os.listdir(ref_d)))
    a = trimesh.load(os.path.join(ref_d, sorted(rows)[0]), force='mesh'); b = a.copy(); b.apply_translation((0, 1.0, 0))
    ctl = dist(a, b)
    RES['carsdiff'] = dict(rows=rows, worst_mm=round(worst, 4), extra_in_regenerated=extra, control=dict(name='a committed shell moved 1 mm', mm=round(ctl, 3), red=ctl >= 0.99),
                           verdict='UNDETERMINED' if ctl < 0.99 else ('PASS' if worst <= 0.05 and not extra else 'FAIL'),
                           rule='regenerated shells13 output = committed laptop shells within 0.05 mm (every file, no extras)')
    print('carsdiff', RES['carsdiff']['verdict'], RES['carsdiff']['worst_mm'], len(rows), extra, flush=True); save()


# ---------------------------------------------------------------- spool socket
def _frame(theta, yy):
    zb_ = d13.ztb(theta, yy); th_ = math.radians(theta)
    tv = np.array([0, math.cos(th_), math.sin(th_)]); nin = np.array([0, -math.sin(th_), math.cos(th_)])
    return zb_, tv, nin


def key_mesh(theta, yy, dimple, mode=None):
    """the spool's pill key (d13.spool_key13, as on spool13_sdf; dimple False = no bumps) on the runner bottom at station yy, runner frame"""
    xc = K['run_x']; zb_, tv, nin = _frame(theta, yy); o = np.array([xc, yy, zb_])

    def f(Pp):
        rel = Pp - o
        qq = np.c_[Pp[:, 0], yy + rel @ tv, zb_ + rel @ nin]
        d = d13.spool_key13(qq, (xc, yy), zb_, mode) if dimple else KT.pill_key(qq, (xc, yy), zb_, dimple=False)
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


def key_proud(mode, h=0.05):
    """how far the click bumps stand proud of the key's drafted flank: key at the origin (stand plane z 0), the max |y| of the
    bumped key minus the plain key in the band |x| <= 1, z = H/2 +- 0.15 (mesh step h)"""
    H = K['key_H']
    def band(dimple):
        f = (lambda P: d13.spool_key13(P, (0.0, 0.0), 0.0, mode)) if dimple else (lambda P: KT.pill_key(P, (0.0, 0.0), 0.0, dimple=False))
        m = KT.build(lambda P: np.maximum(f(P), np.maximum(np.abs(P[:, 0]) - 1.0, np.abs(P[:, 2] - H / 2) - 0.15)),
                     (-1.5, -8.0, H / 2 - 0.5, 1.5, 8.0, H / 2 + 0.5), h)
        return float(np.abs(m.vertices[:, 1]).max())
    return round(band(True) - band(False), 3)


def keybumps():
    """lead decision (8 Dec): the spool-key click bumps stand 0.4 proud of the DRAFTED flank (d13.KEY_BUMPS 'drafted'), so they
    press 0.2 into the socket's 0.2 clearance. Rule: proud 0.4 +- 0.1 (mesh h 0.05); engagement = proud - sock_c >= 0.1 (lower
    bound: it must click; the h 0.65 runner mesh can read 0.0 overlap at 0 deg, so the bound is taken from the fine key mesh); bump
    interference with the socket (overlap with bumps - plain, both stations, 15 deg runner) <= 2 mm3. Red control: kit8's own bumps
    (KEY_BUMPS 'kit8'): proud ~1.49, must FAIL."""
    flank = round(K['key_W'] / 2 - (d13.KEY_DATUM + K['key_H'] / 2) * math.tan(math.radians(K['key_draft'])), 3)
    rows = {}
    for mode in ('drafted', 'kit8'):
        proud = key_proud(mode)
        r = d13.runner12_local(15, 0); ov = []
        for yy in K['spool_y']:
            k0 = key_mesh(15, yy, False); k1 = key_mesh(15, yy, True, mode)
            ov.append(round((to_mf(r) ^ to_mf(k1)).volume() - (to_mf(r) ^ to_mf(k0)).volume(), 2))
        eng = round(proud - K['sock_c'], 3)
        ok = abs(proud - 0.4) <= 0.1 and eng >= 0.1 and max(ov) <= 2.0
        rows[mode] = dict(proud_mm=proud, engagement_mm=eng, bump_interference_mm3=ov, ok=ok)
        print('keybumps', mode, rows[mode], flush=True)
    red = not rows['kit8']['ok']
    RES['key_bumps'] = dict(rows=rows, rule=keybumps.__doc__.split('Rule: ')[1].split(' Red control')[0], control="KEY_BUMPS 'kit8' (must FAIL)",
                            flank_half_width_mid_mm=flank,verdict='UNDETERMINED' if not red else ('PASS' if rows['drafted']['ok'] else 'FAIL'),
                            run=_stamp())
    save()


def _pen(rail_mf, c, R, seg=96):
    """mesh penetration of a sphere (centre c, radius R) into rail_mf: R - the largest radius with no overlap (bisection)"""
    vol = lambda r: (rail_mf ^ mf.Manifold.sphere(r, seg).translate(tuple(c))).volume()
    if vol(R) <= 1e-5: return 0.0
    lo, hi = 0.0, R
    for _ in range(30):
        m = (lo + hi) / 2
        if vol(m) <= 1e-5: lo = m
        else: hi = m
    return round(R - lo, 3)


def click():
    """review #23 #2 / #27 #1 (8 Dec): the chair click bump must be REAL. Rule (round-12 intent: bump 0.7, clearance 0.4):
    sliding (dy 3..6 off the dimple, plain flank) the bump presses into the rail flank 0 < pen <= target + 0.05 (target
    click_bump - rail_c = 0.3); seated (dy 0, in the 0.6 dimple) pen <= 0.05 (it clicks home, no preload); and the bump stands
    proud of the tooth into the channel air (proud volume > 0). Mesh: d13.rail_heads (manifold, dimples in) vs manifold spheres.
    Red control: 'buried' (the old FS placement, centre on the vertical slot wall): pen 0 and proud 0 -> must FAIL."""
    rail = d13.rail_heads(XR)
    target = L['click_bump'] - L['rail_c']
    y0, y1 = L['teeth'][0]; yc = (y0 + y1) / 2                       # tooth TF centre = a dimple at position 0
    assert any(abs(yc - y) < 1e-6 for y in L['dimples']), 'tooth centre is not a dimple station'
    slot = to_mf(along_y(sbox(-SLOT_HW, -1.0, SLOT_HW, L['channel_h']), y0, y1, XR))
    mode0 = d13.CLICK_BUMP
    d13.CLICK_BUMP = 'none'; air = slot - d13.teeth_mf(XR); d13.CLICK_BUMP = mode0
    rows = {}
    for mode in ('flank', 'buried'):
        cx, cz = d13.click_bump_centres(XR, mode)[0]                 # the +x flank bump
        seat = _pen(rail, (cx, yc, cz), d13.CLICK_BUMP_R)
        slide = max(_pen(rail, (cx, yc + dy, cz), d13.CLICK_BUMP_R) for dy in (3.0, 4.0, 5.0, 6.0))
        proud = round((air ^ mf.Manifold.sphere(d13.CLICK_BUMP_R, 96).translate((cx, yc, cz))).volume(), 3)
        ok = 0 < slide <= target + 0.05 and seat <= 0.05 and proud > 0
        rows[mode] = dict(centre_xz=[round(cx - XR, 3), round(cz, 3)], pen_seated_mm=seat, pen_sliding_mm=slide, proud_mm3=proud, ok=ok)
        print('click', mode, rows[mode], flush=True)
    red = not rows['buried']['ok']
    RES['click'] = dict(rows=rows, target_interference_mm=round(target, 3), rule=click.__doc__.split('Rule ')[1].split(' Red control')[0],
                        control="'buried' (old FS placement) must FAIL", verdict='UNDETERMINED' if not red else ('PASS' if rows['flank']['ok'] else 'FAIL'),
                        run=_stamp())
    save()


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
                               note='runner mesh = d13.runner12_local (SDF h 0.65 + manifold rail heads); key = d13.spool_key13 in the bottom-face frame (h 0.2). The click bumps (0.4 proud of the drafted flank vs 0.2 clearance, lead 8 Dec) overlap by design: see overlap_with_bumps_mm3 and key_bumps.')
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
    pkey = 'print' if d13.LOCK_HOLES == 'cap15' else 'print_lockholes_' + d13.LOCK_HOLES      # variants kept apart for the cost table
    out = dict(RES.get(pkey, {}))
    for nm, mk, up, how in parts:
        m = mk(); up = up() if callable(up) else up
        p = os.path.join(TMP, 'print', nm + '.stl'); m.export(p)
        out[nm] = _run(f'print_{nm}', [PY, f'{SK}/printcheck.py', p, f'--up={up}', '--units', 'mm', '--concept', f'{nm}: {how}'])
        out[nm]['orientation'] = how
        out[nm]['run'] = RUN_STAMP
        if nm.startswith('runner'):
            th_, o_ = map(int, nm.split('_')[1:])
            out[nm]['nose_planes_from'] = d13.NOSE_SOURCE.get((th_, o_), 'none: theta 0 has no nose cut and no window (nose_lines not called)' if th_ == 0 else 'n/a')
            out[nm]['lock_holes'] = d13.LOCK_HOLES
        print(nm, out[nm]['verdict'], out[nm]['rows'], flush=True)
        RES[pkey] = out; save()


# ---------------------------------------------------------------- review must-fix #1: rail-head wall at the lock stations
RUNNERS = ((0, 0), (15, 0), (30, 0), (15, 56), (30, 66))
WALL_MIN = 1.5


def railwall():
    """must-fix #1: at the lock stations under a rail head (y -33.4 / -8.4) the lock-bore / flare teardrops (peak +x, print up) thin
    the rail head between the hole and its 45 deg flanks / click dimples. Measured in 3D on the meshes (manifold min_gap, exact on
    the manifold rail heads and cutters): gap between each lock cutter (clipped to the rail band z -4..5.9, i.e. without the hole
    mouth at the rail top) and the air around the uncut runner (box - runner0; the dimples are air). This is the true minimum wall
    in any direction, so it is <= the x-direction (horizontal) wall the review asks for. Also the gap to each click dimple sphere.
    Rule: >= 1.5 mm at both head stations of all five runners. Red control: LOCK_HOLES 'open' (flare teardrop uncapped, apex 10.1
    from the bore axis, past the flank at 9): must come back < 1.5. 'r13' (f59d2e4 shapes) is recorded as the before number."""
    def measure(R0, mode):
        out = {}
        for y in L['lock_runner']:
            ztop = 6.0 if any(h[0] <= y <= h[1] for h in L['heads']) else 0.0
            if not ztop: continue
            box = mf.Manifold.cube((36.0, 20.0, 9.9)).translate((XR - 18.0, y - 10.0, -4.0))
            air = box - R0
            cut = [c ^ box for c in d13.lock_cutters(y, ztop, mode)]
            gaps = [round(c.min_gap(air, 5.0), 3) for c in cut]
            yd = min(L['dimples'], key=lambda v: abs(v - y)); dim = {}
            for sx in (1, -1):
                c0 = np.array([XR + sx * 9.0, yd, 3.0]) + (1.5 - L['dimple_d']) * np.array([sx / math.sqrt(2), 0, -1 / math.sqrt(2)])
                sph = to_mf(trimesh.creation.icosphere(2, radius=1.5).apply_translation(c0))
                dim['+x' if sx > 0 else '-x'] = round(min(c.min_gap(sph, 5.0) for c in cut), 3)
            out[str(y)] = dict(per_cutter=gaps, wall=min(gaps), to_dimple=dim)
        return out
    rows = []; ok = True; red = True
    for th, o in RUNNERS:
        d13._RB.pop((th, o), None); d13.runner12_local(th, o); R0 = d13._RB0[(th, o)]     # the uncut runner does not depend on LOCK_HOLES
        res = {m: measure(R0, m) for m in ('cap15', 'r13', 'open', 'round')}
        w = {m: min(v['wall'] for v in res[m].values()) for m in res}
        good = w['cap15'] >= WALL_MIN; bad = w['open'] < WALL_MIN
        ok &= good; red &= bad
        rows.append(dict(runner=f'{th}_{o}', min_wall=w, stations=res, ok=good, control_red=bad))
        print('railwall', th, o, w, flush=True)
    RES['railwall'] = dict(rows=rows, rule=f'3D wall from each lock cutter to the air (flanks, dimples) >= {WALL_MIN} mm at the head stations, all five runners (LOCK_HOLES cap15)',
                           control="LOCK_HOLES 'open' (uncapped flare teardrop): wall < 1.5 (red)", before="LOCK_HOLES 'r13' (f59d2e4)",
                           hand='cap15: bore 1.73 (full teardrop below z -1.5 to the rail root corner), flare 1.70 (flank at z 3), dimple 1.60; '
                                'r13: bore 0.87 horizontal at the root corner (the review read 0.62 normal), flare 1.06, dimple 0.73',
                           verdict='UNDETERMINED' if not red else ('PASS' if ok else 'FAIL'))
    print('railwall', RES['railwall']['verdict'], flush=True); save()


# ---------------------------------------------------------------- print pass: the proofs the changed parts touch
ANTISPIN_MAX_DEG = 5.0
ANTISPIN_RULE = ('fixed before the run (review, 6 Dec): (1) analytic free play of the M6 nut (AF 10) in the hex pocket (AF 10.3), nut '
                 'centred, <= 5 deg; (2) mesh: the aligned nut fits (overlap <= 0.5 mm3) and, turned 5 deg, it hits the pocket walls '
                 '(overlap > 0.5 mm3), the overlap not falling from 5 to 30 deg.')


def antispin_free_play(nut_af, pocket_af, pocket_r=None):
    """deg the centred hex nut turns before a corner meets a pocket flat: Rc cos(30 - phi) = AF_pocket / 2, Rc = AF_nut / sqrt 3.
    A round pocket of radius >= Rc never stops it (360). Hand: AF 10 in AF 10.3 -> 3.12 deg."""
    rc = nut_af / math.sqrt(3)
    if pocket_r is not None: return 360.0 if pocket_r >= rc else 0.0
    h = pocket_af / 2
    if h >= rc: return 360.0
    return 30.0 - math.degrees(math.acos(h / rc))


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
    an, an_ctl = antispin_free_play(10.0, 10.3), antispin_free_play(10.0, None, 5.8)
    hit = res[False][5] > 0.5 and all(res[False][a] <= res[False][b] for a, b in ((5, 10), (10, 15), (15, 20), (20, 30)))
    fits = res[False][0] <= 0.5
    ok = an <= ANTISPIN_MAX_DEG and fits and hit
    red = an_ctl > ANTISPIN_MAX_DEG and max(res[True].values()) <= 0.5
    RES['foot_nut_antispin'] = dict(hex_pocket=res[False], control_round_pocket=res[True],
                                   analytic_free_play_deg=round(an, 2), control_analytic_free_play_deg=round(an_ctl, 2) if an_ctl < 360 else 'free (360)',
                                   rule=ANTISPIN_RULE,
                                   superseded_rules=['run 1: ">= 5 mm3 at every 10-30 deg" (4.98 at 10 deg read FAIL)',
                                                     'run 2 (ac0d923): "contact within 10 deg, rising to >= 5 mm3 by 30 deg" (written after run 1)'],
                                   control='round Ø11.6 pocket: analytic free play 360 deg and mesh overlap <= 0.5 mm3 at every angle (red)',
                                   verdict='UNDETERMINED' if not red else ('PASS' if ok else 'FAIL'))
    print('foot_nut', RES['foot_nut_antispin']['verdict'], res, flush=True); save()


FRONT_AREA_TOL = 0.01


def front_area(m, tol=0.25):
    """area of the mesh faces lying on the front face u 0 and facing -u (the face that mates the next part's rear face)"""
    n, c = m.face_normals, m.triangles_center
    sel = (n[:, 0] < -0.98) & (np.abs(c[:, 0]) < tol)
    return round(float(m.area_faces[sel].sum()), 1)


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
        return [round(float(m.bounds[0][0]), 2), round(float(m.bounds[1][0]), 2), front_area(m)]
    for n in ('layer11', 'layer25', 'layer44', 'foot'):
        for th in (0, 15, 30):
            a, b = ext(n, th, False), ext(n, th, True)
            good_u = max(abs(a[0] - b[0]), abs(a[1] - b[1])) <= 0.1
            good_a = abs(a[2] - b[2]) <= FRONT_AREA_TOL * a[2]
            ok &= good_u and good_a
            rows.append(dict(part=n, theta=th, u_before=a[:2], u_after=b[:2], front_area_before=a[2], front_area_after=b[2], ok=good_u and good_a))
    c0, c1 = ext('layer25', 15, False), ext('layer25', 15, True, tweak=1.0)
    red_u = max(abs(c0[0] - c1[0]), abs(c0[1] - c1[1])) > 0.1
    a0, a30 = ext('layer11', 0, True)[2], ext('layer11', 30, True)[2]            # front-area control: the 0 and 30 deg tilt-code grooves differ
    red_a = abs(a0 - a30) > FRONT_AREA_TOL * a0
    red = red_u and red_a
    tc = {f'key {a} -> stack {b}': P13.tongue_entry(a, b) for a in (0, 15, 30) for b in (0, 15, 30)}
    wrong = [v for k, v in tc.items() if k.split()[1] != k.split()[-1]]; right = [v for k, v in tc.items() if k.split()[1] == k.split()[-1]]
    ctl_tc = P13.tongue_entry(0, 0)
    RES['stack_unchanged'] = dict(rows=rows, rule=f'u extent within 0.1 mm and front-face area (faces at u 0 facing -u) within {FRONT_AREA_TOL:.0%}, before vs after',
                                  control=dict(name='layer 25 at 15 deg built 1 mm thinner (u); layer11 front face at 0 vs 30 deg (area)',
                                               u=[c0[:2], c1[:2]], red_u=red_u, area_0_30=[a0, a30], red_area=red_a, red=red),
                                  verdict='UNDETERMINED' if not red else ('PASS' if ok else 'FAIL'),
                                  note='stop gap: pending (chair STLs). This check only shows that the print pass did not move the stack parts\' mating faces (u extents, front-face area); it is not a stop-gap proof.')
    RES['tilt_code'] = dict(matrix=tc, min_wrong_stop_short=min(wrong), max_right=max(right), control=dict(name='same-tilt pair enters fully', value=ctl_tc, red=ctl_tc < 0.05),
                            verdict='UNDETERMINED' if ctl_tc >= 0.05 else ('PASS' if min(wrong) >= 1.0 and max(right) < 0.05 else 'FAIL'),
                            note='2D, proofs13.tongue_entry on the unchanged tongue / groove (the print pass does not touch them)')
    print('stack', RES['stack_unchanged']['verdict'], 'tilt', RES['tilt_code']['verdict'], flush=True); save()


def tentwall():
    """review #6: layer11 (rear grooves B, C, F + the 50 deg tents that make their roofs 3-4 mm deeper toward the front face).
    Minimum wall (manifold min_gap, 3D) from the rear-groove cavity, clipped inside the outline and to u <= t - 0.3 (no rear mouth),
    to each front-face feature: the air in front of the front face (u <= 0 over the outline), the tilt-code groove, the M6 hole,
    the M6 head pocket. 0 / 15 / 30 deg (the groove differs), PRINT_FIX before (no tent) and after. SDF meshes at h 0.25.
    Rule: >= 1.5. Red control: the after-cavity moved toward the front by (its wall + 0.5) must read < 1.5."""
    t, h = 11.0, 0.25; rear = d13.REAR_CODES[11]; ws = L['stack_screw_w']
    fS = KT._o('spine', lambda: KT.sdf2(KT.spine_outline(), 0.2))
    b = (-5.0, -K['spine_w'] / 2 - 2, -K['spine_h'] / 2 - 2, t + 1, K['spine_w'] / 2 + 2, K['spine_h'] / 2 + 2)
    def clip(dd, u, v, w): return np.maximum(np.maximum(dd, u - (t - 0.3)), fS(v, w))
    def cavity(fix):
        d13.PRINT_FIX = fix
        try:
            return to_mf(KT.build(lambda q: clip(d13.rear_groove_cavity(q, t, rear), q[:, 0], q[:, 1], q[:, 2]), b, h))
        finally:
            d13.PRINT_FIX = True
    def features(th):
        fG = KT.sdf2(d13.tongue_poly(th, 0.4), 0.1)
        def p_(q): return np.stack([q[:, 1], q[:, 2], q[:, 0]], -1)
        fs = {'front face air': lambda q: np.maximum(np.maximum(q[:, 0], -4.0 - q[:, 0]), fS(q[:, 1], q[:, 2]) - 1.0),
              'tilt-code groove': lambda q: np.maximum(fG(q[:, 1], q[:, 0]), np.maximum(L['groove_w'][0] - q[:, 2], q[:, 2] - L['groove_w'][1])),
              'M6 hole': lambda q: S.cyl_z(p_(q), (0, ws), 3.3, -5, t + 5),
              'M6 head pocket': lambda q: S.cyl_z(p_(q), (0, ws), 5.6, -5, 3.8)}
        return {k: to_mf(KT.build(lambda q, f=f: clip(f(q), q[:, 0], q[:, 1], q[:, 2]) if k != 'front face air' else f(q), b, h)) for k, f in fs.items()}
    cav = {fix: cavity(fix) for fix in (False, True)}
    rows = []; ok = True; red = True
    for th in (0, 15, 30):
        F = features(th)
        g = {fix: {k: round(cav[fix].min_gap(m, 8.0), 3) for k, m in F.items()} for fix in (False, True)}
        wall = min(g[True].values()); good = wall >= WALL_MIN; ok &= good
        moved = cav[True].translate((-(wall + 0.5), 0, 0))
        ctl = min(moved.min_gap(m, 8.0) for m in F.values()); bad = ctl < WALL_MIN; red &= bad
        rows.append(dict(theta=th, after=g[True], before=g[False], min_wall_after=wall, ok=good, control_moved_mm=round(wall + 0.5, 2), control_wall=round(ctl, 3), control_red=bad))
        print('tentwall', th, rows[-1], flush=True)
    # re-review c: the 1.50 minimum is the B / C groove (lanes v +-7.5) to the M6 hole (Ø6.6 at v 0, w 24), not the tent. Analytic, from
    # the constants: groove half-width at the dovetail head (and under the tent) = lane_head / 2 + sock_c; the groove runs up through w 24.
    an = K['domino']['C'] - (K['lane_head'] / 2 + K['sock_c']) - 3.3
    tent_apex = min(min(v for k, v in r_['after'].items() if k != 'M6 hole') for r_ in rows)
    pre = all(abs(r_['after']['M6 hole'] - r_['before']['M6 hole']) < 0.05 for r_ in rows)
    at_limit = pre and abs(an - WALL_MIN) < 0.05
    v_ = 'UNDETERMINED' if not red else ('FAIL' if not ok else ('AT LIMIT (pre-existing, analytic = limit; UNDET at h 0.25 mesh)' if at_limit else 'PASS'))
    RES['tentwall_layer11'] = dict(rows=rows, rule=f'3D wall from the rear-groove cavity (+ tents) to every front-face feature >= {WALL_MIN} mm',
                                   control='the cavity moved toward the front by (its wall + 0.5): < 1.5 (red)', mesh=f'SDF h {h}, no smooth-subtract rounding (cutters as drawn)',
                                   analytic_groove_to_m6=dict(value=round(an, 3), formula="domino lane v 7.5 - (lane_head 5 / 2 + sock_c 0.2) - M6 r 3.3",
                                                              pre_existing=pre, note='the tent does not change it; carry to CAD (#26) as a named constant check'),
                                   tent_apex_min_wall=tent_apex,
                                   verdict=v_)
    save()


def membrane():
    """review #7: the foot's 0.4 sacrificial membrane (u 2.1-2.5 over the nut pocket) must exist in the meshes the print check reads.
    Rays along +u (the M6 axis) at (v, w) = (0, ws) and 4 points 1.5 off-axis (inside the Ø6.6 hole). Present = a hit pair (enter
    + leave) with both hits in u 1.9..2.7 on every ray. Meshes: the production foot (stack_part, h 0.5) and a fine crop (h 0.1).
    Red control: the same fine crop with PRINT_FIX False (blind hole, no membrane): no hit pair in u 1.9..2.7."""
    ws = L['stack_screw_w']; Tt = K['foot_t']
    rays = [(0.0, ws)] + [(dv, ws + dw) for dv, dw in ((1.5, 0), (-1.5, 0), (0, 1.5), (0, -1.5))]
    def hits(m):
        out = []
        for v, w in rays:
            loc, _, _ = m.ray.intersects_location([[-10.0, v, w]], [[1.0, 0, 0]], multiple_hits=True)
            out.append(sorted(round(float(p[0]), 2) for p in loc))
        return out
    def present(hs): return all(sum(1 for x in h_ if 1.9 <= x <= 2.7) >= 2 for h_ in hs)
    def crop(fix):
        d13.PRINT_FIX = fix
        try:
            f, _ = d13.foot12_sdf(15)
            fc = lambda q: np.maximum(f(q), np.maximum(np.abs(q[:, 1]) - 9.0, np.abs(q[:, 2] - ws) - 9.0))   # closed crop
            return KT.build(fc, (-2.0, -9.0, ws - 9.0, Tt + 2, 9.0, ws + 9.0), 0.1)
        finally:
            d13.PRINT_FIX = True
    prod = stack_part('foot', 15)
    res = dict(production_h05=hits(prod), fine_h01=hits(crop(True)), control_fine_no_membrane=hits(crop(False)))
    ok_prod, ok_fine = present(res['production_h05']), present(res['fine_h01'])
    red = not present(res['control_fine_no_membrane'])
    RES['foot_membrane'] = dict(rays_vw=rays, hits_u=res, present_production=ok_prod, present_fine=ok_fine,
                                rule='a hit pair in u 1.9..2.7 on all 5 rays, in the production mesh (the one printcheck reads)',
                                control='fine crop with PRINT_FIX False (no membrane): no pair (red)',
                                note='if the production mesh loses it (h 0.5 > 0.4), the foot print PASS is not on the designed part: rebuild finer',
                                verdict='UNDETERMINED' if not red else ('PASS' if ok_prod else 'FAIL'))
    print('membrane', RES['foot_membrane']['verdict'], json.dumps(res)[:400], flush=True); save()


def _probe_l(tag, d, fixed, box, into, ctl, concept, step='0.5'):
    cmd = [PY, f'{SK}/probe.py', 'trap', d, '--fixed', fixed, f'--box={box}', '--step', step, f'--into={into}', f'--ctl-at={ctl}', '--concept', concept]
    t = time.time(); r = subprocess.run(cmd, capture_output=True, text=True)
    open(os.path.join(TMP, 'logs', f'trap_{tag}.log'), 'w').write(' '.join(cmd) + '\n' + r.stdout + r.stderr)
    tail = [l for l in r.stdout.splitlines() if l.strip()]
    deep = [l for l in tail if 'TRAP-KITOFF' in l]; ctl_l = [l for l in tail if 'control' in l]
    return dict(rc=r.returncode, verdict={0: 'PASS', 1: 'FAIL', 2: 'UNDETERMINED'}.get(r.returncode, 'ERROR (could not look)'), s=round(time.time() - t, 1),
                row=deep[-1] if deep else (tail[-3:] if tail else r.stderr[-400:]), control=ctl_l[-1] if ctl_l else None)


def trap_layers():
    """review #8: probe.py trap (kit off: a 5.5 finger, 12 finger, TRAP-KITOFF deepest 5.5-12 region < 10 mm) on the layer25 vents
    (5.0 wide teardrops through v) and the layer44 window (50 deg diamond, 26.2 x 22, 80 / 100 deg corners, through v). The finger comes
    from the +v side face (into -v); the box spans the whole part. Control (probe.py's own): a 7.5 x 40 slot cut from the +v face at
    mid-thickness must FAIL. Layer25 at 0 and 30 deg (thickest / thinnest), layer44 at 15."""
    out = {}
    for n, th in (('layer25', 0), ('layer25', 30), ('layer44', 15)):
        d = os.path.join(TMP, 'trap', f'{n}_{th}'); os.makedirs(d, exist_ok=True)
        m = stack_part(n, th).copy(); bx = m.bounds; m.apply_scale(0.001); m.export(os.path.join(d, 'part.stl'))
        # margins: >= 8 all round and 10 on the entry (+v) side, so a 12 finger (cl >= 6) fits in the air at the mouth and around the
        # part. The first run used 2 / 6: no 12 centre was reachable at the mouth, so every 5.5 point in the box read as a trap (39 mm,
        # region = the whole box): an instrument setup error, not the part.
        lo = (bx[0][0] - 8, bx[0][1] - 8, bx[0][2] - 8); hi = (bx[1][0] + 8, bx[1][1] + 10, bx[1][2] + 8)
        ctl = f'{(bx[0][0] + bx[1][0]) / 2:.1f},{bx[1][1]:.1f},{ws_ctl(n):.1f}'
        out[f'{n} {th}'] = _probe_l(f'{n}_{th}', d, 'part', f'{lo[0]:.1f},{lo[1]:.1f},{lo[2]:.1f}:{hi[0]:.1f},{hi[1]:.1f},{hi[2]:.1f}', '0,-1,0', ctl,
                                    f'{n} {th} deg: vents / window from the side face', step='0.6')
        print('trap', n, th, out[f'{n} {th}'], flush=True)
    # green control (re-review b): a plain block of layer25's size with one Ø13 hole through v at the vent zone must PASS with the
    # same box / step / direction (a 12 finger goes through a Ø13): shows the probe does not flag good openings.
    d = os.path.join(TMP, 'trap', 'green'); os.makedirs(d, exist_ok=True)
    bx = stack_part('layer25', 0).bounds
    blk = mf.Manifold.cube(tuple(float(v) for v in (bx[1] - bx[0]))).translate(tuple(float(v) for v in bx[0]))
    hole = mf.Manifold.cylinder(80.0, 6.5, circular_segments=64).rotate((90.0, 0.0, 0.0)).translate(((bx[0][0] + bx[1][0]) / 2, 40.0, -8.0))
    g = to_tm(blk - hole); g.apply_scale(0.001); g.export(os.path.join(d, 'part.stl'))
    lo = (bx[0][0] - 8, bx[0][1] - 8, bx[0][2] - 8); hi = (bx[1][0] + 8, bx[1][1] + 10, bx[1][2] + 8)
    green = _probe_l('green', d, 'part', f'{lo[0]:.1f},{lo[1]:.1f},{lo[2]:.1f}:{hi[0]:.1f},{hi[1]:.1f},{hi[2]:.1f}', '0,-1,0',
                     f'{(bx[0][0] + bx[1][0]) / 2:.1f},{bx[1][1]:.1f},30.0', 'green control: block with a Ø13 through hole', step='0.6')
    print('trap green', green['verdict'], green['row'][:200], flush=True)
    vs = [v['verdict'] for v in out.values()]
    gok = green['verdict'] == 'PASS'
    RES['trap_layers'] = dict(rows=out, green_control=green,
                              rule='probe.py TRAP-KITOFF < 10 mm from the side face (its own 7.5 x 40 slot control must FAIL, and the green control '
                                   '- a block with a Ø13 through hole - must PASS; else UNDETERMINED)',
                              verdict='UNDETERMINED' if not gok else ('FAIL' if 'FAIL' in vs else ('PASS' if all(v == 'PASS' for v in vs) else 'UNDETERMINED')))
    save()


def trap_m6():
    """re-review b: the M6 stack-screw hole (Ø6.6 along u at v 0, w 24, through every layer; the head pocket Ø11.2 x 3.8 on the front)
    is a 5.5-finger opening whenever the screw is out. Probe it ALONG u, from the front face (into +u) and from the rear face (into
    -u), on layer11 / 25 / 44 (0 deg) and the foot (blind, behind the membrane). Box: the hole +- 14 in v / w, 10 of air at both faces.
    Controls: probe.py's slot (red); green = the same layer with the hole filled (stack_part on a copy with a Ø6.6 plug) must PASS."""
    ws = L['stack_screw_w']; out = dict(RES.get('trap_m6', {}).get('rows', {}))
    parts = os.environ.get('M6_PARTS', 'layer11,layer25,layer44,foot').split(',')
    for n in parts:
        m = stack_part(n, 0); bx = m.bounds; u0, u1 = float(bx[0][0]), float(bx[1][0])
        plug = mf.Manifold.cylinder(u1 - u0 + 2.0, 5.7, circular_segments=64).rotate((0.0, 90.0, 0.0)).translate((u0 - 1.0, 0.0, ws))
        for tag, part_m in (('as designed', to_mf(m)), ('green: hole and pocket filled', to_mf(m) + plug)):
            for into, face in (('1,0,0', 'front'), ('-1,0,0', 'rear')):
                d = os.path.join(TMP, 'trap', f'm6_{n}_{face}_{"g" if tag.startswith("green") else "d"}'); os.makedirs(d, exist_ok=True)
                t_ = to_tm(part_m); t_.apply_scale(0.001); t_.export(os.path.join(d, 'part.stl'))
                # box inside the spine outline in (v, w) (stadium 40 x 66, R20 ends: at v +-8 the top is at w 31.3): only the hole, the
                # head pocket and 10 of air at both faces. The first run used v +-14, w 10..38, which reached past the rounded top into
                # thin air slivers only a 5.5 finger fits: its green control (hole filled) failed too (20 / 39 mm) - a setup error.
                box = f'{u0 - 10:.1f},-8.0,{ws - 7:.1f}:{u1 + 10:.1f},8.0,{ws + 6:.1f}'
                ctl = f'{(u0 if face == "front" else u1):.1f},0.0,{ws:.1f}'
                r = _probe_l(f'm6_{n}_{face}', d, 'part', box, into, ctl, f'{n} M6 hole from the {face} face ({tag})', step='0.5')
                out[f'{n} {face} ({tag})'] = r
                print('trap_m6', n, face, tag, r['verdict'], str(r['row'])[str(r['row']).find('"value"'):][:260], flush=True)
                RES['trap_m6'] = dict(RES.get('trap_m6', {}), rows=out); save()          # one row at a time (the first run was killed)
    green_ok = all(v['verdict'] == 'PASS' for k, v in out.items() if 'green' in k)
    des = [v['verdict'] for k, v in out.items() if 'green' not in k]
    # analytic (re-check of 6faa0f2): the Ø6.6 hole (a 5.5 finger fits, a 12 does not) runs through the whole layer, with the Ø11.2 x 3.8
    # head pocket (< 12) on the front, so the honest trap depth is the layer thickness. The probe reads more because its region carries
    # on into the air beyond the far face. The foot's hole is blind behind the 0.4 membrane.
    analytic = {n: dict(through=n != 'foot', depth_mm=round(float(L['layers'][('layer11', 'layer25', 'layer44').index(n)]), 1) if n != 'foot' else 0.0)
                for n in ('layer11', 'layer25', 'layer44', 'foot')}
    layers_trap = [n for n, a in analytic.items() if a['through'] and a['depth_mm'] >= 10.0]
    if layers_trap:
        v_ = f"FAIL (analytic: Ø6.6/Ø11.2 through {'/'.join(str(int(analytic[n]['depth_mm'])) for n in layers_trap)}; probe green rows " \
             f"{'PASS' if green_ok else 'UNDET'})"
    else:
        v_ = 'UNDETERMINED' if not green_ok else ('FAIL' if 'FAIL' in des else ('PASS' if all(v == 'PASS' for v in des) else 'UNDETERMINED'))
    RES['trap_m6'] = dict(rows=out, rule='probe.py TRAP-KITOFF < 10 mm along u (screw out, part off the stack)',
                          controls='probe.py slot (red) per row; green = the same part with the M6 hole and head pocket filled must PASS',
                          analytic=analytic, honest_depth='the layer thickness (11 / 25 / 44 mm); the probe numbers (16-55) include the air beyond the far face',
                          probe_designed_rows=des, verdict=v_,
                          note='a FAIL here is a deviation question for the owner (screw always in when the layers are reachable), not a geometry fix')
    save()


def ws_ctl(n):
    """w of the control slot mouth: clear of the vents (w -20 / -8 / 4) and window (w -8 +- 11); the slot is 20 tall"""
    return 30.0 if n == 'layer25' else 22.0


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
    for n in (ARGS or ['socket', 'print', 'foot_nut', 'stack', 'paper', 'railwall', 'tentwall', 'membrane', 'trap_layers', 'trap_m6']):
        {'socket': socket, 'print': printc, 'foot_nut': foot_nut, 'stack': stack_thickness, 'paper': paper, 'railwall': railwall,
         'tentwall': tentwall, 'membrane': membrane, 'trap_layers': trap_layers, 'trap_m6': trap_m6, 'baseref': baseref, 'carsdiff': carsdiff, 'borefill': borefill, 'p13': p13, 'pinch': pinch_l, 'scrub': scrub, 'fillside': fillside, 'keybumps': keybumps, 'click': click}[n]()
