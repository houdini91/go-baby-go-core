import trimesh, numpy as np, os
D=os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/')
for n in ('base','mid_back'):
  m=trimesh.load(D+n+'.stl'); m.apply_scale(1000)
  for x in (-7,0,12):
    for z in range(140,190,4):
      loc,_,_=m.ray.intersects_location([[x,-200,z]],[[0,1,0]])
      print(n,x,z,sorted(np.round(loc[:,1],1).tolist()) if len(loc) else [], 'rear', round(110+0.0875*z,1))
