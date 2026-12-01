"""l58w: LOCAL EMULATION of gbgSidePadWingLite (left side) on the V16 wing mesh, manifold3d. APPROXIMATE: the FS fits splines
through the same points (here: polylines), lofts are emulated by ruled slabs through interpolated sections, and the rounds
(crossing R4, mouth R1.5, pocket mouth R2, pin entries R1.5, rims R2, tool back loop R1.5) are NOT modelled (they only remove
sharp material or add a fillet in a concave corner). Usage: emulate.py <table json> <out stl> [--xclr 0.35] [--shift 0]"""
import sys, json, math, numpy as np, trimesh, manifold3d as m3
import os; sys.path.insert(0,os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
from sframe import QS, toS
from shapely.geometry import Polygon, LineString
a=sys.argv; opt=lambda k,d: type(d)(a[a.index(k)+1]) if k in a else d
XCLR=opt('--xclr',0.35); SHIFT=opt('--shift',0.0)
P0=np.array([131.3,80.7]); AXH=np.array([0.79577626,0.60559074]); TH=np.array([-0.6083053,0.79370313])
D_SHIFT=2.0; Z0=227.8; SHEAR=np.array([0.8/32.9,2.7/32.9]); ZREF=244.25; LD=0.0565; LT=0.069; ZC=227.0
T_FRONT=-14.27; XD=[2.5,19.5]; XZ=[210.0,300.0]; XT_END=10.0; XDC=11.0; XA=8.5; XZC=255.0; WEDGE=1.5; WEDGE_L=6.0
SOCK_T0=-30.0; ROOF_T0=6.0; ROOF_RAMP=3.0; ROOF_RR=2.0; ROOF_ANG=46.0
BOLT=[-2.0,8.8,12.9,27.85,230.5,257.5]; POCKET=[0.2,0.5,0.0,0.25]
PIN_T=5.0; PIN_Z=[222.0,266.0]; PIN_BR=1.7; CSK_H=1.3; SF_R=3.4; SF_D=0.3; SF_RO=4.7; SF_H3=2.5
lean=LD*AXH+LT*TH; c0=P0+D_SHIFT*AXH+(ZREF-Z0)*SHEAR-ZC*lean
M=np.eye(4); M[:2,0]=AXH; M[:2,1]=TH; M[:2,2]=lean; M[:2,3]=c0       # S (d,t,z) -> world
def toMan(m):
    m=trimesh.Trimesh(m.vertices,m.faces,process=True); trimesh.repair.fix_normals(m)
    return m3.Manifold(m3.Mesh(vert_properties=np.asarray(m.vertices,np.float32),tri_verts=np.asarray(m.faces,np.uint32)))
def fromMan(M_):
    mm=M_.to_mesh(); return trimesh.Trimesh(np.asarray(mm.vert_properties)[:,:3],np.asarray(mm.tri_verts))
def loft(rings, plane2d):
    """rings: list of (N,3) S-frame point arrays, same N, same order; plane2d(ring)->(N,2) for the caps"""
    N=len(rings[0]); V=np.vstack(rings); F=[]
    for i in range(len(rings)-1):
        for j in range(N):
            a0=i*N+j; a1=i*N+(j+1)%N; b0=a0+N; b1=a1+N; F+=[[a0,a1,b1],[a0,b1,b0]]
    for i,flip in [(0,True),(len(rings)-1,False)]:
        p2=plane2d(rings[i]); v,f=trimesh.creation.triangulate_polygon(Polygon(p2))
        idx=[int(np.argmin(np.linalg.norm(p2-q,axis=1))) for q in v]
        for t in f:
            tri=[i*N+idx[k] for k in t]; F.append(tri[::-1] if flip else tri)
    m=trimesh.Trimesh(V,np.array(F),process=False); m.apply_transform(M); return toMan(m)
def resample(P,N):
    P=np.vstack([P,P[:1]]); seg=np.linalg.norm(np.diff(P,axis=0),axis=1); s=np.r_[0,np.cumsum(seg)]
    u=np.linspace(0,s[-1],N,endpoint=False); return np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]
