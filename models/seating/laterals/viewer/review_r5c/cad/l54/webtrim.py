# l54 item 2: can the l53 notch rub be cleared on the BUTTON side (invisible)? Cut the button where the l51 skin lens sits
# (t' -15.5..-14.3 over each web z band +-0.3) and test (a) drop-in rub vs the l51 carrier, (b) whether the button stays ONE piece.
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'l53', 'dropin')); from load import *
L = load(sys.argv[1]); C = man(L['car']); B = man(L['btn'])
def box(d0,d1,t0,t1,z0,z1): return m3.Manifold.cube([d1-d0,t1-t0,z1-z0]).translate([d0,t0,z0])
WEBS = [[235.8, 240.1], [247.9, 252.2]]
cut = box(-10, 40, -15.5, -14.3, WEBS[0][0]-0.3, WEBS[0][1]+0.3) + box(-10, 40, -15.5, -14.3, WEBS[1][0]-0.3, WEBS[1][1]+0.3)
for name, Bx in [('button as built', B), ('button minus lens path', B - cut)]:
    T = tmof(Bx); comps = [c for c in T.split(only_watertight=False) if abs(c.volume) > 0.5]
    worst = max(((Bx.translate([u, 0, 0]) ^ C).volume(), u) for u in np.arange(0.0, 12.01, 0.25))
    print(f"{name}: vol {Bx.volume():.1f} pieces {len(comps)} vols {[round(abs(c.volume),1) for c in comps]}  worst rub vs carrier {worst[0]:.3f} mm3 at u {worst[1]}")
