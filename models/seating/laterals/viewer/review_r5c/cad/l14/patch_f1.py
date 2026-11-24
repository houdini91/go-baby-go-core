# lane 14, F1: engrave the catch's part number on its child-side face (d' CATCH[0], hidden in the carrier's pocket).
# The other small parts (release shaft Ø3.5, release arm 3.6 thick, rear key plug 1.2, tell sleeve 2.4, pin caps) have no
# face that takes 2.5 mm text; they are identified by shape / colour (BOM). usage: python3 l14/patch_f1.py <in.fs> <out.fs>
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
old = '''        jobs = append(jobs, [pad, op, vector(0, 1, 0), np, "PD r5c", 5.0]);'''
assert s.count(old) == 1
s = s.replace(old, old + '''
        // lane 14 (F1): the catch, on its child-side face (d' CATCH[0], leaned with the blade), text along the lean
        const ez = normalize(dirD() * LD + dirT() * LT + vector(0, 0, 1));
        jobs = append(jobs, [car.ctch, QS(CATCH[0], (CATCH[2] + CATCH[3]) / 2, 224.0), ez, normalize(cross(ez, dirT())), "CT r5c", 2.5]);''')
open(dst, 'w').write(s)
