# lane 11: pull-off of button B, captive on the release arm (jaws on the cap back + rest-stop lug sector on the arm hub), AS BUILT
# (FS: JAW = [2.0 back bar, 1.6 wall/roof, ...], tip sphere R1.8, bar 3.6 -> 2.0 wide x 2.4 thick, lug sector 115-150 deg r 3.6,
# t' 3.5, stop wall = carrier beyond 151.5 deg below z 236, contact r 2.8..3.6).
# Load path: button -> jaw back bar -> tip sphere -> arm bar -> hub: torque to the lug -> stop wall; force -> shaft -> bore.
# Pull F along world +x on the button (child prying it out, button at rest). For each member: F at which the peak stress reaches
# the PETG limit, nominal and with every printed section 0.1 smaller. Retention is geometric (the sphere cannot pass the back bar;
# it can only drop out of the slot if the arm turns ~25 deg past rest, the lug stops it at 1.5 deg), so 0.1 matters via sections.
from math import *
SIG = 50.0; BEAR = 40.0                          # PETG flexural/tensile limit, bearing limit, MPa
L = 8.79; PHI = radians(30); AX = 0.79577626     # arm length, rest lean, d' share of world x
T_per_F = AX * L * cos(PHI)                      # torque about the shaft per N of pull (z lever of the tip 7.61)
def members(e):
    r = {}
    # jaw back bar: cantilever from the +y wall (span to the pin at rest 2.0) and hanging from the roof; take the wall cantilever
    # alone (conservative): section z 4.0 (tip centre -0.3 .. slot top) x 2.0
    h = 4.0 - e; t = 2.0 - e; r['jaw back bar, cantilever 2.0 from the wall (%.1f x %.1f)' % (h, t)] = SIG * (h * t * t / 6) / 2.0
    # sphere: contact on its back hemisphere, neck = the bar's tip section (2.0 x 2.4) in shear
    r['tip neck shear (bar 2.0 x 2.4)'] = 0.6 * SIG * (2.0 - e) * (2.4 - e)
    # arm bar at the hub (3.6 wide x 2.4 thick), perpendicular force share AX*cos(PHI), lever 6.19 from the hub surface
    w = 3.6 - e; tt = 2.4 - e; r['arm bar at the hub (%.1f x %.1f)' % (w, tt)] = SIG * (tt * w * w / 6) / (AX * cos(PHI) * (L - 2.6))
    # lug: torque reacted at r ~3.2 on the stop wall; root at the hub surface r 2.6: arc width 2.6 * 35 deg, t' 3.5, lever 0.6
    Fl = T_per_F / 3.2; b = 2.6 * radians(35) - e; tl = 3.5 - e
    r['lug root (%.2f x %.1f)' % (b, tl)] = SIG * (tl * b * b / 6) / (Fl * 0.6)
    r['lug bearing on the stop wall (0.8 x %.1f)' % tl] = BEAR * (0.8 - e) * tl / Fl
    # shaft double-D (2.5 x 3.5) cantilever ~2.5 out of its bore carries F
    dd = 2.5 - e; r['shaft double-D %.1f, lever 2.5' % dd] = SIG * (3.5 * dd * dd / 6) / 2.5
    return r
for e in (0.0, 0.1):
    print('print error %.1f mm:' % e); m = members(e)
    for k, v in sorted(m.items(), key=lambda kv: kv[1]): print('  %-52s %6.0f N' % (k, v))
    print('  -> pull-off (weakest) %.0f N  (target >= 40)' % min(m.values()))
