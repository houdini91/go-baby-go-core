"""compare a station table's outer profile (polyline) against a built wing mesh's section at the same z: Hausdorff of the outboard part (d' > 3)"""
import sys, json
from sec import *
from shapely.geometry import LineString
tab=json.load(open(sys.argv[1])); m=trimesh.load(sys.argv[2]); m.apply_scale(1000 if m.extents.max()<2 else 1)
worst=0
for r in tab['stations']:
    z=r['z']
    if z>=330 or z<205: continue
    P=[p for p in r['pts'] if p[0]>8 and p[1]<16]   # full-bulge region, outside the socket mouth (the mouth face is cut)
    P=[p for p in P if not (2<p[0]<20.5 and p[1]<-5 and 209<z<301)]
    s=secS(m,z).boundary
    ds=[s.distance(Point(p)) for p in P]
    worst=max(worst,max(ds) if ds else 0)
    print(f"z {z:7.2f} n {len(P):3d} max dist {max(ds) if ds else -1:6.3f}  mean {np.mean(ds) if ds else -1:6.3f}")
print('WORST',round(worst,3))
