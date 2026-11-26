# lane 25: geometry the direct-press layout depends on (8cb5 carrier L-L-LO + left wing, S frame):
#  - the button patch window: per z, t' where world x = 164.5 / 165 meets d' = H (patch height), and the neck line TF - 5.5;
#  - room under the button along d': the carrier's child-side outer surface (min d') under t' -27..-15 (spring seat = that + 1.2 wall);
#  - offset between the button centre line and the bolt centre line (t').
# usage: <py> l25/measure.py
import sys, os, numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', 'l9')); import sframe
from scipy.optimize import brentq
car = sframe.loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl')
TF = -14.27; NECK = TF - 5.5; BOLT_T = (-2.2 + 0.2, 9.3 - 0.2)
def xw(d, t, z): return sframe.QS(d, t, z)[0]
for h in (19.5, 19.0, 18.5):
    row = []
    for z in (231.0, 244.0, 257.0):
        t1645 = brentq(lambda t: xw(h, t, z) - 164.5, -60, 20); t165 = brentq(lambda t: xw(h, t, z) - 165.0, -60, 20)
        row.append(f"z {z:.0f}: x=164.5 at t' {t1645:6.2f}, x=165 at t' {t165:6.2f}")
    print(f"patch d' {h}: " + " | ".join(row) + f"  (neck t' {NECK:.2f}, mouth {TF})")
for z in (231.0, 237.0, 244.0, 251.0, 257.0):
    for t in (-26.0, -22.0, -18.0, -15.5):
        loc, _, _ = car.ray.intersects_location([[40.0, t, z]], [[-1.0, 0, 0]])
        h = sorted(loc[:, 0], reverse=True)
        print(f"z {z:.0f} t' {t:6.1f}: carrier surfaces along -d' from d' 40: " + ", ".join(f"{x:.2f}" for x in h))
print("lowest / highest carrier surface along d' (t' x z grid; lowest = child-side outer face, highest = parent side):")
for t in (-30.0, -29.0, -28.0, -27.0, -26.0, -25.0, -24.0, -23.0, -22.0, -21.0):
    lo, hi = [], []
    for z in np.arange(233.0, 256.1, 3.0):
        loc, _, _ = car.ray.intersects_location([[40.0, t, z]], [[-1.0, 0, 0]])
        lo.append(loc[:, 0].min()); hi.append(loc[:, 0].max())
    print(f"  t' {t:6.1f}: lowest {min(lo):6.2f}..{max(lo):6.2f}  highest {min(hi):6.2f}..{max(hi):6.2f}  (z 233..255)")
