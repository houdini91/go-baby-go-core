"""Visible creases on the carrier collar: mesh edges with dihedral angle > A deg, on the outside (not inside the mouth), clustered."""
import sys,pickle,numpy as np,trimesh
sys.path.insert(0,'/home/mikey/.claude/skills/gobabygo-design-cycle/scripts')
from gbg.common import frame,in_frame
from scipy.sparse.csgraph import connected_components
from scipy.sparse import coo_matrix
tag=sys.argv[1]; A=float(sys.argv[2]) if len(sys.argv)>2 else 30
M=pickle.load(open(f'M{tag}.pkl','rb')); m=in_frame(M['carL'],frame('r5c_S')); m.merge_vertices()
ang=np.degrees(m.face_adjacency_angles); e=m.face_adjacency_edges
conv=m.face_adjacency_convex
V=m.vertices; mid=V[e].mean(1)
# outside collar zone, visible: t' -40..-14.6, z 200..336, exclude button well (d' 9..23, z 226..262, t' -30..-14)
k=(ang>A)&(mid[:,1]<-14.6)&(mid[:,1]>-40)&(mid[:,2]>200)&(mid[:,2]<336)
well=(mid[:,0]>8)&(mid[:,0]<24)&(mid[:,2]>225)&(mid[:,2]<263)&(mid[:,1]>-31)
k&=~well
E=e[k]; n=len(V)
G=coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(n,n)); nc,lab=connected_components(G,directed=False)
L=np.linalg.norm(V[E[:,0]]-V[E[:,1]],axis=1); cl=lab[E[:,0]]
out=[]
for c in np.unique(cl):
    s=cl==c; P=V[E[s]].reshape(-1,3); out.append((L[s].sum(),P.min(0),P.max(0),ang[k][s].max(),conv[k][s].mean()))
out.sort(key=lambda x:-x[0])
print(f'[{tag}] collar outside creases >{A} deg: {len(E)} edges, total {L.sum():.0f} mm, {len(out)} clusters')
for l,lo,hi,a,cv in out[:14]:
    print(f"  L {l:6.1f}  d' {lo[0]:6.1f}..{hi[0]:6.1f}  t' {lo[1]:6.1f}..{hi[1]:6.1f}  z {lo[2]:6.1f}..{hi[2]:6.1f}  max {a:4.0f} deg  {'convex' if cv>0.5 else 'CONCAVE'}")
