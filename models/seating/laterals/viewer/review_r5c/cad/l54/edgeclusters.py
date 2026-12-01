# l54: clusters of crease edges (break >= TH deg, convex AND concave) on the left LO carrier, in an S box; bbox + length + kind per cluster
import sys, os, numpy as np, trimesh, networkx as nx
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe
m = trimesh.load(sys.argv[1], force='mesh'); m.apply_scale(1000.0); m.merge_vertices()
B = [float(x) for x in sys.argv[2].split(',')]; TH = float(sys.argv[3]) if len(sys.argv) > 3 else 15
e = m.face_adjacency_edges; th = np.degrees(m.face_adjacency_angles); cv = m.face_adjacency_convex
v = m.vertices; mid = (v[e[:, 0]] + v[e[:, 1]]) / 2; S = sframe.toS(mid); L = np.linalg.norm(v[e[:, 0]] - v[e[:, 1]], axis=1)
k = (th >= TH) & (S[:, 0] >= B[0]) & (S[:, 0] <= B[1]) & (S[:, 1] >= B[2]) & (S[:, 1] <= B[3]) & (S[:, 2] >= B[4]) & (S[:, 2] <= B[5])
G = nx.Graph(); idx = np.where(k)[0]
for i in idx: G.add_edge(int(e[i, 0]), int(e[i, 1]), i=int(i))
out = []
for comp in nx.connected_components(G):
    ii = [d['i'] for _, _, d in G.subgraph(comp).edges(data=True)]
    s = S[ii]; out.append((L[ii].sum(), len(ii), s.min(0), s.max(0), th[ii].max(), cv[ii].mean()))
for o in sorted(out, key=lambda x: -x[0])[:int(os.environ.get('N', 25))]:
    print(f"L {o[0]:6.1f} n {o[1]:3d} maxbreak {o[4]:5.1f} convex {o[5]:.2f}  d' {o[2][0]:6.1f}..{o[3][0]:6.1f} t' {o[2][1]:6.1f}..{o[3][1]:6.1f} z {o[2][2]:6.1f}..{o[3][2]:6.1f}")
