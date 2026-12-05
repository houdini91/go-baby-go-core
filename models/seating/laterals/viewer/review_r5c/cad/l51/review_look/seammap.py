import sys,numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
tag=sys.argv[1]; R=np.load(f'seam_{tag}.npz'); O,wf,cb=R['O'],R['wf'],R['cb']
face=~np.isnan(wf)&(wf<-12.5); gap=np.where(face&~np.isnan(cb),wf-cb,np.nan)
ledge=face&np.isnan(cb)
ds=np.unique(O[:,0]); zs=np.unique(O[:,2]); G=gap.reshape(len(zs),len(ds)); L=ledge.reshape(len(zs),len(ds))
fig,ax=plt.subplots(figsize=(6,9))
im=ax.imshow(G,origin='lower',extent=[ds[0],ds[-1],zs[0],zs[-1]],vmin=0,vmax=3,cmap='viridis',aspect='auto')
ax.contourf(ds,zs,L.astype(float),levels=[0.5,1.5],colors=['red'],alpha=0.6)
ax.set_xlabel("d' (mm, + parent)"); ax.set_ylabel('z'); ax.set_title(f'{tag}: seam gap along t\' (0-3 mm); red = wing face with no collar in front')
plt.colorbar(im,label='gap mm'); plt.savefig(f'seammap_{tag}.png',dpi=90,bbox_inches='tight')
