# seated min gap L-L-LO carrier <-> left arm rest, deterministic (vertices + 400k seeded samples, KD prefilter, exact refine).
# The two left arm rest exports (PS1 de48 / carrier tab + scratch c23d) are identical (0.00 vertex deviation both ways).
import trimesh, numpy as np, sys, os
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks')); import sframe
def L(p): m=trimesh.load(p,force='mesh'); m.apply_scale(1000.); return m
arm=L("/home/mikey/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad/stl_l51/left_arm_rest.stl"); apq=trimesh.proximity.ProximityQuery(arm)
kd=cKDTree(np.vstack([arm.vertices, trimesh.sample.sample_surface(arm, 600000, seed=3)[0]]))
A="/tmp/claude-1000/-home-mikey-mikey/361a8116-886a-46f6-82ed-6fdd40aedccb/scratchpad/l37o/stl_37d"
cs0={'37d PS1 top (0a0e)':A+"/GBG-SP-AR-L-L-LO-r5c carrier.stl",'37d carrier tab (d954)':A+"/carriers/GBG-SP-AR-L-L-LO-r5c carrier.stl",
    'stl lane30 PS1 (8979)':"/home/mikey/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad/stl/GBG-SP-AR-L-L-LO-r5c carrier.stl",'stl/carriers tab (868f)':"/home/mikey/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad/stl/carriers/GBG-SP-AR-L-L-LO-r5c carrier.stl",
    'l47 PS1 (2136)':"/home/mikey/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad/stl_l47/GBG-SP-AR-L-L-LO-r5c carrier.stl",'l51 scratch (839b)':"/home/mikey/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad/stl_l51/GBG-SP-AR-L-L-LO-r5c carrier.stl"}
import sys as _s
cs={k:v for k,v in cs0.items() if any(x in k for x in _s.argv[1:])} if len(_s.argv)>1 else cs0
def gap(pts):
    d0,_=kd.query(pts); cand=np.argsort(d0)[:4000]; d=apq.on_surface(pts[cand])[1]; i=d.argmin(); return d.min(), pts[cand][i]
for k,p in cs.items():
    c=L(p); pts=np.vstack([c.vertices, trimesh.sample.sample_surface(c, 400000, seed=7)[0]])
    g,q=gap(pts); s=sframe.toS(q[None])[0]
    print(f"{k:26s} seated min gap {g:.2f} at world {q.round(1)} S d' {s[0]:.1f} t' {s[1]:.1f} z {s[2]:.1f}", flush=True)
    if 'l51' in k: P=pts
g,_=gap(P-np.array([0,0,2.0])); print(f"CTL l51 carrier moved -2 z: {g:.2f} (must drop ~2)")
