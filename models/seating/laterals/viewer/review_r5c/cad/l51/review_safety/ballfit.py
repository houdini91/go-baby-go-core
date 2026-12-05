# Tessellation-independent radius test on the reachable flagged edges of sharp_edges.py (left carrier + button + pad + depth piece):
# surface points within 2 mm of each flagged edge; an inside ball of radius R at p - R n must not cut the surface (TOL 0.1).
# Per region, the largest R in (0.5, 0.75, 1.0, 1.25, 1.45) that passes at >= 98 % of points = the effective edge radius.
# Control: a sharp test cube (R 0) must read < 0.5, a cube with R1.5 rounded edges (trimesh capsule-ish via minkowski) must read 1.45.
import sys, os, glob, numpy as np, trimesh
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
D = sys.argv[1]
REG = {  # S-frame boxes of the sharp_edges_l51.log clusters (d', t', z)
 'A carrier collar top (skin x roof)': ('AR-L-L-LO', (-8, 23), (-38, -15), (277, 334)),
 'B carrier arm under pad': ('AR-L-L-LO', (-41, -18), (-42, -21), (168, 199)),
 'C carrier collar bottom (clip z 204.5)': ('AR-L-L-LO', (-12, 23), (-45, -15), (195, 216)),
 'D well rims at the oval (gap 0.45)': ('AR-L-L-LO', (13, 23), (-30, -15), (221, 261)),
 'E carrier nose / front': ('AR-L-L-LO', (-8, 7), (-43, -33), (228, 244)),
 'F button cap perimeter': ('BT-r5c', (13, 22), (-28.5, -17.5), (229, 258)),
 'G depth piece': ('DP-D1', (-69, -24), (-25, -4), (165, 204)),
}
def load(f): m = trimesh.load(f, force='mesh'); m.apply_scale(1000.0); m.merge_vertices(); return m
def radius(m, P, Nn):
    out = {}
    for R in (0.5, 0.75, 1.0, 1.25, 1.45):
        c = P - R * Nn; _, d, _ = trimesh.proximity.closest_point(m, c); out[R] = np.mean(d >= R - 0.1)
    ok = [R for R, f in out.items() if f >= 0.98]; return (max(ok) if ok else 0.0), out
# control
cube = trimesh.creation.box((10, 10, 10)); P, fi = trimesh.sample.sample_surface(cube, 20000, seed=1); sel = np.abs(P).max(1) > 4.999
e = (np.sort(np.abs(P), 1)[:, 1] > 3.5)   # within 1.5 of an edge
print("CTL sharp cube:", radius(cube, P[e], cube.face_normals[fi][e])[0])
rc = trimesh.creation.capsule(height=10, radius=1.5, count=[64, 64]); P2, f2 = trimesh.sample.sample_surface(rc, 20000, seed=1)
print("CTL capsule R1.5:", radius(rc, P2, rc.face_normals[f2])[0])
files = {os.path.basename(f): f for f in glob.glob(os.path.join(D, '*.stl'))}
for name, (part, dr, tr, zr) in REG.items():
    f = [p for n, p in files.items() if part in n and load(p).bounds.mean(0)[0] > 0][0]; m = load(f)
    P, fi = trimesh.sample.sample_surface(m, int(m.area / 0.02), seed=3); S = sframe.toS(P)
    box = (S[:, 0] > dr[0]) & (S[:, 0] < dr[1]) & (S[:, 1] > tr[0]) & (S[:, 1] < tr[1]) & (S[:, 2] > zr[0]) & (S[:, 2] < zr[1])
    P, Nn = P[box], m.face_normals[fi][box]
    # keep points near a convex crease: normals in a 2 mm neighbourhood differ by > 30 deg
    from scipy.spatial import cKDTree
    kd = cKDTree(P); nb = kd.query_ball_point(P, 2.0)
    near = np.array([len(j) > 1 and (Nn[j] @ Nn[i]).min() < np.cos(np.radians(30)) for i, j in enumerate(nb)])
    P, Nn = P[near], Nn[near]
    if len(P) > 6000: k = np.random.default_rng(0).choice(len(P), 6000, replace=False); P, Nn = P[k], Nn[k]
    r, fr = radius(m, P, Nn)
    # where the R1.45 ball fails: S-frame spread
    c = P - 1.45 * Nn; _, d, _ = trimesh.proximity.closest_point(m, c); bad = d < 1.35; Sb = sframe.toS(P[bad])
    loc = f"fails at d' {Sb[:,0].min():.1f}..{Sb[:,0].max():.1f} t' {Sb[:,1].min():.1f}..{Sb[:,1].max():.1f} z {Sb[:,2].min():.1f}..{Sb[:,2].max():.1f}" if bad.any() else ''
    print(f"{name:40s} pts {len(P):5d}  effective R {r:.2f}  pass share {' '.join(f'R{k}:{v:.2f}' for k, v in fr.items())}  {loc}")
