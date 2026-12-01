"""l58w: faithful wing stand-in for the MCP scratch: closed-spline sections of the V16 left wing's plain-blade reference (the
fs47i reference: cheek + W1 filled), tip region t' <= 48, lofted. Emits STUB_SEC for stub_wl.fs."""
import sys, json, math
sys.argv=[sys.argv[0], 'ref/v16_left_wing.stl', '/dev/null']+sys.argv[1:]
exec(open('gen_table.py').read().split('tab=[]; raw={}')[0])
from shapely.geometry.polygon import orient
N=40; ZS=[197.0,205.0,215.0,230.0,245.0,260.0,275.0,290.0,305.0,320.0,335.0,345.0]
out=[]
for z in ZS:
    s=refSec(z).buffer(3.0,join_style=2).buffer(-3.0,join_style=2).intersection(box(-30,-30,45,48))   # closing: the strap slit S1 + the channel filled (stub only)
    g=max(getattr(s,'geoms',[s]),key=lambda q:q.area); g=orient(Polygon(g.exterior),1.0)
    ring=g.exterior; L=ring.length
    # start at the point of the ring nearest S (-6, 44) (child-side face near the clip), then N points by arc length
    s0=ring.project(Point(-6,44))
    pts=[ring.interpolate((s0+L*k/N)%L) for k in range(N)]
    P=[[round(p.x,1),round(p.y,1)] for p in pts]
    for gd in [g for g in json.load(open('table320.json'))['guard'] if abs(g[2]-z)<1e-6]:   # the guard points exactly (the spline passes through them)
        sg=ring.project(Point(gd[0],gd[1])); k=min(range(N),key=lambda i:(ring.project(pts[i])-sg)%L)   # first sample after it
        P.insert(k,[gd[0],gd[1]]); pts.insert(k,Point(gd[0],gd[1]))
    out.append([z,P])
    print(z, round(g.area,1), 'holes', len(g.interiors))
f=lambda x: ("%.1f"%x).replace(".0","") if False else "%.1f"%x
txt='const STUB_SEC = [\n'+',\n'.join('    [%.1f, [%s]]'%(z,', '.join('[%s, %s]'%(('%.3f'%p[0]) if p[0]!=round(p[0],1) else f(p[0]),('%.3f'%p[1]) if p[1]!=round(p[1],1) else f(p[1])) for p in P)) for z,P in out)+'];\n'
open('stub_sec.fs','w').write(txt); print(len(txt))
