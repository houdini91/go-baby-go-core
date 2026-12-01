# lane 15 (F2b): the teardrop roof flanks at ROOF_ANG = 46 deg in the WORLD (lane 14 aimed at exactly 45.0 and the main flanks
# measured 44.7 on the STLs: l15/roof_flanks_94c2.log). World slope k = tan(ROOF_ANG); after the lean shear (d' += LD z) the
# child-side flank's world slope is mL / (1 + LD mL) and the parent side's mR / (1 - LD mR), so mL = k / (1 - LD k) and
# mR = k / (1 + LD k) (k = 1 gives lane 14's 1/(1-LD), 1/(1+LD)). The apex rises a (1/cos 46 - 1/cos 45) = 0.022 a = 0.19 mm.
# usage: python3 l15/patch_roof46.py <in.fs> <out.fs>
import sys
s = open(sys.argv[1]).read()
old = "    const mL = 1 / (1 - LD);  const mR = 1 / (1 + LD);\n"
assert s.count(old) == 1
s = s.replace(old, "    const kR = tan(ROOF_ANG * degree);  const mL = kR / (1 - LD * kR);  const mR = kR / (1 + LD * kR);   // lane 15: 46 deg in the world (45 + margin for the 0.3 residual)\n")
old2 = "const ROOF_RR = 2.0;"
assert s.count(old2) == 1
s = s.replace(old2, "const ROOF_RR = 2.0;  const ROOF_ANG = 46.0;")
s = s.replace("// S-frame slopes are mL = 1 / (1 - LD) on the child side (-d') and mR = 1 / (1 + LD) on the parent side, each tangent to the arch.",
              "// S-frame slopes are mL = k / (1 - LD k) on the child side (-d') and mR = k / (1 + LD k) on the parent side (k = tan ROOF_ANG,\n// lane 15: 46 deg, the STLs measured 44.7 at a 45 deg aim), each tangent to the arch.")
open(sys.argv[2], 'w').write(s)
