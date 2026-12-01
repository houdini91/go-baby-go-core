# lane 33: reviews2 (design-safety-use) render.py, kept in git as the standing-view tell check; --press U also moves the tell FLAG.
# perspective z-buffer renderer (own), edge lines from normal breaks; usage: render.py stl_dir out.png eye_x eye_y eye_z tgt_x tgt_y tgt_z fov [--press U] [--kitoff] [--carrier path] [--noside R]
import sys, os, glob, numpy as np, trimesh
from PIL import Image
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../l9')); import sframe
A = sys.argv; D, OUT = A[1], A[2]; E = np.array(list(map(float, A[3:6]))); T = np.array(list(map(float, A[6:9]))); FOV = float(A[9])
U_ = float(A[A.index('--press')+1]) if '--press' in A else 0.0; KITOFF = '--kitoff' in A
CAR = A[A.index('--carrier')+1] if '--carrier' in A else None
COL = [('button',(0.70,0.76,0.84)),('tell',(1.0,0.42,0.16)),('HW-',(0.62,0.64,0.67)),('spring',(0.55,0.55,0.55)),('carbon',(0.1,0.1,0.11)),
       ('foam',(0.98,0.93,0.62)),('cover',(0.10,0.16,0.36)),('GBG-SP',(0.70,0.76,0.84))]
def colour(n):
    for k,c in COL:
        if k in n: return c
    return (0.93,0.93,0.91)
dvec = sframe.QS(1,0,244)-sframe.QS(0,0,244); dvec/=np.linalg.norm(dvec)
V = (T-E)/np.linalg.norm(T-E); up=np.array([0,0,1.0]); R=np.cross(V,up); R/=np.linalg.norm(R); U=np.cross(R,V)
L = -V*0.5+U*0.7+R*0.3; L/=np.linalg.norm(L)
ms=[]
for f in sorted(glob.glob(os.path.join(D,'*.stl'))):
    n=os.path.basename(f)
    if KITOFF and n.startswith('GBG-SP'): continue
    if CAR and 'carrier' in n and n.startswith('GBG-SP-AR-L'): f=CAR
    m=trimesh.load(f,force='mesh'); m.apply_scale(1000.0)
    if U_ and m.vertices[:,0].mean()>0 and ('button' in n or 'bolt' in n or 'flag' in n): m.apply_translation(-U_*dvec)
    ms.append((n,m,colour(n)))
W,H,SS=1400,1050,2; W2,H2=W*SS,H*SS; f=(W2/2)/np.tan(np.radians(FOV/2))
zb=np.full((H2,W2),1e9); img=np.ones((H2,W2,3))*np.array([0.97,0.97,0.98]); nb=np.zeros((H2,W2,3)); idb=np.full((H2,W2),-1)
cnt={}
for mi,(n,m,c) in enumerate(ms):
    tri=m.vertices[m.faces]-E; nrm=m.face_normals
    Z=tri@V; X=W2/2+f*(tri@R)/np.maximum(Z,1e-3); Y=H2/2-f*(tri@U)/np.maximum(Z,1e-3)
    keep=(Z.min(1)>1)&(X.max(1)>=0)&(X.min(1)<W2)&(Y.max(1)>=0)&(Y.min(1)<H2)
    lam=np.abs(nrm@L); shade=0.35+0.65*lam
    for k in np.where(keep)[0]:
        x,y,z=X[k],Y[k],Z[k]
        xa,xb=max(int(x.min()),0),min(int(np.ceil(x.max())),W2-1); ya,yb=max(int(y.min()),0),min(int(np.ceil(y.max())),H2-1)
        if xb<xa or yb<ya: continue
        gx,gy=np.meshgrid(np.arange(xa,xb+1)+.5,np.arange(ya,yb+1)+.5)
        d=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
        if abs(d)<1e-12: continue
        a=((y[1]-y[2])*(gx-x[2])+(x[2]-x[1])*(gy-y[2]))/d; b=((y[2]-y[0])*(gx-x[2])+(x[0]-x[2])*(gy-y[2]))/d; g=1-a-b
        ins=(a>=-1e-6)&(b>=-1e-6)&(g>=-1e-6)
        if not ins.any(): continue
        zz=1/(a/z[0]+b/z[1]+g/z[2])
        sub=zb[ya:yb+1,xa:xb+1]; upd=ins&(zz<sub)
        sub[upd]=zz[upd]; img[ya:yb+1,xa:xb+1][upd]=np.array(c)*shade[k]; nb[ya:yb+1,xa:xb+1][upd]=nrm[k]; idb[ya:yb+1,xa:xb+1][upd]=mi
# edges
e=np.zeros((H2,W2),bool)
for ax in (0,1):
    n2=np.roll(nb,1,axis=ax); z2=np.roll(zb,1,axis=ax)
    e|=((nb*n2).sum(2)<np.cos(np.radians(25)))&(zb<1e8)
    e|=(np.abs(zb-z2)>3)&((zb<1e8)|(z2<1e8))
img[e]*=0.35
for mi,(n,m,c) in enumerate(ms):
    k=(idb==mi).sum()
    if k: cnt[n]=k/SS/SS
im=Image.fromarray((np.clip(img,0,1)*255).astype(np.uint8)).resize((W,H),Image.LANCZOS); im.save(OUT)
tl=sum(v for k,v in cnt.items() if 'tell' in k and ('(1)' not in k)); print(OUT,'tell px (left, 1400w):',round(tl,1))
