# translation that carries the L-LO arm end (tenon + pin bores) onto carrier C's arm end; pins checked as the fit test
import trimesh,numpy as np,sys,json
from scipy.spatial import cKDTree
D=sys.argv[1]; out={}
ld=lambda f:(lambda m:(m.apply_scale(1000),m)[1])(trimesh.load(f))
ref=ld(D+'/carriers/GBG-SP-AR-L-L-LO-r5c carrier.stl')
pins=[ld(D+f'/GBG-SP-CF2-r5c carbon pin Ø2 x 22{s}.stl') for s in ['',' (1)',' (2)',' (3)']]
def region(m,zc): v=m.vertices; return v[(v[:,0]<138)&(abs(v[:,2]-zc)<14)]
for c,zc in [('L-L-LO',183),('L-S-LO',205),('L-S-HI',249),('L-L-HI',271)]:
    m=ld(D+f'/carriers/GBG-SP-AR-{c}-r5c carrier.stl'); A=region(ref,183); B=region(m,zc); T=np.array([0,0,zc-183.])
    tr=cKDTree(B)
    for it in range(60):
        d,i=tr.query(A+T); k=d<=np.percentile(d,80); T+= (B[i[k]]-(A[k]+T)).mean(0)
    d,_=tr.query(A+T)
    # pin fit: pin axis points inside the bore -> distance from pin surface samples to carrier surface small, and pin centreline inside carrier
    pq=trimesh.proximity.ProximityQuery(m); cen=[(p.bounds.mean(0)+T) for p in pins]
    inside=[bool(m.contains([c_])[0]) for c_ in cen]
    out[c]=T.tolist(); print(c,np.round(T,2),'rms',round(float(np.sqrt((d**2).mean())),3),'p90',round(float(np.percentile(d,90)),3),'pin centres in carrier material?',inside)
json.dump(out,open(sys.argv[2],'w'))
