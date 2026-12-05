import numpy as np, trimesh, json, sys
from armcol import *
from slices import skin_d
from slices2 import arm_rings, cut
from shapely.geometry import Polygon, Point
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def arm_mesh(R):
    n=len(R[0]); V=np.vstack(R); F=[]
    for i in range(len(R)-1):
        for j in range(n):
            a=i*n+j; b=i*n+(j+1)%n; c=(i+1)*n+j; d=(i+1)*n+(j+1)%n; F+= [[a,c,b],[b,c,d]]
    m=trimesh.Trimesh(V,F,process=True); m.fill_holes(); m.fix_normals(); return m
def blend2(sd,sz,c): return [[c[0]+(p[0]-c[0])*sd, c[1]+(p[1]-c[1])*sz, max(1.5,p[2]*min(sd,sz))] for p in colHold()]
def poly(cs):
    from shapely.geometry import Polygon
    rmin=min(p[2] for p in cs); return Polygon([(p[0],p[1]) for p in cs]).buffer(-rmin).buffer(rmin)
def inset_inside(m,t,P,sk):
    """min distance (mm) of the station outline (parent side trimmed at the skin) inside the arm; negative = outside"""
    Pc=P.intersection(Polygon([(-80,0),(sk,0),(sk,500),(-80,500)]))
    xy=np.array(Pc.exterior.coords); pts=np.column_stack([xy[:,0],np.full(len(xy),t),xy[:,1]])
    # S frame is near-orthonormal; signed distance via trimesh (positive inside)
    d=trimesh.proximity.signed_distance(m,pts); return d.min(), Pc
import os
ZS=int(os.environ.get("ZS","1"))
CAND=json.load(open(sys.argv[1])) if len(sys.argv)>1 else None
if __name__=='__main__':
    for drop in DROPS:
        R,p=arm_rings(ZS,drop,0.4); m=arm_mesh(R); print('drop',drop,'arm mesh watertight',m.is_watertight)
        # control: a point at the arm's centre line must be inside (+), a far point outside (-)
        c0=toS(armCentre(p,10.0)); print(' control inside', trimesh.proximity.signed_distance(m,[c0])[0].round(2), 'outside', trimesh.proximity.signed_distance(m,[c0+np.array([0,0,40])])[0].round(2))
        fig,ax=plt.subplots(1,len(CAND['nose']),figsize=(4*len(CAND['nose']),5))
        for k,(t,sd,sz,cd,cz) in enumerate(CAND['nose']):
            cs=blend2(sd,sz,[cd,cz]); sk=skin_d(t,cz); dmin,Pc=inset_inside(m,t,poly(cs),sk)
            print(f"  t' {t}: sd {sd} sz {sz} c ({cd},{cz}) -> d' {Pc.bounds[0]:.1f}..{Pc.bounds[2]:.1f} z {Pc.bounds[1]:.1f}..{Pc.bounds[3]:.1f}; inside the arm by min {dmin:+.2f} mm")
            a=ax.flat[k]; A=cut(R,t)
            if len(A): a.plot(A[:,0],A[:,1],'.',ms=1)
            x,y=Pc.exterior.xy; a.plot(x,y,'r-'); a.axvline(sk,c='g',ls='--',lw=.8); a.set_title(f"t' {t}"); a.set_aspect('equal'); a.set_xlim(-40,30); a.set_ylim(185,340)
        fig.suptitle(CAND['name']+f' drop {drop}'); fig.savefig(f"nose_{CAND['tag']}_drop{int(drop)}.png",dpi=70)
