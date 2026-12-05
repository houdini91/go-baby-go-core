# lane 32 (reviews2 mech-strength finding 1): STANDING mesh-section sweep of the plug strength.
# For every t' in the sweep the REAL carrier mesh is cut by the S-frame plane t' = const; the section (d' -3 .. 19.6 = the plug + its
# skin, every hole the mesh has: bolt channel, web slots, foot cavity, pin bores, nut pockets, spring bores) is rasterised at 0.1 mm by
# ray parity, and its A, I_vert, I_lat, centroid and EXTREME FIBRES (both sides) go into l32/strength_d.plug_x with the same xi contact
# model (loads behind the cut only). One contact solve per load case, re-used for every section.
# usage: <l10venv py> l32/plug_sweep.py <stl dir> <carrier stem> [t0 t1 step]   (default -14 9 0.25)
#   env CTL=1: NEGATIVE CONTROL = the idealised lane 28 section (no mesh) at every t' (it must give lane 28/31's throat numbers and no
#   t' dependence of the section), env MIN=2.0 the pass bar. Exit 1 when any section is below MIN (so checks.sh can gate on it).
import os, sys, glob, json, math, numpy as np, trimesh
from matplotlib.path import Path
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'checks')); import sframe
OUT0 = os.path.abspath(os.environ.get('OUT', os.getcwd()))   # skill: before strength_d's chain chdir()s
ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
os.environ.setdefault('E', '8.0'); os.environ.setdefault('ZB', '230.5,257.5'); os.environ.setdefault('TAG', 'E8_l32_sweep')
import importlib.util
spec = importlib.util.spec_from_file_location('sd', os.path.join(H, 'strength_d.py')); sd = importlib.util.module_from_spec(spec); spec.loader.exec_module(sd)
D, STEM = os.path.abspath(ARGS[0]), ARGS[1]
T0, T1, DT = (float(x) for x in ARGS[2:5]) if len(ARGS) >= 5 else (-14.0, 9.0, 0.25)
MIN = float(os.environ.get('MIN', '2.0')); CTL = os.environ.get('CTL') == '1'
def left(stem):
    fs = sorted(glob.glob(os.path.join(D, stem + '*.stl')))
    if not fs: sys.exit('NO MESH for %r in %s (could not look: not a pass)' % (stem, D))
    for f in fs:
        m = trimesh.load(f, force='mesh'); m.apply_scale(1000.)
        if m.bounds.mean(0)[0] > 0: return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False), f
    sys.exit('no LEFT (x > 0) mesh for %r' % stem)
# env PINMOVE='old,new' (Phase 1 local estimate of moving the static pins along t' on the EXISTING mesh): in each section the old
# pin columns (|z - PIN_Z| <= 4.8, t' within 4.8 of old) are FILLED across the plug's solid d' span read 6 mm further into the plug
# (z 228 / 260: full solid rows beside the channel), then the new holes are CUT: the hex pocket as its circumscribed circle r 4.62
# (conservative) from the inner face (d' 0.5) to the nut top NUT_TOP, the bore r 2.75 from NUT_TOP - 0.7 to the face. Pin axis taken
# along d' (S tilt < 0.2 mm over the plug, from the ps1d nut / pin STL bounds). Control: PINMOVE='-3.2,-3.2' must reproduce the mesh.
PINMOVE = [float(x) for x in os.environ['PINMOVE'].split(',')] if os.environ.get('PINMOVE') else None
PIN_Z = (222.0, 266.0); NUT_TOP = float(os.environ.get('NUT_TOP', '11.1')); HEX_R = 8.0 / math.sqrt(3); BORE_R = 2.75
HEXFLAT = os.environ.get('HEXFLAT') == '1'
def pinmove(k, Dd, Z, t):
    k = k.copy(); t_old, t_new = PINMOVE
    for zp, zr in ((222.0, 228.0), (266.0, 260.0)):
        if abs(t - t_old) <= 4.8:
            j = np.argmin(abs(Z[0] - zr)); row = k[:, j]
            if row.any():
                d0, d1 = Dd[row, 0].min(), Dd[row, 0].max()
                k |= (abs(Z - zp) <= 4.8) & (Dd >= d0) & (Dd <= d1)
        dt = abs(t - t_new)
        if HEXFLAT and dt < 4.0:    # env HEXFLAT=1: the real AF 8 hex with its flats facing +-t' (corners along z, r 4.62)
            hz = HEX_R * (1 - 0.5 * dt / 4.0); k &= ~((abs(Z - zp) < hz) & (Dd >= 0.5) & (Dd <= NUT_TOP))
        elif not HEXFLAT and dt < HEX_R:
            hz = math.sqrt(HEX_R ** 2 - dt ** 2); k &= ~((abs(Z - zp) < hz) & (Dd >= 0.5) & (Dd <= NUT_TOP))
        if dt < BORE_R:
            bz = math.sqrt(BORE_R ** 2 - dt ** 2); k &= ~((abs(Z - zp) < bz) & (Dd >= NUT_TOP - 0.7))
    return k
