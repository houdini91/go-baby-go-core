# per carbon pin: radial skin = (2nd hit - 1st hit) of rays cast from the pin axis outward through the carrier, along the pin; also the end caps.
# usage: python pinskin.py <stl dir>  (negative control: env R0=2.0 starts rays outside the bore -> must read the skin ~0.85 thinner)
import sys, os, glob, re, numpy as np, trimesh
D=sys.argv[1]
def load(p): m=trimesh.load(p,force='mesh'); m.apply_scale(1000.0); return m
cars={os.path.basename(p):load(p) for p in glob.glob(os.path.join(D,'*carrier*.stl'))}
pins=[p for p in sorted(glob.glob(os.path.join(D,'*carbon pin*.stl')))]
for p in pins:
    m=load(p); v=m.vertices; c=v.mean(0); u=np.linalg.svd(v-c)[2][0]
    if u[0]<0: u=-u
    s=(v-c)@u; a,b=s.min(),s.max()
    code=re.search(r'AR-[LR]-[SL]-(LO|HI)',os.path.basename(p))
    cn=[k for k in cars if code.group(0) in k][0] if code else min(cars,key=lambda k:np.linalg.norm(cars[k].bounds.mean(0)-c))
    car=cars[cn]; e1=np.cross(u,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(u,e1)
    th=np.linspace(0,2*np.pi,72,endpoint=False); prof=[]; worst=(9,None)
    for t in np.linspace(a+0.1,b-0.1,45):
        O_=np.tile(c+t*u,(len(th),1)); Dd=np.array([np.cos(q)*e1+np.sin(q)*e2 for q in th])
        loc,ri,_=car.ray.intersects_location(O_,Dd,multiple_hits=True)
        mn=9
        for k in range(len(th)):
            h=np.sort(np.linalg.norm(loc[ri==k]-O_[k],axis=1))
            if len(h)>=2 and h[0]<1.4: sk=h[1]-h[0]
            elif len(h)==1: sk=0
            else: continue
            if sk<mn: mn=sk
            if sk<worst[0]: worst=(sk,(c+t*u+h[0]*Dd[k]).round(1))
        prof.append((t-a,mn))
    pr=' '.join(f"{t:.1f}:{s:.2f}" for t,s in prof[::4])
    print(f"{os.path.basename(p)[-16:]:16s} {cn[7:21]} x[{(c+a*u)[0]:.1f},{(c+b*u)[0]:.1f}] worst radial skin {worst[0]:.2f} at {worst[1]} | {pr}")
