"""l58w: local checks of a wing-lite LEFT wing mesh against the frozen fs47i export (stl_l53) and the V16 wing.
Usage: wl_checks.py <test wing stl (mm or m)> <stl_l53 dir> <v16 left wing stl> [--tag X] -> prints sections + JSON line.
1 FIT: intersection volume of the wing with the left kit parts that sit in / on it (carrier L-L-LO incl. plug + collar, bolt,
  2 static M3 pins, 2 nuts, bolt spring) -- manifold3d booleans; per part mm3 and S-frame box.
2 D3b: V16 child-side vertices (d' < -2, t' -16..60, z 180..360) -> distance to the test mesh surface; gate max < 0.06.
3 D5: wall thickness from the socket cavity into the material (rays along -face normal from cavity faces), by sector;
  the pocket and pin-hole zones are reported apart (not part of the >= 6 gate).
4 TOP: highest z where the outer face at t' -8/0/5/10 stands > 0.1 proud of the V16 wing (bulge top).
5 PINS/POCKET: open bore along each pin axis; the pocket's S box empty."""
import sys, json, math, glob, os, numpy as np, trimesh, manifold3d as m3
sys.path.insert(0,os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
from sframe import QS, toS, side
a=sys.argv; tag=a[a.index('--tag')+1] if '--tag' in a else os.path.basename(a[1])
def load(p):
    m=trimesh.load(p,force='mesh')
    if m.extents.max()<2: m.apply_scale(1000.0)
    return m
def man(m):
    m=m.copy(); m.merge_vertices(); trimesh.repair.fix_normals(m)
    return m3.Manifold(m3.Mesh(vert_properties=np.asarray(m.vertices,np.float32),tri_verts=np.asarray(m.faces,np.uint32)))
W=load(a[1]); V16=load(a[3]); res={'tag':tag}
Wm=man(W)
# 1 FIT
parts=[]
for f in sorted(glob.glob(os.path.join(a[2],'*.stl'))):
    b=os.path.basename(f)
    if not any(k in b for k in ['AR-L-L-LO','BL-r5c bolt','M3x20K','M3N nut','spring Lee CI 012EG 13 M OD 5.54 x 0.30 x 44.45 (bolt','x 45 (AliExpress, sorted) (bolt']): continue
    m=load(f)
    if side(m,f)!='L': continue
    parts.append((b,m))
fit={}
for b,m in parts:
    try:
        I=Wm^man(m); v=I.volume()
        box=''
        if v>1e-3:
            mm=I.to_mesh(); P=toS(np.asarray(mm.vert_properties)[:,:3]); box="d' %.1f..%.1f t' %.1f..%.1f z %.1f..%.1f"%(P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max(),P[:,2].min(),P[:,2].max())
        fit[b]=[round(v,3),box]
    except Exception as e: fit[b]=['COULD NOT LOOK '+str(e)[:60],'']
print('== 1 FIT (mm3 of overlap)'); [print('  %-80s %s %s'%(k,v[0],v[1])) for k,v in fit.items()]
res['fit']=fit
# 2 D3b
Sv=toS(V16.vertices); k=(Sv[:,0]<-2)&(Sv[:,1]>=-16)&(Sv[:,1]<=60)&(Sv[:,2]>=180)&(Sv[:,2]<=360)
_,d,_=trimesh.proximity.closest_point(W,V16.vertices[k])
res['d3b']=dict(n=int(k.sum()),max=round(float(d.max()),4),p99=round(float(np.percentile(d,99)),4))
print('== 2 D3b child side: n %d max %.4f p99 %.4f'%(k.sum(),d.max(),np.percentile(d,99)))
# 3 D5 walls from the socket cavity
c=W.triangles_center; S=toS(c); n=W.face_normals
dS=toS(c+n)-S   # normal in S (approx, small lean)
cav=(S[:,0]>1.5)&(S[:,0]<20.6)&(S[:,1]>-12.0)&(S[:,1]<10.6)&(S[:,2]>208.5)&(S[:,2]<306)
# cavity faces: their normal points into the socket (toward the socket axis region)
toward=((S[:,0]<5)&(dS[:,0]>0.5))|((S[:,0]>16)&(dS[:,0]<-0.5))|((S[:,2]<220)&(dS[:,2]>0.5))|((S[:,2]>290)&(dS[:,2]<-0.3))
sel=np.where(cav&toward)[0]
rays=trimesh.ray.ray_triangle.RayMeshIntersector(W)
o=c[sel]-n[sel]*0.01; dirs=-n[sel]
loc,ri,ti=rays.intersects_location(o,dirs,multiple_hits=True)
th=np.full(len(sel),np.inf)
for L,r_ in zip(loc,ri):
    dd=np.linalg.norm(L-o[r_])
    if dd>0.05: th[r_]=min(th[r_],dd)
Ss=S[sel]
pin=np.zeros(len(sel),bool)
for z in [222.0,266.0]: pin|=(np.abs(Ss[:,2]-z)<6.5)&(np.abs(Ss[:,1]-5.0)<6.5)&(Ss[:,0]>15)
pock=(Ss[:,0]>15)&(Ss[:,1]>-4.5)&(Ss[:,1]<11)&(Ss[:,2]>228)&(Ss[:,2]<260)
mouthz=Ss[:,1]<-11.27            # the first 3 mm behind the face: rays leave through the mouth round / flare (not a wall)
w2=(Ss[:,0]<5)&(np.abs(Ss[:,1])<8.5)&(((Ss[:,2]>215)&(Ss[:,2]<235))|((Ss[:,2]>250)&(Ss[:,2]<270)))   # old W2 holes (filled by gbgSidePadWingBase; not in an emulation)
pin=pin&~mouthz; pock=pock&~mouthz
sectors={'child wall (d\' <5)':(Ss[:,0]<5),'parent wall (d\' >16)':(Ss[:,0]>16),'floor (z <220)':(Ss[:,2]<220),'roof (z >290)':(Ss[:,2]>290)}
d5={}
print('== 3 D5 wall from the socket (mm), gate >= 6 outside the [zones] reported apart')
for nm,m_ in sectors.items():
    for lab,mask in [('',m_&~pin&~pock&~mouthz&~w2),(' [pocket]',m_&pock),(' [pins]',m_&pin),(' [mouth 3 mm]',m_&mouthz),(' [W2 zone]',m_&w2&~mouthz)]:
        v=th[mask]; v=v[np.isfinite(v)]
        if len(v)==0: continue
        i=np.argmin(v); q=Ss[mask][np.isfinite(th[mask])][i]
        d5[nm+lab]=[round(float(v.min()),2),int(len(v)),"d' %.1f t' %.1f z %.1f"%tuple(q)]
        print('  %-34s min %6.2f  (n %4d) at %s'%(nm+lab,v.min(),len(v),d5[nm+lab][2]))
res['d5']=d5
# 4 bulge top
def dhit(m,t,z):
    o=QS(60,t,z); dv=np.r_[QS(59,t,z)-o]; dv/=np.linalg.norm(dv)
    loc,_,_=m.ray.intersects_location([o],[dv])
    return toS(loc[np.argmin(np.linalg.norm(loc-o,axis=1))][None])[0,0] if len(loc) else None
top={}
for t in [-8.0,0.0,5.0,10.0]:
    zz=None
    for z in np.arange(296,345,0.5):
        h1=dhit(W,t,z); h0=dhit(V16,t,z)
        if h1 is not None and h0 is not None and h1-h0>0.1: zz=float(z)
    top[str(t)]=zz
print('== 4 bulge top (highest z proud > 0.1 of V16) by t\':',top); res['top']=top
# 5 pins / pocket open
pins={}
LD,LT=0.0565,0.069; AXH=np.array([0.79577626,0.60559074]); TH=np.array([-0.6083053,0.79370313])
lean=LD*AXH+LT*TH; tz=np.r_[lean,1.0]; dT=np.r_[TH,0]; wn=np.cross(dT,tz); wn/=np.linalg.norm(wn); ax=wn if wn[:2]@AXH>0 else -wn
for z in [222.0,266.0]:
    cw=QS(19.85,5.0,z); pts=np.array([cw+ax*s for s in np.arange(0.3,9.0,0.3)])
    pins[str(z)]=int(W.contains(pts).sum())
pk=np.array([QS(d,t,z) for d in np.arange(20.5,27.5,1.0) for t in np.arange(-1.8,8.9,1.5) for z in np.arange(231,257,3)])
res['pins_material_pts']=pins; res['pocket_material_pts']=int(W.contains(pk).sum())
print('== 5 pin bores: material points on the axis (0 = open):',pins,'| pocket box material points (0 = open):',res['pocket_material_pts'],'of',len(pk))
res['vol']=round(float(W.volume),0)
print('JSON',json.dumps(res))
