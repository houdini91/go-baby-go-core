import numpy as np, sys
from scipy.cluster.hierarchy import fcluster, linkage
tag,SC=sys.argv[1],sys.argv[2]; TH=float(sys.argv[3]) if len(sys.argv)>3 else 60
for c in ['L-L-LO','L-S-LO','R-S-LO','L-L-HI','L-S-HI']:
    d=np.load(f'{SC}/dump_{tag}/x_GBG-SP-AR-{c}-r5c.npz'); m=d['rch']&(d['th']>=TH)
    S,L,th,R,X=d['S'][m],d['L'][m],d['th'][m],d['R'][m],d['mid'][m]
    if len(S)<2: print(c,'none'); continue
    lab=fcluster(linkage(S,'single'),4.0,'distance')
    out=[]
    for k in np.unique(lab):
        i=lab==k; out.append((L[i].sum(),i.sum(),th[i].max(),*S[i].min(0),*S[i].max(0)))
    out.sort(key=lambda r:-r[0]); print(f'== {tag} {c} th>={TH}')
    for r in out[:6]: print("  L %6.1f n %3d th %5.1f  d' %6.1f..%6.1f  t' %6.1f..%6.1f  z %6.1f..%6.1f"%(r[0],r[1],r[2],r[3],r[6],r[4],r[7],r[5],r[8]))
