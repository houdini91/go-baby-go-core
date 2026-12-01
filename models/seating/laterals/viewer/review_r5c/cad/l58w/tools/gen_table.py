"""l58w: the wing-lite bulge station table, generated locally from the V16 wing (port of fs47i wingX ref + bulgeProfile).
Usage: gen_table.py <v16 left wing stl> <out json> [--top 320 --ft 15]   (control: --top 338 --ft 33 = the fs47i table)"""
import sys, json, math
from sec import *
from shapely.geometry import LineString
T_FRONT=-14.27; BULGE=13.5; BULGE_IN=0.4; GROW_P=2.82; GROW_T=[-3.2,10.3]; GROW_Z=[229.25,258.75]; GROW_F=[11.0,25.0,15.0]; GROW_D=[20.3,3.0]
a=sys.argv; opt=lambda k,d: type(d)(a[a.index(k)+1]) if k in a else d
TOP=opt('--top',320.0); FT=opt('--ft',15.0); Z0B=199.0
ST320=[199.0,202.0,206.0,210.0,214.0,220.0,225.0,229.25,240.0,248.0,258.75,264.0,270.0,275.0,285.0,298.0,305.0,310.0,315.0,320.0,326.0]
ST338=[199.0,202.0,206.0,210.0,214.0,220.0,225.0,229.25,240.0,248.0,258.75,264.0,270.0,275.0,285.0,298.0,308.0,318.0,324.0,338.0]
ST = ST320 if TOP==320.0 else ST338
def ss5(x): u=min(1,max(0,x)); return u*u*u*(u*(6*u-15)+10)
def bulgeB(z): return BULGE*ss5((z-Z0B)/15.0)*ss5((TOP-z)/FT)
def bulgeW(d,t): return ss5((d-3.0)/5.0)*ss5((36.0-t)/20.0)
def fade1(x,a_,b,fa,fb): return ss5(1-(a_-x)/fa) if x<a_ else (ss5(1-(x-b)/fb) if x>b else 1.0)
def growG(t,z): return GROW_P*fade1(t,GROW_T[0],GROW_T[1],GROW_F[0],GROW_F[1])*fade1(z,GROW_Z[0],GROW_Z[1],GROW_F[2],GROW_F[2])
m=trimesh.load(a[1])
S198=secS(m,198.0); S240=secS(m,240.0)
def refSec(z):
    s=secS(m,z)
    if 196.9<=z<=281.1:
        b=box(7,-20,40,30); s=s.difference(b).union(S198.intersection(b))
    if 218<=z<=270:
        b=box(-14,T_FRONT-1,7.5,17); s=s.union(S240.intersection(b))
    return s
def ray(s,d,t,cd,ct):
    n=math.hypot(cd,ct); cd/=n; ct/=n
    L=LineString([(d,t),(d+cd*200,t+ct*200)]); x=L.intersection(s.boundary)
    pts=[]
    for g in getattr(x,'geoms',[x]):
        if g.is_empty: continue
        if g.geom_type=='Point': pts.append((g.x,g.y))
        else: pts+=list(g.coords)
    if not pts: return None
    return min(pts,key=lambda p:(p[0]-d)**2+(p[1]-t)**2)
def profile(z):
    s=refSec(z); pts=[]
    d=2.5
    while d<=9.6: h=ray(s,d,-60.0,0,1); pts+= [h] if h else []; d+=1.0
    th=-85.0
    while th<=0.1: h=ray(s,4.0,-4.0,math.cos(math.radians(th)),math.sin(math.radians(th))); pts+=[h] if h else []; th+=5.0
    tt=-6.0
    while tt<=36.1: h=ray(s,60.0,tt,-1,0); pts+=[h] if h else []; tt+=2.0
    assert len(pts)>=10, z
    srt=sorted(pts,key=lambda p: math.atan2(p[1]+4.0,p[0]-4.0))
    clean=[srt[0]]
    for p in srt[1:]:
        if math.hypot(p[0]-clean[-1][0],p[1]-clean[-1][1])>0.4: clean.append(p)
    B=bulgeB(z); inset=1.0 if z<Z0B+0.5 else BULGE_IN; off=[]
    for i,c in enumerate(clean):
        pa=clean[max(i-1,0)]; pb=clean[min(i+1,len(clean)-1)]
        tv=np.array([pb[0]-pa[0],pb[1]-pa[1]]); tv/=np.linalg.norm(tv); nv=(tv[1],-tv[0])
        e0=B*bulgeW(c[0],c[1]); e=e0+growG(c[1],z)*min(1,max(0,(c[0]+e0-GROW_D[0])/GROW_D[1]))
        off.append([round(c[0]+e-inset*nv[0],4), round(c[1]-inset*nv[1],4)])
    return off, clean
tab=[]; raw={}
for z in ST:
    off,clean=profile(z); tab.append({'z':z,'pts':off}); raw[z]=clean
# guard points: plain-wing points that wing-lite never touches (front face inboard of the mouth d' -6/-9, the inner face),
# picked on the V16 section at z 290 / 305 / 320 (planar there: linear in z to 0.001): the FS throws unless all 6 lie within 0.05 of the wing it is given
guard=[]
for z in [290.0,305.0,320.0]:
    s=secS(m,z)
    h=ray(s,-6.0,-60.0,0,1); guard.append([-6.0,round(h[1],4),z])
    h=ray(s,-60.0,10.0,1,0); guard.append([round(h[0],4),10.0,z])
json.dump({'top':TOP,'ft':FT,'stations':tab,'guard':guard,'src':a[1]},open(a[2],'w'))
for r in tab: print(r['z'], len(r['pts']), 'd max %.2f'%max(p[0] for p in r['pts']), 't %.1f..%.1f'%(min(p[1] for p in r['pts']),max(p[1] for p in r['pts'])))
print('guard',guard)
