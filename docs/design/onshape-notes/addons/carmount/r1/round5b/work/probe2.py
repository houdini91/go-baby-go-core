import numpy as np, trimesh
D='<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/'
def load(n):
    t=trimesh.load(D+n+'.stl'); t.apply_scale(1000.0); return t
ms={n:load(n) for n in ['base','mid_back','top_back']}
for x in (0,25,30,35):
  for z in range(140,300,8):
    row=[]
    for n,m in ms.items():
      loc,ri,_=m.ray.intersects_location([[x,300,z]],[[0,-1,0]])
      ys=sorted(np.asarray(loc).reshape(-1,3)[:,1].round(1),reverse=True)
      if ys: row.append((n[:3],ys[:6]))
    print(x,z,row)
# holes: rays along y through mid/top back at x grid near 30, find through-holes (no hit)
for n in ['mid_back','top_back','base']:
  m=ms[n]; hits=[]
  for x in np.arange(-90,91,2.0):
    for z in np.arange(m.bounds[0][2]+2,m.bounds[1][2]-2,2.0):
      loc,ri,_=m.ray.intersects_location([[x,300,z]],[[0,-1,0]])
      if len(loc)==0: hits.append((x,z))
  hits=np.array(hits); print(n,'no-hit points',len(hits))
  if len(hits):
    from collections import Counter
    print(sorted(Counter([(round(a/6)*6,round(b/6)*6) for a,b in hits]).items())[:60])
