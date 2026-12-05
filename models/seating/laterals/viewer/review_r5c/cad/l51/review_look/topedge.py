import sys,numpy as np
tag=sys.argv[1]; R=np.load(f'seam_{tag}.npz'); O,wf,cb=R['O'],R['wf'],R['cb']
face=~np.isnan(wf)&(wf<-12.5); col=face&~np.isnan(cb)&((wf-cb)<1.0)
d=O[:,0]; z=O[:,2]
print("d'   wing-face top z  collar(flush<1mm) top z  diff | wing bottom z  collar bottom z")
for dv in [-6,-3,0,3,6,9,12,15,18,21]:
    k=np.isclose(d,dv)
    wz=z[k&face]; cz=z[k&col]
    if len(wz)==0: continue
    print(f'{dv:4d}   {wz.max():6.1f}          {cz.max() if len(cz) else np.nan:6.1f}           {wz.max()-(cz.max() if len(cz) else np.nan):4.1f} | {wz.min():6.1f}   {cz.min() if len(cz) else np.nan:6.1f}')
# notches beside button: cells at d' 19-23, z 230-260 that are wing face without collar
k=face&np.isnan(cb)&(d>19)&(d<23.5)&(z>228)&(z<262)
print('notch cells', k.sum(), 'z set', sorted(set(np.round(z[k],1)))[:3], '...', sorted(set(np.round(z[k],1)))[-3:], 'd range', d[k].min() if k.any() else None, d[k].max() if k.any() else None)
