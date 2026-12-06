#!/usr/bin/env python3
"""Printability + safety + chair-fit checks for a GbG add-on STL (mm, printed bottom-down on z=0).
usage: check_part.py part.stl [--chair chair_base.stl --place dx,dy,dz]"""
import sys, argparse, numpy as np, trimesh
ap = argparse.ArgumentParser(); ap.add_argument("stl"); ap.add_argument("--chair", nargs="*", default=[])
ap.add_argument("--place", default="0,-60,20", help="translate part into chair coordinates")
a = ap.parse_args()
m = trimesh.load(a.stl)
m.apply_translation([0, 0, -m.bounds[0][2]])
out = {}
out["size_mm"] = [round(x, 1) for x in m.extents]
out["volume_cm3"] = round(m.volume / 1000, 1)
out["watertight"] = bool(m.is_watertight)
out["bodies"] = len(m.split(only_watertight=False))
n = m.face_normals; c = m.triangles_center; A = m.area_faces
bed = (c[:, 2] < 0.05) & (n[:, 2] < -0.99)
down = (~bed) & (n[:, 2] < -np.cos(np.radians(45)))      # steeper than 45 deg overhang
out["bed_contact_cm2"] = round(A[bed].sum() / 100, 1)
out["overhang_gt45_cm2"] = round(A[down].sum() / 100, 2)
if down.any():
    # cluster the overhang facets and report each region's horizontal size (bridge span) and height
    sub = m.submesh([np.where(down)[0]], append=True)
    regs = sub.split(only_watertight=False)
    out["overhang_regions"] = sorted([{"z_mm": round(float(r.bounds[0][2]), 1), "span_mm": round(float(min(r.extents[0], r.extents[1])), 1),
                                       "flat": bool(np.all(np.abs(r.face_normals[:, 2]) > 0.99))} for r in regs], key=lambda r: -r["span_mm"])[:8]
# sharpness: dihedral angles between adjacent faces on convex edges (exclude tessellation noise < 25 deg)
ang = np.degrees(m.face_adjacency_angles)
convex = m.face_adjacency_convex
sharp = convex & (ang > 60)
out["sharp_convex_edges_gt60deg"] = int(sharp.sum())
if sharp.any():
    e = m.face_adjacency_edges[sharp]; pts = m.vertices[e].mean(axis=1)
    out["sharp_edge_z_range"] = [round(float(pts[:, 2].min()), 1), round(float(pts[:, 2].max()), 1)]
for path in a.chair:
    ch = trimesh.load(path)
    p = m.copy(); p.apply_translation([float(v) for v in a.place.split(",")])
    try:
        inter = trimesh.boolean.intersection([p, ch], engine="manifold")
        iv = inter.volume
    except Exception as ex:
        iv = f"n/a ({ex})"
    d = ch.nearest.signed_distance(p.vertices[::max(1, len(p.vertices) // 4000)])
    out[f"fit:{path.split('/')[-1]}"] = {"intersection_mm3": iv if isinstance(iv, str) else round(iv, 2),
                                          "max_penetration_mm": round(float(max(d.max(), 0)), 3)}
import json; print(json.dumps(out, indent=1))
