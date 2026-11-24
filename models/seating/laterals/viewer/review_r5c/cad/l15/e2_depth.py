# lane 15 E2: depth piece fit on the tenon, and the D0 margin at 15 deg (ROUND5_PLAN 3.5: tenon tip to the tilted floor >= 2).
# Left kit export (chair coordinates, metres). Rays from the carrier's tenon-tip face (the faces at the carrier's min x, normal
# -x) going -x: first the depth piece's step face (the sleeve end, STEP_GAP 0.1), then the depth piece material until the
# next cut (pad-back trim, dovetail grooves, nut pockets, screw holes) = the wall left in front of the tenon tip.
# Fit: overlap volumes (manifold) depth piece x carrier / pins / pad shell / nuts / caps, and the gap on the sleeve walls.
# usage: <venv>/python l15/e2_depth.py <kit stl dir> <depth piece stl name>
import sys, os, glob, numpy as np, trimesh, manifold3d as mf
D = sys.argv[1]; DPN = sys.argv[2]
def L(n): m = trimesh.load(os.path.join(D, n), force='mesh'); m.apply_scale(1000.); return m
def to_mf(m): return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
car = L('GBG-SP-AR-L-L-LO-r5c carrier.stl'); dp = L(DPN)
xmin = car.bounds[0, 0]; fc = car.triangles_center; sel = (fc[:, 0] < xmin + 0.3) & (car.face_normals[:, 0] < -0.9)
print(f"{DPN}: carrier min x (tenon tip) {xmin:.2f}; tip-face triangles {sel.sum()} area {car.area_faces[sel].sum():.1f} mm2")
pts = trimesh.sample.sample_surface_even(trimesh.Trimesh(car.vertices, car.faces[sel]), 600)[0] + [-0.02, 0, 0]
loc, ri, _ = dp.ray.intersects_location(pts, np.tile([-1.0, 0, 0], (len(pts), 1)), multiple_hits=True)
gap, wall, ok = [], [], []
for i in range(len(pts)):
    x = np.sort(pts[i, 0] - loc[ri == i][:, 0])
    if len(x) >= 2: gap.append(x[0]); wall.append(x[1] - x[0]); ok.append(i)
gap, wall = np.array(gap), np.array(wall); ok = np.array(ok)
thin = wall < 2.0
print(f"  rays with wall < 2.0: {thin.sum()} of {len(wall)}" + (f" at y {pts[ok[thin], 1].min():.1f}..{pts[ok[thin], 1].max():.1f}, z {pts[ok[thin], 2].min():.1f}..{pts[ok[thin], 2].max():.1f} (tip face y {pts[:, 1].min():.1f}..{pts[:, 1].max():.1f} z {pts[:, 2].min():.1f}..{pts[:, 2].max():.1f}); walls {np.round(np.sort(wall[thin])[:10], 2).tolist()}" if thin.any() else ""))
print(f"  tip -> step face gap: min {gap.min():.2f} median {np.median(gap):.2f}; WALL in front of the tip (to the next cut): min {wall.min():.2f} p5 {np.percentile(wall, 5):.2f} median {np.median(wall):.2f} (rays {len(wall)})")
P = to_mf(dp)
oth = {'carrier': 'GBG-SP-AR-L-L-LO-r5c carrier.stl', 'pad shell': 'GBG-SP-PD-r5c pad shell.stl'}
for f in glob.glob(os.path.join(D, '*carbon pin*.stl')): oth[os.path.basename(f)[:40]] = os.path.basename(f)
for f in glob.glob(os.path.join(D, '*pin cap*.stl')): oth[os.path.basename(f)[:40]] = os.path.basename(f)
for k, n in oth.items():
    try: v = (to_mf(L(n)) ^ P).volume()
    except Exception as e: v = float('nan')
    print(f"  depth piece x {k}: overlap {v:.3f} mm3")
