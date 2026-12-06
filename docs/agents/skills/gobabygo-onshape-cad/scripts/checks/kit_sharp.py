# lane 17 D1 kit audit (mesh, independent of the FS): convex edges of each kit body whose local round radius is < R_MIN.
# Per mesh adjacency edge: break angle th (normals) and the narrower adjacent facet's height h across that edge.
# A real round tessellated at angleTolerance 2.5 deg / minFacetWidth 0.1 mm gives h ~ R * th, so R_est = h / th.
# Flag: convex, th >= 3 deg and (th >= 20 deg  or  R_est < R_MIN). th >= 20 = no round at all ("sharp").
# Flagged edges are grouped (shared vertices) into features; each reported with length, max break, R_est, centre (world + S).
# Reachability: a finger probe sphere (diameter PROBE) touching the edge from outside along the bisector of its two normals;
# reachable if the probe clears every body in the scene (kit on: the fitted kit + chair; loose: the part alone).
# usage: <venv>/python l17/kit_sharp.py <stl dir> [--probe 5.5] [--rmin 1.45] [--only substr] [--scene] [--detail] [--legacy-scene]
import sys, os, glob, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import sframe
D = sys.argv[1]; arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
PROBE = arg('--probe', 5.5); RMIN = arg('--rmin', 1.45); ONLY = arg('--only', ''); SCENE = '--scene' in sys.argv; DET = '--detail' in sys.argv; REACHONLY = '--reachonly' in sys.argv; PLOT = arg('--plot', '')
SKIP = ('reference', 'bought', 'carbon pin', 'wing', 'arm_rest', 'back', 'base', 'gauge')
def load(f):
    m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices(); return m
files = sorted(glob.glob(os.path.join(D, '**', '*.stl'), recursive=True))
scene = None
if SCENE:   # the fitted assembly in D's top level (kit on): every body, for the probe test
    scene = trimesh.util.concatenate([load(f) for f in glob.glob(os.path.join(D, '*.stl'))])
    sq = trimesh.proximity.ProximityQuery(scene)
# lane 63: a carriers/ variant must be probed in ITS scene, not the top-level L-LO one. The pad group (pins, depth piece, shell,
# ring, foam, cover) sits on the arm end, so for S-LO / S-HI / L-HI it is moved up by the arm-end dz (pin heights 183 / 205 / 249 /
# 271, ACCEPTANCE l26; registered l63 regpad: 0 / 22.0 / 65.98 / 87.97), and the top-level L-LO carriers are swapped for the
# variant. Before: S-LO read 125 mm of 90-deg tenon edges 'reachable' that the depth piece covers in the real fit (l63).
# --legacy-scene keeps the old behaviour (the negative control).
ARM_DZ = {'L-LO': 0.0, 'S-LO': 22.0, 'S-HI': 65.98, 'L-HI': 87.97}
PADG = ('carbon pin', 'depth piece', 'pad shell', 'clip ring', 'foam', 'neoprene cover')
_vq = {}
def variant_query(n, m):
    import re
    if not SCENE or '--legacy-scene' in sys.argv or os.sep not in n: return None
    v = re.search(r'AR-[LR]-([LS]-(?:LO|HI))-', n)
    if not v: return None
    k = v.group(1)
    if k not in _vq:
        parts = []
        for f in glob.glob(os.path.join(D, '*.stl')):
            b = os.path.basename(f)
            if 'L-LO-r5c carrier' in b: continue
            p = load(f)
            if any(g in b for g in PADG): p.apply_translation([0, 0, ARM_DZ[k]])
            parts.append(p)
        _vq[k] = (trimesh.util.concatenate(parts), [])
    sc, extra = _vq[k]
    return trimesh.proximity.ProximityQuery(trimesh.util.concatenate([sc, m]))
