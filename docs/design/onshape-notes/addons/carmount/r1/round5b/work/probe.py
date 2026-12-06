import numpy as np, trimesh
D='<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/'
def load(n):
    t=trimesh.load(D+n+'.stl'); t.apply_scale(1000.0); return t
b=load('base'); print('base bounds', b.bounds.round(1))
for n in ['mid_back','top_back','left_arm_rest','left_wing','GBG-SP-PD-r5c pad shell','GBG-SP-DP-D1-T0-r5c depth piece','GBG-SP-FM-20-r5c foam 20 mm (reference, not printed)','GBG-SP-AR-L-L-LO-r5c carrier']:
    print(n, load(n).bounds.round(1).tolist())
for x in (0,20,40):
  for z in (5,10,15,20,25,30,40,50,60,80,100,120,140,150,160):
    loc,ri,_=b.ray.intersects_location([[x,300,z]],[[0,-1,0]])
    ys=sorted(loc[:,1].round(1),reverse=True)
    print(x,z,ys[:8])
# seat pan top: vertical rays down at x 0
for y in (-80,-40,0,40,60,70,80,90,100):
    loc,ri,_=b.ray.intersects_location([[0,y,300]],[[0,0,-1]])
    print('pan y',y,sorted(loc[:,2].round(1),reverse=True)[:6])
