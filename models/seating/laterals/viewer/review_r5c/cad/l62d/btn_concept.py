# l62d item 2 (LOCAL concept proof, APPROXIMATE): the l61 button + the lug change (lugs built to LUG_TOP_C2 and cut to the plate-top
# plane = the ring-zone prism's floor s = TRIM[1] + C2_FREE, world x = SKIN_X - 2.05 dirD_x), with the l62s lug width (BSP_BORE 2.8 +
# LUG_WALL 1.0 = hw 3.8). Writes a button STL (metres, like the export) into an stl dir copy for latch_checks' print audit.
import sys, os, glob, numpy as np, trimesh, manifold3d as m3
sys.path.insert(0, os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
import sframe as S
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(os.path.join(SRC, '*.stl')):
    d = os.path.join(OUT, os.path.basename(f))
    if not os.path.exists(d) and not os.path.basename(f).startswith('GBG-SP-BT'): os.symlink(f, d)
SKIN_X = 161.4; dirD = S.AXH / np.linalg.norm(S.AXH); xcut = SKIN_X - 2.05 * dirD[0]
def man(m):
    m = m.copy(); m.merge_vertices(); trimesh.repair.fix_normals(m)
    return m3.Manifold(m3.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
def tomesh(M):
    mm = M.to_mesh(); return trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=False)
def sbox(d0, d1, t0, t1, z0, z1):
    P = np.array([S.QS(d, t, z) for d in (d0, d1) for t in (t0, t1) for z in (z0, z1)])
    return man(trimesh.convex.convex_hull(P))
half = man(trimesh.creation.box(bounds=[[xcut - 400, -400, -400], [xcut, 400, 800]]))
for f in sorted(glob.glob(os.path.join(SRC, 'GBG-SP-BT-r5c button*.stl'))):
    b = trimesh.load(f, force='mesh'); b.apply_scale(1000.0)
    side = S.side(b, f)
    B = man(b)
    if side == 'L':
        add = None
        for z in (236.0, 252.0):
            L = sbox(6.9, 13.5, -31.3, -27.36, z - 3.8, z + 3.8) ^ half
            add = L if add is None else add + L
        B = B + add
        Sb = S.toS(np.asarray(B.to_mesh().vert_properties)[:, :3])
        print('L button with lugs to the plate top: volume %.1f -> %.1f mm3; S bbox' % (man(b).volume(), B.volume()), np.round(Sb.min(0), 2), np.round(Sb.max(0), 2))
    out = tomesh(B); out.apply_scale(0.001); out.export(os.path.join(OUT, os.path.basename(f)))
