# lane 17 (reviewer finding 4, D7b): pad-face-to-pad-face width per depth piece x foam, r5c vs r5/r5b vs v1, against chest breadth.
# Geometry from the FS constants (identical in v1 / r5 / r5c: SHELL_T 4.5, A_REF 85, B_REF 88, YC_REF 34, WRAP 0.7, COVER_T 3),
# cross-checked on the cad/stl D1 F20 export (cover inner face min |x| 60.1 at y -20.6 = the front wrap edge).
# Cover inner face x(y) = shellXi(y, xs) - foam - COVER_T, shellXi = xs - SHELL_T - WRAP (A_REF - ex(y)).
# Chest breadth at axilla (standing, arms lowered onto the instrument), Snyder et al. 1977 #64 via NIST AnthroKids, as tabulated in
# ~/research/onshape/gobabygo/addons/laterals/chair_interfaces.md section 2: 2y P5 138, 2y P50 160, 5y P50 171, 5y P95 190.
import sys, os, numpy as np, trimesh
SHELL_T, A_REF, B_REF, YC, WRAP, COVER_T = 4.5, 85.0, 88.0, 34.0, 0.7, 3.0
def xi(y, xs): ex = A_REF * max(1 - abs((y - YC) / B_REF) ** 3, 0) ** (1 / 3); return xs - SHELL_T - WRAP * (A_REF - ex)
CHEST = [('2y P5', 138), ('2y P50', 160), ('5y P50', 171), ('5y P95', 190)]
VER = {'v1 (gbg_sidepad_v1.fs: depthX 104/92/80/68, 30 mm reference foam)': ([104, 92, 80, 68], [30]),
       'r5 / r5b (gbg_sidepad_r5.fs: XS 104 = D0 only, foam 5/10/20/30)': ([104], [5, 10, 20, 30]),
       'r5c (gbg_sidepad_r5c.fs: DEPTHS 104/92/80/68, foam 5/10/20/30)': ([104, 92, 80, 68], [5, 10, 20, 30])}
D = sys.argv[1] if len(sys.argv) > 1 else None
if D:
    m = trimesh.load(os.path.join(D, 'GBG-SP-CV-r5c neoprene cover 3 mm (reference, not printed).stl')); v = m.vertices * 1000
    print(f"check on the export (D1, F20): cover inner face min x {v[:, 0].min():.2f} (model {xi(-20.6, 92) - 20 - COVER_T:.2f} at y -20.6; front edge y {-27 + 6.4:.1f})")
for k, (deps, foams) in VER.items():
    print('\n' + k)
    print("  depth  foam | gap at chest centre y 30 | gap at the pad front edge y -20.6 (narrowest) | fits (centre gap >= chest breadth)")
    for xs in deps:
        for f in foams:
            gc = 2 * (xi(30, xs) - f - COVER_T); ge = 2 * (xi(-20.6, xs) - f - COVER_T)
            fits = ' '.join(f"{n}:{'Y' if gc >= b else 'n'}({(gc - b) / 2:+.0f}/side)" for n, b in CHEST)
            print(f"  D{[104, 92, 80, 68].index(xs)} x{xs:4.0f} F{f:2d} | {gc:6.1f} | {ge:6.1f} | {fits}")
