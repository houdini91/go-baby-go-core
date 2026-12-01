import sys, os; sys.path.insert(0,os.path.join(os.environ.get('GBG_SKILLS', os.path.expanduser('~/.claude/skills')), 'gobabygo-onshape-cad/scripts/checks'))
import trimesh, numpy as np
from shapely.geometry import LineString, Polygon, MultiPolygon, box, Point
from shapely.ops import unary_union
from shapely import affinity
from sframe import toS, QS
def secS(m, z):
    s = m.section([0,0,1],[0,0,z])
    if s is None: return Polygon()
    p2, T = s.to_2D(to_2D=np.eye(4))
    out = []
    for pf in p2.polygons_full:
        def tr(c):
            c = np.asarray(c); w = toS(np.c_[c[:,0], c[:,1], np.full(len(c), z)]); return w[:,:2]
        out.append(Polygon(tr(pf.exterior.coords), [tr(i.coords) for i in pf.interiors]))
    return unary_union(out)
