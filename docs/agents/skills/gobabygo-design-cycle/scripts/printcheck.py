#!/usr/bin/env python3
"""Printability in a stated orientation: bridge-aware overhang audit (FDM PETG, P1S, no internal supports).

Generalises section 8 of cad/l29/latch_checks.py (lane 28/29, 91e9f78). The part is rotated so `--up` points to +z, the bed is
its lowest point. Down-facing facets above the bed (normal . up < -0.707):
  - sloped ones (45-80 deg) are OVERHANG area (rule PRINT-OVH);
  - near-flat ones are grouped into connected patches per height. A patch is a BRIDGE if its narrow span (min extent over 36
    directions) is <= 11 and the part has material under both ends (a down ray from 0.4 beyond each end hits it); else it is
    UNSUPPORTED (rule PRINT-UNSUP must be 0).
Negative control (always run): a 14 x 14 x 1 shelf hung 10 mm above the bed on the part's side (lane 28 CTL8). It must add an
UNSUPPORTED patch; if not, the audit is blind.
Works on concept meshes too (a quick manifold3d / trimesh model of the new part), not only on CAD exports.

usage: python printcheck.py <stl | dir> [--part STEM[@L]] --up 0,0,1 [--frame r5c_S] [--units m|mm] [--concept ...]
  --frame: rotate into this frame first (the lanes audited the r5c parts in the S frame, where 'up' was given).
"""
import os, sys, argparse
import numpy as np, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gbg.common import part, load_stl, frame, in_frame, Report, vec3


def audit(m, up):
    from trimesh.ray.ray_triangle import RayMeshIntersector
    import networkx as nx
    m = m.copy(); up = np.asarray(up, float); up /= np.linalg.norm(up)
    if not np.allclose(up, [0, 0, 1.0]):
        R_ = trimesh.geometry.align_vectors(up, [0, 0, 1.0]) if not np.allclose(up, [0, 0, -1.0]) else trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0])
        m.apply_transform(R_)
    n = m.face_normals[:, 2]; c = m.triangles_center; bed = m.bounds[0, 2]; a_ = m.area_faces
    hi = c[:, 2] > bed + 0.3
    slope = (n < -0.7072) & (n > -0.985) & hi; flat = (n <= -0.985) & hi
    ov = float(a_[slope].sum())
    fl = np.where(flat)[0]; idx = {f: i for i, f in enumerate(fl)}
    G = nx.Graph(); G.add_nodes_from(range(len(fl)))
    for f1, f2 in m.face_adjacency:
        if f1 in idx and f2 in idx and abs(c[f1, 2] - c[f2, 2]) < 0.3: G.add_edge(idx[f1], idx[f2])
    Rm = RayMeshIntersector(m); bridges, bad = [], []
    for comp in nx.connected_components(G):
        fs = fl[list(comp)]; A = a_[fs].sum()
        if A < 0.5: continue
        P = m.triangles[fs].reshape(-1, 3); h = P[:, 2].mean() - bed; ctr0 = P[:, :2].mean(0)
        best = None; okb = None
        for th in np.radians(np.arange(0, 180, 5)):
            d2 = np.array([np.cos(th), np.sin(th)]); pr = P[:, :2] @ d2; span = pr.max() - pr.min()
            if best is None or span < best: best = span
            if span > 11.0: continue
            ctr = ctr0 - (ctr0 @ d2) * d2; sup = 0
            for e2 in (ctr + (pr.min() - 0.4) * d2, ctr + (pr.max() + 0.4) * d2):
                o_ = np.array([[e2[0], e2[1], P[:, 2].mean() + 0.05]]); lc, _, _ = Rm.intersects_location(o_, np.array([[0, 0, -1.0]]))
                sup += int(len(lc) > 0)
            if sup == 2 and (okb is None or span < okb): okb = span
        rec = (round(float(A), 1), round(float(okb if okb is not None else best), 1), round(float(h), 1))
        (bridges if okb is not None else bad).append(rec)
    return ov, bridges, bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('--part'); ap.add_argument('--up', required=True); ap.add_argument('--frame', default='world')
    ap.add_argument('--units', default='m'); ap.add_argument('--concept', default='')
    a = ap.parse_args()
    m = part(a.src, a.part)[1] if a.part else load_stl(a.src, a.units)
    m = in_frame(m, frame(a.frame)); up = vec3(a.up)
    ov, br, bad = audit(m, up)
    nm = a.part or os.path.basename(a.src)
    print(f"{nm} up {a.up}: sloped overhang 45-80 deg {ov:.1f} mm2; {len(br)} bridges <= 11 supported both ends (largest {max([b[1] for b in br], default=0):.1f}); "
          f"UNSUPPORTED / > 11: {len(bad)} (area, span, height) {sorted(bad, reverse=True)[:6]}")
    rep = Report('printcheck', a.concept or nm)
    rep.add('PRINT-UNSUP', len(bad), f'{sorted(bad, reverse=True)[:3]}')
    rep.add('PRINT-OVH', round(ov, 1))
    # negative control: a shelf 10 above the bed, beside the part (in the print orientation), joined to the part's side
    mm = m.copy()
    if not np.allclose(up / np.linalg.norm(up), [0, 0, 1.0]):
        u = up / np.linalg.norm(up)
        mm.apply_transform(trimesh.geometry.align_vectors(u, [0, 0, 1.0]) if not np.allclose(u, [0, 0, -1.0]) else trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0]))
    b0 = mm.bounds; sh = trimesh.creation.box(extents=[14, 14, 1.0]); sh.apply_translation([b0[1, 0] + 6.9, b0[:, 1].mean(), b0[0, 2] + 10.5])
    _, _, bad2 = audit(trimesh.util.concatenate([mm, sh]), [0, 0, 1.0])
    rep.control('14 x 14 x 1 shelf 10 above the bed (lane 28 CTL8)', 'FAIL' if len(bad2) > len(bad) else 'PASS', f'unsupported {len(bad)} -> {len(bad2)}')
    rep.finish()


if __name__ == '__main__':
    main()