def sbox(d0,d1,t0,t1,z0,z1):
    b=m3.Manifold.cube([d1-d0,t1-t0,z1-z0]).translate([d0,t0,z0]); return b.transform(M[:3,:4].tolist() if False else M[:3,:4])
# ---- bulge
tab=json.load(open(a[1])); CL=[[7.0,30.0],[5.0,10.0],[5.0,-10.0]]
rings=[]
for r in tab['stations']:
    P=resample(np.array(r['pts']+CL,float),240); rings.append(np.c_[P,np.full(len(P),r['z'])])
bulge=loft(rings,lambda R:R[:,:2])
# ---- socket (port of wlRoof / wlRho / wlSecPts)
def roof(a_):
    kR=math.tan(math.radians(ROOF_ANG)); mL=kR/(1-LD*kR); mR=kR/(1+LD*kR)
    xL=-a_*mL/math.sqrt(1+mL*mL); yL=a_/math.sqrt(1+mL*mL); xR=a_*mR/math.sqrt(1+mR*mR); yR=a_/math.sqrt(1+mR*mR)
    xA=(yR-yL+mR*xR+mL*xL)/(mL+mR); yA=yL+mL*(xA-xL); A=np.array([xA,yA])
    uL=np.array([xL,yL])-A; uL/=np.linalg.norm(uL); uR=np.array([xR,yR])-A; uR/=np.linalg.norm(uR)
    beta=math.acos(np.dot(uL,uR))/2; Lt=ROOF_RR/math.tan(beta); tR=A+uR*Lt; tL=A+uL*Lt
    bis=(uL+uR)/np.linalg.norm(uL+uR); cc=A+bis*(ROOF_RR/math.sin(beta))
    return dict(a=a_,thR=math.atan2(yR,xR),thL=math.atan2(yL,xL),thtR=math.atan2(tR[1],tR[0]),thtL=math.atan2(tL[1],tL[0]),cc=cc)
def rho(r,th):
    a_=r['a']
    if th<=r['thR'] or th>=r['thL']: return a_
    if th<=r['thtR']: return a_/math.cos(th-r['thR'])
    if th>=r['thtL']: return a_/math.cos(r['thL']-th)
    u=np.array([math.cos(th),math.sin(th)]); b=u@r['cc']; return b+math.sqrt(b*b-r['cc']@r['cc']+ROOF_RR**2)
NQ,NS,NT=8,24,40
def secPts(a_,hz,f):
    yT=hz-a_; yB=-(hz-a_); rf=roof(a_); p=[]
    for k in range(NQ+1): th=-math.pi/2+math.pi/2*k/NQ; p.append([a_*math.cos(th),yB+a_*math.sin(th)])
    for k in range(1,NS+1): p.append([a_,yB+(yT-yB)*k/(NS+1)])
    for k in range(NT+1):
        th=math.pi*k/NT; rr=a_+f*(rho(rf,th)-a_); p.append([rr*math.cos(th),yT+rr*math.sin(th)])
    for k in range(1,NS+1): p.append([-a_,yT-(yT-yB)*k/(NS+1)])
    for k in range(NQ): th=math.pi+math.pi/2*k/NQ; p.append([a_*math.cos(th),yB+a_*math.sin(th)])
    return np.array(p)
def ring(t,a_,hz,f):
    p=secPts(a_,hz,f); return np.c_[XDC+p[:,0],np.full(len(p),t),XZC+p[:,1]]
