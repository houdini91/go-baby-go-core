import sys,numpy as np,trimesh
from trimesh.ray.ray_triangle import RayMeshIntersector
m=trimesh.load(sys.argv[1],force='mesh'); m.apply_scale(1000.0); R=RayMeshIntersector(m)
for x in [115.15,115.3,115.4,115.6,115.8,116.0,116.5,117.0,118,120]:
  O=np.array([[x,33.5,250.0],[x,42.5,250.0]]); loc,ri,_=R.intersects_location(O,np.tile([0,0,-1.],(2,1)),multiple_hits=True)
  print(x,[sorted(np.round(loc[ri==k][:,2],2).tolist()) for k in range(2)])
