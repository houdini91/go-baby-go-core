import sys,glob,numpy as np,trimesh
from trimesh.ray.ray_triangle import RayMeshIntersector
D=sys.argv[1]
m=trimesh.load(glob.glob(D+'/GBG-SP-AR-L-L-LO-r5c carrier.stl')[0],force='mesh'); m.apply_scale(1000.0)
R=RayMeshIntersector(m)
# radial ray cast from each pin axis outward: first hit = bore wall (1.15), second = outer skin; skin = r_out - 1.15
for (y,z) in [(33.5,192),(42.5,192),(33.5,174),(42.5,174)]:
  res={}
  for x0,x1,tag in [(115.4,117.15,'tip 0.25-2.0'),(117.15,137.0,'x>=tip+2')]:
    th=np.linspace(0,2*np.pi,90,endpoint=False); xs=np.arange(x0,x1,0.25)
    O=np.array([[x,y,z] for x in xs for q in th]); Dd=np.array([[0,np.cos(q),np.sin(q)] for x in xs for q in th])
    loc,ri,_=R.intersects_location(O,Dd,multiple_hits=True)
    r=np.linalg.norm(loc-O[ri],axis=1); sk=[]
    for k in range(len(O)):
      rr=np.sort(r[ri==k]); rr=rr[rr>1.3]
      if len(rr): sk.append(rr[0]-1.15)
    res[tag]=round(min(sk),2)
  print(y,z,res)
