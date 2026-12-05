"""Face-on raycast along -x world over the button area. Per pixel: first part hit and its depth below SKIN_X 161.4.
Prints per-z-row the gap (pixels deeper than 0.6 mm below skin that are not button top) on the front (-y) and rear (+y) side of the button."""
import sys,pickle,numpy as np,trimesh
tag=sys.argv[1]; M=pickle.load(open(f'M{tag}.pkl','rb'))
P=[('car',M['carL']),('btn',M['btnL']),('wing',M['wingL']),('bolt',M['boltL']),('tell',M['tellL'])]
ys=np.arange(60,92,0.1); zs=np.arange(222,266,0.25); Y,Z=np.meshgrid(ys,zs)
O=np.c_[np.full(Y.size,175.0),Y.ravel(),Z.ravel()]; Dr=np.tile([-1.0,0,0],(len(O),1))
best=np.full(len(O),-1e9); who=np.full(len(O),-1)
for i,(n,m) in enumerate(P):
    loc,ri,_=m.ray.intersects_location(O,Dr,multiple_hits=False)
    upd=loc[:,0]>best[ri]; best[ri[upd]]=loc[upd,0]; who[ri[upd]]=i
dep=161.4-best; W=who.reshape(Z.shape); Dp=dep.reshape(Z.shape)
names=[n for n,_ in P]
print(tag,'visible part counts in window:',{names[i]:int((who==i).sum()) for i in range(len(P))})
# per row through the button: button-top span and the gaps either side
print(' z     btn-top y span     front gap(mm)  rear gap(mm)  rear: parts seen in gap')
for z in [229,231,234,238,240,244,248,250,254,257,259]:
    r=np.argmin(abs(zs-z)); w=W[r]; d=Dp[r]
    bt=np.where((w==1)&(d<1.6))[0]
    if len(bt)==0: print(z,'no button top'); continue
    a,b=bt.min(),bt.max()
    # front side: scan left from a until carrier skin (d<0.6)
    i=a-1
    while i>0 and not (w[i]==0 and d[i]<0.6): i-=1
    j=b+1; seen=set()
    while j<len(ys)-1 and not ((w[j]==0 and d[j]<0.6) or (w[j]==2 and d[j]<1.0)): seen.add(names[w[j]]); j+=1
    print(f' {z}  {ys[a]:6.1f}..{ys[b]:6.1f}       {(a-i-1)*0.1:5.1f}        {(j-b-1)*0.1:5.1f}      {sorted(seen)}  ends at {names[w[j]]}')
np.savez(f'faceon_{tag}.npz',W=W,D=Dp,ys=ys,zs=zs)
