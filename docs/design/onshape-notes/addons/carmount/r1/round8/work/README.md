sdf8.py: smooth, filleted concept meshes (numpy SDF -> manifold3d level_set). Python: scratchpad l10venv (manifold3d 5.2.2).
1. Write a vectorised f(p) for (N,3) points, < 0 inside, from box/rbox/cyl_z/stadium_z(draft)/plane.
2. Fillets: rbox(..., r) rounds convex edges; smin(a,b,k) blends a concave fillet ~k; ssub(a,b,k) is a cut with a rounded mouth.
3. m = sdf8.mesh(f, (x0,y0,z0,x1,y1,z1), h=0.6-1.0) -> manifold3d.Manifold (watertight); sdf8.to_trimesh(m) for STL/GLB.
4. Smoke test: `python sdf8.py` (plate + boss + soft hole, 2.2 s, 87k tris at h 0.8, watertight). Use h 1.0 for scene meshes to keep GLBs small.
