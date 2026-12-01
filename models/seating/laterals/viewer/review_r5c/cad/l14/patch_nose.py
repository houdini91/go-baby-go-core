# lane 14, D1: on the HI carriers (zs < 0) the collar's nose section (t' -42.4) is wider toward the child side and taller
# (d' 4.2 -> 2.5, z 229..253 -> 227..255, corner R 2.0 -> 2.5), so the rising arm leaves the collar through the nose cap's
# flat middle instead of its rounded corner: every arm-root and collar edge then takes R1.5 (scratch 'V8': S-HI + L-HI, both
# sides CLEAN). The LO carriers keep the as-built nose (V8 on S-LO breaks its own nose rounds; the as-built LO nose is clean).
# usage: python3 l14/patch_nose.py <in.fs> <out.fs>
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
old = '''    const cl = [[-42.4, 4.2, fx(-42.4) + 3.0, 229.0, 253.0, 2.0], [-41.0, 3.0, fx(-41.0) + 3.0, 224.0, 258.0, 3.0],'''
assert s.count(old) == 1
s = s.replace(old, '''    // lane 14 (D1): HI carriers: nose section d' 4.2 -> 2.5, z 229..253 -> 227..255, R 2.0 -> 2.5, so the rising arm leaves through
    // the cap's flat middle (the old rounded corner left a near-tangent sliver no R1.5 round could take); LO keeps the old nose
    const nose = zs < 0 ? [2.5, 227.0, 255.0, 2.5] : [4.2, 229.0, 253.0, 2.0];
    const cl = [[-42.4, nose[0], fx(-42.4) + 3.0, nose[1], nose[2], nose[3]], [-41.0, 3.0, fx(-41.0) + 3.0, 224.0, 258.0, 3.0],''')
open(dst, 'w').write(s)
