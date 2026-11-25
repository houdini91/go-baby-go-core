# lane 26: rate window. For the chosen type (OD 6 x 0.35 x 45, solid 4.2) and a MEASURED rate k, the best cavity lengths (Lc at TS -23.5,
# Lb) and the min relative margin over {press mu.2 +-5 <= 12, press mu.3 <= 15, return mu.3 >= 1.5, relatch >= 1.5}.
# Also the nominal design's numbers when the spring comes in at k x 0.8 / 1.2 with the cavities NOT re-tuned.
# usage: <py> l26/window.py
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(__file__)); import twopart
import importlib.util; spec = importlib.util.spec_from_file_location('s4', os.path.join(os.path.dirname(__file__), 'sweep4.py'))
src = open(spec.origin).read().split("rows = []")[0].replace('print(', 'None and print('); ns = {'__file__': spec.origin}; exec(src, ns)
ev = ns['evaluate']; L0, solid, TS = 45.0, 4.2, -23.5
def marg(o): return min((12 - o['press2']) / 12, (15 - o['press3']) / 15, (o['ret3'] - 1.5) / 1.5, (o['relatch'] - 1.5) / 1.5)
for k in (0.050, 0.060, 0.070, 0.080, 0.090, 0.100, 0.110, 0.120):
    best = None
    for Lc in np.arange(8.9 + solid + 1.0, 18.0 - ns['seat'](TS) + 0.01, 0.25):
        for Lb in np.arange(14.5, 22.01, 0.5):
            o = ev(k, L0, solid, Lb, Lc, TS)
            if o['mb'] < 1: continue
            m = marg(o)
            if best is None or m > best[0]: best = (m, Lc, Lb, o)
    m, Lc, Lb, o = best
    print(f"k {k:.3f}: best Lc {Lc:5.2f} Lb {Lb:4.1f} -> min margin {100*m:5.1f} % | press mu.2 {o['press2']:5.2f} mu.3 {o['press3']:5.2f} | ret {o['ret3']:4.2f} | relatch {o['relatch']:4.2f} | ins {o['ins3']:4.2f}")
print("nominal k 0.082 (MW, 10 active), Lc 14.10, Lb 22.0, spring arriving at another rate, cavities NOT re-tuned:")
for f in (0.8, 0.9, 1.0, 1.1, 1.2):
    o = ev(0.082 * f, L0, solid, 22.0, 14.10, TS)
    print(f"  k x {f:.1f}: press mu.2 {o['press2']:5.2f} ({o['press2c']:5.2f}) mu.3 {o['press3']:5.2f} | ret {o['ret3']:4.2f} | relatch {o['relatch']:4.2f} | ins {o['ins3']:4.2f}")
