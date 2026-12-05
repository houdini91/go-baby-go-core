import sys,os,numpy as np,trimesh
sys.path.insert(0,os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
from trimesh.ray.ray_triangle import RayMeshIntersector
D=sys.argv[1]
for nm in ['GBG-SP-AR-L-L-LO-r5c carrier.stl']:
  m=trimesh.load(os.path.join(D,nm),force='mesh'); m.apply_scale(1000.0)
  c=trimesh.Trimesh(sframe.toS(m.vertices),m.faces,process=False); R=RayMeshIntersector(c)
  for t in np.arange(-6,9.01,0.5):
    zs=np.arange(231,257.1,1.0); O=np.c_[np.full(len(zs),-5.0),np.full(len(zs),t),zs]
    loc,ri,_=R.intersects_location(O,np.tile([1.0,0,0],(len(O),1)),multiple_hits=True)
    inn=[];fl=[]
    for k in range(len(O)):
      h=np.sort(loc[ri==k][:,0]); 
      if len(h)>=2: inn.append(h[0]); fl.append(h[1])
    print('%5.1f inner max %.2f  floor min %.2f  skin min %.2f'%(t,max(inn),min(fl),min(np.array(fl)-np.array(inn))))
