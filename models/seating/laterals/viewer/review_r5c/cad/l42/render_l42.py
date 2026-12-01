# lane 42: closest-result render (adapted from l41/render_l41.py). Left: crest profile (d' 10, along the lean) of candidate (iii) (MCP stub, measured) vs the R4.5 roll (analytic).
# Right: the REAL fs37d carrier (PS1 export 9a607e8a, part 'AR-L-L-HI' / the right-side PS1 carrier) near the rear parent corner, with the
# stub's failing-edge midpoints (S frame -> world via QS) marked. usage: python render_l41.py <stl dir> <out.png>
import sys, glob, os, math, numpy as np, trimesh
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
P0=[131.3,80.7]; AXH=[0.79577626,0.60559074]; TH=[-0.6083053,0.79370313]; D_SHIFT=2.0
Z0=227.8; SHEAR=[0.8/32.9,2.7/32.9]; ZREF=244.25; LD=0.0565; LT=0.069; ZC=227.0
def Q(d,t,z):
    dd=d+D_SHIFT; return np.array([P0[0]+dd*AXH[0]+t*TH[0]+(ZREF-Z0)*SHEAR[0], P0[1]+dd*AXH[1]+t*TH[1]+(ZREF-Z0)*SHEAR[1], z])
def QS(d,t,z): return Q(d+LD*(z-ZC), t+LT*(z-ZC), z)
fails={'control (iii), lane 41 order: 4 sharp':[(16.5,-24.3,301),(18.8,-21.4,207),(19.3,-19.6,209.7),(19.0,-20.3,299.4)],
       "(a') call 1: rear-corner sharp 2":[(17.0,-21.1,206.5),(16.7,-21.2,303.7)],
       "(a') call 2: collar-alone round fails":[(-2.0,-20.0,255.0),(12.2,-30.0,275.5),(8.5,-35.1,214.8),(17.0,-21.1,206.5),(16.7,-21.2,303.7)]}
stl_dir, out = sys.argv[1], sys.argv[2]
fig,(a1,a2)=plt.subplots(1,2,figsize=(15,7),dpi=110)
# left: rear-plane section (d', z) at the parent top: collar outline cut at d' 19.5 vs the plug arc -> the crescent and its cusp
th=np.linspace(0,np.pi/2,100)
a1.plot(11+8.5*np.cos(th),291.5+8.5*np.sin(th),c='#495057',lw=2,label='plug stadium arc (r 8.5), tangent to d\' 19.5 at z 291.5')
zc=291.8; a1.plot(14+10*np.cos(th),zc+10*np.sin(th),c='#1c7ed6',lw=2,label='collar outline at the rear plane (r 10, (iii) lowered ~2.7)')
a1.axvline(19.5,c='#d9480f',lw=1.5,ls='--',label='facet = plug face d\' 19.5 (trim)')
zz=np.linspace(291.5,299.99,60); a1.fill_betweenx(zz,11+np.sqrt(np.maximum(0,8.5**2-(zz-291.5)**2)),19.5,color='#ffd8a8',alpha=.8,label='rear face (crescent)')
for z,w in ((292,0.01),(293,0.13),(295,0.75)): a1.annotate(f'width {w}',(19.5-w/2,z),xytext=(20.6,z-1.2),fontsize=8,arrowprops=dict(arrowstyle='-',lw=.6))
a1.scatter([19.5],[291.5],c='#e03131',s=60,zorder=5); a1.text(15.2,289.0,'cusp: ring width -> 0\n(fillet runs out)',fontsize=8,color='#e03131')
a1.set_xlim(8,24); a1.set_ylim(286,305); a1.set_aspect('equal'); a1.set_xlabel("d' (mm)"); a1.set_ylabel('z (mm)')
a1.legend(fontsize=7,loc='lower left'); a1.set_title("why the parent rear corner will not round: section at the rear plane\n(b) is impossible: the crease t' -20.3..-20.8 is only 1.0-1.3 in front of the rear plane",fontsize=9)
# right: real carrier mesh, rear parent corner
fs=[p for p in glob.glob(os.path.join(stl_dir,'*carrier*.stl'))]
m=None
for p in fs:
    mm=trimesh.load(p); mm.apply_scale(1000.0)
    if mm.bounds[1][0]>150 and (m is None): m=mm; name=os.path.basename(p)
c=QS(19.0,-20.5,255.0); eye=c+np.array([60,-140,40]); f=c-eye; f/=np.linalg.norm(f); up=np.array([0,0,1.0]); r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f)
L=-f*.6+u*.6+r*.3; L/=np.linalg.norm(L)
k=np.linalg.norm(m.triangles_center-c,axis=1)<75; tri=m.triangles[k]; n=m.face_normals[k]
rel=tri-eye; x=rel@r; y=rel@u; z=rel@f; P=np.stack([x/z,y/z],-1); sh=np.clip(n@L,0,1)*.65+.35; fr=(n@f)<0
o=np.argsort(z[fr].mean(1))[::-1]; col=np.array(matplotlib.colors.to_rgb('#9db8cc'))
PP=P[fr][o]; CC=np.clip(col[None]*sh[fr][o][:,None],0,1)
a2.add_collection(PolyCollection(list(PP),facecolors=CC,edgecolors=CC,linewidths=.2))
for lab,mk,cc in ((list(fails)[0],'o','#7048e8'),(list(fails)[1],'x','#e03131'),(list(fails)[2],'^','#2f9e44')):
    W=np.array([QS(*s) for s in fails[lab]]); rel=W-eye; pz=rel@f
    a2.scatter((rel@r)/pz,(rel@u)/pz,marker=mk,s=90,facecolors='none' if mk=='o' else cc,edgecolors=cc,linewidths=2,label=lab,zorder=5)
a2.set_xlim(PP[:,:,0].min(),PP[:,:,0].max()); a2.set_ylim(PP[:,:,1].min(),PP[:,:,1].max()); a2.set_aspect('equal'); a2.axis('off')
a2.legend(fontsize=8,loc='lower left'); a2.set_title(f"{name} (fs37d export, pre-skin; geometry approximate)\nMCP stub (real plug) edges left < R1.5 after the round ladder",fontsize=9)
plt.tight_layout(); plt.savefig(out); print('wrote',out,name)
