import trimesh, numpy as np, os
from PIL import Image
D=os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/')
parts=['base','mid_back','top_back','left_arm_rest','right_arm_rest']
ms=[]
for n in parts:
    m=trimesh.load(D+n+'.stl'); m.apply_scale(1000); ms.append(m)
M=trimesh.util.concatenate(ms)
xs=np.arange(-100,100.1,1.0); zs=np.arange(0,300.1,1.0)
X,Z=np.meshgrid(xs,zs)
o=np.stack([X.ravel(), np.full(X.size,250.0), Z.ravel()],1)
d=np.tile([0,-1.0,0],(len(o),1))
idx_tri, idx_ray, loc = M.ray.intersects_id(o,d,multiple_hits=False,return_locations=True)
depth=np.full(X.size,np.nan)
rear=110+0.0875*o[:,2]
depth[idx_ray]=rear[idx_ray]-loc[:,1]
depth=depth.reshape(X.shape)
np.save('rear_depth.npy',depth)
img=np.zeros(X.shape+(3,),np.uint8)
dd=np.nan_to_num(depth,nan=99)
img[...,0]=np.clip(255-dd*20,0,255); img[...,1]=np.clip(255-dd*20,0,255); img[...,2]=np.clip(255-dd*20,0,255)
img[dd>=30]=[255,0,0]
Image.fromarray(img[::-1]).resize((600,900),Image.NEAREST).save('rear_depth.png')
# print rows summary: features deeper than 1 mm
for z in range(0,300,4):
    row=dd[int(z)]; f=np.where(row>1.0)[0]
    if len(f): 
        segs=np.split(f, np.where(np.diff(f)>1)[0]+1)
        print(z, [(int(xs[s[0]]),int(xs[s[-1]]),round(float(row[s].max()),1)) for s in segs])
