# l38 flush skin: K_r = {x <= XW} ∩ {d' <= PD} with the convex crease rounded R (exact 2-plane wedge), world mm, LEFT side.
import sys, numpy as np, trimesh, manifold3d as m3
import os; sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks')); import sframe as S
def planes(XW, PD):
    # d'(p) affine: grad via finite differences of toS
    p0 = np.array([150.0, 80.0, 244.0]); g = np.array([(S.toS(p0 + e)[0, 0] - S.toS(p0)[0, 0]) for e in np.eye(3)])
    n2 = g / np.linalg.norm(g); c2 = (PD - S.toS(p0)[0, 0]) / np.linalg.norm(g) + n2 @ p0
    return (np.array([1.0, 0, 0]), XW), (n2, c2)
def halfspace(n, c, big=2000.0):
    # cube [-big,big]^2 x [-2big, 0] then rotate so its +z face normal -> n, at n.p = c
    b = m3.Manifold.cube([2 * big, 2 * big, 2 * big]).translate([-big, -big, -2 * big])
    z = np.array([0, 0, 1.0]); v = np.cross(z, n); s = np.linalg.norm(v); cth = z @ n
    if s < 1e-9: R = np.eye(3) if cth > 0 else np.diag([1, -1, -1])
    else:
        vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); R = np.eye(3) + vx + vx @ vx * ((1 - cth) / s ** 2)
    M = np.c_[R, n * c]
    return b.transform(M)
def Kr(XW, PD, R):
    (n1, c1), (n2, c2) = planes(XW, PD)
    if R <= 0: return halfspace(n1, c1) ^ halfspace(n2, c2)
    K = halfspace(n1, c1) ^ halfspace(n2, c2)
    u = np.cross(n1, n2); u /= np.linalg.norm(u); A = np.array([n1, n2, u]); C = np.linalg.solve(A, [c1 - R, c2 - R, u @ np.array([150.0, 80.0, 244.0])])
    k1 = n2 - (n2 @ n1) * n1; k1 /= np.linalg.norm(k1); k2 = n1 - (n1 @ n2) * n2; k2 /= np.linalg.norm(k2)
    cone = halfspace(-k1, -k1 @ C) ^ halfspace(-k2, -k2 @ C)          # {(p - C).k >= 0} both
    cyl = m3.Manifold.cylinder(1200.0, R, R, 128, True)
    z = np.array([0, 0, 1.0]); v = np.cross(z, u); s = np.linalg.norm(v); cth = z @ u
    vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); Rm = np.eye(3) + vx + vx @ vx * ((1 - cth) / s ** 2)
    cyl = cyl.transform(np.c_[Rm, C])
    return K - ((K ^ cone) - cyl)
def tm2m(t):

    return m3.Manifold(m3.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))
def m2tm(m):
    mm = m.to_mesh(); return trimesh.Trimesh(mm.vert_properties[:, :3], mm.tri_verts, process=False)
if __name__ == '__main__':
    d = sys.argv[1]; TLIM = float(sys.argv[5]) if len(sys.argv) > 5 else -14.6; XW = float(sys.argv[2]); R = float(sys.argv[3]); out = sys.argv[4]
    import os; os.makedirs(out, exist_ok=True)
    K = Kr(XW, 19.5, R); Km = trimesh.Trimesh(*[None, None]) if False else None
    for stem in ['GBG-SP-AR-L-L-LO-r5c carrier', 'GBG-SP-BT-r5c button']:
        f, t = S.left(d, stem); a = tm2m(t)
        (n1, c1), (n2, c2) = planes(XW, 19.5)
        # t'-limit: only in front of TLIM (the plug / lip ring / webs behind it are not part of the collar skin)
        p0 = np.array([150.0, 80.0, 244.0]); gt = np.array([(S.toS(p0 + e)[0, 1] - S.toS(p0)[0, 1]) for e in np.eye(3)])
        nt = gt / np.linalg.norm(gt); ct = (TLIM - S.toS(p0)[0, 1]) / np.linalg.norm(gt) + nt @ p0
        front = halfspace(nt, ct); b = a ^ (K + halfspace(-nt, -ct)); rem = a - b
        tb = m2tm(b); tr = m2tm(rem)
        print(f"{stem}: vol {a.volume():.1f} -> {b.volume():.1f} (removed {a.volume() - b.volume():.2f} mm3), x max {t.bounds[1,0]:.2f} -> {tb.bounds[1,0]:.2f}")
        if len(tr.vertices):
            for piece in tr.split(only_watertight=False):
                if piece.volume < 0.5: continue
                qs = S.toS(piece.vertices)
                print(f"   removed piece {piece.volume:7.1f} mm3  d' {qs[:,0].min():.1f}..{qs[:,0].max():.1f} t' {qs[:,1].min():.1f}..{qs[:,1].max():.1f} z {qs[:,2].min():.1f}..{qs[:,2].max():.1f}")
        tb.export(os.path.join(out, os.path.basename(f)))
