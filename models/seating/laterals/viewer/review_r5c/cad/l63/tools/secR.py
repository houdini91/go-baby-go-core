# independent radius per flagged edge: section across the edge, tangent legs at 3.5-6 mm, apex gap d -> R = d / (sec(theta/2) - 1)
import numpy as np, trimesh, sys
def secR(m, p, u, r0=3.5, r1=6.0):
    s = m.section(plane_origin=p, plane_normal=u)
    if s is None: return None
    P = np.vstack([e for e in s.discrete])
    # 2D frame in the plane
    e1 = np.cross(u, [0,0,1.]); e1 = e1/np.linalg.norm(e1) if np.linalg.norm(e1)>1e-6 else np.cross(u,[1,0,0.])/np.linalg.norm(np.cross(u,[1,0,0.]))
    e2 = np.cross(u, e1); Q = np.c_[(P-p)@e1, (P-p)@e2]
    # keep the loop piece through the nearest point
    best=None
    for path in s.discrete:
        q=np.c_[(path-p)@e1,(path-p)@e2]; dd=np.linalg.norm(q,axis=1); i=dd.argmin()
        if best is None or dd[i]<best[0]: best=(dd[i],q,i)
    d0,q,i=best
    if d0>0.5: return None
    # densify
    seg=np.diff(q,axis=0); n=np.maximum(1,(np.linalg.norm(seg,axis=1)/0.05).astype(int))
    dq=np.vstack([q[k]+np.outer(np.linspace(0,1,n[k],endpoint=False),seg[k]) for k in range(len(seg))]); 
    j=np.linalg.norm(dq-q[i],axis=1).argmin(); c=dq[j]
    # walk both ways along the path
    ar=np.r_[0,np.cumsum(np.linalg.norm(np.diff(dq,axis=0),axis=1))]; s0=ar[j]
    legs=[]
    for sg in (-1,1):
        k=(sg*(ar-s0)>=r0)&(sg*(ar-s0)<=r1)
        if k.sum()<5: return None
        X=dq[k]; mu=X.mean(0); w,v=np.linalg.eigh(np.cov((X-mu).T)); dirv=v[:,1]
        if np.dot(dirv, mu-c)<0: dirv=-dirv
        legs.append((mu,dirv, w[0]/max(w[1],1e-12)))
    (m1,d1,f1),(m2,d2,f2)=legs
    th=np.degrees(np.arccos(np.clip(-np.dot(d1,d2),-1,1)))  # turning angle
    # apex = intersection of the two leg lines
    A=np.c_[d1,-d2]; 
    try: t=np.linalg.solve(A,m2-m1)
    except np.linalg.LinAlgError: return None
    apex=m1+t[0]*d1; gap=np.min(np.linalg.norm(dq-apex,axis=1))
    half=np.radians(th)/2
    R = gap/(1/np.cos(half)-1) if th>8 else np.nan
    return th, gap, R, max(f1,f2)
if __name__=='__main__':
    m=trimesh.load(sys.argv[1]); m.apply_scale(1000)
    d=np.load(sys.argv[2]); S,th,rch,L,a,b=d['S'],d['th'],d['rch'],d['L'],d['a'],d['b']; sel=eval(sys.argv[3])
    idx=np.where(sel)[0]; out=[]
    for i in idx:
        u=(b[i]-a[i]); u/=np.linalg.norm(u); r=secR(m,(a[i]+b[i])/2,u)
        if r: out.append((i,L[i],th[i],*r))
    for o in out: print("edge %5d L %5.1f meshbreak %5.1f | section turn %5.1f apexgap %5.2f R %6.2f legcurv %.3f  S %s"%(*o, np.round(S[o[0]],1)))
    ok=[o for o in out if o[5]==o[5]]
    print("N",len(out),"reach-length with section R<1.45:",round(sum(o[1] for o in ok if o[5]<1.45),1),"of",round(sum(o[1] for o in out),1))
