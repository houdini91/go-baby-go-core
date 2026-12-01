# lane 29: which of l17/kit_sharp.py's reachable flags are REAL sharp edges? Same edge test + probe (copied), then only the edges with
# a break >= BRK deg (no round at all; a tessellated R >= 1.5 at angleTolerance 2.5 deg never breaks more than ~3-5 deg per edge),
# clustered by 3 mm proximity; per cluster: length, max/median break, S centre, and whether the edge's two facets are both larger than
# 0.3 mm (a sliver facet = a tessellation artefact, not geometry).  usage: <py> l29/sharp_clusters.py <stl dir> <name substr> [BRK]
import sys, os, glob, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
D, ONLY = sys.argv[1], sys.argv[2]; BRK = float(sys.argv[3]) if len(sys.argv) > 3 else 20.0; PROBE = 5.5
def load(f):
    m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices(); return m
scene = trimesh.util.concatenate([load(f) for f in glob.glob(os.path.join(D, '*.stl'))]); sq = trimesh.proximity.ProximityQuery(scene)
for f in sorted(glob.glob(os.path.join(D, '**', '*.stl'), recursive=True)):
    n = os.path.relpath(f, D)
    if ONLY not in n: continue
    m = load(f); fa = m.face_adjacency; e = m.face_adjacency_edges; th = np.degrees(m.face_adjacency_angles); cv = m.face_adjacency_convex
    v = m.vertices; a, b = v[e[:, 0]], v[e[:, 1]]; L = np.linalg.norm(b - a, axis=1)
    idx = np.where(cv & (th >= BRK) & (L > 0.05))[0]
    nb = m.face_normals[fa[idx, 0]] + m.face_normals[fa[idx, 1]]; nb /= np.linalg.norm(nb, axis=1)[:, None]
    pc = (a[idx] + b[idx]) / 2 + nb * (PROBE / 2 + 0.02)
    dm = np.concatenate([sq.on_surface(pc[i:i + 2000])[1] for i in range(0, len(pc), 2000)]) if len(pc) else np.zeros(0)
    dp = trimesh.proximity.ProximityQuery(m).on_surface(pc)[1] if len(pc) else np.zeros(0)
    idx = idx[(dm >= PROBE / 2 - 0.05) & (dp >= PROBE / 2 - 0.05)]
    area = m.area_faces; sliver = np.minimum(area[fa[idx, 0]], area[fa[idx, 1]]) / np.maximum(L[idx], 1e-9) < 0.3   # facet height < 0.3
    mid = (a[idx] + b[idx]) / 2
    # cluster: union-find on 3 mm
    lab = -np.ones(len(idx), int); k = 0
    for i in range(len(idx)):
        if lab[i] >= 0: continue
        st = [i]; lab[i] = k
        while st:
            j = st.pop(); d = np.linalg.norm(mid - mid[j], axis=1); nn = np.where((d < 3.0) & (lab < 0))[0]; lab[nn] = k; st += list(nn)
        k += 1
    rows = []
    for c in range(k):
        s = lab == c; Lc = L[idx][s].sum(); cen = (mid[s] * L[idx][s, None]).sum(0) / Lc
        rows.append((Lc, th[idx][s].max(), np.median(th[idx][s]), sframe.toS(cen[None])[0], cen, s.sum(), sliver[s].mean()))
    rows.sort(key=lambda r: -r[0])
    print(f"{n}: {len(idx)} reachable edges with a break >= {BRK} deg, {L[idx].sum():.1f} mm, {k} clusters")
    for r in rows[:25]:
        print(f"   L {r[0]:6.1f} n {r[5]:3d} break max {r[1]:5.1f} med {r[2]:5.1f}  sliver-facet share {r[6]:.2f}  S d' {r[3][0]:6.1f} t' {r[3][1]:6.1f} z {r[3][2]:6.1f}  xyz ({r[4][0]:.1f} {r[4][1]:.1f} {r[4][2]:.1f})")
