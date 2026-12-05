import trimesh, numpy as np, json
D='<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62/'
parts=['base','left_arm_rest','right_arm_rest','mid_back','top_back','left_wing','right_wing']
ms=[trimesh.load(D+p+'.stl') for p in parts]
for m in ms: m.apply_scale(1000)
M=trimesh.util.concatenate(ms)
print('bounds',M.bounds.round(1))
# side silhouette: project onto y,z via convex-ish: use sections at x=0 and x=150
out={}
for x in [0,40,150]:
    s=M.section(plane_origin=[x,0,0],plane_normal=[1,0,0])
    out[x]=[e[:,[1,2]].round(1).tolist() for e in s.discrete]
    print(x,len(out[x]))
# silhouette in y-z: project all vertices, take alpha hull via 2D grid
V=M.vertices
json.dump(out,open('sections_yz.json','w'))
# rotate about rear-bottom pivot P=(y110,z0) by th (back tilt: top to +y)
CG=np.array([-50,201.0]); P=np.array([110,0.0])
def rot(pt,th,P=P):
    t=np.radians(th); d=np.array(pt)-P
    return P+np.array([d[0]*np.cos(t)+d[1]*np.sin(t), -d[0]*np.sin(t)+d[1]*np.cos(t)])
yz=V[:,[1,2]]
for th in [0,10,20,30]:
    R=np.array([rot(p,th) for p in yz[::7]])
    fb=rot([-90,0],th); cg=rot(CG,th)
    # back wedge: wall plane at foot: wall line y=110+0.0875 z (back rear plane at 0 deg). rotated back rear plane points
    gaps={}
    for zw in [152,220,260,310]:
        # rotated rear plane: points (110+0.0875z, z) z in 0..330
        zz=np.linspace(0,330,700); pts=np.array([rot([110+0.0875*z,z],th) for z in zz])
        # find point with height zw
        i=np.argmin(abs(pts[:,1]-zw)); gaps[zw]=round(pts[i,0]-(110+0.0875*zw),1)
    print(th,'front-bottom',fb.round(1),'cg',cg.round(1),'max z',R[:,1].max().round(0),'max y',R[:,0].max().round(0),'min y',R[:,0].min().round(0),'rear-plane rearward shift at wall z',gaps)
