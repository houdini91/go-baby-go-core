"""l55d concept meshes (APPROXIMATE, world mm) + render set. Face = world x 161.4 plane (SKIN_X), button walls along d' (world D)."""
import json, os, glob
from load import *
S = os.environ.get('GBG_STL_L53', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..','..', 'stl_l53'))
HERE=os.path.dirname(os.path.abspath(__file__)); os.makedirs(HERE+'/mesh',exist_ok=True)
XS=161.4; D=np.array([0.79577626,0.60559074,0.0]); SEAM_Y=88.28
def ld(f,side=+1):
    for g in (f, f.replace('.stl',' (1).stl')):
        p=os.path.join(S,g)
        if not os.path.exists(p): continue
        m=trimesh.load(p,force='mesh'); m.vertices=m.vertices*1000
        if np.sign(m.vertices[:,0].mean())==side: return m
    raise SystemExit('no '+f)
def M(tm):
    return man(tm)
def T(m): return tmof(m)
def save(name,m):
    if not isinstance(m,trimesh.Trimesh): m=T(m)
    m.export(HERE+'/mesh/'+name+'.stl'); return 'mesh/'+name+'.stl'
TILT=np.arctan(0.0875)   # the wing's leading edge on the face leans 5.0 deg (y 84.49 @ z 226 -> 87.64 @ z 262)
def y_edge(z): return 84.49+0.0875*(z-226.0)
def stad_pts(yc,zc,w,l,g=0.0,n=40,tilt=None):
    # stadium on the face: width w along y, length l along z (end radius w/2), grown by g; long axis tilted to the wing edge
    tilt=TILT if tilt is None else tilt
    r=w/2+g; h=(l-w)/2; P=[]
    for a in np.linspace(0,np.pi,n): P.append((r*np.cos(a), h+r*np.sin(a)))
    for a in np.linspace(np.pi,2*np.pi,n): P.append((r*np.cos(a), -h+r*np.sin(a)))
    P=np.array(P); c,s_=np.cos(tilt),np.sin(tilt)
    return np.c_[yc+P[:,0]*c+P[:,1]*s_, zc-P[:,0]*s_+P[:,1]*c]
def slab(P2,x,thick=0.01):
    # thin planar slice at world x (face-parallel) -> manifold
    cs=m3.CrossSection([P2.tolist()])
    m=m3.Manifold.extrude(cs,thick)          # extruded along +Z of the (y,z)->(X,Y) sketch
    # sketch coords (u=y, v=z, w) -> world (x=w+x, y=u, z=v)
    A=[[0,0,1,x-thick],[1,0,0,0],[0,1,0,0]]
    return m.transform(A)
def along_d(P2,x_top,length):
    """prism: stadium on the plane x=x_top extruded along -D by length (button walls along d')."""
    s0=slab(P2,x_top+0.001); s1=s0.translate((-D*length).tolist())
    return m3.Manifold.batch_hull([s0,s1])
def rounded_cut(yc,zc,w,l,R,depth,up=3.0):
    """aperture cutter: R round on the face edge (fillet profile) + walls along d' to depth."""
    parts=[]; prev=None
    for i,dl in enumerate(np.linspace(0,R,9)):
        g=R-np.sqrt(max(R*R-(R-dl)**2,0)) if R>0 else 0
        s=slab(stad_pts(yc,zc,w,l,g),XS-dl)
        if prev is not None: parts.append(m3.Manifold.batch_hull([prev,s]))
        prev=s
    top=m3.Manifold.batch_hull([slab(stad_pts(yc,zc,w,l,R),XS),slab(stad_pts(yc,zc,w,l,R),XS+up)])
    parts.append(top); parts.append(along_d(stad_pts(yc,zc,w,l),XS-R+0.01,depth))
    return m3.Manifold.batch_boolean(parts,m3.OpType.Add)
def cap(yc,zc,w,l,R,proud,depth,dish):
    top=XS+proud; parts=[]; prev=None
    for dl in np.linspace(0,R,9):
        g=-(R-np.sqrt(max(R*R-(R-dl)**2,0)))
        s=slab(stad_pts(yc,zc,w,l,g),top-dl)
        if prev is not None: parts.append(m3.Manifold.batch_hull([prev,s]))
        prev=s
    parts.append(along_d(stad_pts(yc,zc,w,l),top-R+0.01,depth))
    c=m3.Manifold.batch_boolean(parts,m3.OpType.Add)
    if dish>0:   # shallow concave dish: big ellipsoid, dish deep at centre
        cz=4.0; f=np.sqrt(1-(1-dish/cz)**2); a,b=w*0.40/f,l*0.40/f
        e=m3.Manifold.sphere(1.0,128).scale([cz,a,b]).rotate([np.degrees(TILT),0,0]).translate([top+cz-dish,yc,zc])
        c=c-e
    return c
# ---------- real parts ----------
car=ld('GBG-SP-AR-L-L-LO-r5c carrier.stl'); btn=ld('GBG-SP-BT-r5c button.stl'); wing=ld('left_wing.stl')
others=[ld(f) for f in ['GBG-SP-PD-r5c pad shell.stl','GBG-SP-TS-r5c tell strip (orange).stl','GBG-SP-BL-r5c bolt.stl']]
CROP=m3.Manifold.cube([60,70,90]).translate([120,45,200])
Mcar=M(car); Mw=M(wing)
files={'wing':save('wing',M(wing)^m3.Manifold.cube([80,120,140]).translate([110,30,180])),'car_today':save('car_today',Mcar),'btn_today':save('btn_today',M(btn)),
       'pad':save('pad',M(others[0])),'tell':save('tell',M(others[1])),'bolt':save('bolt',M(others[2]))}
# fill the l53 opening (the face plane, down to x 150) minus the wing
RE=2.5; sl=[]
for dl in np.linspace(0,RE,8):
    ye=lambda z: y_edge(z)+np.sqrt(max(RE*RE-(RE-dl)**2,0))
    sl.append(slab(np.array([[65.5,225.0],[ye(225.0),225.0],[ye(263.0),263.0],[65.5,263.0]]),XS-dl))
FILL=m3.Manifold.batch_boolean([m3.Manifold.batch_hull([a,b_]) for a,b_ in zip(sl[:-1],sl[1:])]+[m3.Manifold.batch_hull([sl[-1],sl[-1].translate([-11.4,0,0])])],m3.OpType.Add)-Mw
base=Mcar+FILL
YT0,YT1=70.86,85.83   # today's cap y (t' -28.06 / -16.15)
def y_of(t): return YT0+(t+28.063)*1.2583
def t_of(y): return -28.063+(y-YT0)/1.2583
LAND=1.2
CON={
 'A':dict(w=12.8,l=31.0,proud=0.0,note='bridge clip'),
 'B':dict(w=11.0,l=27.0,proud=0.2,note='face panel'),
 'C':dict(w=11.0,l=27.0,proud=0.2,note='bezel ring'),
}
GAP=0.5; R=1.5
info={}
for k,c in CON.items():
    w=c['w']; l=c['l']; yc=y_edge(244.0)-LAND-R-GAP-w/2; y0,y1=yc-w/2,yc+w/2; c['t']=(t_of(y0),t_of(y1))
    cut=rounded_cut(yc,244.0,w+2*GAP,l+2*GAP,R,14.0)
    carK=base-cut
    shadow=(along_d(stad_pts(yc,244.0,w+2*GAP-0.02,l+2*GAP-0.02),XS-R-0.4,6.0))-along_d(stad_pts(yc,244.0,w+0.02,l+0.02),XS,12)
    capK=cap(yc,244.0,w,l,R,c['proud'],10.0,1.0)
    files['car_'+k]=save('car_'+k,carK); files['cap_'+k]=save('cap_'+k,capK); files['sh_'+k]=save('sh_'+k,shadow)
    land=y_edge(244.0)-(yc+w/2+GAP+R)
    info[k]=dict(cap_t=[round(c['t'][0],2),round(c['t'][1],2)],yc=round(yc,2),cap_face_mm=[round(w,2),l],cap_y=[round(y0,2),round(y1,2)],aperture=[round(w+2*GAP,2),l+2*GAP],rim_R=R,gap=GAP,land_to_seam_mm=round(land,2),proud=c['proud'],kit_xmax=XS+c['proud'])
    print(k,info[k])
json.dump(dict(files=files,info=info,yc={k:(y_of(c['t'][0])+y_of(c['t'][1]))/2 for k,c in CON.items()},tilt=float(TILT)),open(HERE+'/build.json','w'),indent=1)
