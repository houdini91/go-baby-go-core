# l62d item 1 (LOCAL concept, APPROXIMATE): the rib-end construction of ribEndTools applied to the l61 carrier export (left), to render
# before/after and to run edge_probe on the l60 rib-front targets. Geometry as the FS: O on the seam round's axis (stl_l61 fit S d' 21.36
# t' -15.70; axis = the S z-axis), R 1.5; sectors T1 / TS / T2 (bounded half-spaces through O) minus C1 / S1 / C2; cut from the carrier.
import sys, os, glob, numpy as np, trimesh, manifold3d as m3
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
import sframe as S
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
STEM = 'GBG-SP-AR-L-L-LO-r5c carrier'
for f in glob.glob(os.path.join(SRC, '*.stl')):
    d = os.path.join(OUT, os.path.basename(f))
    if not os.path.exists(d) and not os.path.basename(f).startswith(STEM): os.symlink(f, d)
def man(m):
    m = m.copy(); m.merge_vertices(); trimesh.repair.fix_normals(m)
    return m3.Manifold(m3.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
def tomesh(M):
    mm = M.to_mesh(); return trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=False)
def frame(o, n):
    n = n / np.linalg.norm(n); x = np.cross(n, [0, 0, 1.0] if abs(n[2]) < 0.9 else [1.0, 0, 0]); x /= np.linalg.norm(x); y = np.cross(n, x)
    T = np.eye(4); T[:3, 0], T[:3, 1], T[:3, 2], T[:3, 3] = x, y, n, o; return T
def hs(o, n, L):
    b = trimesh.creation.box(bounds=[[-L, -L, 0], [L, L, L]]); b.apply_transform(frame(o, n)); return man(b)
def cyl(p0, p1, r):
    c = trimesh.creation.cylinder(radius=r, segment=[p0, p1], sections=96); return man(c)
def sph(o, r):
    s = trimesh.creation.icosphere(subdivisions=5, radius=r); s.apply_translation(o); return man(s)
det = S.AXH[0] * S.TH[1] - S.TH[0] * S.AXH[1]
gd = np.array([S.TH[1] / det, -S.TH[0] / det, -S.LD]); gt = np.array([-S.AXH[1] / det, S.AXH[0] / det, -S.LT])
nt = gd / np.linalg.norm(gd); nr = gt / np.linalg.norm(gt); ez = np.array([0, 0, 1.0])
D = np.array([S.AXH[0], S.AXH[1], 0]); D /= np.linalg.norm(D); Tdir = np.array([S.TH[0], S.TH[1], 0]); Tdir /= np.linalg.norm(Tdir)
a0 = S.QS(21.36, -15.70, 1.0) - S.QS(21.36, -15.70, 0.0); a0 /= np.linalg.norm(a0)
R = 1.5; tools = None
for zw, s in [(235.5, -1), (240.4, 1), (247.6, -1), (252.5, 1)]:
    O = S.QS(21.36, -15.70, zw + s * R); O = O + a0 * ((zw + s * R - O[2]) / a0[2])
    sl = -s * ez; a = a0 if a0 @ sl > 0 else -a0
    et = np.cross(nt, ez); et /= np.linalg.norm(et); et = -et if et @ Tdir > 0 else et
    m1 = np.cross(D, nr); m1 /= np.linalg.norm(m1); m1 = m1 if m1 @ sl > 0 else -m1
    m2 = np.cross(et, nt); m2 /= np.linalg.norm(m2); m2 = m2 if m2 @ sl > 0 else -m2
    pa = man(trimesh.convex.convex_hull(np.array([S.QS(d, t, z) for d in (19.5, 40) for t in (-40, 20) for z in (zw - 20, zw + 20)])))
    t1 = (hs(O, -D, 2.5) ^ hs(O, nr, 2.5) ^ hs(O, m1, 2.5) ^ pa) - cyl(O - D * 6, O + D * 0.5, R)
    ts = (hs(O, D, 2.5) ^ hs(O, -et, 2.5) ^ hs(O, a, 2.5)) - sph(O, R)
    t2 = (hs(O, et, 1.0) ^ hs(O, nt, 2.5) ^ hs(O, m2, 2.5)) - cyl(O - et * 0.5, O + et * 1.5, R)
    T = t1 + ts + t2; tools = T if tools is None else tools + T
for f in sorted(glob.glob(os.path.join(SRC, STEM + '*.stl'))):
    c = trimesh.load(f, force='mesh'); c.apply_scale(1000.0); C = man(c)
    if S.side(c, f) == 'L': C = C - tools; print('L carrier: removed %.2f mm3' % (man(c).volume() - C.volume()))
    out = tomesh(C); out.apply_scale(0.001); out.export(os.path.join(OUT, os.path.basename(f)))
