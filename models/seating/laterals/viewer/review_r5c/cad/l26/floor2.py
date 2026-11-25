# lane 26: how low can the button well floor go? child-side outer face (lowest carrier hit along -d') under the cap rear half (2nd button spring)
# t' -29..-21, z 231..257 (8cb5 L-L-LO carrier, S frame). floor >= face + 1.2 wall. usage: <py> l26/floor.py
import sys, os, numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', 'l9')); import sframe
car = sframe.loadS('GBG-SP-AR-L-L-LO-r5c carrier.stl')
print("t'    : child-side face d' per z 231,235,...,257 (lowest hit)            max  -> min floor (+1.2)")
worst = -99
for t in np.arange(-21.0, -14.9, 1.0):
    row = []
    for z in np.arange(231.0, 257.1, 4.0):
        loc, _, _ = car.ray.intersects_location([[40.0, t, z]], [[-1.0, 0, 0]]); row.append(loc[:, 0].min() if len(loc) else np.nan)
    m = np.nanmax(row); worst = max(worst, m)
    print(f"{t:6.1f}: " + " ".join(f"{v:6.2f}" for v in row) + f"   {m:6.2f} -> {m + 1.2:5.2f}")
print(f"skirt footprint worst child-side face {worst:.2f} -> floor >= {worst + 1.2:.2f} (lane 25 used 1.5)")