tot = {}
for f in files:
    n = os.path.relpath(f, D)
    if any(s in n for s in SKIP) or (ONLY and ONLY not in n): continue
    m = load(f)
    fa = m.face_adjacency; e = m.face_adjacency_edges; th = np.degrees(m.face_adjacency_angles); cv = m.face_adjacency_convex
    v = m.vertices; a, b = v[e[:, 0]], v[e[:, 1]]; L = np.linalg.norm(b - a, axis=1)
    # height of each adjacent facet over the shared edge (distance of its third vertex to the edge line)
    def hgt(fi):
        tri = m.faces[fi]; p3 = v[tri].reshape(-1, 3, 3)
        third = np.where((tri != e[:, :1]) & (tri != e[:, 1:]), True, False)
        o = p3[np.arange(len(fi)), third.argmax(1)]
        u = (b - a) / np.maximum(L, 1e-12)[:, None]; w = o - a
        return np.linalg.norm(w - (w * u).sum(1)[:, None] * u, axis=1)
    h = np.minimum(hgt(fa[:, 0]), hgt(fa[:, 1]))
    R = h / np.maximum(np.radians(th), 1e-9)
    flag = cv & (th >= 3.0) & ((th >= 20.0) | (R < RMIN)) & (L > 0.05)
    idx = np.where(flag)[0]
    rch = np.ones(len(th), bool)
    if SCENE and len(idx):
        nb = m.face_normals[fa[idx, 0]] + m.face_normals[fa[idx, 1]]; nn_ = np.linalg.norm(nb, axis=1); nb = np.where(nn_[:, None] > 1e-6, nb / np.maximum(nn_, 1e-12)[:, None], m.face_normals[fa[idx, 0]])   # lane 37: a knife edge (opposite normals) gave nan -> crash
        pc = (a[idx] + b[idx]) / 2 + nb * (PROBE / 2 + 0.02)
        q_ = variant_query(n, m) or sq
        dm = np.concatenate([q_.on_surface(pc[i:i + 2000])[1] for i in range(0, len(pc), 2000)])
        # the part itself too (scene contains it when it is a fitted body; loose parts: test against the part)
        dp = trimesh.proximity.ProximityQuery(m).on_surface(pc)[1]
        rch[idx] = (dm >= PROBE / 2 - 0.05) & (dp >= PROBE / 2 - 0.05)
        if REACHONLY: idx = idx[rch[idx]]
    if len(idx) == 0:
        print(f"{n}: 0 flagged convex edges"); tot[n] = (0, 0.0, 0); continue
    if PLOT:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(24, 9))
        for k, (i0, i1, lab) in enumerate(((1, 2, 'y-z (parent view, from +x)'), (0, 2, 'x-z (front view)'), (0, 1, 'x-y (top)'))):
            ax[k].triplot(v[:, i0], v[:, i1], m.faces, color='0.85', lw=0.1)
            for i in idx: ax[k].plot([a[i, i0], b[i, i0]], [a[i, i1], b[i, i1]], 'r' if th[i] >= 20 else 'm', lw=1.2)
            ax[k].set_aspect('equal'); ax[k].set_title(n + ' ' + lab)
        plt.tight_layout(); plt.savefig(PLOT + '_' + os.path.basename(n).split(' ')[0] + '.png', dpi=60); plt.close()
    # group by shared vertices
    g = trimesh.graph.connected_components(e[idx], min_len=1)
    vg = {}
    for k, comp in enumerate(g):
        for vv in comp: vg[vv] = k
    grp = {}
    for i in idx: grp.setdefault(vg[e[i, 0]], []).append(i)
    feats = []
    for k, ii in grp.items():
        ii = np.array(ii); mid = (a[ii] + b[ii]) / 2; c = (mid * L[ii, None]).sum(0) / L[ii].sum()
        # probe: from the longest edge's midpoint, along the mean of its two face normals
        j = ii[np.argmax(L[ii])]; nb = m.face_normals[fa[j, 0]] + m.face_normals[fa[j, 1]]; nb /= np.linalg.norm(nb)
        reach = f'reach {L[ii][rch[ii]].sum():.1f} mm' if SCENE else '-'
        s = sframe.toS(c[None])[0]
        feats.append((L[ii].sum(), th[ii].max(), np.median(R[ii]), c, s, reach, len(ii)))
    feats.sort(key=lambda r: -r[0])
    sharp = sum(1 for r in feats if r[1] >= 20)
    tot[n] = (len(feats), sum(r[0] for r in feats), sharp)
    print(f"{n}: {len(feats)} features, {sum(r[0] for r in feats):.1f} mm, {sharp} with a break >= 20 deg (no round)")
    for r in feats[: (200 if DET else 12)]:
        print(f"   L {r[0]:6.1f} n {r[6]:3d} maxbreak {r[1]:5.1f} R_est {r[2]:5.2f}  xyz ({r[3][0]:7.1f} {r[3][1]:7.1f} {r[3][2]:7.1f})  S d' {r[4][0]:6.1f} t' {r[4][1]:6.1f} z {r[4][2]:6.1f}  {r[5]}")
print("TOTAL flagged features:", sum(t[0] for t in tot.values()), " sharp:", sum(t[2] for t in tot.values()))
