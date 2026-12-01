import numpy as np, sys
tag=sys.argv[1]; SC=sys.argv[2]
Z=[('collar top z>=300',lambda S:S[:,2]>=300),('collar z260-300',lambda S:(S[:,2]>=260)&(S[:,2]<300)),('junction z228-260',lambda S:(S[:,2]>=228)&(S[:,2]<260)),('arm z<228',lambda S:S[:,2]<228)]
print(f"{tag}: reachable length mm, th>=20 [th>=60]")
print('carrier   '+''.join(f'{n:>24}' for n,_ in Z)+'     total')
for c in ['L-L-LO','R-L-LO','L-S-LO','R-S-LO','L-L-HI','R-L-HI','L-S-HI','R-S-HI']:
    d=np.load(f'{SC}/dump_{tag}/x_GBG-SP-AR-{c}-r5c.npz'); S,L,th,r=d['S'],d['L'],d['th'],d['rch']
    row=''; 
    for n,f in Z:
        m=f(S)&r; row+=f'{L[m&(th>=20)].sum():>15.0f} [{L[m&(th>=60)].sum():>5.0f}]  '
    print(f'{c:8}  '+row+f'{L[r&(th>=20)].sum():>6.0f} [{L[r&(th>=60)].sum():.0f}]')
