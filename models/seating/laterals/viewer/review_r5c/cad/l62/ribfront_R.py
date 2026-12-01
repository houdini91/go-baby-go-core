# l62: for the rib-front targets, the R_est (facet height / break, as kit_sharp / edge_probe.sharp) of every mesh edge that edge_probe
# finds REACHABLE (kit off pressed = the worst state), so 'reachable' can be split into 'reachable and R >= 1.5' vs 'reachable and sharp'.
# Usage: T_JSON=<targets> python ribfront_R.py <stl dir>  (CTL: run on stl_l61, where the 4 corners were R1 -> must show R_est < 1.5)
import os, sys, numpy as np; sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks'))
src = open(os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks/edge_probe.py')).read()
src = src.split("print(f\"CTL={CTL}")[0]
sys.argv = [sys.argv[0], sys.argv[1]]; exec(src)
def Rest(m, p):
    fa = m.face_adjacency; e = m.face_adjacency_edges; th = m.face_adjacency_angles; v = m.vertices
    a, b = v[e[:, 0]], v[e[:, 1]]; mid = (a + b) / 2; k = np.argmin(np.linalg.norm(mid - p, axis=1))
    L = np.linalg.norm(b[k] - a[k]); u = (b[k] - a[k]) / max(L, 1e-12)
    hs = []
    for fi in fa[k]:
        tri = m.faces[fi]; o = [v[t] for t in tri if t not in e[k]][0]; w = o - a[k]; hs.append(np.linalg.norm(w - (w @ u) * u))
    return min(hs) / max(th[k], 1e-9), np.degrees(th[k])
for lbl, nm, q in T:
    d = np.linalg.norm(SB[nm] - np.array(q), axis=1); es = [EB[nm][k] for k in np.where(d < 1.5)[0]]
    bs, mv = bodies(0, True, False); r = reach(es, bs, mv)
    rows = [(Rest(car, e[1]), e[3]) for e, ok in zip(es, r) if ok]
    sharp = [(round(R, 2), round(br, 1), round(L, 2)) for (R, br), L in rows if R < 1.45 and br >= 3]
    print(f"{lbl:30s} reachable kit-off pressed {len(rows)}/{len(es)}; R_est min {min([x[0][0] for x in rows], default=float('nan')):.2f}; "
          f"break max {max([x[0][1] for x in rows], default=0):.1f}; reachable with R_est < 1.45: {len(sharp)} {sorted(sharp)[:6]}")
