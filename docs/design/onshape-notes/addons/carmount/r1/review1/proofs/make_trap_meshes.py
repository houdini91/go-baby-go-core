"""Concept meshes (APPROXIMATE) for the kit-off trap probes, written as STL in METRES (Onshape convention).
2020 B-type profile simplified: 20x20, 4 T-slots (6.2 mouth through a 1.8 lip, 9 wide cavity to 5.4 deep (diagonal webs kept)), 7.3 core, Ø4.2 bore.
Rail axis = X, open end at x 0. rail_capped adds a 4 mm printed foot cap over the end. dovetail = ID r1 car plate channel,
20 wide at the mouth, 45° undercut to 40 wide at 10 deep, 200 long."""
import numpy as np, trimesh
from shapely.geometry import box, Point
from shapely.ops import unary_union
from trimesh.creation import extrude_polygon
outer = box(-10, -10, 10, 10)
cuts = []
for r in range(4):
    mouth = box(-3.1, 10 - 1.8, 3.1, 10.01); cav = box(-4.5, 4.6, 4.5, 10 - 1.8)
    s = unary_union([mouth, cav])
    from shapely import affinity
    cuts.append(affinity.rotate(s, 90 * r, origin=(0, 0)))
prof = outer.difference(unary_union(cuts)).difference(Point(0, 0).buffer(2.1, 32))
def rail(L=150):
    m = extrude_polygon(prof, L)           # along +Z of the profile; map profile (u,v) -> (y,z), extrusion -> x
    T = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.]]); m.apply_transform(T); return m
def save(m, path): m.apply_scale(0.001); m.export(path, file_type='stl_ascii')
save(rail(), 'trap_meshes/rail_open/rail.stl')
r = rail(); cap = trimesh.creation.box(extents=[4, 28, 28]); cap.apply_translation([-2, 0, 0])
save(r, 'trap_meshes/rail_capped/rail.stl'); save(cap, 'trap_meshes/rail_capped/cap.stl')
plate = box(-60, -15, 60, 15)
dt = [(-10, 15.01), (10, 15.01), (20, 5), (-20, 5)]
from shapely.geometry import Polygon
p2 = plate.difference(Polygon(dt))
m = extrude_polygon(p2, 200); T = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.]])
m.apply_transform(np.array([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1.]]))  # (u,v,w)->(x=u, y=w, z=v): channel along Y, mouth up at z 15
save(m, 'trap_meshes/dovetail/plate.stl')
print('ok')
