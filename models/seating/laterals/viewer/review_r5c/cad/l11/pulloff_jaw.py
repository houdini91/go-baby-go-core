# lane 11: pull-off of button B, captive on the release arm (jaws on the cap back + rest-stop lug on the arm hub).
# Load path: button -> back bar of the jaws -> tip pin -> arm bar -> hub: torque to the lug -> stop wall (carrier), force to the
# shaft -> carrier bore. Pull F along world +x on the button. Each member: the F at which its peak stress reaches the PETG limit.
# Nominal geometry and with every printed section 0.1 smaller (print error). Retention itself is geometric (the 3.6 pin would have
# to pass a 0.15 gap, or drop 3 mm = arm 28 deg past rest against the lug), so the 0.1 error only matters through the sections.
from math import *
SIG = 50.0    # PETG tensile / flexural limit, MPa (datasheet ~50; conservative, no 2x on it)
L = 8.79; PHI = radians(30); AXH0 = 0.79577626   # arm length, rest lean, d' component of world x
def members(e):
    r = {}
    # jaw back bar: fixed-fixed beam along y between the slanted wall and the +y wall, span ~5.4, load at mid; section z 4.6 (244.9..249.5) x JAW_T 1.5
    span = 5.4 + 2 * e; h = 4.6 - e; t = 1.5 - e
    r['jaw back bar (fixed-fixed, span %.1f, %.1f x %.1f)' % (span, h, t)] = SIG * (h * t * t / 6) / (span / 8)
    # tip pin R1.8: cantilever above the bar junction, load at ~1.6 above it
    d = 3.6 - e; r['tip pin d %.1f (cantilever 1.6)' % d] = SIG * (pi * d ** 3 / 32) / 1.6
    # arm bar: bending at the hub; perpendicular force component = F * AXH0 * cos(PHI); bar w 3.6 (bending depth) x t 3.5
    w = 3.6 - e; tt = 3.5 - e; Mper = AXH0 * cos(PHI) * (L - 2.6)    # moment arm from the hub surface
    r['arm bar %.1f x %.1f at the hub' % (w, tt)] = SIG * (tt * w * w / 6) / Mper
    # lug: torque F*AXH0*(z lever 7.61) reacted at r ~4.2 on the stop wall; root section 3 (d') x 3.5 (t'), lever 1.2 from the hub surface
    T = AXH0 * L * cos(PHI); Flug = T / 4.2
    b = 3.0 - e; tl = 3.5 - e
    r['lug root %.1f x %.1f' % (b, tl)] = SIG * (tl * b * b / 6) / (Flug * 1.2)
    r['lug bearing (1.5 x %.1f, 40 MPa)' % tl] = 40.0 * 1.5 * tl / Flug
    # shaft: double-D (2.5 x 3.5) cantilever ~2.5 out of its bore, carries F
    dd = 2.5 - e; r['shaft double-D %.1f, lever 2.5' % dd] = SIG * (3.5 * dd * dd / 6) / 2.5
    return r
for e in (0.0, 0.1):
    print('print error %.1f mm:' % e)
    m = members(e)
    for k, v in sorted(m.items(), key=lambda kv: kv[1]): print('  %-48s %6.0f N' % (k, v))
    print('  -> pull-off (weakest) %.0f N  (target >= 40)' % min(m.values()))
