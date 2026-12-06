#!/usr/bin/env python3
"""lane A: where the runners' remaining PRINT-OVH area sits (same facet rule as printcheck.py: down-facing 10-45 deg from straight
down, above bed + 0.3; print up = +x, inboard face on the bed). Reads the STLs proofs13_l.py printed to $GBG_TMP/print and adds
`print_residual` to ../proofs13_l.json. Feature bins are by position (runner frame, side +1, xc 41.5, bed x 26.5)."""
import os, sys, json, numpy as np, trimesh
HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.environ['GBG_TMP']; OUTJ = os.path.abspath(os.path.join(HERE, '..', 'proofs13_l.json'))
XC, BED = 41.5, 26.5
LOCK, SPOOL = (-58.4, -33.4, -8.4), (16.0, 96.0)


def binname(x, y, z):
    if x < BED + 1.2: return 'bed band (1 mm bed chamfer around the window / pocket mouths, first 1.2 mm)'
    if x > 52.5 and min(abs(y - s) for s in SPOOL) < 12: return 'spool-well cap (designed flat 7.3 bridge; marching-cube facets at its edges)'
    if y > 105: return 'tail zip slot'
    if y < -76: return 'nose'
    if 46.0 < x < 52.5 and min(abs(y - s) for s in LOCK) < 11 and -14 < z < -4: return 'washer / nut pocket tent ridges (50 deg tents, ridge facets)'
    if min(abs(y - s) for s in SPOOL) < 14 and x < 52.5: return 'spool socket / bore'
    return 'other'


def residual(p):
    m = trimesh.load(p); up = np.array([1.0, 0, 0])
    R_ = trimesh.geometry.align_vectors(up, [0, 0, 1.0]); m2 = m.copy(); m2.apply_transform(R_)
    n = m2.face_normals[:, 2]; c2 = m2.triangles_center; bed = m2.bounds[0, 2]
    sel = (n < -0.7072) & (n > -0.985) & (c2[:, 2] > bed + 0.3)
    c = m.triangles_center[sel]; a = m.area_faces[sel]
    out = {}
    for (x, y, z), ar in zip(c, a):
        k = binname(x, y, z); out[k] = out.get(k, 0.0) + float(ar)
    return {k: round(v, 1) for k, v in sorted(out.items(), key=lambda kv: -kv[1])}, round(float(a.sum()), 1)


def mc_probe():
    """instrument probe: a plain block (runner-sized, printed the same way) with ONLY the spool well (teardrop13 Ø21, flat cap at 12),
    the same SDF -> marching-cube build (h 0.65). Its true PRINT-OVH is 0 (the flanks are 50 deg, the cap is a 7.3 bridge), so any
    area read here is the mesher's facets at the cap edges. Red control: the same block with a ROUND Ø21 well (true overhang)."""
    import types
    try: import gl12
    except Exception: sys.modules['gl12'] = types.ModuleType('gl12')
    sys.path.insert(0, HERE)
    import d13
    from d13 import KT, S, teardrop13, _ss
    out = {}
    for tag, depth in (('0 deg (well 5.2)', 5.2), ('30 deg (well 33.5)', 33.5)):
        for shape in ('teardrop13 + cap 12', 'round (control)'):
            def f(P, depth=depth, shape=shape):
                d = np.maximum(np.maximum(np.abs(P[:, 0] - 41.5) - 15, np.abs(P[:, 1] - 16) - 30), np.maximum(-40 - P[:, 2], P[:, 2] - 6))
                hole = teardrop13(P, 41.5, 16.0, 10.5, -depth, 6, cap=12.0) if shape.startswith('tear') else S.cyl_z(P, (41.5, 16.0), 10.5, -depth, 6)
                return _ss(d, hole, 1.5)
            m = KT.build(f, (24.5, -16, -42, 58.5, 48, 8), 0.65)
            p = os.path.join(TMP, 'print', 'probe.stl'); m.export(p)
            r = residual(p)[1]
            out[f'{tag}, {shape}'] = r
    out['note'] = 'true overhang of the teardrop block = 0; the round block has the real arc overhang'
    return out


if __name__ == '__main__':
    d = json.load(open(OUTJ)); res = {}
    d['mc_noise_probe'] = mc_probe(); print('probe', d['mc_noise_probe'])
    for nm in ('runner_0_0', 'runner_15_0', 'runner_30_0', 'runner_15_56', 'runner_30_66'):
        bins, tot = residual(os.path.join(TMP, 'print', nm + '.stl'))
        res[nm] = dict(total_mm2=tot, bins=bins); print(nm, tot, bins)
    d['print_residual'] = res
    sys.path.insert(0, HERE)
    from scrub13 import scrub                                  # privacy (PR #23, public repo): no host paths in the committed json
    json.dump(scrub(d), open(OUTJ, 'w'), indent=1, default=float)
