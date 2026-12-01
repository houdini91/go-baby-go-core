import json, numpy as np, trimesh
B=json.load(open('build.json')); I=B['info']
m=trimesh.load('mesh/car_B.stl'); fn=m.face_normals; cen=m.triangles_center
sel=np.where((fn[:,0]>0.999)&(np.abs(cen[:,0]-161.4)<0.02))[0]; sub=m.submesh([sel],append=True); outl=sub.outline()
loops=sorted([outl.vertices[e.points] for e in outl.entities],key=lambda p: np.ptp(p[:,2]))[::-1]
face=loops[0]; face=face+[0.02,0,0]
TL=B['tilt']
def stad(yc,zc,w,l,g,n=40):
    r=w/2+g; h=(l-w)/2; P=[]
    for a in np.linspace(0,np.pi,n): P.append((r*np.cos(a), h+r*np.sin(a)))
    for a in np.linspace(np.pi,2*np.pi,n): P.append((r*np.cos(a), -h+r*np.sin(a)))
    P=np.array(P); c,s_=np.cos(TL),np.sin(TL)
    return np.c_[yc+P[:,0]*c+P[:,1]*s_, zc-P[:,0]*s_+P[:,1]*c]
def y_edge(z): return 84.49+0.0875*(z-226.0)
X=161.42
def pts3(P): return [[X,float(y),float(z)] for y,z in P]
yc=B['yc']
# C bezel: aperture + 4.0, clipped at the seam
w=I['C']['aperture'][0]; l=I['C']['aperture'][1]
bz=stad(yc['C'],244.0,w,l,5.5,90); keep=bz[:,0]<y_edge(bz[:,1])-0.05; i0=[i for i in range(len(bz)) if keep[i] and not keep[i-1]][0]; bz=np.roll(bz,-i0,axis=0)[np.roll(keep,-i0)]
# A bridge ends
ya=I['A']['cap_y'][1]+0.5+1.5
lineA=[dict(pts=[[X,ya+0.0875*(z-244),z],[X,y_edge(z)-0.05,z]]) for z in (233.3,254.7)]
K='#eef0f3'; G='#555a61'; W='#9fcfe8'
tgt=[161.4,80.0,244.0]
def cam(yaw=14,pitch=4,dist=235):
    a=np.radians(yaw); p=np.radians(pitch)
    v=np.array([np.cos(a)*np.cos(p),np.sin(a)*np.cos(p),np.sin(p)])
    return dict(pos=(np.array(tgt)+v*dist).tolist(),tgt=tgt,fov=20)
common=[dict(f=B['files']['wing'],c=W,rough=0.35),dict(f=B['files']['pad'],c='#b9c4cf')]
def shot(name,meshes,lines=[],**kw):
    return dict(name=name,w=700,h=1000,cam=cam(**kw),meshes=common+meshes,lines=lines)
shots=[]
for tag,kw in (('',{}),('_ob',dict(yaw=-22,pitch=10))):
    shots.append(shot('today'+tag,[dict(f=B['files']['car_today'],c=K),dict(f=B['files']['btn_today'],c=G,rough=0.45),dict(f=B['files']['tell'],c='#ff7a1a'),dict(f=B['files']['bolt'],c=G)],**kw))
    for k in 'ABC':
        ln=[]
        if k=='A': ln=lineA
        if k=='B': ln=[dict(pts=face.tolist(),closed=True,r=0.11)]
        if k=='C': ln=[dict(pts=pts3(bz),r=0.11)]
        shots.append(shot(k+tag,[dict(f=B['files']['car_'+k],c=K),dict(f=B['files']['cap_'+k],c=G,rough=0.45),dict(f=B['files']['sh_'+k],c='#1d1f22')],ln,**kw))
json.dump(dict(out='img',shots=shots),open('l55d.json','w'))
print(len(shots))