def section(car, t, res=0.1):
    sl = car.section(plane_origin=[0, t, 0], plane_normal=[0, 1, 0])
    if sl is None: return None
    ds = np.arange(-3, 19.6, res) + res / 2; zs = np.arange(205, 305, res) + res / 2
    Dd, Z = np.meshgrid(ds, zs, indexing='ij'); pts = np.c_[Dd.ravel(), Z.ravel()]; inside = np.zeros(len(pts), bool)
    for pl in sl.discrete: inside ^= Path(pl[:, [0, 2]]).contains_points(pts)
    k = inside.reshape(Dd.shape)
    if PINMOVE: k = pinmove(k, Dd, Z, t)
    if k.sum() == 0: return None
    a = res * res; A = k.sum() * a; dc = Dd[k].mean(); zc = Z[k].mean()
    Iv = ((Z[k] - zc) ** 2).sum() * a; Il = ((Dd[k] - dc) ** 2).sum() * a
    cz = max(Z[k].max() + res / 2 - zc, zc - Z[k].min() + res / 2); cd = max(Dd[k].max() + res / 2 - dc, dc - Dd[k].min() + res / 2)
    Idz = ((Dd[k] - dc) * (Z[k] - zc)).sum() * a
    return dict(t=float(t), A=float(A), Iv=float(Iv), Il=float(Il), dc=float(dc), zc=float(zc), cz=float(cz), cd=float(cd),
                wd=float(Dd[k].max() - Dd[k].min() + res), hz=float(Z[k].max() - Z[k].min() + res), Idz=float(Idz),
                pts=np.c_[Dd[k], Z[k]][::7].tolist())
ts = np.round(np.arange(T0, T1 + 1e-9, DT), 3)
if CTL:
    car, f = None, 'CTL (idealised lane 28 PLUG_SEC, no mesh)'
else:
    car, f = left(STEM)
print('mesh', f, '| sweep t\'', T0, T1, DT, '| bar', MIN, flush=True)
secs = []
for t in ts:
    if CTL:
        A_, Iz, Id_, wd, hz = sd.S.PLUG_SEC; secs.append(dict(t=float(t), A=A_, Iv=Iz, Il=Id_, dc=11.0, zc=255.0, cz=hz / 2, cd=wd / 2, wd=wd, hz=hz))
    else:
        s = section(car, t)
        if s is None: print(f"t' {t:7.2f}: NO SECTION (could not look)"); secs.append(None); continue
        secs.append(s)
# three readings per section: REV = the reviewer's (real A / I, lane 28 fibres hz/2 = 45, wd/2 = 8.5 about (11, 255));
# FIB = lane 28's abs-sum at the REAL centroid + extreme fibres; LIN = the stress field over the real cells (GATED, env GATE)
GATE = os.environ.get('GATE', 'LIN')
def rev(s): return dict(s, dc=11.0, zc=255.0, cz=45.0, cd=8.5, wd=17.0, hz=90.0)
MODES = {'REV': lambda rows, s: sd.plug_x(rows, rev(s), 'L28'), 'FIB': lambda rows, s: sd.plug_x(rows, s, 'L28'),
         'LIN': lambda rows, s: sd.plug_x(rows, s, 'LIN' if 'pts' in s else 'L28')}
worst = {}; allm = {}
for name, vec in sd.LOADS:
    R, ns = sd.solve(vec, sd.DN[name])
    for nm, rows in R.items():
        for i, s in enumerate(secs):
            if s is None: continue
            for m, fn in MODES.items():
                x = fn(rows, s) * sd.P / sd.FUSE_N
                if (i, m) not in allm or x < allm[(i, m)][0]: allm[(i, m)] = (x, name + ' ' + nm)
            worst[i] = allm[(i, GATE)]
bad = 0; lo = (9e9, None)
for i, s in enumerate(secs):
    if s is None: bad += 1; continue
    x, w = worst[i]; flag = 'FAIL' if x < MIN else ''
    if x < lo[0]: lo = (x, s['t'], w)
    if x < MIN: bad += 1
    print(f"t' {s['t']:7.2f}: A {s['A']:6.0f} Iv {s['Iv']:8.0f} Il {s['Il']:6.0f} Idz/sqrt {s.get('Idz', 0) / math.sqrt(s['Iv'] * s['Il']):+.2f} c (d' {s['dc']:5.2f}, z {s['zc']:5.1f}) fibre z {s['cz']:4.1f} d' {s['cd']:4.1f} | REV {allm[(i, 'REV')][0]:5.2f} FIB {allm[(i, 'FIB')][0]:5.2f} | {GATE} {x:5.2f} x fuse ({w}) {flag}")
for m in MODES:
    v = [(allm[(i, m)][0], secs[i]['t']) for i in range(len(secs)) if secs[i] is not None]
    print(f"  min {m}: {min(v)[0]:.2f} at t' {min(v)[1]}")
print(f"MIN plug ({GATE}) {lo[0]:.2f} x fuse at t' {lo[1]} ({lo[2]}); {bad} of {len(secs)} sections below {MIN} or not looked at")
json.dump(dict(mesh=f, secs=[None if q is None else {k: v for k, v in q.items() if k not in ('pts', '_np')} for q in secs], worst={str(secs[i]['t']): worst[i] for i in worst}), open(os.path.join(OUT0, 'plug_sweep_%s.json' % os.environ.get('TAGS', 'run')), 'w'), indent=0)
sys.exit(1 if bad else 0)
