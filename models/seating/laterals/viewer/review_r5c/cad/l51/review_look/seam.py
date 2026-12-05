"""Seam map: rays along +t' in r5c_S on a (d',z) grid. For each ray: collar rear = last carrier hit before the wing,
wing face = first wing hit. gap = wing - collar. Also counts wing-face cells with no collar in front (ledge, #8) and collar cells
with no wing behind (proud).  usage: seam.py TAG"""
import sys, pickle, numpy as np, trimesh
sys.path.insert(0,'/home/mikey/.claude/skills/gobabygo-design-cycle/scripts')
from gbg.common import frame, in_frame
tag=sys.argv[1]; M=pickle.load(open(f'M{tag}.pkl','rb')); F=frame('r5c_S')
W=in_frame(M['wingL'],F); C=in_frame(M['carL'],F); B=in_frame(M['btnL'],F)
ds=np.arange(-14,30,0.5); zs=np.arange(196,345,0.5)
D,Z=np.meshgrid(ds,zs); O=np.c_[D.ravel(),np.full(D.size,-45.0),Z.ravel()]; dirs=np.tile([0,1,0.0],(len(O),1))
def hits(m):
    loc,ri,_=m.ray.intersects_location(O,dirs,multiple_hits=True)
    return loc,ri
wl,wr=hits(W); cl,cr=hits(C)
wf=np.full(len(O),np.nan)
for t,i in zip(wl[:,1],wr):
    if t>-20 and (np.isnan(wf[i]) or t<wf[i]): wf[i]=t     # wing first hit (leading face ~ -14)
cb=np.full(len(O),np.nan)
for t,i in zip(cl[:,1],cr):
    lim=wf[i] if not np.isnan(wf[i]) else 0
    if t<=lim+0.05 and (np.isnan(cb[i]) or t>cb[i]): cb[i]=t
face=~np.isnan(wf)&(wf<-12.5)        # wing leading face cell
both=face&~np.isnan(cb)
gap=wf-cb
print(f'[{tag}] wing leading-face cells {face.sum()}, with collar in front {both.sum()}, ledge (no collar) {(face&np.isnan(cb)).sum()}')
dd=O[:,0]; zz=O[:,2]
regs={'parent d>15':dd>15,'child d<0':dd<0,'mid 0..15':(dd>=0)&(dd<=15)}
for zn,zm in [('bottom z<215',zz<215),('mid 215-295',(zz>=215)&(zz<=295)),('top z>295',zz>295)]:
    for rn,rm in regs.items():
        k=both&zm&rm
        if k.sum()<3: print(f'  {zn:13s} {rn:11s} n={k.sum()}'); continue
        g=gap[k]; print(f'  {zn:13s} {rn:11s} n={k.sum():5d} gap min {g.min():.2f} p50 {np.median(g):.2f} p95 {np.percentile(g,95):.2f} max {g.max():.2f}')
# outline: per z, d' extent of wing face vs collar-in-front
print(' z    wing-face d range    collar-over-face d range   ledge child  ledge parent')
for z in [205,210,220,240,260,280,300,310,320,330,335]:
    k=np.isclose(zz,z)&face
    if not k.any(): print(f' {z} no wing face'); continue
    kc=k&~np.isnan(cb)&(gap<3)
    wd=(dd[k].min(),dd[k].max()); cd=(dd[kc].min(),dd[kc].max()) if kc.any() else (np.nan,np.nan)
    print(f' {z}  {wd[0]:6.1f} {wd[1]:6.1f}        {cd[0]:6.1f} {cd[1]:6.1f}            {cd[0]-wd[0]:5.1f}   {wd[1]-cd[1]:5.1f}')
np.savez(f'seam_{tag}.npz',O=O,wf=wf,cb=cb)
