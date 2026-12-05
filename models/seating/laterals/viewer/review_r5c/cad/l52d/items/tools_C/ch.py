import sys,os,numpy as np,trimesh
sys.path.insert(0,os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
from trimesh.ray.ray_triangle import RayMeshIntersector
m=trimesh.load(os.path.join(sys.argv[1],'GBG-SP-AR-L-L-LO-r5c carrier.stl'),force='mesh'); m.apply_scale(1000.0)
c=trimesh.Trimesh(sframe.toS(m.vertices),m.faces,process=False); R=RayMeshIntersector(c)
for t in [8.0,8.5,8.9,8.95,9.0,9.5,10.0]:
  for z in [240.0]:
    inside=c.contains([[10.0,t,z],[5.0,t,z]])
    loc,ri,_=R.intersects_location([[10.0,t,z]],[[-1.0,0,0]],multiple_hits=True)
    loc2,_,_=R.intersects_location([[-5.0,t,z]],[[1.0,0,0]],multiple_hits=True)
    print(t,z,'origin d10 inside solid:',inside[0],'d5:',inside[1],'hits -d from 10:',np.round(np.sort(loc[:,0])[::-1],2),' hits +d from -5:',np.round(np.sort(loc2[:,0]),2)[:6])
