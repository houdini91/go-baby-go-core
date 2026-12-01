# lane 17: classify the FS kit D1 re-check list (gbgKitSharp: "<tag> E|F x y z nx ny nz <deg|Rr> <len|area>;") by finger reach.
# Probe = sphere of diameter PROBE touching the hit from outside along its normal. KIT-ON: it must clear every body of the fitted
# assembly (the STL dir's top level: kit + chair). LOOSE: it must clear the part itself (the part held in the hand).
# usage: <venv>/python l17/kit_reach.py <kitsharp.txt> <stl dir> [--probe 5.5] [--list]
import sys, os, glob, collections, numpy as np, trimesh
src, D = sys.argv[1], sys.argv[2]; PROBE = float(sys.argv[sys.argv.index('--probe') + 1]) if '--probe' in sys.argv else 5.5; LIST = '--list' in sys.argv
r = PROBE / 2
rows = []
for s in open(src).read().split(';'):
    s = s.strip().split()
    if len(s) < 9: continue
    rows.append(dict(tag=s[0], kind=s[1], p=np.array(list(map(float, s[2:5]))), n=np.array(list(map(float, s[5:8]))), a=s[8], L=float(s[9]), var=len(s) > 10))
meshes = {}
for f in glob.glob(os.path.join(D, '*.stl')):
    m = trimesh.load(f, force='mesh'); m.apply_scale(1000.); meshes[os.path.basename(f)] = m
scene = trimesh.util.concatenate(list(meshes.values())); sq = trimesh.proximity.ProximityQuery(scene)
pqs = {k: trimesh.proximity.ProximityQuery(m) for k, m in meshes.items()}
P = np.array([x['p'] for x in rows]); N = np.array([x['n'] for x in rows])
own = []
dists = np.array([pqs[k].on_surface(P)[1] for k in meshes])          # (bodies, hits)
keys = list(meshes); own = [keys[i] for i in dists.argmin(0)]
C = P + N * (r + 0.05)
d_on = sq.on_surface(C)[1]
d_lo = np.array([pqs[own[i]].on_surface(C[i:i + 1])[1][0] for i in range(len(rows))])
on = d_on >= r - 0.1; lo = d_lo >= r - 0.1
agg = collections.OrderedDict()
for i, x in enumerate(rows):
    k = (x['tag'], x['kind']); a = agg.setdefault(k, [0, 0.0, 0, 0.0, 0, 0.0, own[i]])
    a[0] += 1; a[1] += x['L']
    if on[i]: a[2] += 1; a[3] += x['L']
    if lo[i]: a[4] += 1; a[5] += x['L']
print(f"probe diameter {PROBE}; E = convex edge >= 10 deg (size = length mm), F = convex round R < 1.45 (size = area mm2)")
print("tag   kind | all n / size | KIT-ON reachable n / size | LOOSE reachable n / size | body")
for (t, k), a in agg.items():
    print(f"{t:8s} {k} | {a[0]:4d} / {a[1]:7.1f} | {a[2]:4d} / {a[3]:7.1f} | {a[4]:4d} / {a[5]:7.1f} | {a[6][:50]}")
if LIST:
    print("\nKIT-ON reachable hits:")
    for i, x in enumerate(rows):
        if on[i]: print(f"  {x['tag']} {x['kind']} at ({x['p'][0]:.1f} {x['p'][1]:.1f} {x['p'][2]:.1f}) n ({x['n'][0]:.2f} {x['n'][1]:.2f} {x['n'][2]:.2f}) {x['a']} size {x['L']}{' var' if x['var'] else ''}  probe clear {d_on[i]:.2f}")
