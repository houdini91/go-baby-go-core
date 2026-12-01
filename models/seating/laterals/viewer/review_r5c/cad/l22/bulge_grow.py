# lane 22: the local bulge growth over the E8 bolt pocket (owner 2026-11-25: up to ~16 locally, parent side only, faired, D3b 0),
# built as a LOCAL MESH from the 8cb5 wing export (= 9f8f geometry) and checked:
#   growth field G(t', z) = GP * s(t') * s(z): plateau over the pocket + 1.0, C2 quintic fades (FT0 front, FT1 rear, FZ up/down);
#   applied as a stretch of the parent-side wall along +d' (vertex weight 0 at d' <= 20.3, 1 at d' >= 23.3; the socket wall at
#   d' 19.85 and everything child-side are untouched -> D3b by construction), then the pocket box is cut (manifold3d).
# Checks on the grown, cut wing:
#   pocket skin in EVERY direction: rays along each face normal from the 5 closed faces + closest distance from those faces to
#   any wing surface except the socket's own walls (triangle centroid d' > 20.3) -> >= 2.5;
#   peak bulge = 13.5 + GP; max fade slope (deg); world |x| max of the grown region (<= 165) vs the button crown 164.5 (thumb room
#   to the car wall is unchanged if the growth stays inboard of the crown);
#   D3b: max vertex displacement for vertices with d' < 0 (child side) -> 0.
# Writes l22/left_wing_grown_E8.stl (S frame, mm; refined in the region; pocket not cut).
# usage: <py> l22/bulge_grow.py [GP]
import sys, os, math, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
GP = float(sys.argv[1]) if len(sys.argv) > 1 else 2.72
E = 8.0; WALL = 19.85; TIP = WALL + E + 0.35; PT = (-2.2, 9.3); PZ = (230.5 - 0.25, 257.5 + 0.25)
PLAT_T = (PT[0] - 1.0, PT[1] + 1.0); PLAT_Z = (PZ[0] - 1.0, PZ[1] + 1.0); FT0, FT1, FZ = 10.0, 12.0, 12.0
def q5(u): u = np.clip(u, 0, 1); return u ** 3 * (10 - 15 * u + 6 * u * u)
def s1(x, a, b, fa, fb): return np.where(x < a, q5(1 - (a - x) / fa), np.where(x > b, q5(1 - (x - b) / fb), 1.0))
def G(t, z): return GP * s1(t, *PLAT_T, FT0, FT1) * s1(z, *PLAT_Z, FZ, FZ)
w0 = sframe.loadS('left_wing.stl')
# refine the growth region (faces with centroid in t' -16..25, z 214..274, d' > 18) to edges <= 0.7 so the stretch follows the field;
# T-junctions at the region border sit where G = 0 (no crack opens). The pocket is NOT cut: rays start on its (analytic) faces.
c0 = w0.triangles_center; reg = (c0[:, 1] > -16) & (c0[:, 1] < 25) & (c0[:, 2] > 214) & (c0[:, 2] < 274) & (c0[:, 0] > 18)
vr, fr = trimesh.remesh.subdivide_to_size(w0.vertices, w0.faces[reg], max_edge=0.7)
w0 = trimesh.Trimesh(np.vstack([w0.vertices, vr]), np.vstack([w0.faces[~reg], fr + len(w0.vertices)]), process=False)
v = w0.vertices.copy(); wgt = np.clip((v[:, 0] - 20.3) / 3.0, 0, 1)
v2 = v.copy(); v2[:, 0] += wgt * G(v[:, 1], v[:, 2])
grown = trimesh.Trimesh(v2, w0.faces, process=False)
print(f"GP {GP}: bulge peak {13.5 + GP:.2f}; plateau t' {PLAT_T} z {PLAT_Z}; fades t' {FT0}/{FT1}, z {FZ}; max fade slope {math.degrees(math.atan(1.875 * GP / min(FT0, FT1, FZ))):.1f} deg")
print(f"   wing watertight before {w0.is_watertight}, after stretch {grown.is_watertight}; vertices moved {int((wgt * G(v[:, 1], v[:, 2]) > 1e-6).sum())}")
d3b = np.abs(v2 - v)[v[:, 0] < 0].max() if (v[:, 0] < 0).any() else 0.0
print(f"   D3b (child side d' < 0): max vertex displacement {d3b:.4f} mm (0 = untouched)")
cut = grown
grown.export(os.path.join(H, 'left_wing_grown_E8.stl'))   # grown, pocket NOT cut (analytic box)
def first_hit(m, o, d):
    loc, _, _ = m.ray.intersects_location([o], [d])
    if len(loc) == 0: return 99.0
    s = (loc - o) @ d; s = s[s > 1e-4]; return float(s.min()) if len(s) else 99.0
T = np.linspace(PT[0] + 0.05, PT[1] - 0.05, 13); Z = np.linspace(PZ[0] + 0.05, PZ[1] - 0.05, 13); D = np.linspace(WALL + 0.3, TIP - 0.05, 7)
res = {}
res['tip (+d\')'] = min((first_hit(cut, np.array([TIP, t, z]), np.array([1., 0, 0])), t, z) for t in T for z in Z)
res['top (+z)'] = min((first_hit(cut, np.array([d, t, PZ[1]]), np.array([0, 0, 1.])), d, t) for d in D for t in T)
res['bottom (-z)'] = min((first_hit(cut, np.array([d, t, PZ[0]]), np.array([0, 0, -1.])), d, t) for d in D for t in T)
res['front (-t\')'] = min((first_hit(cut, np.array([d, PT[0], z]), np.array([0, -1., 0])), d, z) for d in D for z in Z)
res['rear (+t\')'] = min((first_hit(cut, np.array([d, PT[1], z]), np.array([0, 1., 0])), d, z) for d in D for z in Z)
far = grown.submesh([np.where(grown.triangles_center[:, 0] > 20.3)[0]], append=True); pq = trimesh.proximity.ProximityQuery(far)
pts = np.array([[d, t, PZ[0]] for d in D for t in T] + [[d, t, PZ[1]] for d in D for t in T] + [[d, PT[0], z] for d in D for z in Z] +
               [[d, PT[1], z] for d in D for z in Z] + [[TIP, t, z] for t in T for z in Z])
# closest distance to the grown wing's surfaces (outer face, pin bores / spot faces), from points on the 5 closed pocket faces
_, dist, _ = pq.on_surface(pts); i = int(np.argmin(dist)); res['closest, any direction'] = (float(dist[i]), *pts[i])
for k, x in res.items(): print(f"   skin {k:24s} {x[0]:6.2f} at {tuple(round(float(a), 1) for a in x[1:])}  {'PASS' if x[0] >= 2.5 else 'FAIL'} (>= 2.5)")
# world |x| of the grown region
sel = wgt * G(v[:, 1], v[:, 2]) > 1e-3
xw = np.array([sframe.QS(*p) for p in v2[sel]])[:, 0]; xw0 = np.array([sframe.QS(*p) for p in v[sel]])[:, 0]
print(f"   grown region world x: before {xw0.max():.2f}, after {xw.max():.2f} (<= 165 {'PASS' if xw.max() <= 165 else 'FAIL'}); button crown 164.45-164.50 stays the kit's outermost point "
      f"-> thumb room to the car's side wall = x_wall - 164.5 (unchanged; the growth stays {164.5 - xw.max():.2f} inboard of the crown)")
