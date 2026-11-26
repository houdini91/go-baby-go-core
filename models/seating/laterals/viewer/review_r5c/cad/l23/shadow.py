# lane 23: ASSEMBLY REACH. A one-piece button (cap + bar) is inserted through its opening in the flat parent face (world x = 164.5)
# along U = world -x; so every point of it lies in the face's U-shadow: S = {p : the ray p - lambda U (lambda >= 0) leaves the carrier
# through the flat face}. Upper bound used here: the shadow of the WHOLE flat face (any cap position, any opening size).
# The bolt enters through its slot in the plug's parent-side wall along -d' (footprint t' -2.15..8.8); with a hidden assembly window
# cut forward in that wall the bolt could carry a tongue forward to the throat (t' >= -14), but every bolt point lies in d' >= 12.9
# latched (it retracts 8.9 to the plug floor 3.7 + 0.3).
# Question per z: the max t' of the shadow inside the plug room at usable heights, and the region where a button point (latched,
# d' >= 4.0 + 0.796 * B_stop) can touch a bolt point (d' in [12.9, 18.0] latched).
# usage: <py> l23/shadow.py [B_stop]     CONTROL=1: a bolt 10 mm further forward (t' >= -12) must give an overlap
import sys, os, numpy as np
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
sys.path.insert(0, 'l9'); import sframe
BST = float(sys.argv[1]) if len(sys.argv) > 1 else 7.08
U = np.array([0.6083, -0.7958])                      # (t', d')
car = sframe.loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl'); carw = sframe.load('GBG-SP-AR-L-L-LO-r5c carrier.stl')
vS = car.vertices; vW = carw.vertices
CTL = os.environ.get('CONTROL') == '1'
BOLT_T0 = -60.0 if CTL else -2.15                  # control: a bolt region covering the whole head MUST overlap the shadow
print(f"B_stop {BST}: button point usable if d'(latched) >= {4.0 + 0.7958 * BST:.2f}; bolt reachable t' >= {BOLT_T0} (slot) / -14 (hidden window), d' 12.9..18.0")
for z in np.arange(230.0, 260.1, 2.0):
    s = car.section([0, 0, 1], [0, 0, z])
    if s is None: continue
    polys = [Polygon(e[:, [1, 0]]) for e in s.discrete if len(e) > 3]
    P = max(polys, key=lambda p: p.area); P = Polygon(P.exterior)
    # flat-face points: points of the WORLD section polyline (densified 0.2) whose world x >= 164.40 (the face plane), mapped to S
    sw = carw.section([0, 0, 1], [0, 0, z]); pts = []
    for ew in sw.discrete:
        for i in range(len(ew) - 1):
            n = max(2, int(np.linalg.norm(ew[i + 1] - ew[i]) / 0.2) + 1)
            for f in np.linspace(0, 1, n): pts.append(ew[i] + f * (ew[i + 1] - ew[i]))
    pts = np.array(pts); pts = pts[pts[:, 0] >= 164.40]
    fp = sframe.toS(pts)[:, [1, 0]] if len(pts) else np.zeros((0, 2))
    if len(fp) < 2: print(f"z {z:5.1f}: no flat-face vertices"); continue
    e = np.array([-U[1], U[0]]); ee = fp @ e; a, b = fp[ee.argmin()], fp[ee.argmax()]
    face = LineString([a, b])
    band = Polygon([a, b, b + 80 * U, a + 80 * U])          # the whole shadow of the face segment
    room = P.buffer(-1.2)
    sh = band.intersection(room)
    usable = sh.intersection(box(-60, 4.0 + 0.7958 * BST, 30, 18.0))
    bolt1 = box(BOLT_T0, 12.9, 8.8, 18.0); bolt2 = box(min(-14.0, BOLT_T0), 12.9, 8.8, 18.0)
    o1 = usable.intersection(bolt1); o2 = usable.intersection(bolt2)
    tmax = usable.bounds[2] if not usable.is_empty else float('nan')
    print(f"z {z:5.1f}: face ({a[0]:6.1f},{a[1]:5.1f})-({b[0]:6.1f},{b[1]:5.1f}) len {face.length:4.1f}; shadow max t' at usable d' {tmax:6.1f};"
          f" overlap with the bolt via its slot {o1.area:5.1f} mm2, via a hidden window to the throat {o2.area:5.1f} mm2"
          + (f" (t' {o2.bounds[0]:.1f}..{o2.bounds[2]:.1f}, d' {o2.bounds[1]:.1f}..{o2.bounds[3]:.1f})" if o2.area > 0 else ''))