c=XCLR; A_=XA+c; HZ=(XZ[1]-XZ[0])/2+c; r0=T_FRONT+ROOF_T0; r1=r0+ROOF_RAMP; tA=XT_END-WEDGE_L; tB=XT_END+c
S=[ring(SOCK_T0,A_,HZ,0)]
for k in range(0,9): u=k/8; S.append(ring(r0+(r1-r0)*u,A_,HZ,3*u*u-2*u**3))
for k in range(0,9): u=k/8; g=u*u; S.append(ring(tA+(tB-tA)*u,A_-WEDGE*g,HZ-WEDGE*g,1))
S=[S[0]]+S[1:]   # r1..tA is the straight piece between the ramp's last ring and the wedge's first ring
sock=loft(S,lambda R:R[:,[0,2]])
FL=[T_FRONT-0.5,T_FRONT+0.77,9.0]
if '--noflare' not in a: sock=sock+loft([ring(FL[0],A_+FL[2],HZ+FL[2],0),ring(FL[1],A_,HZ,0)],lambda R:R[:,[0,2]])
pocket=sbox(XD[1]+XCLR-WEDGE-0.5,BOLT[3]+POCKET[2],BOLT[0]-POCKET[0],BOLT[1]+POCKET[1],BOLT[4]-POCKET[3],BOLT[5]+POCKET[3])
cheek=sbox(17.0,40.0,-20.0,16.0,207.0,276.0)
wing=toMan(trimesh.load(a[3] if len(a)>3 and a[3].endswith('.stl') else 'ref/v16_left_wing.stl'))
# W2 fill (gbgSidePadWingBase), emulated: the V16 z 240 section (plain there) as a prism over the old W2 holes' box
from sec import secS
from shapely.geometry import box as sbox2
g=secS(trimesh.load('ref/v16_left_wing.stl'),240.0).intersection(sbox2(-14,-9,5,9))
g=max(getattr(g,'geoms',[g]),key=lambda q:q.area)
P=np.array(g.exterior.coords)[:-1]; P=resample(P,200)
w2=loft([np.c_[P,np.full(len(P),z)] for z in (216.0,272.0)],lambda R:R[:,:2])
if '--w2' in a: wing=wing+w2   # off by default: crude, and the W2 fill is base-feature code unchanged from fs47i
w=(wing-cheek)+bulge
w=w-sock-pocket
# ---- pins (approximate: bore, countersink, spot-face land + 45 deg flare to r RO, opened outward)
tzS=np.r_[lean,1.0]; dT=np.r_[TH,0]; wn=np.cross(dT,tzS); wn/=np.linalg.norm(wn); ax=wn if wn[:2]@AXH>0 else -wn
wm=fromMan(w); rays=trimesh.ray.ray_triangle.RayMeshIntersector(wm)
def cyl(p0,p1,r0_,r1_=None):
    r1_=r0_ if r1_ is None else r1_; L=np.linalg.norm(p1-p0); z=(p1-p0)/L
    cc=m3.Manifold.cylinder(L,r0_,r1_,48); x=np.cross(z,[0,0,1.0]); x/=np.linalg.norm(x); y=np.cross(z,x)
    R=np.c_[x,y,z]; T=np.eye(4)[:3]; T[:,:3]=R; T[:,3]=p0; return cc.transform(T)
tools=[]
for z in PIN_Z:
    cw=QS(XD[1]+XCLR,PIN_T,z); up=np.cross(ax,[0,0,1.0]); up/=np.linalg.norm(up); vv=np.cross(ax,up)
    def hit(o):
        loc,_,_=rays.intersects_location([o+ax*40],[-ax]); 
        return 40-min(np.linalg.norm(loc-(o+ax*40),axis=1)) if len(loc) else None
    so=hit(cw); sm=min(h for h in [hit(cw+(up*math.cos(k*math.pi/6)+vv*math.sin(k*math.pi/6))*(SF_R+0.4)) for k in range(12)] if h is not None)
    land=sm-SF_D
    tools+=[cyl(cw-ax*0.25,cw+ax*(so+0.5),PIN_BR), cyl(cw+ax*(land-CSK_H),cw+ax*(land+0.5),PIN_BR,PIN_BR+CSK_H+0.5),
            cyl(cw+ax*land,cw+ax*(land+SF_RO+1.0),SF_R,SF_R+SF_RO+1.0), cyl(cw+ax*(land+SF_RO+0.99),cw+ax*(land+20),SF_R+SF_RO+1.0)]
    print(f'pin z{z}: wall so {so:.2f}, land {land:.2f}')
for t_ in tools: w=w-t_
out=fromMan(w)
if SHIFT: out.apply_translation(np.r_[AXH*SHIFT,0])
out.export(a[2]); print('wrote',a[2],'vol %.0f'%out.volume, 'watertight',out.is_watertight, 'bodies', len(out.split()))
