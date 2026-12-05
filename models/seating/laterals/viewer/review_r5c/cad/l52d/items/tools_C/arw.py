import sys,os,numpy as np,trimesh
sys.path.insert(0,os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
D=sys.argv[1]
ar=trimesh.load(os.path.join(D,'left_arm_rest.stl'),force='mesh'); ar.apply_scale(1000.)
w=trimesh.load(os.path.join(D,'left_wing.stl'),force='mesh'); w.apply_scale(1000.)
c=trimesh.load(os.path.join(D,'GBG-SP-AR-L-L-LO-r5c carrier.stl'),force='mesh'); c.apply_scale(1000.)
pq=trimesh.proximity.ProximityQuery(ar)
P0=np.array([139.0,65.5,204.5])
for nm,m in [('wing',w),('carrier',c)]:
  p,_=trimesh.sample.sample_surface_even(m,400000); p=p[np.linalg.norm(p-P0,axis=1)<12]
  d=pq.on_surface(p)[1]; k=np.argmin(d); S=sframe.toS(p)
  print(nm,'near the l51 min point (12 mm ball): n',len(p),'min %.2f at world %s S %s'%(d[k],p[k].round(1),S[k].round(1)))
  for zc in [200,202,204,204.5,205,206,208]:
    s=np.abs(p[:,2]-zc)<0.5
    if s.any(): print('   z %.1f  min %.2f'%(zc,d[s].min()))
