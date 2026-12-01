# lane 41: closest-result render. Left: crest profile (d' 10, along the lean) of candidate (iii) (MCP stub, measured) vs the R4.5 roll (analytic).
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
iii=[(-27,288),(-25,301.96),(-24,303.95),(-23,304.58),(-22,304.48),(-21.5,304.25),(-21,303.9),(-20.5,303.41),(-20,302.75),(-19.75,302.34)]
fails={'iii R1.5 ladder (call 5)':[(18.9,-21.1,207.3),(19.4,-19.5,209.8),(19.4,-19.4,213.8)],
       'iii real ladder (call 6)':[(16.5,-24.3,301),(18.8,-21.4,207),(19.3,-19.6,209.7),(19.0,-20.3,299.4)]}
stl_dir, out = sys.argv[1], sys.argv[2]
fig,(a1,a2)=plt.subplots(1,2,figsize=(15,7),dpi=110)
t=np.linspace(-23.8,-19.3,60); a1.plot(t,300.4+np.sqrt(np.maximum(0,4.5**2-(t+23.8)**2)),'k--',label='lane 37-40: R4.5 roll cutter (separate feature)')
a1.plot([p[0] for p in iii],[p[1] for p in iii],'o-',c='#d9480f',label='(iii) loft carries the roll (MCP stub, measured)')
a1.axvspan(-23.4,-17.9,color='#ffe8cc',alpha=.6,label="R8 skin blend span t' -23.4..-17.9")
a1.axvline(-19.6,c='gray',lw=.8); a1.text(-19.55,296.5,'rear plane\n(d\' 11)',fontsize=8)
a1.axhline(302.1,c='#1c7ed6',lw=.8,ls=':'); a1.text(-27,302.2,'flag cavity needs >= ~302.1 (1.2 skin)',fontsize=8,color='#1c7ed6')
a1.set_xlabel("t' (mm, S frame)"); a1.set_ylabel('collar top z at d\' 10 (mm)'); a1.set_ylim(295,306); a1.legend(fontsize=8,loc='lower left'); a1.set_title("collar crest: (iii) = the roll within 0.06 mm, no separate roll edges",fontsize=10)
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
for lab,mk,cc in (('iii R1.5 ladder (call 5)','x','#e03131'),('iii real ladder (call 6)','o','#7048e8')):
    W=np.array([QS(*s) for s in fails[lab]]); rel=W-eye; pz=rel@f
    a2.scatter((rel@r)/pz,(rel@u)/pz,marker=mk,s=90,facecolors='none' if mk=='o' else cc,edgecolors=cc,linewidths=2,label=lab+': sharp left',zorder=5)
a2.set_xlim(PP[:,:,0].min(),PP[:,:,0].max()); a2.set_ylim(PP[:,:,1].min(),PP[:,:,1].max()); a2.set_aspect('equal'); a2.axis('off')
a2.legend(fontsize=8,loc='lower left'); a2.set_title(f"{name} (fs37d, pre-skin) + stub failures: all at the parent-side rear corner\n(facet d' 19.5 = plug face -> rear ring width 0; R8 blend reaches the rear plane)",fontsize=9)
plt.tight_layout(); plt.savefig(out); print('wrote',out,name)
