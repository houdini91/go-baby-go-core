# lane 13: socket wall vs plug side along t' (S frame, left side, straight sides z 220..290): ray casts along +-d' from d' 11.
# usage: <venv>/python l13/sidegap.py <stl dir>
import sys, os, numpy as np, trimesh
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l9')); import sframe
def loadS(d, n):
    m = trimesh.load(os.path.join(d, n), force='mesh'); m.apply_scale(1000.0)
    return trimesh.Trimesh(sframe.toS(m.vertices), m.faces, process=False)
D = sys.argv[1]; w = loadS(D, 'left_wing.stl'); c = loadS(D, 'GBG-SP-AR-L-L-LO-r5c carrier.stl')
def hit(m, o, dvec):
    loc, ri, _ = m.ray.intersects_location(o, dvec, multiple_hits=True)
    out = np.full(len(o), np.nan)
    for i in range(len(o)):
        d = np.dot(loc[ri == i] - o[i], dvec[i]) if (ri == i).any() else []
        d = [x for x in d if x > 1e-6]
        if d: out[i] = min(d)
    return out
zs = np.arange(222.0, 290.1, 4.0)
print("t'    | wall -d' (d')  plug -d'  gap-  | wall +d'  plug +d'  gap+   (min over z 222..290; wall = first wing hit from d' 11, plug = carrier side)")
for t in np.arange(-13.0, 10.01, 1.0):
    row = [f"{t:5.1f}"]
    for sg in (-1, 1):
        o = np.array([[11.0, t, z] for z in zs]); dv = np.tile([sg, 0, 0], (len(zs), 1)).astype(float)
        wd = hit(w, o, dv)                          # from inside the socket: first wing hit = the wall
        # plug side: from outside the plug (d' 11 + sg*12) back toward the centre: first carrier hit
        o2 = o + dv * 12.0; pd = hit(c, o2, -dv); pside = 12.0 - pd
        gap = wd - pside
        row.append(f"{np.nanmin(11 + sg * wd) if sg > 0 else np.nanmax(11 + sg * wd):8.3f}  {np.nanmedian(11 + sg * pside):8.3f}  {np.nanmin(gap):6.3f}/{np.nanmedian(gap):5.3f}")
    print(" | ".join(row))
