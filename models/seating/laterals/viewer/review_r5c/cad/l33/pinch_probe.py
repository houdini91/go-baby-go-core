# lane 33: reviews2 probe.py (5.5 probe in the space the button returns into, + wing / carrier overhang), STL dir as argv[2].
import sys,trimesh,numpy as np
from scipy.spatial import cKDTree
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../l9')); import sframe
S=(sys.argv[2].rstrip('/') + '/') if len(sys.argv) > 2 else os.path.join(os.environ.get('GBG_STL_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../stl')), 'l30', 'stl_ps1d') + '/'
def L(n): m=trimesh.load(S+n,force='mesh'); m.apply_scale(1000); return m
d=sframe.QS(1,0,244)-sframe.QS(0,0,244); d/=np.linalg.norm(d)
w=L('left_wing.stl'); c=L('GBG-SP-AR-L-L-LO-r5c carrier.stl'); b0=L('GBG-SP-BT-r5c button.stl')
U=float(sys.argv[1]); b=b0.copy(); b.apply_translation(-U*d)
pts=np.vstack([trimesh.sample.sample_surface_even(m,n,seed=1)[0] for m,n in ((w,300000),(c,300000),(b,60000))])
tree=cKDTree(pts)
G=np.array([sframe.QS(dd,tt,zz) for dd in np.arange(8,22,0.5) for tt in np.arange(-32,-6,0.5) for zz in np.arange(226,262,1.0)])
cl,_=tree.query(G)
ok=cl>=2.75
# region swept by the button on return: points that the RESTING button occupies (or within 0.3) -> closing volume
swept=(cKDTree(trimesh.sample.sample_surface_even(b0,60000,seed=2)[0]).query(G)[0]<0.3)
cand=np.where(ok)[0]
def ch(m,P):
    return np.concatenate([m.contains(P[i:i+2000]) for i in range(0,len(P),2000)]) if len(P) else np.zeros(0,bool)
# inside the resting button = closing volume
cand2=np.where(ok&~swept)[0]; inb=ch(b0,G[cand2]); swept[cand2[inb]]=True
hit=ok&swept
idx=np.where(hit)[0]; P_=G[idx]
bad=ch(w,P_)|ch(c,P_)|ch(b,P_); hit[idx[bad]]=False
sp=sframe.toS(G[hit])
print(f'U {U}: probe-5.5 centres free {ok.sum()}, of which in the space the button returns into: {hit.sum()}')
if hit.sum(): print("   S d'",sp[:,0].min().round(1),sp[:,0].max().round(1),"t'",sp[:,1].min().round(1),sp[:,1].max().round(1),'z',sp[:,2].min(),sp[:,2].max())
P_=G[hit]
for nm,m in (('wing',w),('carrier',c)):
    loc,ri,_=m.ray.intersects_location(P_,np.tile(d,(len(P_),1)),multiple_hits=False)
    dist=np.full(len(P_),np.inf); dist[ri]=np.linalg.norm(loc-P_[ri],axis=1)
    k=dist<15
    print(f'  {nm} overhang above the probe (+d\' within 15): {k.sum()} centres', end='')
    if k.any():
        sp=sframe.toS(P_[k]); print(f"; S d' {sp[:,0].min():.1f}..{sp[:,0].max():.1f} t' {sp[:,1].min():.1f}..{sp[:,1].max():.1f} z {sp[:,2].min():.0f}..{sp[:,2].max():.0f}; min clearance above {dist[k].min():.2f}")
    else: print()
