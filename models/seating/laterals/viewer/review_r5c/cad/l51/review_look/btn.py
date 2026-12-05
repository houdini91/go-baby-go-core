import sys,pickle,numpy as np,trimesh
from scipy.spatial import ConvexHull
tag=sys.argv[1]; M=pickle.load(open(f'M{tag}.pkl','rb')); b=M['btnL']; c=M['carL']
xmax=b.vertices[:,0].max(); print(tag,'button max x',round(xmax,2),'carrier max x',round(c.vertices[:,0].max(),2))
# face-on silhouette of the button (view along -x): outline of all button verts in (y,z)
for lo in [0.3,1.5,3.0]:
    v=b.vertices[b.vertices[:,0]>xmax-lo][:,1:]
    if len(v)<4: continue
    h=ConvexHull(v); p=v[h.vertices]
    print(f'  button verts within {lo} of top: y {p[:,0].min():.2f}..{p[:,0].max():.2f} (w {np.ptp(p[:,0]):.2f})  z {p[:,1].min():.2f}..{p[:,1].max():.2f} (h {np.ptp(p[:,1]):.2f}), hull area {h.volume:.0f} mm2 (15x32 ellipse 377, stadium 432)')
# visible-face normals of button top: how many distinct facet planes (flat faces >2mm2) in the upper 3 mm
f=b.faces[(b.triangles_center[:,0]>xmax-3)&(b.face_normals[:,0]>0.2)]
fn=b.face_normals[(b.triangles_center[:,0]>xmax-3)&(b.face_normals[:,0]>0.2)]
fa=b.area_faces[(b.triangles_center[:,0]>xmax-3)&(b.face_normals[:,0]>0.2)]
q=np.round(fn,2); u,inv=np.unique(q,axis=0,return_inverse=True)
big=[(u[i],fa[inv==i].sum()) for i in range(len(u)) if fa[inv==i].sum()>2]
print('  planar facet groups >2 mm2 on the button top (x-facing):',len(big)); 
for n,a in sorted(big,key=lambda x:-x[1])[:8]: print('    n',n,'area',round(a,1))
# carrier opening: carrier edges on the skin x>=161.0 within the button y,z box -> opening outline
v=c.vertices; k=(v[:,0]>160.9)&(v[:,2]>224)&(v[:,2]<264)&(v[:,1]>60)&(v[:,1]<100)
print('  carrier skin verts near the opening',k.sum())
