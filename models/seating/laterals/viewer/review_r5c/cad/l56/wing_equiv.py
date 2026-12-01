"""l56 step-3 gate: the Wing r5c PS wings must equal the reference wings (stl_l53) within tessellation sampling.
Usage: wing_equiv.py <ref dir> <test dir> [--test-names left_wing,right_wing] [--out json]
Metric per side: |volume diff| / volume, and the symmetric surface distance (50k area samples each way, nearest point on the other mesh):
p99.9 and max. PASS needs dvol < 0.1 %, p99.9 < 0.05 mm, max < 0.25 mm (export chord tolerance is 0.02 mm).
Units: a mesh whose bbox diagonal is < 5 is taken as metres and scaled x1000.
Negative control: run it with the plain Main V16 wings (chair_mesh/chair_*_wing.stl, no socket) as the test: it must FAIL.
"""
import sys, os, json, numpy as np, trimesh

TOL = dict(dvol=1e-3, p999=0.05, max=0.25)


def load(p):
    m = trimesh.load(p, force='mesh')
    if np.linalg.norm(m.extents) < 5:
        m.apply_scale(1000.0)
    return m


def sdist(a, b, n=50000, seed=1):
    pa, _ = trimesh.sample.sample_surface(a, n, seed=seed)
    _, d, _ = trimesh.proximity.closest_point(b, pa)
    return d


def compare(ref, tst):
    a, b = load(ref), load(tst)
    d = np.concatenate([sdist(a, b), sdist(b, a, seed=2)])
    r = dict(ref=ref, test=tst, vol_ref=float(a.volume) / 1e3, vol_test=float(b.volume) / 1e3, dvol=float(abs(a.volume - b.volume) / a.volume),
             p999=float(np.percentile(d, 99.9)), max=float(d.max()), mean=float(d.mean()), watertight=bool(a.is_watertight and b.is_watertight))
    r['pass'] = bool(r['dvol'] < TOL['dvol'] and r['p999'] < TOL['p999'] and r['max'] < TOL['max'])
    return r


def main(a):
    ref, tst = a[0], a[1]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    tn = opt('--test-names', 'left_wing,right_wing').split(',')
    res = []
    for side, t in zip(['left_wing', 'right_wing'], tn):
        rp, tp = os.path.join(ref, side + '.stl'), os.path.join(tst, t + '.stl')
        if not (os.path.isfile(rp) and os.path.isfile(tp)):
            res.append(dict(side=side, pass_=None, why='COULD NOT LOOK: missing ' + (rp if not os.path.isfile(rp) else tp)))
            continue
        r = compare(rp, tp); r['side'] = side; res.append(r)
        print('%-10s %s  vol %.3f / %.3f cm3 (d %.4f %%)  p99.9 %.4f  max %.4f  mean %.5f mm  watertight %s' % (
            side, 'PASS' if r['pass'] else 'FAIL', r['vol_ref'], r['vol_test'], 100 * r['dvol'], r['p999'], r['max'], r['mean'], r['watertight']))
    ok = all(r.get('pass') is True for r in res) and len(res) == 2
    und = any(r.get('pass_', 0) is None for r in res)
    print('VERDICT', 'UNDETERMINED' if und else ('PASS' if ok else 'FAIL'), 'tol', TOL)
    if opt('--out'):
        json.dump(dict(results=res, tol=TOL, verdict='UNDETERMINED' if und else ('PASS' if ok else 'FAIL')), open(opt('--out'), 'w'), indent=1)
    return 0 if ok else (2 if und else 1)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
