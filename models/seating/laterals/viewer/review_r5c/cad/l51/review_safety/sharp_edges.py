# Per-edge version of kit_sharp.py (same flag + same probe rule), no top-12 truncation, top-level STLs only (no carriers/ symlink duplicates).
# Prints each reachable flagged edge cluster (3 mm voxel groups) with R_est median, break, S-frame location. Left side only (x > 0).
# usage: python sharp_edges.py <stl dir> [--rmin 1.45] [--probe 5.5]
import sys, os, glob, numpy as np, trimesh
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
D = sys.argv[1]; arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
PROBE = arg('--probe', 5.5); RMIN = arg('--rmin', 1.45)
SKIP = ('reference', 'bought', 'carbon pin', 'wing', 'arm_rest', 'back', 'base', 'gauge')
def load(f): m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices(); return m
files = sorted(glob.glob(os.path.join(D, '*.stl')))
scene = trimesh.util.concatenate([load(f) for f in files]); sq = trimesh.proximity.ProximityQuery(scene)
out = []
for f in files:
    n = os.path.basename(f)
    if any(s in n for s in SKIP): continue
    m = load(f)
    if m.bounds.mean(0)[0] < 0: continue          # left side only (right is the mirror)
    fa = m.face_adjacency; e = m.face_adjacency_edges; th = np.degrees(m.face_adjacency_angles); cv = m.face_adjacency_convex
    v = m.vertices; a, b = v[e[:, 0]], v[e[:, 1]]; L = np.linalg.norm(b - a, axis=1)
    def hgt(fi):
        tri = m.faces[fi]; p3 = v[tri].reshape(-1, 3, 3)
        third = (tri != e[:, :1]) & (tri != e[:, 1:]); o = p3[np.arange(len(fi)), third.argmax(1)]
        u = (b - a) / np.maximum(L, 1e-12)[:, None]; w = o - a
        return np.linalg.norm(w - (w * u).sum(1)[:, None] * u, axis=1)
    h = np.minimum(hgt(fa[:, 0]), hgt(fa[:, 1])); R = h / np.maximum(np.radians(th), 1e-9)
    idx = np.where(cv & (th >= 3.0) & ((th >= 20.0) | (R < RMIN)) & (L > 0.05))[0]
    nb = m.face_normals[fa[idx, 0]] + m.face_normals[fa[idx, 1]]; nn_ = np.linalg.norm(nb, axis=1)
    nb = np.where(nn_[:, None] > 1e-6, nb / np.maximum(nn_, 1e-12)[:, None], m.face_normals[fa[idx, 0]])
    pc = (a[idx] + b[idx]) / 2 + nb * (PROBE / 2 + 0.02)
    dm = np.concatenate([sq.on_surface(pc[i:i + 2000])[1] for i in range(0, len(pc), 2000)])
    dp = trimesh.proximity.ProximityQuery(m).on_surface(pc)[1]
    r = (dm >= PROBE / 2 - 0.05) & (dp >= PROBE / 2 - 0.05)
    for k in np.where(r)[0]:
        i = idx[k]; s = sframe.toS(((a[i] + b[i]) / 2)[None])[0]
        out.append((n.split(' ')[0].replace('GBG-SP-', ''), L[i], th[i], R[i], s))
# cluster by part + 4 mm grid in S
from collections import defaultdict
g = defaultdict(list)
for p, l, t, rr, s in out: g[(p, tuple(np.round(s / 6.0).astype(int)))].append((l, t, rr, s))
# merge neighbouring cells
keys = list(g); par = {k: k for k in keys}
def fnd(k):
    while par[k] != k: par[k] = par[par[k]]; k = par[k]
    return k
ks = set(keys)
for k in keys:
    for dd in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,-1,0),(1,0,-1),(0,1,-1)]:
        q = (k[0], (k[1][0]+dd[0], k[1][1]+dd[1], k[1][2]+dd[2]))
        if q in ks: par[fnd(q)] = fnd(k)
cl = defaultdict(list)
for k in keys: cl[fnd(k)] += g[k]
rows = []
for k, es in cl.items():
    L_ = sum(x[0] for x in es); S_ = np.array([x[3] for x in es]); Rm = np.median([x[2] for x in es]); Tm = max(x[1] for x in es)
    sharp = sum(x[0] for x in es if x[2] < 1.0); hard = sum(x[0] for x in es if x[1] >= 30 and x[2] < 1.0); nE = len(es); Lmax = max(x[0] for x in es)
    rows.append((L_, k[0], Rm, Tm, sharp, S_.min(0), S_.max(0), hard, nE, Lmax))
rows.sort(key=lambda r: -r[0])
print(f"LEFT side, top-level parts, probe {PROBE}, rmin {RMIN}: reachable flagged edges {sum(r[0] for r in rows):.0f} mm in {len(rows)} clusters; of it R_est < 1.0: {sum(r[4] for r in rows):.0f} mm")
for r in rows:
    if r[0] < 3: continue
    print(f"{r[1]:14s} L {r[0]:6.1f} (R<1: {r[4]:5.1f}; hard brk>=30 & R<1: {r[7]:5.1f}; n {r[8]}, longest {r[9]:5.1f})  R_med {r[2]:4.2f} brk_max {r[3]:5.1f}  d' {r[5][0]:6.1f}..{r[6][0]:6.1f}  t' {r[5][1]:6.1f}..{r[6][1]:6.1f}  z {r[5][2]:5.1f}..{r[6][2]:5.1f}")
