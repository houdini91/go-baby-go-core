import sys,os,numpy as np,trimesh
sys.path.insert(0,os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
for D in sys.argv[1:]:
  ar=trimesh.load(os.path.join(D,'left_arm_rest.stl'),force='mesh'); ar.apply_scale(1000.)
  c=trimesh.load(os.path.join(D,'GBG-SP-AR-L-L-LO-r5c carrier.stl'),force='mesh'); c.apply_scale(1000.)
  p,_=trimesh.sample.sample_surface_even(c,60000); p=np.vstack([p,c.vertices])
  q,d,_=trimesh.proximity.ProximityQuery(ar).on_surface(p)
  o=np.argsort(d)[:1]
  print(os.path.basename(D),'ar bounds',ar.bounds.round(1).tolist(),'car bounds',c.bounds.round(1).tolist(), 'vol %.0f'%c.volume)
  for k in o: print('  min %.2f carrier pt world %s S %s  ar pt %s'%(d[k],p[k].round(1),sframe.toS(p[k])[0].round(1),q[k].round(1)))
  for thr in [8,9,10,12]:
    s=p[d<thr]; 
    if len(s): print('  carrier pts < %d: n %d  world x %.1f..%.1f y %.1f..%.1f z %.1f..%.1f'%(thr,len(s),*np.c_[s.min(0),s.max(0)].ravel()))
