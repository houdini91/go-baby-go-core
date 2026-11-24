# lane 14 F2b: print audit on the exported STLs in a print orientation (up vector), PETG on a P1S.
# For every face pointing down (normal n, print z up): surface angle from horizontal = acos(|n_z|) (90 = vertical wall).
# A face needs attention when the angle < 45 deg and it is not on the bed (z > zmin + BED). Such faces are grouped into connected
# regions and classified:
#   bed-edge  : the region lies within EDGE mm of the bed (first-layer rounds / chamfers, prints as elephant foot)
#   strip     : its horizontal width (minor extent of the projected region) <= STRIP mm: an R1.5-type round band, each layer
#               overhangs < STRIP (self-supporting)
#   bridge    : nearly flat (angle < 15) and its span (minor extent) <= 11 mm: bridged
#   SUPPORT   : anything else (needs support or a 45 deg / teardrop roof)
# "worst" = the smallest angle over the faces not on the bed (raw), and over the SUPPORT regions.
# usage: <venv>/python l14/print_audit.py <stl> <up: x|-x|y|-y|z|-z|d|-d|t|-t|ux,uy,uz> [--json]
import sys, os, json, numpy as np, trimesh, scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
BED, EDGE, STRIP, BRIDGE = 0.05, 0.6, 1.0, 11.0
DIRD = np.array([0.79577626, 0.60559074, 0.0]); DIRT = np.array([-0.6083053, 0.79370313, 0.0])
AX = {'x': [1, 0, 0], 'y': [0, 1, 0], 'z': [0, 0, 1], 'd': DIRD, 't': DIRT}
def updir(s, mirror=False):
    sg = -1 if s.startswith('-') else 1; k = s.lstrip('-')
    if k in AX:
        v = np.array(AX[k], float) * sg
        if mirror and k in ('x', 'd', 't'): v[0] = -v[0]      # right side parts are the mirror (x -> -x)
        return v / np.linalg.norm(v)
    v = np.array([float(a) for a in s.split(',')]); return v / np.linalg.norm(v)
