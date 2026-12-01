# where does each carrier differ from its side's L-LO? two-way surface distance on 200k samples, binned by world z; plus the region of difference
import trimesh, numpy as np, sys
ld=lambda f:(lambda m:(m.apply_scale(1000),m)[1])(trimesh.load(f))
np.random.seed(1)
for s in 'LR':
    ref=ld(f'GBG-SP-AR-{s}-L-LO-r5c carrier.stl'); qr=trimesh.proximity.ProximityQuery(ref)
    for c in ['S-LO','S-HI','L-HI']:
        m=ld(f'GBG-SP-AR-{s}-{c}-r5c carrier.stl'); qm=trimesh.proximity.ProximityQuery(m)
        p=m.sample(150000); d=np.abs(qr.signed_distance(p)); p2=ref.sample(150000); d2=np.abs(qm.signed_distance(p2))
        P=np.r_[p,p2]; D=np.r_[d,d2]; diff=P[D>0.05]
        print(f'{s}-{c} vs {s}-L-LO: same(<=0.05) above z {diff[:,2].max():.1f}? differing pts z {diff[:,2].min():.1f}..{diff[:,2].max():.1f}; '
              f'max dev at z>=262: {D[P[:,2]>=262].max():.3f}  z>=230: {D[P[:,2]>=230].max():.3f}  vol {m.volume/1000:.1f} vs {ref.volume/1000:.1f} cm3')
        h=np.histogram(diff[:,2],bins=np.arange(160,330,10))[0]; print('   diff pts per 10 mm z from 160:',h.tolist())
