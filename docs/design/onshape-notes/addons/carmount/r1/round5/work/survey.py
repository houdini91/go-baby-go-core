import trimesh, numpy as np, os
D=os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/')
for n in ['base','left_arm_rest','right_arm_rest','mid_back','top_back','left_wing','right_wing']:
    m=trimesh.load(D+n+'.stl'); m.apply_scale(1000)
    print(n, np.round(m.bounds,1).tolist(), 'vol cm3', round(m.volume/1000,1))
base=trimesh.load(D+'base.stl'); base.apply_scale(1000)
# back section of base at x=0 and x=59: y extent at several z
for x in (0,30,59.3,80):
  for z in (5,30,60,100,140):
    s=base.section([0,0,1],[x,0,z])
    if s is None: continue
    # ray along y at (x,z)
    loc,_,_=base.ray.intersects_location([[x,-200,z]],[[0,1,0]])
    ys=sorted(np.round(loc[:,1],1)) if len(loc) else []
    print('base x',x,'z',z,'y hits',ys)
mb=trimesh.load(D+'mid_back.stl'); mb.apply_scale(1000)
for x in (0,30,59.3):
  for z in (160,200,231,260):
    loc,_,_=mb.ray.intersects_location([[x,-200,z]],[[0,1,0]]); print('mid x',x,'z',z,sorted(np.round(loc[:,1],1)))
