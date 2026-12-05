import trimesh, numpy as np, glob, os
D=os.path.expanduser('<worktree:r5c-x>/models/seating/laterals/viewer/review_r5c/cad/stl_l62')
NAMES=['base','left_arm_rest','right_arm_rest','mid_back','top_back','left_wing','right_wing']
def load(n):
    m=trimesh.load(f'{D}/{n}.stl',force='mesh'); m.apply_scale(1000.0); return m
import shapely
def zsec(m,z):
    s=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
    if s is None: return None
    p,_=s.to_2D(to_2D=np.array([[1,0,0,0],[0,1,0,0],[0,0,1,-z],[0,0,0,1.]]))
    return p
def holes(p):
    out=[]
    for poly in p.polygons_full:
        for h in poly.interiors:
            hp=shapely.Polygon(h); c=hp.centroid
            out.append((round(c.x,1),round(c.y,1),round(2*np.sqrt(hp.area/np.pi),1)))
    return sorted(out)
