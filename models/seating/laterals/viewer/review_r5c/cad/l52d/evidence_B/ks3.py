# l52d B: kit_sharp flagged edges (same gate as kit_sharp.py: convex, th>=3, (th>=20 or R_est<RMIN)), LEFT kit parts only,
# reach A = kit_sharp's contact test (probe centre clears scene + part), reach B = A + swept 30 mm out along the bisector (latch_reach style).
# clusters: single-linkage at 2.0 mm on edge midpoints. usage: ks2.py <stl dir> [rmin]
import sys, os, glob, numpy as np, trimesh
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
from scipy.sparse.csgraph import connected_components; from scipy.spatial import cKDTree
D = sys.argv[1]; RMIN = float(sys.argv[2]) if len(sys.argv) > 2 else 1.45; PR = 2.75
def load(f): m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices(); return m
top = glob.glob(os.path.join(D, '*.stl')); scene = trimesh.util.concatenate([load(f) for f in top]); sq = trimesh.proximity.ProximityQuery(scene)
tot = 0; totB = 0
for f in sorted(top):
    n = os.path.basename(f)
    if not n.startswith('GBG-SP') or any(s in n for s in ('reference', 'bought', 'carbon pin')): continue
    m = load(f)
    if m.vertices[:, 0].mean() < 0: continue
    fa = m.face_adjacency; e = m.face_adjacency_edges; th = np.degrees(m.face_adjacency_angles); cv = m.face_adjacency_convex
    v = m.vertices; a, b = v[e[:, 0]], v[e[:, 1]]; L = np.linalg.norm(b - a, axis=1)
    def hgt(fi):
        tri = m.faces[fi]; p3 = v[tri]; third = (tri != e[:, :1]) & (tri != e[:, 1:]); o = p3[np.arange(len(fi)), third.argmax(1)]
        u = (b - a) / np.maximum(L, 1e-12)[:, None]; w = o - a; return np.linalg.norm(w - (w * u).sum(1)[:, None] * u, axis=1)
    R = np.minimum(hgt(fa[:, 0]), hgt(fa[:, 1])) / np.maximum(np.radians(th), 1e-9)
    idx = np.where(cv & (th >= 3) & ((th >= 20) | (R < RMIN)) & (L > 0.05))[0]
    nb = m.face_normals[fa[idx, 0]] + m.face_normals[fa[idx, 1]]; nn = np.linalg.norm(nb, axis=1); nb = np.where(nn[:, None] > 1e-6, nb / np.maximum(nn, 1e-12)[:, None], m.face_normals[fa[idx, 0]])
    mid = (a[idx] + b[idx]) / 2; pmq = trimesh.proximity.ProximityQuery(m)
    pc = mid + nb * (PR + 0.02); rA = (sq.on_surface(pc)[1] >= PR - 0.05) & (pmq.on_surface(pc)[1] >= PR - 0.05)
    rB = rA.copy()
    for s in np.arange(PR + 0.52, 30.0, 0.5):
        k = np.where(rB)[0]
        if len(k) == 0: break
        c = mid[k] + nb[k] * s; rB[k] = sq.on_surface(c)[1] >= PR - 0.05
    sel = np.where(rA)[0]
    if len(sel) == 0: print(f"{n}: 0 reachable"); continue
    ctree = cKDTree(m.triangles_center); CL = {}
    P = mid[sel]; pairs = cKDTree(P).query_pairs(2.0, output_type='ndarray')
    import scipy.sparse as sp
    G = sp.coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(len(P), len(P))) if len(pairs) else sp.coo_matrix((len(P), len(P)))
    nc, lab = connected_components(G, directed=False)
    LA = L[idx][sel].sum(); LB = L[idx][rB].sum(); tot += LA; totB += LB
    print(f"{n}: reach(contact) {LA:.1f} mm in {nc} clusters; swept-out reach {LB:.1f} mm")
    rows = []
    for c in range(nc):
        k = sel[lab == c]; Lk = L[idx][k]; S = sframe.toS(mid[k]); w = Lk / Lk.sum(); cs = (S * w[:, None]).sum(0); cx = (mid[k] * w[:, None]).sum(0)
        j = k[np.argmax(Lk)]; p = mid[j]
        sp = []
        for rho in (0.35, 1.5):
            cand = ctree.query_ball_point(p, rho + 12.0)
            cand = np.array(cand); tri = m.triangles[cand]; cp = trimesh.triangles.closest_point(tri, np.repeat(p[None], len(cand), 0))
            ok = cand[np.linalg.norm(cp - p, axis=1) <= rho]; nrm = m.face_normals[ok]
            sp.append(np.degrees(np.arccos(np.clip((nrm @ nrm.T).min(), -1, 1))) if len(ok) > 1 else 0.0)
        R3 = 0.7 / max(np.radians(sp[0]), 1e-6)
        cls = 'SHALLOW' if sp[1] < 12 else ('ROUND-OK' if R3 >= 1.2 and sp[0] < 0.85 * sp[1] else 'LOW-R')
        rows.append((Lk.sum(), L[idx][k][rB[k]].sum(), th[idx][k].max(), np.median(R[idx][k]), cs, cx, S.min(0), S.max(0), sp, R3, cls))
    rows.sort(key=lambda r: -r[0])
    for r in rows:
        if r[0] < 0.0: continue
        CL[r[10]] = CL.get(r[10], 0) + r[1]
        print(f"   {r[10]:8s} sp {r[8][0]:5.1f}/{r[8][1]:5.1f} R3 {r[9]:5.2f} L {r[0]:6.1f} swept {r[1]:6.1f} brk {r[2]:5.1f} Rmed {r[3]:4.2f}  S d {r[4][0]:6.1f} t {r[4][1]:6.1f} z {r[4][2]:6.1f}  x {r[5][0]:6.1f}  [t {r[6][1]:.1f}..{r[7][1]:.1f} z {r[6][2]:.1f}..{r[7][2]:.1f} d {r[6][0]:.1f}..{r[7][0]:.1f}]")
    print('   swept-reach by class:', {k: round(v, 1) for k, v in CL.items()})
print(f"TOTAL left kit: contact-reach {tot:.1f} mm, swept-out {totB:.1f} mm")