def audit(path, up, mirror=False):
    m = trimesh.load(path, force='mesh'); m.apply_scale(1000.0) if m.extents.max() < 5 else None
    u = updir(up, mirror); zv = m.vertices @ u; z0 = zv.min()
    n = m.face_normals; nz = n @ u; fz = zv[m.faces]
    ang = np.degrees(np.arccos(np.clip(np.abs(nz), 0, 1)))
    down = nz < -1e-6; onbed = down & (fz.max(1) < z0 + BED)
    bad = down & ~onbed & (ang < 45.0)
    res = dict(part=os.path.basename(path), up=up, height=round(float(zv.max() - z0), 1), bed_area=round(float(m.area_faces[onbed].sum()), 1),
               worst_raw=round(float(ang[down & ~onbed].min()), 1) if (down & ~onbed).any() else 90.0, regions=[])
    idx = np.where(bad)[0]
    if len(idx):
        adj = m.face_adjacency; k = np.isin(adj[:, 0], idx) & np.isin(adj[:, 1], idx); a = adj[k]
        pos = -np.ones(len(m.faces), int); pos[idx] = np.arange(len(idx))
        G = sp.coo_matrix((np.ones(len(a)), (pos[a[:, 0]], pos[a[:, 1]])), shape=(len(idx), len(idx)))
        nc, lab = connected_components(G, directed=False)
        # horizontal basis
        e1 = np.cross(u, [1, 0, 0] if abs(u[0]) < 0.9 else [0, 1, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
        for c in range(nc):
            f = idx[lab == c]; V = m.vertices[np.unique(m.faces[f])]; P = np.c_[V @ e1, V @ e2]
            P = P - P.mean(0)
            if len(P) >= 2:
                w, vec = np.linalg.eigh(np.cov(P.T) + 1e-12 * np.eye(2)); pr = P @ vec
                minor = float(pr[:, 0].max() - pr[:, 0].min()); major = float(pr[:, 1].max() - pr[:, 1].min())
            else: minor = major = 0.0
            zr = (float(fz[f].min() - z0), float(fz[f].max() - z0)); amin = float(ang[f].min()); A = float(m.area_faces[f].sum())
            if zr[1] <= EDGE: kind = 'bed-edge'
            elif minor <= STRIP: kind = 'strip'
            elif amin < 15 and minor <= BRIDGE and ang[f].max() < 45: kind = 'bridge'
            else: kind = 'SUPPORT'
            c3 = m.vertices[np.unique(m.faces[f])].mean(0)
            if kind == 'SUPPORT':
                # internal? from just below the region's lowest face centre: the ray down and 8 horizontal rays; if all hit the part
                # the support would sit in an enclosed cavity (not removable)
                fc = m.triangles_center[f][np.argmin(fz[f].mean(1))] - u * 0.3
                dirs = [-u] + [np.cos(a) * e1 + np.sin(a) * e2 for a in np.linspace(0, 2 * np.pi, 8, endpoint=False)]
                hits = [len(m.ray.intersects_location([fc], [dv])[0]) > 0 for dv in dirs]
                kind = 'SUPPORT-internal' if all(hits) else ('SUPPORT-on-part' if hits[0] else 'SUPPORT-to-bed')
            res['regions'].append(dict(kind=kind, area=round(A, 2), min_angle=round(amin, 1), width=round(minor, 2), length=round(major, 2),
                                       z=(round(zr[0], 1), round(zr[1], 1)), at=[round(float(x), 1) for x in c3]))
    R = res['regions']
    res['summary'] = {k: dict(n=sum(1 for r in R if r['kind'] == k), area=round(sum(r['area'] for r in R if r['kind'] == k), 1)) for k in ('bed-edge', 'strip', 'bridge', 'SUPPORT-to-bed', 'SUPPORT-on-part', 'SUPPORT-internal')}
    sup = [r for r in R if r['kind'].startswith('SUPPORT')]
    res['worst_support_region'] = min((r['min_angle'] for r in sup), default=None)
    res['max_bridge'] = max((r['width'] for r in R if r['kind'] == 'bridge'), default=0.0)
    return res
def flat_candidates(path, k=6):
    """up vectors that put one of the k largest planar faces (facets) of the part on the bed (up = -facet normal)"""
    m = trimesh.load(path, force='mesh'); m.apply_scale(1000.0) if m.extents.max() < 5 else None
    fa = [(m.area_faces[f].sum(), m.facets_normal[i]) for i, f in enumerate(m.facets)]
    out = []
    for a, nv in sorted(fa, key=lambda x: -x[0]):
        if all(np.dot(nv, o[1]) < 0.995 for o in out): out.append((a, nv))
        if len(out) >= k: break
    return [(round(float(a), 1), ','.join(f'{-x:.5f}' for x in nv)) for a, nv in out]

if __name__ == '__main__':
    if sys.argv[2] == 'auto':
        for a, up in flat_candidates(sys.argv[1]):
            r = audit(sys.argv[1], up)
            print(f"facet {a:8.1f} mm2 up {up}: h {r['height']} SUPPORT bed/part/INTERNAL {[r['summary'][k]['area'] for k in ('SUPPORT-to-bed','SUPPORT-on-part','SUPPORT-internal')]} worst SUPPORT {r['worst_support_region']} max bridge {r['max_bridge']}")
        sys.exit(0)
    r = audit(sys.argv[1], sys.argv[2], '--mirror' in sys.argv)
    if '--json' in sys.argv: print(json.dumps(r))
    else:
        print(f"{r['part']} up {r['up']}: h {r['height']} bed {r['bed_area']} mm2, worst raw {r['worst_raw']} deg, summary {r['summary']}, worst SUPPORT {r['worst_support_region']}, max bridge {r['max_bridge']}")
        for g in sorted(r['regions'], key=lambda g: -g['area']):
            if g['kind'] != 'strip' and g['kind'] != 'bed-edge': print('   ', g)
