# where is the child-side face of the base at x 0, by height s? (ray forward from inside the rail floor)
import numpy as np, trimesh
D='<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/'
t=trimesh.load(D+'base.stl'); t.apply_scale(1000.0)
print('base bounds', t.bounds.round(1))
for s in range(0,170,6):
    o=[0,300,s]; loc,_,_=t.ray.intersects_location([o],[[0,-1,0]])
    ys=sorted(np.asarray(loc).reshape(-1,3)[:,1].round(1),reverse=True)
    print(s, 'rear', round(110+0.0875*s,1), 'hits', ys[:6])
